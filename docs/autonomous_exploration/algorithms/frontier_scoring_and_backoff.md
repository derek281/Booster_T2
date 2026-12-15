# Frontier Selection Algorithm

The physical planner searches the reachable safe component. The first frontier cell at least .45 m from the base and .40 m from remembered goals wins. Neighbor order determines ties. There is no physical cluster data structure or information-gain score.

A future ranked candidate can combine normalized gain G, path cost L and failure penalty F. Illustrative utility U=G−0.4L−F gives .5 for G=.8, L=.5, F=.1. Group candidate cells first, and keep goals on reachable safe approaches to clusters. The walking simulation has its own selection logic.

[frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py)



[Read implementation](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [Main chapter](../10_FRONTIER_SELECTION_ALGORITHM.md)
