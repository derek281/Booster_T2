# The project as one robot system

Think of the project as independent programs that exchange evidence about images, pose, motion and faults. Firmware provides sensor and state endpoints. A Jetson or a development PC can host compatible ROS consumers. The SDK supplies client and data interfaces. ROS supplies a typed graph. RTAB-Map estimates and assembles maps, perception identifies observations, and the browser displays evidence and sends scoped commands.

## Worked example

A frame may produce both depth points for SLAM and detected text for the dashboard. Each consumer has its own input rate and output; seeing text says little about whether the pose is valid.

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
  N0["Camera / odometry"]
  N1["ROS 2 topics and TF"]
  N2["SLAM and perception"]
  N3["Map and detections"]
  N4["RViz or dashboard"]
  N0 --> N1 --> N2 --> N3 --> N4
```

## Inspect it

Read launch arguments before using a runtime graph. Identify which process publishes each input. Compare the architecture, simulation and physical chapters.
