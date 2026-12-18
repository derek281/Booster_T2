#!/usr/bin/env bash
# Start the dashboard and physical ROS graph on the same host.
set -eo pipefail
project="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
export BOOSTER_ROS_DISTRO="${BOOSTER_ROS_DISTRO:-kilted}"
export BOOSTER_ROS_INSTALL="${BOOSTER_ROS_INSTALL:-$project/ros2_ws/install-physical}"
rgb_topic=/boostercamera/head/rgb
depth_topic=/boostercamera/head/depth
database_arg=()
explicit_database=false
for argument in "$@"; do
    case "$argument" in
        rgb_topic:=*) rgb_topic="${argument#rgb_topic:=}" ;;
        depth_topic:=*) depth_topic="${argument#depth_topic:=}" ;;
        database_path:=?*) explicit_database=true ;;
    esac
done
if [[ "$explicit_database" == false ]]; then
    database_arg=("database_path:=${ROS_HOME:-$HOME/.ros}/t2_physical_$(date +%Y%m%d_%H%M%S_%N).db")
fi
export DASHBOARD_CAMERA_TOPICS="${DASHBOARD_CAMERA_TOPICS:-$rgb_topic,$depth_topic}"
export BOOSTER_DASHBOARD_PROJECTION_RGB="$rgb_topic"

if [[ ! -r "$BOOSTER_ROS_INSTALL/local_setup.bash" ]]; then
    printf 'Physical ROS overlay is missing at %s\nBuild the hardware overlay using %s\n' \
        "$BOOSTER_ROS_INSTALL" "$project/docs/physical_t2.md" >&2
    exit 1
fi

source "/opt/ros/$BOOSTER_ROS_DISTRO/setup.bash"
source "$BOOSTER_ROS_INSTALL/local_setup.bash"

export BOOSTER_DASHBOARD_PHYSICAL_DIR="$(mktemp -d /tmp/t2-physical-dashboard.XXXXXXXX)"
export BOOSTER_DASHBOARD_PROJECTION_SCRIPT="$project/tools/dashboard_cart_perception.py"
launch_pid=
dashboard_pid=
cleanup() {
    trap - EXIT INT TERM
    if [[ -n "$dashboard_pid" ]]; then kill -TERM "$dashboard_pid" 2>/dev/null || true; fi
    if [[ -n "$launch_pid" ]]; then kill -INT "$launch_pid" 2>/dev/null || true; fi
    wait || true
    rm -f -- "$BOOSTER_DASHBOARD_PHYSICAL_DIR/cart-perception.json"
    rmdir -- "$BOOSTER_DASHBOARD_PHYSICAL_DIR" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

env --default-signal=INT setsid ros2 launch --noninteractive booster_t2_slam physical_dashboard.launch.py "$@" "${database_arg[@]}" &
launch_pid=$!
bash "$project/dashboard/scripts/start_dashboard.sh" --ros-control &
dashboard_pid=$!
wait -n "$launch_pid" "$dashboard_pid"
