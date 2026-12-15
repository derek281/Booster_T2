# Fault · Exploration process crashes

**What you see.** The process can cease heartbeat/velocity without reaching finally. C++ watchdog is separate.

**Read-only investigation.** Inspect process logs and watchdog decision; compare timestamps.

**Resolution and acceptance.** Verify no stale control survives and impose session rearm. Repeat first on the preview graph or mock evidence. A physical recovery needs separately verified conditions.

[booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · [Related chapter](../19_SAFETY_AND_COMMAND_AUTHORIZATION.md)
