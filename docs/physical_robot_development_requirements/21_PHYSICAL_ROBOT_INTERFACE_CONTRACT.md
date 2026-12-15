# Physical robot interface contract

| Signal | Source and type | Consumer | Admission / failure policy |
| --- | --- | --- | --- |
| RGB | Verified head ROS Image | Perception, RTAB-Map | Check time, offered QoS, encoding and optical frame. Hold maps if required frames are absent. |
| Aligned depth | Verified head ROS Image | RTAB-Map, frontier guard | Confirm millimeters/meters from encoding and target calibration. Reject stale or invalid samples. |
| CameraInfo | Calibration for the exact camera stream | Synchronizer and mapper | Intrinsics, resolution and optical frame must match. |
| Joint state and IMU | Verified ROS bridge or calibrated native conversion | Shadow and optional head TF | Named joints, measured units, source/receive freshness. Missing signal remains unavailable. |
| Odometry and TF | Actual robot provider or isolated, selected visual estimator | RTAB-Map and pose consumers | One authority per edge; calibrated pose at image time. Frame errors invalidate navigation readiness. |
| Map and cloud | RTAB-Map project-generated OccupancyGrid and PointCloud2 | Explorer and RViz | Require valid dimensions, matching data size, timestamp and declared frame. |
| Route and status | Project frontier Path and status | Operator preview | Invalidate an old route on loss of inputs. A retained path alone does not authorize travel. |
| High-level velocity | Separately authorized source-bound intent | Existing C++ SDK bridge | Commission vendor support, lease, bounds, manual priority, independent stop, loss/reconnect. |
| Preview joints | Project retarget or recorder | Visualization only | Hardware compatibility is unverified. Preview data is not a command interface. |

Before defining an adapter, record exact names, types, encoder ABI, QoS, clock and reset policy per endpoint and firmware revision. The available Booster DDS wire baseline is `rt/tf`, `rt/odom`, `rt/imu/data`, `rt/joint_states`; the resolved ROS topics must be verified on device. The native `rt/odometer_state` has a different type. [Booster ROS-like topics](https://doc-dev.booster.tech/docs/developer-guide/cpp/low-level-topics/ros-like-topics/)
