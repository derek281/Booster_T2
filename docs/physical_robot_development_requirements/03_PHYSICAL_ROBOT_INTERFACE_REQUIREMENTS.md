# Physical robot interface requirements

The first stationary pass should record the firmware revision, physical network interface, approved ROS and SDK domains, sources of RGB, depth and CameraInfo, ordered joint names, IMU/odom, and the actual TF tree. Observe headers and offered QoS in addition to discovery. Do not assume the Gazebo clock, virtual joint states or ground-truth pose exist on hardware. If a vendor export already supplies a standard ROS type, use the documented topic or remap.

Booster documents ROS-compatible DDS wire names for TF, odometry, IMU and joint states. Treat the ROS-side resolved names and bridge availability as commissioning evidence, not an inferred result on the target. [Booster ROS-like topics](https://doc-dev.booster.tech/docs/developer-guide/cpp/low-level-topics/ros-like-topics/)

| Gate | Evidence |
| --- | --- |
| Sensor provider | Publisher, type, frame, encoding/units, QoS, source age, nominal/measured rate |
| Base and head transforms | Single producer per edge, calibrated static mounts and dated articulated sensor transforms |
| Robot state | Firmware-supported names/order, valid measurements, mode and transport ownership |
| Walking intent | Manufacturer-supported high-level transport, exclusive qualified owner and verified response |
| Physical stop | Site/vendor procedure independent of application messages and fully commissioned |

See the [interface contract](21_PHYSICAL_ROBOT_INTERFACE_CONTRACT.md) and the [native topic evidence](../../Booster_T2/docs/BOOSTER_T2_NATIVE_INTERFACES.md).
