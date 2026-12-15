#!/usr/bin/env bash
set -euo pipefail

tools_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
project="$(dirname -- "$tools_dir")"
output="$(dirname -- "$project")/.booster-runtime/dashboard-simulation"
config="$project/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz"
python="${BOOSTER_T2_CAPTURE_PYTHON:-/usr/bin/python3}"

if ! command -v rviz2 >/dev/null || [[ -z "${DISPLAY:-}" ]]; then
    echo "Source the physical ROS overlay and run this script in the dashboard PC's graphical session." >&2
    exit 1
fi
"$python" -c 'import PIL'
setsid rviz2 -d "$config" --ros-args -p use_sim_time:=false &
rviz_pid=$!
capture_pid=
cleanup() {
    if [[ -n "$capture_pid" ]]; then
        kill "$capture_pid" 2>/dev/null || true
        wait "$capture_pid" 2>/dev/null || true
    fi
    kill -- "-$rviz_pid" 2>/dev/null || true
    wait "$rviz_pid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
"$python" "$tools_dir/dashboard_simulation_capture.py" "$output" --physical-rviz "$rviz_pid" &
capture_pid=$!
wait -n "$rviz_pid" "$capture_pid"
