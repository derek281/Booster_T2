# Build the workspace once:

```bash
cd ~/robot_project/booster_t2/ros2_ws && source /opt/ros/humble/setup.bash && colcon build
```

# Start the bridge and teleop nodes, then the dashboard:

```bash
source /opt/ros/humble/setup.bash && source ~/robot_project/booster_t2/ros2_ws/install/setup.bash
ros2 run booster_t2_ros_bridge booster_t2_bridge_node &
ros2 run booster_t2_ros_bridge booster_t2_teleop_node &
cd ~/robot_project/booster_t2/dashboard && ./scripts/start_dashboard.sh --ros
```