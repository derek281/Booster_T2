# Interfaces, bringup and SDK bridge · Programming Concepts

Identify what happens immediately, what depends on an event, and what initializes once.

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

A declaration establishes names or state. A callback/worker gets data later. Find its caller and every output branch before changing it.

[Course index](../00_START_HERE.md)
