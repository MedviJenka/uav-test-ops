#!/usr/bin/env bash
# Start PX4 SITL + Gazebo natively in WSL Ubuntu.
# Usage: sim/run_wsl.sh [target] [world]     e.g. sim/run_wsl.sh gz_x500 test_field
# Optional env: PX4_DIR, PX4_HOME_LAT/LON/ALT (all three), PX4_GZ_MODEL_POSE="x,y,z,roll,pitch,yaw"
set -euo pipefail

TARGET="${1:-gz_x500}"
WORLD="${2:-default}"
PX4_DIR="${PX4_DIR:-$HOME/PX4-Autopilot}"
REPO_WORLDS="$(cd "$(dirname "$0")" && pwd)/worlds"
PX4_WORLDS="$PX4_DIR/Tools/simulation/gz/worlds"

# PX4 only loads worlds from its own folder, so link this repo's worlds in.
for world_file in "$REPO_WORLDS"/*.sdf; do
    [ -e "$world_file" ] && ln -sf "$world_file" "$PX4_WORLDS/"
done

if [ ! -e "$PX4_WORLDS/$WORLD.sdf" ]; then
    echo "Unknown world '$WORLD'. Available:" >&2
    ls "$PX4_WORLDS" | sed 's/\.sdf$//' >&2
    exit 1
fi

cd "$PX4_DIR"
PX4_GZ_WORLD="$WORLD" exec make px4_sitl "$TARGET"
