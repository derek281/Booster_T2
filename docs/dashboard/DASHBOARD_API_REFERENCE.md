# Dashboard API reference

All endpoints use the local origin displayed at startup. See /docs for deployed OpenAPI. Errors return an HTTP code plus detail with the backend error code and reason.

| Method and path | Behavior |
|---|---|
| GET /api/health | Backend and robot identity/liveness evidence |
| GET /api/robots/active | Selected identity |
| GET /api/robots/{id}/sensors, /cameras, /safety, /perception | Robot-scoped data |
| GET /api/robots/{id}/perception/ocr | Observed recent text results; availability and publisher state |
| GET /api/robots/{id}/navigation/exploration | Real observed status/path/area or simulated joint and scan samples |
| GET /api/robots/{id}/navigation/mapping | Dashboard-owned mapping status |
| GET /api/robots/{id}/motions/retarget-library | Validated batch library metadata only |
| GET /api/simulation/status | Runtime profile and available streams/state |
| GET /api/simulation/{view}/stream.mjpg | Profile-gated captured view |
| GET /api/simulation/navigation and /grid | Current virtual navigation snapshot and versioned grid |
| POST /api/simulation/motion, /task, /navigation | Simulation profiles and selected Booster T2 only |
| WebSocket /ws/telemetry | Same-origin hello and subsequent identified telemetry/audit payloads |

A 503 from a simulator endpoint in monitoring or demonstration mode is intentional. The read-only exploration and OCR endpoints acknowledge availability separately from data reception.

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
