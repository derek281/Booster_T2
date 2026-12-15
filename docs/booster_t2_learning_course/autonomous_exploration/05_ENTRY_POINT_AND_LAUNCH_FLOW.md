# Autonomous exploration · Entry Point And Launch Flow

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

[physical_exploration.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · lines 15–24 in the inspected worktree.

```python
def generate_launch_description():
    share = Path(get_package_share_directory("booster_t2_slam"))
    depth = LaunchConfiguration("depth_topic")
    base = LaunchConfiguration("base_frame")
    return LaunchDescription([
        DeclareLaunchArgument("hardware_motion", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("start_slam", default_value="true"),
        DeclareLaunchArgument("exploration_rviz", default_value="true"),
        DeclareLaunchArgument("base_frame", default_value="base_footprint"),
        DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
```

Read arguments and dependency checks before the first constructor. Distinguish launch actions from executable entry points and imported helpers.

[Course index](../00_START_HERE.md)
