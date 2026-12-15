# Interfaces, bringup and SDK bridge · Package Overview

Provide the wire types, startup composition and the boundary between ROS and robot APIs.

Generated ROS interfaces define data structures. CMake links native nodes and bridge code. Launch selects which processes are started.

```mermaid
flowchart LR
  N0["Input and provenance"]
  N1["booster_t2_teleop_node"]
  N2["booster_sdk_locomotion_backend"]
  N3["Output or state"]
  N0 --> N1 --> N2 --> N3
```

[full_system.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py) · [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · [booster_sdk_locomotion_backend.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/CMakeLists.txt)

[Course index](../00_START_HERE.md)

## Four different responsibilities

- booster_interface (directory booster_ros2_interface) defines ROS interface contracts and their generated bindings.
- booster_msgs (directory booster_sdk_msgs) contains vendor-facing message/interface definitions including the ROS RPC request and response message text and the audio IDL.
- booster_t2_bringup composes startup profiles through launch rather than providing new motion math.
- booster_t2_ros_bridge compiles bridge executables and a locomotion backend. Follow its CMake target source lists, then the resulting source declarations and runtime conditions.

booster_t2_native_adapter is taught in the [Sim-to-Real subsystem](../sim2real/00_STUDY_ORDER.md). Its input monitor checks configured endpoints, reports diagnostics, and distinguishes missing publisher discovery from missing samples. It does not synthesize the monitored firmware data.
