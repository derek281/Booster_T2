# Fault · Camera loss

**What you see.** Affected map/depth evidence ages out. Preview map freshness and physical depth checks are separate.

**Read-only investigation.** Check image rates and compare receipt/stamp clocks.

**Resolution and acceptance.** Latch critical fault and require a fresh session before future hardware retry. Repeat first on the preview graph or mock evidence. A physical recovery needs separately verified conditions.

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [Related chapter](../19_SAFETY_AND_COMMAND_AUTHORIZATION.md)
