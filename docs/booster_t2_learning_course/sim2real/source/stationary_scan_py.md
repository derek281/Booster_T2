# stationary_scan.py

Make differences in clocks, frame conventions, units, hardware and observation quality visible before using robot control.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

The installed capture and stationary scan tools are evidence-gathering entry points. The native input monitor is its own package.

This file is the next implementation boundary to compare. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["setup"]
  N1["stationary_scan"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 16–20

```python
class Scan(Node):
    def __init__(self):
        super().__init__("simulated_stationary_scan")
        self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value
        if not self.angles or not all(math.isfinite(x) and abs(x) <= .7 for x in self.angles):
```

### Lines 17–21

```python
    def __init__(self):
        super().__init__("simulated_stationary_scan")
        self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value
        if not self.angles or not all(math.isfinite(x) and abs(x) <= .7 for x in self.angles):
            raise ValueError("Use simulated yaw viewpoints within ±0.7 rad")
```

### Lines 19–23

```python
        self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value
        if not self.angles or not all(math.isfinite(x) and abs(x) <= .7 for x in self.angles):
            raise ValueError("Use simulated yaw viewpoints within ±0.7 rad")
        self.yaw = None
        self.frames = {}
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 16 | `class Scan` |
| 17 | `def __init__` |
| 37 | `def camera` |
| 40 | `def joints` |
| 46 | `def sensors_ready` |
| 52 | `def start` |
| 62 | `def begin` |
| 68 | `def end` |
| 73 | `def cancel` |
| 80 | `def tick` |
| 99 | `def main` |

## Data, math and interpretation

Observation compatibility means checking both element order and dimensions, then signs, units, stamps and frame IDs. A learned policy can be sensitive to each mismatch.

If a sensor reports 90 degrees and the model expects radians, multiply by π/180 to obtain π/2. A factor-of-57 error can pass a shape check.

The capture and stationary audit tools should be studied separately from vendor locomotion backends and any physical execution gate.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).

## Stationary simulation state machine

The constructor names the simulated node, validates the viewpoint array and registers a steady-clock timer. Subscriber callbacks retain both monotonic arrival and source stamp. For a valid state, yaw feedback and all three image/calibration records must be fresh, camera stamps positive, and the stamps span less than 0.25 s.

The start service enters scanning only after sensors_ready and no active scan. begin publishes the current simulated yaw waypoint and sets a deadline. tick checks freshness and elapsed time, then waits for yaw error below 0.06 rad. It requires a settling interval above 1.25 s and newly arrived frames before incrementing the viewpoint. The end path clears the index, publishes simulated neutral yaw and reports status. Cancel also uses this cleanup if active.

If source stamps are 12.01, 12.03 and 12.21 seconds, their span is 0.20 seconds, which passes the span test. Fresh arrival and joint feedback still have to pass independently.
