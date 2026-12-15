# Integrated system operation

Start with recorded or simulated input and follow startup in layers. First verify the clock and a single camera feed. Next match calibration and pose, then observe a grid and compare it with an independent scene observation. Add perception, verify its timestamps and frame semantics, then exercise one simulated navigation goal with a known safe route. Finally compare the physical graph contract with the observed simulation contract.

```mermaid
flowchart LR
  N0["Sensor alive"]
  N1["TF and timestamps coherent"]
  N2["Map or detection changes"]
  N3["Planner accepts a reachable goal"]
  N4["Simulated action and measured status"]
  N0 --> N1 --> N2 --> N3 --> N4
```

For the browser route, inspect [SimulationNavigation.tsx](../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) and [simulation.py](../../Booster_T2/dashboard/backend/app/api/simulation.py). A set target updates local draft state; sending starts a request; a controller acknowledgement is stronger evidence than an HTTP response. Compare a stalled goal, unknown cell, paused drive, and stale snapshot separately. Read the physical startup chapter before interpreting a physical status panel.
