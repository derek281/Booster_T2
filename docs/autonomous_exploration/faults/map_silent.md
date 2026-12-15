# Fault · SLAM runs without map samples

**What you see.** map_received is idle and timer reports waiting for fresh occupancy map.

**Read-only investigation.** Use topic info -v to check publisher/QoS, then inspect images, TF and RTAB-Map logs.

**Resolution and acceptance.** Correct the first upstream loss rather than changing frontier detection. Repeat first on the preview graph or mock evidence. A physical recovery needs separately verified conditions.

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [Related chapter](../07_SLAM_INTEGRATION_GUIDE.md)
