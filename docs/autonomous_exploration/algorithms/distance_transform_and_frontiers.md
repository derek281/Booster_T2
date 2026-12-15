# Frontier Detection Algorithm

The constructor creates a padded known-free mask, uses an Euclidean distance transform and scales distances by resolution. Safe means distance greater than clearance. Frontier candidates meet that constraint and lie within clearance + max(.25, 2r) of an unknown cell. With r=.05 and nominal clearance .45 m, a cell exactly .45 m from a boundary fails the strict inequality. A valid point is an approach near unknown, subject to connectivity and the visited filter.

[frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py)



[Read implementation](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [Main chapter](../09_FRONTIER_DETECTION_ALGORITHM.md)
