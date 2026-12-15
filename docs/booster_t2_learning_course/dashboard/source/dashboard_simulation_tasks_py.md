# dashboard_simulation_tasks.py

A browser selects a map-frame target and shows controller feedback. The robot-specific mapping view uses a separate runtime.

[Open the original source](../../../../Booster_T2/tools/dashboard_simulation_tasks.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

This file is the related runtime or interface evidence. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["main"]
  N1["dashboard_simulation_tasks"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 23–27

```python
def dashboard_tasks(directory, explorer, database, *, pickup=None):
    directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    path = directory / "tasks.sock"
    with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver:
        receiver.bind(str(path))
```

### Lines 37–41

```python
class SimulationTasks:
    def __init__(self, receiver, explorer, database, directory, *, pickup=None):
        self.receiver = receiver
        self.pickup = pickup
        self.returning_with_ball = False
```

### Lines 38–42

```python
    def __init__(self, receiver, explorer, database, directory, *, pickup=None):
        self.receiver = receiver
        self.pickup = pickup
        self.returning_with_ball = False
        self.pickup_align_until = None
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 23 | `def dashboard_tasks` |
| 37 | `class SimulationTasks` |
| 38 | `def __init__` |
| 75 | `def cancel_object` |
| 84 | `def manual_goal` |
| 92 | `def survey_status` |
| 102 | `def apply` |
| 149 | `def resolve_object` |
| 207 | `def pickup_command` |
| 256 | `def navigation_command` |
| 296 | `def command` |
| 321 | `def manual_status` |
| 335 | `def update_status` |

## Data, math and interpretation

A click is transformed with the inverse SVG screen matrix. The displayed vertical axis reverses map Y. The backend serializes goal fields, and controller status acknowledges a request ID.

A 3–4 m offset gives a straight-line distance of 5 m. The route can be longer because the planner avoids walls.

The software goal controls shown here target the simulated walker. Physical mapping and camera panels depend on the actual selected robot and backend mode.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
