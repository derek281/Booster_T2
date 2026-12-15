# main.py

A browser selects a map-frame target and shows controller feedback. The robot-specific mapping view uses a separate runtime.

[Open the original source](../../../../Booster_T2/dashboard/backend/app/main.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

This file is the startup/configuration reference. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["main"]
  N1["main"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 40–44

```python
class SpaStaticFiles(StaticFiles):
    """Static files with index.html fallback for client-side routes."""

    async def get_response(self, path, scope):  # type: ignore[no-untyped-def]
        try:
```

### Lines 43–47

```python
    async def get_response(self, path, scope):  # type: ignore[no-untyped-def]
        try:
            return await super().get_response(path, scope)
        except StarletteHTTPException as exc:
            if exc.status_code == 404 and not path.startswith(("api", "ws")):
```

### Lines 52–56

```python
def create_app(
    settings: Optional[Settings] = None,
    feed: Optional[Any] = None,
    run_background: bool = True,
    registry: Optional[RobotRegistry] = None,
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 40 | `class SpaStaticFiles` |
| 43 | `def get_response` |
| 52 | `def create_app` |
| 64 | `def lifespan` |

## Data, math and interpretation

A click is transformed with the inverse SVG screen matrix. The displayed vertical axis reverses map Y. The backend serializes goal fields, and controller status acknowledges a request ID.

A 3–4 m offset gives a straight-line distance of 5 m. The route can be longer because the planner avoids walls.

The software goal controls shown here target the simulated walker. Physical mapping and camera panels depend on the actual selected robot and backend mode.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
