# Fault · Frontiers exist but unreachable

**What you see.** BFS only expands the connected safe region. Mask candidates elsewhere do not produce a route.

**Read-only investigation.** View map and coverage and compare obstacle inflation around the start.

**Resolution and acceptance.** Record failed regions and reasoned backoff instead of selecting unknown cells. Repeat first on the preview graph or mock evidence. A physical recovery needs separately verified conditions.

[frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [Related chapter](../10_FRONTIER_SELECTION_ALGORITHM.md)
