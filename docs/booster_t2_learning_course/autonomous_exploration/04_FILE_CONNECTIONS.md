# Autonomous exploration · File Connections

Follow the installed entry point, then verify who constructs the receiver and who publishes matching data. Files listed together may run in separate processes.

[physical_exploration.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py)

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

[Course index](../00_START_HERE.md)
