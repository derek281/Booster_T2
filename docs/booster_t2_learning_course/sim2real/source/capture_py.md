# capture.py

Make differences in clocks, frame conventions, units, hardware and observation quality visible before using robot control.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

The installed capture and stationary scan tools are evidence-gathering entry points. The native input monitor is its own package.

This file is the first implementation step to read. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["setup"]
  N1["capture"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 20–24

```python
class Capture(Node):
    def __init__(self):
        super().__init__("sim2real_motion_capture")
        self.mode = self.declare_parameter("mode", "SIM").value
        if self.mode not in ("SIM", "SHADOW", "REAL"):
```

### Lines 21–25

```python
    def __init__(self):
        super().__init__("sim2real_motion_capture")
        self.mode = self.declare_parameter("mode", "SIM").value
        if self.mode not in ("SIM", "SHADOW", "REAL"):
            raise ValueError("Select SIM, SHADOW, or REAL")
```

### Lines 23–27

```python
        self.mode = self.declare_parameter("mode", "SIM").value
        if self.mode not in ("SIM", "SHADOW", "REAL"):
            raise ValueError("Select SIM, SHADOW, or REAL")
        self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser()
        self.declare_parameter("preview_file", "")
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 20 | `class Capture` |
| 21 | `def __init__` |
| 43 | `def observe` |
| 59 | `def start` |
| 72 | `def finish` |
| 85 | `def load` |
| 104 | `def tick` |
| 125 | `def cancel` |
| 133 | `def main` |

## Data, math and interpretation

Observation compatibility means checking both element order and dimensions, then signs, units, stamps and frame IDs. A learned policy can be sensitive to each mismatch.

If a sensor reports 90 degrees and the model expects radians, multiply by π/180 to obtain π/2. A factor-of-57 error can pass a shape check.

The capture and stationary audit tools should be studied separately from vendor locomotion backends and any physical execution gate.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
