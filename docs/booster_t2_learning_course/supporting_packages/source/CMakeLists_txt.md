# CMakeLists.txt

Provide the wire types, startup composition and the boundary between ROS and robot APIs.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_ros2_interface/CMakeLists.txt) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Generated ROS interfaces define data structures. CMake links native nodes and bridge code. Launch selects which processes are started.

This file is the related runtime or interface evidence. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["full_system.launch"]
  N1["CMakeLists"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 1–5

```text
cmake_minimum_required(VERSION 3.8)
project(booster_interface)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
```

## Definitions to trace

| Line | Definition |
|---:|---|


## Data, math and interpretation

ROS service request IDs and vendor RPC results belong to different boundaries. Verify message shape, enable gates and timing before tracing an SDK call.

At 20 Hz, six intervals take 0.30 s. That sample-based estimate differs from an actual watchdog measurement using timestamps.

Read the telemetry and request validation paths first. Physical execution is governed by the bridge configuration and separate robot-side conditions.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
