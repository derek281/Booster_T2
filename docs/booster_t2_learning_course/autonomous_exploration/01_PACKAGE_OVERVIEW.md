# Autonomous exploration · Package Overview

Find reachable space at the boundary of what the robot has observed.

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

```mermaid
flowchart LR
  N0["Input and provenance"]
  N1["physical_frontier"]
  N2["frontier_route"]
  N3["Output or state"]
  N0 --> N1 --> N2 --> N3
```

[physical_exploration.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py)

[Course index](../00_START_HERE.md)
