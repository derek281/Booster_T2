# Fault · Reconnect after failure

**What you see.** Discovery may recover independently of pose, map and authorization. Existing code has no explicit latched reconnect policy.

**Read-only investigation.** Inspect new publisher identity and time continuity.

**Resolution and acceptance.** Require a new permit session, map/TF reacquisition and operator acknowledgement. Repeat first on the preview graph or mock evidence. A physical recovery needs separately verified conditions.

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [Related chapter](../27_ADDITIONAL_CODE_IMPLEMENTATION_GUIDE.md)
