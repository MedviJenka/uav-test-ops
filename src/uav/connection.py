"""Shared MAVSDK connection helpers for talking to PX4 SITL."""

import asyncio
from contextlib import asynccontextmanager
from typing import Any, AsyncIterator, Optional

from mavsdk.asyncio import ComponentType, Configuration, Mavsdk, System
from mavsdk.asyncio.plugins.telemetry import TelemetryAsync

from uav.ops.logger import log

# PX4 SITL sends its offboard/API MAVLink stream to UDP 14540 on the host.
CONNECTION_URL = "udpin://0.0.0.0:14540"
DISCOVERY_TIMEOUT_S = 30.0
HEALTH_TIMEOUT_S = 60.0


@asynccontextmanager
async def connect_autopilot(
    url: str = CONNECTION_URL,
    timeout_s: float = DISCOVERY_TIMEOUT_S,
) -> AsyncIterator[System]:
    """Open a MAVSDK connection and yield the first autopilot found."""
    config = Configuration.create_with_component_type(ComponentType.GROUND_STATION)
    async with Mavsdk(config) as mavsdk:
        await mavsdk.add_any_connection(url)
        log.fire("Listening on {url}, waiting up to {timeout_s:.0f}s for PX4...", url=url, timeout_s=timeout_s)

        system = await mavsdk.first_autopilot(timeout_s=timeout_s)
        if system is None:
            raise ConnectionError(
                f"No autopilot found on {url} within {timeout_s:.0f}s. "
                "Is the sim running (docker ps)? Did Windows Firewall block python.exe?"
            )
        log.fire("Connected: system id {system_id}", system_id=await system.get_system_id())
        yield system


async def first(stream: AsyncIterator[Any]) -> Optional[Any]:
    """Return the first value from a telemetry subscription."""
    async for value in stream:
        return value
    return None


async def wait_until_healthy(system: System, timeout_s: float = HEALTH_TIMEOUT_S) -> None:
    """Block until PX4 reports all health checks OK (EKF, GPS, ...), or raise TimeoutError."""
    telemetry = TelemetryAsync(system)
    log.fire("Waiting up to {timeout_s:.0f}s for health checks (EKF/GPS)...", timeout_s=timeout_s)
    async with asyncio.timeout(timeout_s):
        async for ok in telemetry.subscribe_health_all_ok():
            if ok:
                log.fire("Health: all OK, vehicle is ready to arm.")
                return
