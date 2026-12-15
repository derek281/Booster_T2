# DDS and network communication

RMW provides ROS middleware. DDS-backed implementations discover endpoints, match interfaces and transport serialized samples. The Booster SDK initializes its own participant with its interface and domain. A ROS domain and SDK domain are independent configuration values.

## Worked example

At 640×480 with RGB8, one image is 921,600 bytes. At 30 Hz the image payload alone is 27.65 MB/s. Discovery can appear healthy while frame throughput remains low.

## Read the implementation

[booster_sdk_locomotion_backend.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · lines 27–38 in the inspected worktree.

```cpp
    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        network_interface
    );

    client_.Init();

    // Transport initialization must work before the robot is online.
    // Each RPC reports its own timeout/failure; discovery at startup must not
    // permanently disable commands when the robot later returns.
    initialized_ = true;
    walking_mode_ready_ = false;
```

```mermaid
flowchart LR
  N0["NIC and addressing"]
  N1["ROS RMW participant or SDK participant"]
  N2["Discovery and matching"]
  N3["Samples or RPC"]
  N0 --> N1 --> N2 --> N3
```

## Inspect it

Use `ip -br addr` to view local interfaces and `printenv ROS_DOMAIN_ID RMW_IMPLEMENTATION` to inspect the shell configuration. Compare names, types, endpoint QoS and actual sample arrival.

[ROS 2 Kilted domain ID](https://docs.ros.org/en/kilted/Concepts/Intermediate/About-Domain-ID.html)
