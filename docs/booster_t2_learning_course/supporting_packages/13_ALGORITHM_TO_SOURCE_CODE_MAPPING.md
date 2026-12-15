# Interfaces, bringup and SDK bridge · Algorithm To Source Code Mapping

Identify the implementation boundary for the computation. The named algorithms are taught in the shared reference, while the source below shows local routing or processing.

[full_system.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py) · [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · [booster_sdk_locomotion_backend.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · [CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/CMakeLists.txt)

[booster_sdk_locomotion_backend.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · lines 27–36 in the inspected worktree.

```cpp
    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        network_interface
    );

    client_.Init();

    // Transport initialization must work before the robot is online.
    // Each RPC reports its own timeout/failure; discovery at startup must not
    // permanently disable commands when the robot later returns.
```

[21_ALGORITHM_AND_EQUATION_REFERENCE.md](../21_ALGORITHM_AND_EQUATION_REFERENCE.md)

[Course index](../00_START_HERE.md)
