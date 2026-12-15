# Interfaces, bringup and SDK bridge · Algorithm Theory

ROS service request IDs and vendor RPC results belong to different boundaries. Verify message shape, enable gates and timing before tracing an SDK call.

At 20 Hz, six intervals take 0.30 s. That sample-based estimate differs from an actual watchdog measurement using timestamps.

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
