# Dashboard architecture

## Layers

```
frontend (React)          pages → panels → components; Zustand stores; one WebSocket;
                          one health poller (GET /api/health, Stage 11)
   │  REST /api/*  +  WebSocket /ws/telemetry
backend (FastAPI)
   api/          thin route handlers; robots reached only through services.robots
   websocket/    /ws/telemetry, pushes snapshot + new log entries
   services/     robot-neutral: container (registry + runtime manager), RobotScope
                 (robot lookup), RobotRuntimeManager (lifecycle, switching, the
                 one-runtime-per-process policy; Stage 10), HealthService
                 (robot-neutral health; Stage 11), TelemetryHub (one loop for all
                 clients), LogService, command guard, common errors
   robots/       RobotAdapter contract (base, paths, capabilities), RobotRegistry
     booster_t2/ BoosterT2Adapter + everything Booster (Stage 08): StatusService
                 (snapshot), translator (ROS JSON → models), TeleopService (forward
                 + deadman lease), MotionService + T2 catalog, MockFeed,
       ros/      RosManager (rclpy node + executor thread), StatusBridge (subs),
                 TeleopBridge (pubs), TopicCache (latest raw msg + timestamps)
     unitree_r1/ UnitreeR1Adapter + runtime factory for the existing R1Robot
                 (Stage 09) + lifecycle boundary (state reception only, no
                 shutdown; Stage 10); integration pending, nothing built at startup
   models/       Pydantic models = the stable public contract (SCHEMA_VERSION)
   │  ROS 2 topics
booster_t2_ros_bridge (Section 34/35) → C++ core → Booster SDK
```

## Key decisions

* **Local only.** The workstation that runs the dashboard is the only client. Uvicorn binds
  `127.0.0.1`; `LocalOnlyMiddleware` also rejects any non-loopback peer and any Host header
  other than localhost/127.0.0.1/[::1] (DNS-rebinding protection); there is no CORS. The
  built UI is served by the backend from the same origin, so no separate web server runs.

* **One translation path.** `MockFeed` writes the same raw JSON the real bridge publishes into the
  same `TopicCache`, so mock mode exercises the real translator. The `source` field
  (`MOCK`/`ROS`) is on every snapshot and the UI shows a MOCK badge.
* **Stable contract.** The frontend consumes `DashboardSnapshot`, never raw ROS JSON. Fields the
  bridge does not publish (robot mode, robot uptime, SDK status, robot link) are `null`/`UNKNOWN`
  and render as UNAVAILABLE. They are never inferred.
* **Freshness everywhere.** Each live source carries `received / last_update / age_ms / stale`.
  The browser keeps ages counting between snapshots with its own monotonic clock. If the
  WebSocket drops or snapshots stop (>2.5 s), every panel is marked not-live.
* **Three separate links.** Browser↔backend (measured in the browser), backend↔ROS 2 (rclpy
  context + publisher discovery) and ROS 2↔robot (not published by the bridge yet → UNKNOWN).
* **Execution state is reported, not decided.** `EXECUTING` requires a fresh bridge
  `execution_enabled=true` and a fresh teleop `dry_run_only=false`. `EXEC_REQUESTED` means
  operator intent only.
* **Teleop forwarding.** The backend rejects non-finite and out-of-limit requests early (422).
  The ROS teleop core re-validates and stays authoritative. STOP publishes a zero Twist plus
  deadman=false and execute=false on the existing topics; it never sends actuator-level
  commands. A held deadman is released if the UI stops refreshing it within 1 s (lease).
* **WebSocket.** One `TelemetryHub` loop builds one snapshot per tick. Each client has a size-1
  queue holding only the newest snapshot, so slow clients never lag. The client reconnects with
  jittered exponential backoff (1 s → 15 s) and a 4 s liveness timeout.

## Adding a module

1. Backend: add models in `models/`, robot-specific code in that robot's package behind its
   adapter (`robots/<robot>/`), a router in `api/` that reaches it through `services.robots`,
   and register it in `api/router.py`. If it is live data, add it to `DashboardSnapshot` with a
   `Freshness`. See `docs/stage06_common_backend_api.md` – `stage08_booster_t2_adapter_integration.md`.
2. Frontend: add the types to `types/api.ts`, a page in `pages/`, and one entry in
   `app/routes.tsx` (the sidebar and router pick it up automatically).
