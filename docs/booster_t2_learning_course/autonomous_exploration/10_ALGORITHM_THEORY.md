# Autonomous exploration · Algorithm Theory

Distance to obstacles restricts the admissible grid. Track unknown cells as missing evidence. Map-based planning still needs current obstacle and localization checks.

At 0.05 m per cell, 0.45 m is nine cells along an axis. A corridor with less usable width can lose its connected free region after inflation.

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
