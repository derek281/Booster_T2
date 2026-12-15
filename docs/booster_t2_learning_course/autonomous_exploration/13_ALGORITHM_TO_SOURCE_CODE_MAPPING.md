# Autonomous exploration · Algorithm To Source Code Mapping

Identify the implementation boundary for the computation. The named algorithms are taught in the shared reference, while the source below shows local routing or processing.

[physical_exploration.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py)

[frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · lines 10–19 in the inspected worktree.

```python
class FrontierGrid:
    def __init__(self, cells, resolution, origin, clearance):
        self.resolution = resolution
        self.origin = origin
        free = cells == 0
        padded = np.pad(free, 1)
        distance = distance_transform_edt(padded)[1:-1, 1:-1] * resolution
        self.safe = distance > clearance
        unknown_distance = distance_transform_edt(cells >= 0) * resolution if np.any(cells < 0) else None
        self.frontiers = (self.safe & (unknown_distance <= clearance + max(.25, 2 * resolution))
```

[21_ALGORITHM_AND_EQUATION_REFERENCE.md](../21_ALGORITHM_AND_EQUATION_REFERENCE.md)

[Course index](../00_START_HERE.md)
