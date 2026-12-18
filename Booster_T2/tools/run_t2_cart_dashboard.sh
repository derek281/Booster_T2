#!/usr/bin/env bash
# Start the SLAM cart and the dashboard in the same ROS domain.
set -eo pipefail
tools="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
project="$(dirname "$tools")"
workspace="$project/ros2_ws"

export ROS_DOMAIN_ID="${ROS_DOMAIN_ID:-203}"
export ROS_AUTOMATIC_DISCOVERY_RANGE="${ROS_AUTOMATIC_DISCOVERY_RANGE:-LOCALHOST}"
export GZ_PARTITION="${GZ_PARTITION:-t2_cart_dashboard_${ROS_DOMAIN_ID}}"
# The cart server, GUI, and bridge all run in this WSL instance.
export GZ_IP="${GZ_IP:-127.0.0.1}"
landmark_python="${BOOSTER_T2_LANDMARK_PYTHON:-$HOME/booster_t2_yolo_venv/bin/python}"
export DASHBOARD_PORT="${DASHBOARD_PORT:-8003}"
export BOOSTER_DASHBOARD_SIM_DIR="${BOOSTER_DASHBOARD_SIM_DIR:-$(dirname "$project")/.booster-runtime/dashboard-cart-$ROS_DOMAIN_ID}"

if [[ ! "$DASHBOARD_PORT" =~ ^[0-9]{1,5}$ ]] || (( 10#$DASHBOARD_PORT < 1 || 10#$DASHBOARD_PORT > 65535 )); then
    echo "DASHBOARD_PORT must be a port number between 1 and 65535." >&2
    exit 2
fi
if command -v ss >/dev/null && ss -H -ltn "sport = :$((10#$DASHBOARD_PORT))" 2>/dev/null |
    awk 'NR { found=1 } END { exit !found }'; then
    echo "Port $DASHBOARD_PORT is already in use. Open the existing dashboard or set DASHBOARD_PORT to a free port before launching a new cart." >&2
    exit 1
fi

source /opt/ros/kilted/setup.bash
if [[ -f "$workspace/.gazebo-runtime/setup.bash" ]]; then
    source "$workspace/.gazebo-runtime/setup.bash"
fi
if [[ -n "${BOOSTER_ROS_INSTALL:-}" ]]; then
    source "$BOOSTER_ROS_INSTALL/local_setup.bash"
else
    cd "$workspace"
    colcon build --packages-select booster_t2_slam --symlink-install
    source install/local_setup.bash
fi

ros_home="${ROS_HOME:-$HOME/.ros}"
mkdir -p "$ros_home"
database_dir="$(mktemp -d "$ros_home/t2-cart-XXXXXXXX")"
database="$database_dir/map.db"
if [[ ! -x "$landmark_python" ]]; then
    printf 'Cart recognition requires the YOLO Python environment. Set BOOSTER_T2_LANDMARK_PYTHON to enable it.\n' >&2
    landmark_python=""
fi
sim_pid=
dashboard_pid=
cleanup() {
    trap - EXIT INT TERM
    if [[ -n "$dashboard_pid" ]]; then kill -TERM "$dashboard_pid" 2>/dev/null || true; fi
    if [[ -n "$sim_pid" ]]; then kill -INT "$sim_pid" 2>/dev/null || true; fi
    wait || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
env --default-signal=INT setsid ros2 launch --noninteractive booster_t2_slam simulation.launch.py \
    gazebo_gui:="${T2_CART_GUI:-true}" rviz:="${T2_CART_RVIZ:-true}" \
    odometry:=gazebo dashboard_tools:="$tools" landmark_python:="$landmark_python" database_path:="$database" &
sim_pid=$!
bash "$project/dashboard/scripts/start_dashboard.sh" --simulation-ros &
dashboard_pid=$!
printf 'Dashboard URL http://127.0.0.1:%s (ROS domain %s)\n' "$DASHBOARD_PORT" "$ROS_DOMAIN_ID"
wait -n "$sim_pid" "$dashboard_pid"
