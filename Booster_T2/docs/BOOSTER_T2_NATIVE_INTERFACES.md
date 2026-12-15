# Native Booster T2 interface evidence

| Interface present in source | Producer / consumer and type | Hardware verification |
| --- | --- | --- |
| `rt/low_state` | Vendor DDS publisher to SDK `LowState` callback in `tools/booster_real_readonly_probe.cpp`. Motor arrays and IMU RPY, gyro and acceleration are inspected. | Device rate, motor indexing, frames and units |
| `rt/battery_state` | Vendor DDS to SDK `BatteryState` callback. The actions bridge can relay standard ROS battery status. | Device availability, battery values and rate |
| `rt/odometer_state` | Vendor DDS `Odometer` callback in the read-only probe, with x, y and theta fields. | Bundled SDK constant `kTopicOdometerState` confirms the name. Live availability and frame are unverified |
| Locomotion | `booster_sdk_locomotion_backend.cpp` calls the vendor `Move` interface. | Robot mode, firmware support and measured response |
| Camera, CameraInfo, depth, TF, normalized joint states | Launch defaults are project inputs. Use discovered hardware topic names and measured frames. | Topic types, QoS, encoding, frame, calibration and rate |
| Joint torques, health flags, stop interfaces | Use the firmware and SDK-supported read-only inspection for discovery. | Hardware evidence required |

## Developer-guide deployment baseline

Booster documents aligned RGB-D streams on the T2 head and waist, with
availability depending on the installed hardware and software. The shared
`booster_t2_slam/launch/slam.launch.py` uses the head defaults below and
provides a launch argument for each one.
[Booster T2 camera hardware](https://doc-dev.booster.tech/docs/developer-guide/cpp/low-level-topics/cameras/t2/camera-hardware/)

| Purpose | Project default | Evidence |
| --- | --- | --- |
| Head RGB | `/boostercamera/head/rgb` | Also used in Booster's published K1 demo configuration |
| Head aligned depth | `/boostercamera/head/depth` | Also used in Booster's published K1 demo configuration |
| Head RGB calibration | `/boostercamera/head/rgb/camera_info` | Project default that requires confirmation on the target T2 |

The two matching example paths come from the K1 demo, so they are starting
values for T2 deployment rather than evidence from a connected T2.
[Booster RoboCup demo configuration](https://doc-dev.booster.tech/docs/developer-guide/open-source/robocup-demo/#34-checking-the-v16-vision-and-visualkick-configuration)

| Booster DDS wire name | ROS name to look for | Documented message type | Guide minimum firmware |
| --- | --- | --- | --- |
| `rt/tf` | `/tf` | `tf2_msgs/msg/TFMessage` | v1.1.0.6 |
| `rt/odom` | `/odom` | `nav_msgs/msg/Odometry` | v1.7.1.0 |
| `rt/imu/data` | `/imu/data` | `sensor_msgs/msg/Imu` | v1.7.1.0 |
| `rt/joint_states` | `/joint_states` | `sensor_msgs/msg/JointState` | v1.7.1.0 |

These wire names are documented. Confirm the resolved ROS names, types, QoS,
frames and publisher availability against the actual firmware and ROS bridge.
Use the verified TF chain or `odometry:=topic odom_topic:=/odom` if the
target supplies compatible `Odometry`. The native `rt/odometer_state` uses
a different vendor message. RTAB-Map and the exploration node create the map
and path topics in the project graph.
[Booster ROS-like topics reference](https://doc-dev.booster.tech/docs/developer-guide/cpp/low-level-topics/ros-like-topics/)

Run [the read-only inspection script](../tools/inspect_booster_t2_interfaces.sh)
from the physical ROS terminal and pass observed topic names to sample their
rates. The bundled CMake SDK declaration does not identify robot firmware.
For typed DDS inspection, the existing `booster_real_readonly_probe` accepts
the interface, SDK domain and duration. It subscribes without sending motion.
