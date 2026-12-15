# Physical preview launch

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 15–23

Resolve installed package and declare parameters.

```python
  15  def generate_launch_description():
  16      share = Path(get_package_share_directory("booster_t2_slam"))
  17      depth = LaunchConfiguration("depth_topic")
  18      base = LaunchConfiguration("base_frame")
  19      return LaunchDescription([
  20          DeclareLaunchArgument("hardware_motion", default_value="false", choices=["true", "false"]),
  21          DeclareLaunchArgument("start_slam", default_value="true"),
  22          DeclareLaunchArgument("exploration_rviz", default_value="true"),
  23          DeclareLaunchArgument("base_frame", default_value="base_footprint"),
```

## Lines 24–39

Optional SLAM include and frontier node parameters.

```python
  24          DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
  25          DeclareLaunchArgument("clearance_m", default_value="0.45"),
  26          IncludeLaunchDescription(
  27              PythonLaunchDescriptionSource(str(share / "launch/physical_robot.launch.py")),
  28              launch_arguments={"use_sim_time": "false", "frame_id": base, "depth_topic": depth,
  29                                "localization": "false", "rviz": "false"}.items(),
  30              condition=IfCondition(LaunchConfiguration("start_slam")),
  31          ),
  32          Node(
  33              package="booster_t2_slam", executable="physical_frontier", output="screen",
  34              parameters=[{
  35                  "hardware_motion": ParameterValue(LaunchConfiguration("hardware_motion"), value_type=bool),
  36                  "base_frame": ParameterValue(base, value_type=str),
  37                  "depth_topic": ParameterValue(depth, value_type=str),
  38                  "clearance_m": ParameterValue(LaunchConfiguration("clearance_m"), value_type=float),
  39              }],
```

## Lines 40–46

Optional RViz display.

```python
  40          ),
  41          Node(
  42              package="rviz2", executable="rviz2", name="physical_exploration_rviz",
  43              condition=IfCondition(LaunchConfiguration("exploration_rviz")),
  44              arguments=["-d", str(share / "config/physical_navigation.rviz")],
  45          ),
  46      ])
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
