# simulation.py

A browser selects a map-frame target and shows controller feedback. The robot-specific mapping view uses a separate runtime.

[Open the original source](../../../../Booster_T2/dashboard/backend/app/api/simulation.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

This file is the next implementation boundary to compare. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["main"]
  N1["simulation"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 26–30

```python
def fresh(stamp):
    return 0 <= time.time() - stamp <= FRAME_TIMEOUT


def available(view):
```

### Lines 30–34

```python
def available(view):
    try:
        return fresh((FRAME_DIR / f"{view}.jpg").stat().st_mtime)
    except FileNotFoundError:
        return False
```

### Lines 37–41

```python
class RobotState(BaseModel):
    activity: str
    position: tuple[float, float, float]
    heading_deg: float
    speed_mps: float
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 26 | `def fresh` |
| 30 | `def available` |
| 37 | `class RobotState` |
| 46 | `def robot_state` |
| 57 | `def status` |
| 62 | `def stream` |
| 67 | `def read_frame` |
| 74 | `def frames` |
| 99 | `def task_status` |
| 108 | `class TaskInput` |
| 113 | `def submit_task` |
| 128 | `class MotionInput` |
| 133 | `def submit_motion` |
| 147 | `def navigation_status` |
| 156 | `def navigation_grid` |
| 177 | `class NavigationInput` |
| 187 | `def submit_navigation` |

## Data, math and interpretation

A click is transformed with the inverse SVG screen matrix. The displayed vertical axis reverses map Y. The backend serializes goal fields, and controller status acknowledges a request ID.

A 3–4 m offset gives a straight-line distance of 5 m. The route can be longer because the planner avoids walls.

The software goal controls shown here target the simulated walker. Physical mapping and camera panels depend on the actual selected robot and backend mode.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
