# Fault · Map available but localization missing

**What you see.** map_received may publish area, tick blocks when map-to-base is missing or stale.

**Read-only investigation.** Inspect frame IDs and tf2_echo.

**Resolution and acceptance.** Ensure one TF authority per edge and use synchronized clocks. Repeat first on the preview graph or mock evidence. A physical recovery needs separately verified conditions.

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [Related chapter](../17_TF_AND_ODOMETRY_REQUIREMENTS.md)
