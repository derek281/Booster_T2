# Sim-to-Real · Algorithm Theory

Observation compatibility means checking both element order and dimensions, then signs, units, stamps and frame IDs. A learned policy can be sensitive to each mismatch.

If a sensor reports 90 degrees and the model expects radians, multiply by π/180 to obtain π/2. A factor-of-57 error can pass a shape check.

[stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) · lines 16–25 in the inspected worktree.

```python
class Scan(Node):
    def __init__(self):
        super().__init__("simulated_stationary_scan")
        self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value
        if not self.angles or not all(math.isfinite(x) and abs(x) <= .7 for x in self.angles):
            raise ValueError("Use simulated yaw viewpoints within ±0.7 rad")
        self.yaw = None
        self.frames = {}
        self.index = None
        self.settled = None
```

[21_ALGORITHM_AND_EQUATION_REFERENCE.md](../21_ALGORITHM_AND_EQUATION_REFERENCE.md)

[Course index](../00_START_HERE.md)
