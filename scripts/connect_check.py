"""
Read-only connection check against the PX4 SITL container.

Listens for MAVLink on UDP 14540 (PX4 sends there), finds the autopilot,
and prints a few telemetry values. It never arms or moves the vehicle.

Run from the project root:  uv run python -m scripts.connect_check
"""

import asyncio

from mavsdk.asyncio.plugins.telemetry import TelemetryAsync

from uav.connection import connect_autopilot, first, wait_until_healthy
from uav.ops.logger import log


async def main() -> None:
    async with connect_autopilot() as system:
        telemetry = TelemetryAsync(system)
        log.fire("Flight mode: {flight_mode}", flight_mode=await first(telemetry.subscribe_flight_mode()))
        log.fire("Armed:       {armed}", armed=await first(telemetry.subscribe_armed()))
        battery = await first(telemetry.subscribe_battery())
        if battery is not None:
            log.fire("Battery:     {voltage_v:.2f} V", voltage_v=battery.voltage_v)

        await wait_until_healthy(system)

        position = await first(telemetry.subscribe_position())
        if position is not None:
            log.fire(
                "Position:    {lat:.6f}, {lon:.6f}  alt AMSL {alt_amsl_m:.1f} m / AGL {alt_agl_m:.1f} m",
                lat=position.latitude_deg,
                lon=position.longitude_deg,
                alt_amsl_m=position.absolute_altitude_m,
                alt_agl_m=position.relative_altitude_m,
            )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (ConnectionError, TimeoutError) as exc:
        raise SystemExit(f"Connection check failed: {exc or 'timed out'}") from exc
