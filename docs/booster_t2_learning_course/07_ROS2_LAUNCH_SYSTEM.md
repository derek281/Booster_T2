# ROS 2 launch system

Launch is a process description. LaunchDescription and DeclareLaunchArgument are in the ROS launch package. LaunchConfiguration is a substitution from launch.substitutions. Node is an action from launch_ros.actions. An included child resolves forwarded arguments in its launch context.

## Worked example

OpaqueFunction receives the launch context at evaluation. LaunchConfiguration.perform reads its value, frequently text. Python regards the nonempty string "false" as true, so code must convert it or delegate to launch conditions. IfCondition and UnlessCondition apply action selection; PythonExpression evaluates an expression at launch time. SetEnvironmentVariable changes environment scope and launch_ros SetParameter contributes scoped node parameters. The generated launch index records which names appear locally.

## Read the implementation

[rgbd_mapping.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · lines 25–36 in the inspected worktree.

```python
    rtabmap = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(official_launch),
        launch_arguments={
            # Runtime
            "use_sim_time": use_sim_time,
            "localization": LaunchConfiguration("localization"),
            "initial_pose": LaunchConfiguration("initial_pose"),
            "namespace": "rtabmap",
            # RTAB-Map always creates a GPS subscription. Keep it hidden and unused.
            "gps_topic": "_unused_gps",

            # Robot and TF frames
```

```mermaid
flowchart LR
  N0["Bash argument"]
  N1["Declared launch value"]
  N2["Include and forwarded values"]
  N3["Child Node action"]
  N4["Parameters and remaps"]
  N0 --> N1 --> N2 --> N3 --> N4
```

## Inspect it

After sourcing a verified overlay, `ros2 launch booster_t2_slam slam.launch.py --show-args` exposes arguments without starting the node graph. Read the included launch to find the final executable.

[ROS 2 Kilted launch tutorials](https://docs.ros.org/en/kilted/Tutorials/Intermediate/Launch/Launch-Main.html)
