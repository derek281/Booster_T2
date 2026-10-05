# booster_msgs (ROS 2 package)

ROS 2 definitions of DDS types that the Booster Robotics SDK (`libbooster_robotics_sdk.a`)
uses on the wire, so a ROS 2 node can talk to the robot's services the way an SDK
application does, without linking the SDK.

| ROS 2 interface | DDS type name (identical to the SDK's) | used for |
|---|---|---|
| `booster_msgs/msg/RpcReqMsg` | `booster_msgs::msg::dds_::RpcReqMsg_` | Booster RPC request envelope (`uuid`, `header`, `body` JSON strings) |
| `booster_msgs/msg/RpcRespMsg` | `booster_msgs::msg::dds_::RpcRespMsg_` | Booster RPC response envelope |
| `booster_msgs/audio/AudioTopicHeader` | `booster_msgs::audio::dds_::AudioTopicHeader_` | header of the audio topics |
| `booster_msgs/audio/AudioCaptureFrameTopic` | `booster_msgs::audio::dds_::AudioCaptureFrameTopic_` | microphone frames of an audio capture session |

Field names, types and order come from the SDK headers
(`sdk/booster_robotics_sdk/include/booster/idl/rpc/RpcReqMsg.h`,
`include/booster/idl/audio/AudioTopic.h`, `AudioCaptureFrameTopic.h`). The `SessionType`
enum is declared as `uint32`, which is how the SDK serializes it. The audio capture
protocol (topics, JSON bodies, call order) is documented in
`Fake_booster_t2/docs/AUDIO_PROTOCOL.md`.

DDS topic names map to ROS 2 names by dropping the `rt` prefix: the SDK channel
`rt/booster/audio/init_capture_streamReq` is the ROS 2 topic
`/booster/audio/init_capture_streamReq`.

Build notes:

* The audio types are `.idl` files because they live in the IDL module
  `booster_msgs::audio`, not `booster_msgs::msg`. A `.msg` file would put them under
  `msg` and change the DDS type name, so the SDK would not match them.
* `rosidl_generator_rs` is excluded in `CMakeLists.txt`, because it only accepts
  `msg`/`srv`/`action` folders.

```bash
cd ~/robot_project/booster_t2/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select booster_msgs
```
