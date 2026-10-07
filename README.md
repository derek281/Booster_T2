# Build the workspace once:

```bash
# Load ROS 2 Humble, then build every package in ros2_ws/src
# (booster_t2_ros_bridge, booster_ros2_interface, booster_sdk_msgs, humanoid_perception).
# Re-run after changing any C++/Python source or package.xml/CMakeLists.txt.
cd ~/robot_project/booster_t2/ros2_ws && source /opt/ros/humble/setup.bash && colcon build
```

# Start the bridge and teleop nodes, then the dashboard:

```bash
# Load ROS 2 and the overlay built above (needed in every new shell).
source /opt/ros/humble/setup.bash && source ~/robot_project/booster_t2/ros2_ws/install/setup.bash

# Status bridge: publishes /booster_t2/bridge/status and /booster_t2/bridge/capabilities
# (every publish_period_ms, default 500 ms) and serves /booster_t2/bridge/get_status.
ros2 run booster_t2_ros_bridge booster_t2_bridge_node &

# Teleop bridge: listens on /booster_t2/teleop/cmd_vel, /deadman and /execute_enable,
# reports on /booster_t2/teleop/status, and stops the robot if no command arrives
# within watchdog_ms (default 500 ms).
ros2 run booster_t2_ros_bridge booster_t2_teleop_node &

# Dashboard (FastAPI + built frontend) at http://127.0.0.1:8000.
# --ros connects to ROS; without it the dashboard runs in mock mode.
# The script also starts the two nodes above if they are not already running.
cd ~/robot_project/booster_t2/dashboard && ./scripts/start_dashboard.sh --ros
```
