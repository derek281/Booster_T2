#!/usr/bin/env bash
# Start the dashboard backend on this computer only (127.0.0.1:8000).
#
#   scripts/start_backend.sh            # mock mode (default, no robot/ROS needed)
#   scripts/start_backend.sh --ros      # ROS 2 mode (bridge + teleop nodes running)
#
# Normally use scripts/start_dashboard.sh, which also builds the UI.
set -eo pipefail
DASH="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ROOT="$(cd "$DASH/.." && pwd)"

# Local-only by design: never bind a network-facing address.
HOST="127.0.0.1"
PORT="${DASHBOARD_PORT:-8000}"

MODE="mock"
[[ "${1:-}" == "--ros" ]] && MODE="ros"

if [[ "$MODE" == "ros" ]]; then
  export DASHBOARD_MOCK_MODE=false
  ros_distro="${BOOSTER_ROS_DISTRO:-${ROS_DISTRO:-}}"
  if [[ -z "$ros_distro" ]]; then
      ros_distro=humble
      [[ -f /opt/ros/kilted/setup.bash ]] && ros_distro=kilted
  fi
  ros_setup="/opt/ros/$ros_distro/setup.bash"
  ros_install="${BOOSTER_ROS_INSTALL:-$ROOT/ros2_ws/install}"
  # shellcheck disable=SC1091
  source "$ros_setup" || exit 1
  if [[ -f "$ros_install/setup.bash" ]]; then
    # shellcheck disable=SC1091
    source "$ros_install/setup.bash" || exit 1
  fi
else
  export DASHBOARD_MOCK_MODE="${DASHBOARD_MOCK_MODE:-true}"
fi

PY="python3"
[[ -x "$DASH/backend/.venv/bin/python" ]] && PY="$DASH/backend/.venv/bin/python"

echo "Backend: mode=$MODE  ->  open http://$HOST:$PORT"
cd "$DASH/backend"
exec "$PY" -m uvicorn app.main:app --host "$HOST" --port "$PORT"


# TEMPORARY BOOSTER T2 CAMERA TEST TOPICS
export DASHBOARD_CAMERA_TOPICS="/camera/color/image_raw,/camera/waist/color/image_raw"
