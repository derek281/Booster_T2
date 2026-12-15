# Dashboard · Algorithm To Source Code Mapping

Identify the implementation boundary for the computation. The named algorithms are taught in the shared reference, while the source below shows local routing or processing.

[main.py](../../../Booster_T2/dashboard/backend/app/main.py) · [SimulationNavigation.tsx](../../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) · [simulation.py](../../../Booster_T2/dashboard/backend/app/api/simulation.py) · [dashboard_simulation_tasks.py](../../../Booster_T2/tools/dashboard_simulation_tasks.py)

[simulation.py](../../../Booster_T2/dashboard/backend/app/api/simulation.py) · lines 187–196 in the inspected worktree.

```python
def submit_navigation(command: NavigationInput) -> dict[str, bool]:
    snapshot = navigation_status()
    if (snapshot is None or snapshot["session"] != command.session
            or command.action == "start" and not snapshot["ready"]):
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Wait for a live map and automatic walking mode.")
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender:
            sender.settimeout(0.3)
            sender.sendto(command.model_dump_json().encode(), str(FRAME_DIR / "tasks.sock"))
    except OSError:
```

[21_ALGORITHM_AND_EQUATION_REFERENCE.md](../21_ALGORITHM_AND_EQUATION_REFERENCE.md)

[Course index](../00_START_HERE.md)
