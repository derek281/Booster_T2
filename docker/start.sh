#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$0")/.."
compose=(docker compose)
if ! docker info >/dev/null 2>&1; then
    compose=(sudo docker compose)
fi
"${compose[@]}" up -d --build dev
"${compose[@]}" exec -T dev bash -e <<'BUILD'
source /opt/ros/kilted/setup.bash
cmake -S . -B build
cmake --build build --target booster_t2_core --parallel 2
cd ros2_ws
CMAKE_BUILD_PARALLEL_LEVEL=2 colcon build --executor sequential --symlink-install --cmake-args -DBUILD_TESTING=OFF
source install/local_setup.bash
ros2 pkg prefix booster_t2_ros_bridge
/opt/dashboard/bin/python -c 'import fastapi, uvicorn, rclpy'
BUILD
"${compose[@]}" exec dev bash
