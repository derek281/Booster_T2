# validate_slam.py

Estimate where the camera moved and assemble observations into a reusable map.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

This file is the related runtime or interface evidence. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["slam.launch"]
  N1["validate_slam"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 35–39

```python
def stamp(msg):
    return msg.header.stamp.sec + 1e-9 * msg.header.stamp.nanosec


def image_depth(msg):
```

### Lines 39–43

```python
def image_depth(msg):
    encodings = {"32FC1": ("f4", 1.), "16UC1": ("u2", 0.001), "mono16": ("u2", 0.001)}
    if msg.encoding not in encodings:
        return None
    kind, scale = encodings[msg.encoding]
```

### Lines 53–57

```python
class Checks:
    def __init__(self):
        self.failures = 0

    def report(self, status, message):
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 35 | `def stamp` |
| 39 | `def image_depth` |
| 53 | `class Checks` |
| 54 | `def __init__` |
| 57 | `def report` |
| 61 | `def verify` |
| 65 | `def environment` |
| 90 | `def inspect_samples` |
| 143 | `def main` |
| 180 | `def receive` |
| 181 | `def callback` |
| 190 | `def tf_receiver` |
| 191 | `def callback` |

## Data, math and interpretation

An aligned depth pixel projects into meters using its focal lengths and principal point. Transform the point at the image stamp before accumulating it; graph optimization can revise previous poses.

With u=420, cx=320, fx=500 and Z=2 m, X=(420−320)×2/500=0.4 m.

The physical launch expects firmware camera streams and a matching frame chain. The cart preset can inject a Gazebo-derived pose prior, which changes how mapping error should be interpreted.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
