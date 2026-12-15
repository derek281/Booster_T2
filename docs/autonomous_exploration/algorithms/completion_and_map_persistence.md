# Exploration Completion And Map Saving

No reachable frontier is a transient planner result. A blocked doorway, oversized margin, stale map or a full observed room may all yield it. Repeated zero candidates during stable fresh positive localization are only part of a completion criterion. Track mapped region boundary, failed and forbidden cells, coverage plateau and time limits; emit a terminal complete/incomplete summary with reasons.

The existing database_path belongs to RTAB-Map. Use a unique writable file for a new run and allow clean shutdown. Retain a copy before reusing a database; explicitly select mapping continuation or localization via available SLAM launch arguments. Database replay/continued mapping and occupancy YAML/image export are different products. Dashboard-owned map saving applies to its own runtime. This physical mission currently has no automatic map exporter or run manifest.

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · [robot_scoped.py](../../../Booster_T2/dashboard/backend/app/api/robot_scoped.py)



[Read implementation](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [Main chapter](../25_EXPLORATION_COMPLETION_AND_MAP_SAVING.md)
