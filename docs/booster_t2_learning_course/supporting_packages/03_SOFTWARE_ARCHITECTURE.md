# Interfaces, bringup and SDK bridge · Software Architecture

Generated ROS interfaces define data structures. CMake links native nodes and bridge code. Launch selects which processes are started.

```mermaid
flowchart LR
  N0["full_system.launch.py"]
  N1["booster_t2_teleop_node.cpp"]
  N2["booster_sdk_locomotion_backend.cpp"]
  N3["CMakeLists.txt"]
  N0 --> N1 --> N2 --> N3
```

This is the reading sequence. Direct calls and process/message boundaries are identified in the next chapter.

[Course index](../00_START_HERE.md)
