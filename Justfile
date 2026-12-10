set shell := ['powershell.exe', '-NoProfile', '-Command']

# List recipes
default:
    @just --list

# Build the image and start PX4 + Gazebo (first build is slow, later starts are fast)
build:
    docker compose up -d --build

# Start PX4 with its built-in SIH physics instead of Gazebo (fast, no camera)
sim-fast:
    $env:PX4_TARGET = 'sihsim_quadx'; docker compose up -d

# Start PX4 + Gazebo natively in WSL (GUI via WSLg), e.g. `just sim-wsl gz_x500_mono_cam test_field`
sim-wsl target='gz_x500' world='default':
    wsl -d Ubuntu --cd "{{justfile_directory()}}" -- bash sim/run_wsl.sh {{target}} {{world}}

# Stop the simulator
down:
    docker compose down

# Follow simulator logs
logs:
    docker logs -f px4-sitl

# Read-only MAVLink check against the running sim
check:
    uv run python -m scripts.connect_check

# Run tests, e.g. `just test` or `just test tests/unit -k takeoff`
test *args:
    uv run pytest -n auto --dist loadscope {{args}}
