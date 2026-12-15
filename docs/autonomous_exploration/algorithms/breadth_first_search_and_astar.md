# Global Path Planning

A deque expands four-connected neighbors at equal edge cost. Parent links reconstruct the first accepted route. Three horizontal and two vertical steps at .05 m/cell make .25 m of grid travel. Worst-case BFS work is proportional to explored vertices plus edges.

A-star instead uses f=g+h, accumulated cost plus a heuristic. g=2.5 and h=1 give priority 3.5. The separate planner preview YAML chooses NavFn with A-star and unknown traversal disabled. Do not interpret the physical preview BFS output as a NavFn action result.

[frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [rgbd_navigation.yaml](../../../Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml)



[Read implementation](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [Main chapter](../11_GLOBAL_PATH_PLANNING.md)
