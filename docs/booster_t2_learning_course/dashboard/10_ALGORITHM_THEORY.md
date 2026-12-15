# Dashboard · Algorithm Theory

A click is transformed with the inverse SVG screen matrix. The displayed vertical axis reverses map Y. The backend serializes goal fields, and controller status acknowledges a request ID.

A 3–4 m offset gives a straight-line distance of 5 m. The route can be longer because the planner avoids walls.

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
