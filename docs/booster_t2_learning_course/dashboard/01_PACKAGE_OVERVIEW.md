# Dashboard · Package Overview

A browser selects a map-frame target and shows controller feedback. The robot-specific mapping view uses a separate runtime.

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

```mermaid
flowchart LR
  N0["Input and provenance"]
  N1["SimulationNavigation"]
  N2["simulation"]
  N3["Output or state"]
  N0 --> N1 --> N2 --> N3
```

[main.py](../../../Booster_T2/dashboard/backend/app/main.py) · [SimulationNavigation.tsx](../../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) · [simulation.py](../../../Booster_T2/dashboard/backend/app/api/simulation.py) · [dashboard_simulation_tasks.py](../../../Booster_T2/tools/dashboard_simulation_tasks.py)

[Course index](../00_START_HERE.md)
