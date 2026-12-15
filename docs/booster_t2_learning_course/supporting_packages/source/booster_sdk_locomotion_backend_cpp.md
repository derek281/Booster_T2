# booster_sdk_locomotion_backend.cpp

Provide the wire types, startup composition and the boundary between ROS and robot APIs.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Generated ROS interfaces define data structures. CMake links native nodes and bridge code. Launch selects which processes are started.

This file is the next implementation boundary to compare. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["full_system.launch"]
  N1["booster_sdk_locomotion_backend"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 27–31

```cpp
    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        network_interface
    );

```

## Definitions to trace

| Line | Definition |
|---:|---|


## Data, math and interpretation

ROS service request IDs and vendor RPC results belong to different boundaries. Verify message shape, enable gates and timing before tracing an SDK call.

At 20 Hz, six intervals take 0.30 s. That sample-based estimate differs from an actual watchdog measurement using timestamps.

Read the telemetry and request validation paths first. Physical execution is governed by the bridge configuration and separate robot-side conditions.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
