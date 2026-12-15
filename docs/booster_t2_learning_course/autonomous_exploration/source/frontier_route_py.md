# frontier_route.py

Find reachable space at the boundary of what the robot has observed.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

This file is the next implementation boundary to compare. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["physical_exploration.launch"]
  N1["frontier_route"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 10–14

```python
class FrontierGrid:
    def __init__(self, cells, resolution, origin, clearance):
        self.resolution = resolution
        self.origin = origin
        free = cells == 0
```

### Lines 11–15

```python
    def __init__(self, cells, resolution, origin, clearance):
        self.resolution = resolution
        self.origin = origin
        free = cells == 0
        padded = np.pad(free, 1)
```

### Lines 22–26

```python
    def cell(self, point):
        return tuple(floor((value - offset) / self.resolution) for value, offset in zip(point, self.origin))

    def point(self, cell):
        return tuple(offset + (value + .5) * self.resolution for value, offset in zip(cell, self.origin))
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 10 | `class FrontierGrid` |
| 11 | `def __init__` |
| 22 | `def cell` |
| 25 | `def point` |
| 28 | `def clear` |
| 32 | `def segment_clear` |
| 37 | `def route` |

## Data, math and interpretation

Distance to obstacles restricts the admissible grid. Track unknown cells as missing evidence. Map-based planning still needs current obstacle and localization checks.

At 0.05 m per cell, 0.45 m is nine cells along an axis. A corridor with less usable width can lose its connected free region after inflation.

The physical exploration launch exposes an explicit hardware_motion argument defaulting to false. Read the preview graph and permit handling independently of the Gazebo goal socket.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).

## Read the actual search

The constructor first treats exactly zero as free. It pads the known-free mask so the grid edges constrain clearance, then converts the Euclidean distance transform from cells to meters. The strict greater-than clearance comparison can exclude a cell exactly on the configured threshold. Unknown distance is calculated only if the map actually contains an unknown cell. The candidate mask intersects clearance with proximity to unknown.

The route method uses a deque, records parent links and expands four-connected neighbors. In this implementation the queue is breadth-first. The first eligible reachable candidate yields a path reconstructed by following parent links and reversing the list. A candidate must be at least 0.45 m from the current position and 0.40 m from marked visited points. A route is therefore constrained by both connectivity and exploration history. A* is a separate technique taught in the algorithm reference.

For a 4×4 free patch, from (0,0) to (2,1) a four-connected route needs three moves before other constraints. With cells 0.05 m wide that discrete path length is 0.15 m.
