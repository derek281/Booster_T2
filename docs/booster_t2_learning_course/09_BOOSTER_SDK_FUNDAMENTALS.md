# Booster SDK fundamentals

The SDK provides client-side interfaces for the robot firmware. The ROS bridge translates selected ROS data into a separate SDK-facing representation. Gate and transport state are part of the call path.

## Worked example

A successful framework response records one boundary. Confirm application return code and later telemetry independently. Use the checked-out declarations to interpret numeric codes and timeout behavior.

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
  N0["ROS request or command"]
  N1["Project validation"]
  N2["SDK client"]
  N3["Native transport"]
  N4["Firmware response and state"]
  N0 --> N1 --> N2 --> N3 --> N4
```

## Inspect it

Use `rg -n "ChannelFactory|B1LocoClient|RpcService" Booster_T2/ros2_ws/src` to find local uses. Trace state-only subscribers and request handlers separately. Firmware internals and firmware-dependent behavior require the deployed version and hardware evidence.

[Booster Robotics SDK](https://github.com/BoosterRobotics/booster_robotics_sdk) · [Vendor ROS 2 interface](https://github.com/BoosterRobotics/booster_robotics_sdk_ros2)
