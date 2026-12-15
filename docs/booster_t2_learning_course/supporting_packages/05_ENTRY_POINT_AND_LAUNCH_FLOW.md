# Interfaces, bringup and SDK bridge · Entry Point And Launch Flow

Generated ROS interfaces define data structures. CMake links native nodes and bridge code. Launch selects which processes are started.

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

Read arguments and dependency checks before the first constructor. Distinguish launch actions from executable entry points and imported helpers.

[Course index](../00_START_HERE.md)
