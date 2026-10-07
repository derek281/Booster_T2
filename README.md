# Build the workspace once:

```bash
# Load ROS 2 Humble, then build every package in ros2_ws/src
# (booster_t2_ros_bridge, booster_ros2_interface, booster_sdk_msgs, humanoid_perception).
# Re-run after changing any C++/Python source or package.xml/CMakeLists.txt.
cd ~/robot_project/booster_t2/ros2_ws && source /opt/ros/humble/setup.bash && colcon build
```

# Start the bridge and teleop nodes, then the dashboard:

```bash
cd ~/robot_project/booster_t2/ros2_ws

source /opt/ros/humble/setup.bash
source install/setup.bash

export ROS_DOMAIN_ID=20
export ROS_LOCALHOST_ONLY=0

export BOOSTER_IFACE="eth0"
export BOOSTER_SDK_DOMAIN=0

echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
echo "BOOSTER_SDK_DOMAIN=$BOOSTER_SDK_DOMAIN"
echo "BOOSTER_IFACE=$BOOSTER_IFACE"

ip addr show "$BOOSTER_IFACE"

ros2 run booster_t2_ros_bridge booster_t2_teleop_node \
  --ros-args \
  -p sdk_backend_enabled:=true \
  -p physical_execution_enabled:=true \
  -p sdk_domain_id:="$BOOSTER_SDK_DOMAIN" \
  -p sdk_network_interface:="$BOOSTER_IFACE"


cd ~/robot_project/booster_t2/dashboard && ./scripts/start_dashboard.sh --ros
```
```
# Load ROS 2 and the overlay built above (needed in every new shell).
# Status bridge: publishes /booster_t2/bridge/status and /booster_t2/bridge/capabilities
# (every publish_period_ms, default 500 ms) and serves /booster_t2/bridge/get_status.
# Teleop bridge: listens on /booster_t2/teleop/cmd_vel, /deadman and /execute_enable,
# reports on /booster_t2/teleop/status, and stops the robot if no command arrives
# within watchdog_ms (default 500 ms).
# Dashboard (FastAPI + built frontend) at http://127.0.0.1:8000.
# --ros connects to ROS; without it the dashboard runs in mock mode.
# The script also starts the two nodes above if they are not already running.
```

Teleop accepts requests while Booster T2 is offline if the local ROS runtime
and command path are running. Robot telemetry still shows OFFLINE/STALE.
The SDK transport initializes without waiting for robot discovery; SDK RPCs
report errors/timeouts when the robot cannot respond. Offline acceptance does
not mean the robot executed a command. With `physical_execution_enabled:=true` (as above), teleop sends SDK commands when the deadman and execution request are held.


In `--ros` mode, the dashboard launcher also starts `booster_t2_actions_node`.
Motions → Execute sends an approved action through `/booster_t2/actions/rpc`
to the official `B1LocoClient` on `BOOSTER_SDK_DOMAIN` and `BOOSTER_IFACE`.
The local ROS domain can differ from the SDK domain. SDK acknowledgement is
shown as ACKNOWLEDGED; completion is not reported by the SDK. Timeouts and
robot refusals are shown without claiming success. Mock mode sends no SDK commands.

After updating the action bridge, rebuild and restart the dashboard and any
previously started teleop/action nodes:

```bash
cd ~/robot_project/booster_t2/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select booster_t2_ros_bridge --symlink-install
source install/setup.bash
export BOOSTER_IFACE=eth0
export BOOSTER_SDK_DOMAIN=0
cd ../dashboard
./scripts/start_dashboard.sh --ros
```

Gripper actions require an installed compatible gripper. Dexterous-hand actions
use the Inspire six-axis profile (type 0); open = 1000, close = 350, and custom
grasp interpolates between them. Other hand models need their own profiles.
Custom trajectory load/activate/unload remain unavailable until a trajectory
artifact and its ID are configured. Unsupported T2 APIs remain unavailable.
