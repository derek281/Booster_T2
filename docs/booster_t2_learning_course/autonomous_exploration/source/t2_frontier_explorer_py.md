# t2_frontier_explorer.py

Find reachable space at the boundary of what the robot has observed.

[Open the original source](../../../../Booster_T2/tools/t2_frontier_explorer.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

This file is the related runtime or interface evidence. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["physical_exploration.launch"]
  N1["t2_frontier_explorer"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 30–34

```python
class WalkingGrid:
    def __init__(self, message, live_obstacles, *, clearance=CLEARANCE):
        info = message.info
        self.origin = np.array([info.origin.position.x, info.origin.position.y])
        self.resolution = info.resolution
```

### Lines 31–35

```python
    def __init__(self, message, live_obstacles, *, clearance=CLEARANCE):
        info = message.info
        self.origin = np.array([info.origin.position.x, info.origin.position.y])
        self.resolution = info.resolution
        cells = np.asarray(message.data).reshape(info.height, info.width)
```

### Lines 53–57

```python
    def cell(self, xy):
        column, row = np.floor((xy - self.origin) / self.resolution).astype(int)
        return row, column

    def world(self, cell):
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 30 | `class WalkingGrid` |
| 31 | `def __init__` |
| 53 | `def cell` |
| 57 | `def world` |
| 61 | `def contains` |
| 65 | `def clear` |
| 68 | `def visible` |
| 73 | `def frontier_goal` |
| 97 | `def approach_goal` |
| 111 | `def route` |
| 143 | `def shortcuts` |
| 156 | `class FrontierExplorer` |
| 157 | `def __init__` |
| 194 | `def goal` |
| 198 | `def clicked_point` |
| 201 | `def request_goal` |
| 218 | `def state` |
| 223 | `def publish_path` |
| 235 | `def clear_path` |
| 241 | `def replan` |
| 247 | `def receive_cloud` |
| 252 | `def observe` |
| 302 | `def command` |

## Data, math and interpretation

Distance to obstacles restricts the admissible grid. Track unknown cells as missing evidence. Map-based planning still needs current obstacle and localization checks.

At 0.05 m per cell, 0.45 m is nine cells along an axis. A corridor with less usable width can lose its connected free region after inflation.

The physical exploration launch exposes an explicit hardware_motion argument defaulting to false. Read the preview graph and permit handling independently of the Gazebo goal socket.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
