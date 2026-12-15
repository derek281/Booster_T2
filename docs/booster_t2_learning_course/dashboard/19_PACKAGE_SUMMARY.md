# Dashboard · Package Summary

A browser selects a map-frame target and shows controller feedback. The robot-specific mapping view uses a separate runtime.

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

A click is transformed with the inverse SVG screen matrix. The displayed vertical axis reverses map Y. The backend serializes goal fields, and controller status acknowledges a request ID.

The software goal controls shown here target the simulated walker. Physical mapping and camera panels depend on the actual selected robot and backend mode.

Read these in order: [main.py](../../../Booster_T2/dashboard/backend/app/main.py) · [SimulationNavigation.tsx](../../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) · [simulation.py](../../../Booster_T2/dashboard/backend/app/api/simulation.py) · [dashboard_simulation_tasks.py](../../../Booster_T2/tools/dashboard_simulation_tasks.py). Begin with the startup profile and follow the corresponding callback in the chosen runtime.

[Course index](../00_START_HERE.md)
