# Dashboard · Software Architecture

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

```mermaid
flowchart LR
  N0["main.py"]
  N1["SimulationNavigation.tsx"]
  N2["simulation.py"]
  N3["dashboard_simulation_tasks.py"]
  N0 --> N1 --> N2 --> N3
```

This is the reading sequence. Direct calls and process/message boundaries are identified in the next chapter.

[Course index](../00_START_HERE.md)
