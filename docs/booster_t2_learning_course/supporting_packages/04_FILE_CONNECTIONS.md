# Interfaces, bringup and SDK bridge · File Connections

Follow the installed entry point, then verify who constructs the receiver and who publishes matching data. Files listed together may run in separate processes.

[full_system.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py) · [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · [booster_sdk_locomotion_backend.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/CMakeLists.txt)

[full_system.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py) · lines 59–68 in the inspected worktree.

```python
def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("mode", default_value="SIM", choices=["SIM", "SHADOW", "REAL"]),
        DeclareLaunchArgument("enable_rviz", default_value="true"),
        DeclareLaunchArgument("gazebo_gui", default_value="true"),
        DeclareLaunchArgument("keyboard", default_value="false"),
        DeclareLaunchArgument("start_simulator", default_value="true"),
        DeclareLaunchArgument("enable_slam", default_value="true"),
        DeclareLaunchArgument("enable_auto_scan", default_value="false"),
        DeclareLaunchArgument("enable_exploration", default_value="false"),
```

[Course index](../00_START_HERE.md)
