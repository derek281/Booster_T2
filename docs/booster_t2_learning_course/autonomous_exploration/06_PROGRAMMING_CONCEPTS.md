# Autonomous exploration · Programming Concepts

Identify what happens immediately, what depends on an event, and what initializes once.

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

A declaration establishes names or state. A callback/worker gets data later. Find its caller and every output branch before changing it.

[Course index](../00_START_HERE.md)
