# Autonomous exploration · Callback Execution Flow

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · lines 27–36 in the inspected worktree.

```python
class PhysicalFrontier(Node):
    def __init__(self, **options):
        super().__init__("physical_frontier", **options)
        self.drive = self.declare_parameter("hardware_motion", False).value
        self.base = self.declare_parameter("base_frame", "base_footprint").value
        depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value
        self.clearance = self.declare_parameter("clearance_m", .45).value
        if not math.isfinite(self.clearance) or self.clearance < .35:
            raise ValueError("clearance_m must be at least 0.35 m")
        self.grid = None
```

```mermaid
flowchart LR
  N0["Message or event arrives"]
  N1["Executor, server or main loop dispatch"]
  N2["physical_frontier"]
  N3["Validate and transform"]
  N4["Publish, persist or return"]
  N0 --> N1 --> N2 --> N3 --> N4
```

On shutdown, trace what owns the worker, socket, node or child process. A service responds when its handler returns; action lifecycle applies only where an action interface exists.

[Course index](../00_START_HERE.md)
