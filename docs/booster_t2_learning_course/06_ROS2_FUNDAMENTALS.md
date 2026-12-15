# ROS 2 fundamentals

A node is a participant in a graph. An executable starts a process that may contain many nodes. Packages group code and dependencies. An overlay exposes installed packages on top of the underlay.

## Worked example

| Term | Meaning and project observation |
|---|---|
| Topic and type | A named channel carrying typed messages. The published camera topic is configurable independently of the Image type. |
| Service and action | Service has a request and response. Action has goal, feedback, result and cancellation. Check the actual graph before assigning an action client to a launcher. |
| Callback, timer, executor, group | Incoming work and timers become ready; an executor schedules callbacks subject to callback-group constraints. |
| QoS | Reliability, queue depth and durability govern transport. Reliable requested and best effort offered can be incompatible. |
| Parameters and remaps | Parameters configure behavior. Remaps resolve graph names. A launch value may become either. |
| Namespace and lifecycle | Namespaces resolve relative graph names. Lifecycle nodes expose managed states if implemented. |
| ROS time and TF | Choose simulation or system time consistently. TF relates frames at timestamps. URDF describes joints; robot_state_publisher uses joint state to compute link transforms. |

## Read the implementation

[slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · lines 68–79 in the inspected worktree.

```python
        DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),
        DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
        DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),
        DeclareLaunchArgument("odom_topic", default_value="/odom"),
        DeclareLaunchArgument("imu_topic", default_value="/rtabmap/unused_imu"),
        DeclareLaunchArgument("frame_id", default_value="base_footprint"),
        DeclareLaunchArgument("odom_frame_id", default_value="odom"),
        DeclareLaunchArgument("vo_frame_id", default_value="rgbd_odom"),
        DeclareLaunchArgument("odometry", default_value="tf", choices=["tf", "topic", "rgbd"],
                              description="External TF, external Odometry topic, or official RGB-D fallback"),
        DeclareLaunchArgument("localization", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("initial_pose", default_value="", description="Optional RTAB-Map localization seed"),
```

```mermaid
flowchart LR
  N0["Publisher and typed sample"]
  N1["RMW discovery and transport"]
  N2["Executor readiness"]
  N3["Subscriber callback"]
  N0 --> N1 --> N2 --> N3
```

## Inspect it

Use `ros2 topic list -t` to see names and types. Use `ros2 topic info <actual_topic> --verbose` to compare endpoint QoS. Discovery alone does not prove samples are flowing.

[ROS 2 Kilted concepts](https://docs.ros.org/en/kilted/Concepts.html)
