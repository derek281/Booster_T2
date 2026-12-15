# Sim-to-Real · Algorithm To Source Code Mapping

Identify the implementation boundary for the computation. The named algorithms are taught in the shared reference, while the source below shows local routing or processing.

[setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py) · [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) · [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) · [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py)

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
