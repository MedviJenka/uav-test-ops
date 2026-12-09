"""Flight control entry point (work in progress).

Run from the project root:  uv run python -m uav.controls
"""

import asyncio

from uav.connection import connect_autopilot, wait_until_healthy


async def main() -> None:
    async with connect_autopilot() as system:
        await wait_until_healthy(system)
        # Next: ActionAsync(system) from mavsdk.asyncio.plugins.action for
        # set_takeoff_altitude(), arm(), takeoff(), land(); catch ActionError.


if __name__ == '__main__':
    asyncio.run(main())
