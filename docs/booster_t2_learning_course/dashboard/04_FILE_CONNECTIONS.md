# Dashboard · File Connections

Follow the installed entry point, then verify who constructs the receiver and who publishes matching data. Files listed together may run in separate processes.

[main.py](../../../Booster_T2/dashboard/backend/app/main.py) · [SimulationNavigation.tsx](../../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) · [simulation.py](../../../Booster_T2/dashboard/backend/app/api/simulation.py) · [dashboard_simulation_tasks.py](../../../Booster_T2/tools/dashboard_simulation_tasks.py)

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

[Course index](../00_START_HERE.md)
