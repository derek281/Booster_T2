# Interfaces, bringup and SDK bridge · Callback Execution Flow

Generated ROS interfaces define data structures. CMake links native nodes and bridge code. Launch selects which processes are started.

[booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · lines 646–655 in the inspected worktree.

```cpp
    rclcpp::init(
        argc,
        argv);


    auto node =
        std::make_shared<
            booster_t2_ros_bridge::
                BoosterT2TeleopNode>();

```

```mermaid
flowchart LR
  N0["Message or event arrives"]
  N1["Executor, server or main loop dispatch"]
  N2["booster_t2_teleop_node"]
  N3["Validate and transform"]
  N4["Publish, persist or return"]
  N0 --> N1 --> N2 --> N3 --> N4
```

On shutdown, trace what owns the worker, socket, node or child process. A service responds when its handler returns; action lifecycle applies only where an action interface exists.

[Course index](../00_START_HERE.md)
