#!/usr/bin/env bash
# Loopback by default. ROS bridge processes are managed separately.
set -euo pipefail
dash="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
project="$(cd -- "$dash/.." && pwd)"
port="${DASHBOARD_PORT:-8000}"
bind_address="${DASHBOARD_BIND_ADDRESS:-127.0.0.1}"
workspace_setup="${BOOSTER_ROS_INSTALL:-$project/ros2_ws/install}/setup.bash"

if [[ ! "$port" =~ ^[0-9]{1,5}$ ]] || (( 10#$port < 1 || 10#$port > 65535 )); then
  echo "DASHBOARD_PORT must be a port number between 1 and 65535." >&2
  exit 2
fi

if [[ $# -gt 1 ]]; then
  echo "Pass exactly one dashboard profile." >&2
  exit 2
fi
case "${1:---simulation}" in
  --demo) profile=demonstration ;;
  --simulation) profile=simulation ;;
  --simulation-ros) profile=simulation_ros ;;
  --ros) profile=monitoring ;;
  --ros-control) profile=guarded_control ;;
  *) echo "Usage: $0 [--demo|--simulation|--simulation-ros|--ros|--ros-control]" >&2; exit 2 ;;
esac
if [[ "$bind_address" != 127.0.0.1 ]]; then
  if [[ "$profile" != simulation && "$profile" != simulation_ros ]]; then
    echo "LAN access is available only for simulation dashboard profiles." >&2
    exit 2
  fi
  if ! /usr/bin/python3 - "$bind_address" "${DASHBOARD_LAN_CLIENT:-}" <<'PYTHON'
import ipaddress
import sys

try:
    addresses = [ipaddress.IPv4Address(value) for value in sys.argv[1:]]
except ValueError:
    sys.exit(1)
sys.exit(any(address.is_unspecified or address.is_multicast or address.is_loopback for address in addresses))
PYTHON
  then
    echo "Set DASHBOARD_BIND_ADDRESS to this PC's LAN IPv4 and DASHBOARD_LAN_CLIENT to the second PC's IPv4." >&2
    exit 2
  fi
fi
export DASHBOARD_PROFILE="$profile"
if [[ "$profile" == demonstration || "$profile" == simulation ]]; then
  export DASHBOARD_MOCK_MODE=true
  if [[ "$profile" == simulation ]]; then
    export DASHBOARD_MOCK_SCENARIO=idle
  fi
else
  export DASHBOARD_MOCK_MODE=false
  distro="${BOOSTER_ROS_DISTRO:-${ROS_DISTRO:-kilted}}"
  ros_setup="/opt/ros/$distro/setup.bash"
  if [[ ! -r "$ros_setup" ]]; then
    echo "ROS setup is missing at $ros_setup. Set BOOSTER_ROS_DISTRO to the installed distribution." >&2
    exit 1
  fi
  # ROS setup scripts can refer to unset environment variables.
  set +u
  source "$ros_setup"
  if [[ -r "$workspace_setup" ]]; then
    source "$workspace_setup"
  fi
  set -u
  if [[ "$profile" == simulation_ros ]]; then
    export DASHBOARD_CAMERA_TOPICS="${DASHBOARD_CAMERA_TOPICS:-/boostercamera/head/rgb,/boostercamera/head/depth}"
  fi
fi

if command -v ss >/dev/null && ss -H -ltn "sport = :$((10#$port))" 2>/dev/null | awk 'NR { found=1 } END { exit !found }'; then
  echo "Port $port is already in use. Open the existing dashboard or set DASHBOARD_PORT to a free port." >&2
  exit 1
fi

python="${DASHBOARD_PYTHON:-python3}"
if [[ -z "${DASHBOARD_PYTHON:-}" && -x "$dash/backend/.venv/bin/python" ]]; then
  python="$dash/backend/.venv/bin/python"
fi
python_entry=(-m uvicorn)
if [[ "$profile" != demonstration && "$profile" != simulation ]] &&
   ! "$python" -c 'import rclpy; import sensor_msgs.msg' >/dev/null 2>&1; then
  # Append distro packages after the venv so its FastAPI dependencies still win.
  if "$python" -c 'import sys; sys.path.append("/usr/lib/python3/dist-packages"); import fastapi; import rclpy; import sensor_msgs.msg' >/dev/null 2>&1; then
    python_entry=(-c 'import runpy, sys; sys.path.append("/usr/lib/python3/dist-packages"); runpy.run_module("uvicorn", run_name="__main__")')
  else
    echo "ROS sensor imports are unavailable in $python. Check the sourced ROS distribution and use a compatible Python virtual environment with Ubuntu NumPy visible." >&2
  fi
fi
echo "Dashboard profile $profile at http://$bind_address:$((10#$port))"
cd "$dash/backend"
exec "$python" "${python_entry[@]}" app.main:app --no-proxy-headers --host "$bind_address" --port "$((10#$port))"
