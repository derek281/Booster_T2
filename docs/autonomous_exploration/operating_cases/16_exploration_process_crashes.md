# Case 16 · Exploration process crashes

## Expected behavior

The process can cease heartbeat/velocity without reaching finally. C++ watchdog is separate.

## Running component and callback evidence

[booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Inspect process logs and watchdog decision; compare timestamps. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Verify no stale control survives and impose session rearm.

[Related chapter](../19_SAFETY_AND_COMMAND_AUTHORIZATION.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
