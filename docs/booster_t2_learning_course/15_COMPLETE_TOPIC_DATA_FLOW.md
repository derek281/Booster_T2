# Topic data flow

Follow a value all the way from producer through timestamp, frame and representation to consumer. The graph can list an advertised interface before a single message arrives.

| Stream | Input and representation | Conversion and consumer |
|---|---|---|
| RGB | sensor_msgs/Image with header, dimensions, encoding, stride and bytes | Decode and check color order for OCR/detection or feed RGB-D synchronization. |
| Depth | sensor_msgs/Image with depth encoding and matching calibration | Convert to meters using the actual encoding, project with CameraInfo, and use TF at the stamp. |
| CameraInfo | Intrinsics, distortion, projection and image geometry | Validate matching resolution and optical frame before projection. |
| IMU | Angular velocity, acceleration, possible orientation and covariance | Check units and frame; examine inactive/default IMU wiring in the launch profile. |
| Odometry | nav_msgs/Odometry with pose, twist, frames and covariance | TF, an odometry message or RGB-D estimation can supply the SLAM motion input. |
| Joint states / TF | Joint names and positions, stamped parent-to-child transforms | State publisher and model turn joints into observation-time link poses. |
| Cloud / occupancy | PointCloud2 describes samples and fields; OccupancyGrid stores row-major occupancy and origin | RViz renders; planner checks free, occupied and unknown cells. |
| OCR / detection | Camera callback to model and post-processing | Read the configured node publishers and schemas; debug images and JSON can have distinct consumers. |
| Retargeted motion | Ordered frames of joint values and timing | MuJoCo preview or archive; compare skeleton and joint order. |
| Policy observations / actions | Numeric arrays with fixed layouts | Simulated controller execution; characterize physical interface independently. |
| Goal / velocity / exploration | Map-frame XY/yaw target, planned waypoints, controller velocities | Explicit owner and guards determine whether a request stays in preview, drives the virtual walker, or reaches a physical bridge. |

```mermaid
flowchart LR
  N0["Image + CameraInfo + depth"]
  N1["Synchronization"]
  N2["Stamped TF"]
  N3["RTAB-Map"]
  N4["Cloud, map and localization"]
  N0 --> N1 --> N2 --> N3 --> N4
```

```mermaid
flowchart LR
  N0["Observed free and unknown cells"]
  N1["Frontier candidate"]
  N2["Route"]
  N3["Controller status"]
  N4["Dashboard / RViz"]
  N0 --> N1 --> N2 --> N3 --> N4
```

Read the defaults in [slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py), and see the generated interface index for endpoint line numbers.
