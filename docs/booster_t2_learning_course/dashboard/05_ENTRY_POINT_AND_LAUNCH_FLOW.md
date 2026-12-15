# Dashboard · Entry Point And Launch Flow

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

[main.py](../../../Booster_T2/dashboard/backend/app/main.py) · lines 52–61 in the inspected worktree.

```python
def create_app(
    settings: Optional[Settings] = None,
    feed: Optional[Any] = None,
    run_background: bool = True,
    registry: Optional[RobotRegistry] = None,
    physical_policy: Optional[Any] = None,
) -> FastAPI:
    """``physical_policy`` is a test-only injection point (Stage 22); production selects the policy for its configured runtime."""
    settings = settings or get_settings()
    services = build_services(settings, feed, registry, physical_policy)
```

Read arguments and dependency checks before the first constructor. Distinguish launch actions from executable entry points and imported helpers.

[Course index](../00_START_HERE.md)
