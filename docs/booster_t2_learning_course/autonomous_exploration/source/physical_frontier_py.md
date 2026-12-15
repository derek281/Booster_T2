# physical_frontier.py

Find reachable space at the boundary of what the robot has observed.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

This file is the first implementation step to read. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["physical_exploration.launch"]
  N1["physical_frontier"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 27–31

```python
class PhysicalFrontier(Node):
    def __init__(self, **options):
        super().__init__("physical_frontier", **options)
        self.drive = self.declare_parameter("hardware_motion", False).value
        self.base = self.declare_parameter("base_frame", "base_footprint").value
```

### Lines 28–32

```python
    def __init__(self, **options):
        super().__init__("physical_frontier", **options)
        self.drive = self.declare_parameter("hardware_motion", False).value
        self.base = self.declare_parameter("base_frame", "base_footprint").value
        depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value
```

### Lines 30–34

```python
        self.drive = self.declare_parameter("hardware_motion", False).value
        self.base = self.declare_parameter("base_frame", "base_footprint").value
        depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value
        self.clearance = self.declare_parameter("clearance_m", .45).value
        if not math.isfinite(self.clearance) or self.clearance < .35:
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 27 | `class PhysicalFrontier` |
| 28 | `def __init__` |
| 64 | `def start_exploration` |
| 73 | `def cancel_exploration` |
| 83 | `def source_fresh` |
| 87 | `def permit_received` |
| 93 | `def map_received` |
| 111 | `def depth_received` |
| 134 | `def report` |
| 139 | `def send` |
| 151 | `def stop` |
| 156 | `def show_path` |
| 167 | `def tick` |
| 240 | `def main` |

## Data, math and interpretation

Distance to obstacles restricts the admissible grid. Track unknown cells as missing evidence. Map-based planning still needs current obstacle and localization checks.

At 0.05 m per cell, 0.45 m is nine cells along an axis. A corridor with less usable width can lose its connected free region after inflation.

The physical exploration launch exposes an explicit hardware_motion argument defaulting to false. Read the preview graph and permit handling independently of the Gazebo goal socket.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
