# Integrated ROS 2 topics

| Interface | Type | Producer |
| --- | --- | --- |
| `/boostercamera/head/rgb`, `/boostercamera/head/depth` | `sensor_msgs/msg/Image` | Gazebo bridge or configured physical input |
| `/boostercamera/head/rgb/camera_info` | `sensor_msgs/msg/CameraInfo` | Gazebo bridge or configured physical input |
| `/booster/common/diagnostics` | `diagnostic_msgs/msg/DiagnosticArray` | Input monitor |
| `/joint_states` | `sensor_msgs/msg/JointState` | Simulated cart head, or configured physical feedback |
| `/booster_t2/gazebo/joint_states` | `sensor_msgs/msg/JointState` | Walking simulator |
| `/sim2real/preview/joint_states` | `sensor_msgs/msg/JointState` | Visualization-only recorder playback |
| `/auto_scan/status`, `/sim2real/motion_status` | `std_msgs/msg/String` | Simulated scanner and recorder |
| `/rtabmap/map`, `/rtabmap/cloud_map` | `OccupancyGrid`, `PointCloud2` | RTAB-Map |
| `/booster_t2/autonomy/path`, `/booster_t2/autonomy/status` | `Path`, `String` | Frontier planner |

These are project interfaces. See [native interface evidence](BOOSTER_T2_NATIVE_INTERFACES.md).
