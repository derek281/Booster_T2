# Autonomous exploration · Debugging Methods

Localize the first failed boundary. For a blank display or silent output, find the source, check an actual sample, validate its representation, then look at downstream output.

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

[physical_exploration.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py)

[19_PRACTICAL_DEBUGGING_METHODS.md](../19_PRACTICAL_DEBUGGING_METHODS.md)

[Course index](../00_START_HERE.md)
