# booster_t2_teleop_node.cpp

Provide the wire types, startup composition and the boundary between ROS and robot APIs.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Generated ROS interfaces define data structures. CMake links native nodes and bridge code. Launch selects which processes are started.

This file is the first implementation step to read. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["full_system.launch"]
  N1["booster_t2_teleop_node"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 27–31

```cpp
class BoosterT2TeleopNode final
    : public rclcpp::Node
{

public:
```

### Lines 28–32

```cpp
    : public rclcpp::Node
{

public:

```

### Lines 38–42

```cpp
                  declare_parameter<int>(
                      "watchdog_ms",
                      500)))
    {
        const bool sdk_backend_enabled =
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 27 | `class BoosterT2TeleopNode final` |
| 302 | `void RequestPhysicalStop(` |
| 373 | `void HandleCmdVel(` |
| 486 | `void HandleDeadman(` |
| 511 | `void HandleExecuteRequest(` |
| 536 | `void HandleWatchdog()` |
| 571 | `void PublishDecision(` |
| 641 | `int main(` |

## Data, math and interpretation

ROS service request IDs and vendor RPC results belong to different boundaries. Verify message shape, enable gates and timing before tracing an SDK call.

At 20 Hz, six intervals take 0.30 s. That sample-based estimate differs from an actual watchdog measurement using timestamps.

Read the telemetry and request validation paths first. Physical execution is governed by the bridge configuration and separate robot-side conditions.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
