# Shared dashboard — Stage 08: Booster T2 adapter integration

| | |
|---|---|
| Built on | Stages 01–07 ([architecture](stage01_dashboard_architecture.md), [common API](stage06_common_backend_api.md), [adapter framework](stage07_robot_adapter_framework.md)) |
| Baseline | `81fc8af` (Stage 07): backend 218 passed, frontend 153 passed (26 files) |
| Scope | Booster ownership only: package, feed, services, runtime attachment, common-code neutrality |
| Out of scope | Unitree runtime (09), connection lifecycle (10), health redesign (11), config split (39), WebSocket redesign (40), command protection (43), physical execution |

## 1. Goal

Everything Booster-specific in the dashboard backend is owned by `BoosterT2Adapter` and its
package. The common backend reaches Booster only through the Stage 07 adapter contract, with no
change to Booster behaviour:

```
Browser → common FastAPI API → RobotScope → RobotRegistry → BoosterT2Adapter
        → app/robots/booster_t2/ (feed, StatusService, TeleopService, MotionService, ros/)
        → ROS 2 teleop topics → booster_t2_teleop_node (RosTeleopCore) → BoosterT2Wrapper (dry run)
```

## 2. Booster ownership before Stage 08 (audit at `81fc8af`)

| Booster-specific item | Where it was | Problem |
|---|---|---|
| `StatusService`, `TeleopService`, `MotionService` | `app/services/` | common directory; `container.py` and `telemetry_hub.py` imported them by class |
| `TelemetryFeed` protocol (cache, subtitles, publish_*, ROS links) | `app/services/feed.py` | Booster-shaped feed contract in common code; typed `Services.feed`, `create_app(feed=…)`, `AdapterContext.feed`, `RobotPaths.feed` |
| `MockFeed`, translators, `SubtitleLog` | `app/services/` | common directory |
| T2 motion catalog (+ `T2Support`) | `app/catalog/` | `models/motions.py` imported the Booster catalog |
| ROS bridges, `RosManager`, `TopicCache` | `app/ros/` | top-level package, not owned by the adapter |
| Feed lifecycle | `main.py` lifespan called `services.feed.start()/stop()` | common code drove the Booster feed |
| `/api/health` | `services.feed.source`, `services.feed.backend_ros_link()`, `services.status.uptime_s` | read the Booster feed directly |
| `/api/ai/state` | `services.feed.subtitles`, Booster `CONTROL_DETAIL` text, AI topic setting | Booster feed internals in a common route |
| `/api/config` | imported `EXECUTION_PATH_DETAIL` from the motion service; hard-coded "Booster T2" / "Booster Robotics"; `services.feed.source` | Booster module import in a route |
| WebSocket hello | `services.feed.source` | read the Booster feed directly |
| Feed creation | already in `BoosterT2Adapter.attach()` (Stage 07) | ✓ |
| Path ownership | already in the adapter (Stage 07) | ✓ |
| Command guard, `RobotScope`, error model | common, robot-neutral | ✓ |
| Conditionals on `booster_t2` in common code | none (Stage 06/07 tests) | ✓ |

## 3. Final `BoosterT2Adapter` responsibilities

* Identity and capability truth (`BOOSTER_T2_SUPPORT`; descriptor bools derived; Stage 07).
* `attach(context)`: the single place that assembles Booster in a process:
  * picks the feed from the existing `mock_mode` setting (`create_booster_feed`) unless one is
    injected, and checks that the feed declares `booster_t2`;
  * builds the existing `StatusService`, `TeleopService` and `MotionService` once;
  * returns `RobotPaths(telemetry, teleop, motions, runtime=feed)`; a second attach raises.
* Availability and runtime status (Stage 07 rules and models, unchanged).
* No command logic, no dispatcher, no SDK call.

The adapter now lives in a package: `app/robots/booster_t2/` (`__init__.py` re-exports
`BoosterT2Adapter`, `BOOSTER_T2_ID`, `BOOSTER_T2_SUPPORT`, so `from app.robots.booster_t2 import
BoosterT2Adapter` still works). Importing the package loads only `adapter.py`.

| Module (moved with `git mv`, content unchanged unless noted) | From |
|---|---|
| `adapter.py` | `robots/booster_t2.py` (docstring; `runtime=feed`) |
| `feed.py` (Booster `TelemetryFeed` protocol) | `services/feed.py` |
| `mock_feed.py`, `subtitle_log.py`, `translator.py`, `robot_translator.py` | `services/` |
| `status_service.py` (+ `ai_state()`, moved from `api/ai.py`) | `services/` |
| `teleop_service.py`, `motion_service.py` | `services/` |
| `motion_catalog.py` (`T2Support` moved to `models/motions.py`, re-exported) | `catalog/` (package removed) |
| `ros/` (`ros_manager`, bridges, `topic_cache`, `robot_msg_convert`) | `ros/` |

## 4. Runtime and feed ownership

* The container constructs no robot object and imports no robot package
  (`test_common_modules_do_not_import_the_booster_package`; the registry is the only common
  module that names the Booster package, as the composition of the adapter list).
* The common backend sees the attached runtime only as `RuntimeHandle` (`start()` / `stop()`),
  `RobotPaths.runtime`, `Services.runtime`. The Booster feed type stays in the Booster package.
* `create_app(feed=…)` / `build_services(feed=…)` take any injected source that declares
  `robot_id`; that robot's adapter attaches it (tests).
* Global endpoints no longer touch the feed:

| Endpoint | Before | After |
|---|---|---|
| `/api/health` | feed `source`, feed `backend_ros_link()`, `StatusService.uptime_s` | snapshot `source` and `connections.backend_ros.state` (common model); `Services.uptime_s` (backend start) |
| `/api/ai/state` | feed subtitles + Booster text in the route | `services.robots.telemetry(feed_robot_id).ai_state()` (Booster `StatusService`) |
| `/api/config` | imported a Booster constant | execution facts from the robot's motion path (`execution_path`, `execution_path_detail`) and adapter (`physical_commands_enabled`); name and SDK from the descriptor |
| WebSocket hello | feed `source` | telemetry path `source` |
| lifespan | `feed.start()/stop()` | `runtime.start()/stop()` |

Responses are identical: all 218 earlier tests pass. Their only changes are import paths (moved
modules), the moved file names in two Stage 07 guards, and `Services.feed` → `Services.runtime`.

## 5. Mock vs ROS behaviour

Unchanged. `DASHBOARD_MOCK_MODE` (default `true`) selects `MockFeed`; `false` selects
`RosManager`. The choice is made only in `create_booster_feed()` inside the Booster package. ROS
mode enables nothing physical: teleop still ends in the dry-run teleop core, motions are validated
only, and `physical_commands_enabled` is false in both modes. ROS mode without a working ROS 2
install still starts: `/api/health` reports `ros_link: ERROR`, commands answer
`503 RUNTIME_UNAVAILABLE` in the common error body (test, §14).

## 6. Path ownership

| Path | Booster implementation | `robot_id` | Mode |
|---|---|---|---|
| telemetry (+ AI conversation) | `StatusService` | `booster_t2` (from the feed) | source `MOCK` / `ROS` |
| teleop | `TeleopService` | `booster_t2` (from the feed) | `execution_mode` `MOCK` / `DRY_RUN` |
| motions | `MotionService` | `booster_t2` (catalog; checked = feed robot) | `MOCK` / `DRY_RUN` |
| runtime | `MockFeed` / `RosManager` | `booster_t2` | – |

Every currently supported path capability (telemetry, teleop, motions) has a Booster path, and
each one is available (test). Areas without a path (sensors, manipulation) stay served through
telemetry and motions as before; no speculative path was added. A Booster path handed to another
adapter is refused by the Stage 07 identity check (test).

## 7. Telemetry flow

`GET /api/robots/booster_t2/telemetry` (or legacy `/api/status`) → `RobotScope.telemetry` →
`BoosterT2Adapter.availability("telemetry")` → `StatusService.snapshot()` → feed `TopicCache` +
translators. Schema unchanged (G6). The WebSocket streams the same `StatusService` through the
`TelemetryHub`, which now depends only on `TelemetryPath` / `TeleopPath`. A Unitree telemetry
request never calls the Booster path (spy test).

## 8. Teleop flow

`POST /api/robots/booster_t2/teleop/{cmd-vel, deadman, execute-request, stop}` (or legacy
`/api/teleop/*`) → `RobotScope.teleop` → `TeleopService` → Stage 05 target guard → limit check →
feed publish (`TeleopBridge` in ROS mode) → `booster_t2_teleop_node`. STOP semantics, deadman
lease and limits are unchanged. Unitree teleop requests leave the Booster publisher untouched
(spy + `published == []` tests).

## 9. Motion flow

`GET …/motions/catalog`, `GET …/motions/log`, `POST …/motions/{action_id}/request` (canonical or
legacy) → `RobotScope.motions` → `MotionService` (catalog, dry-run validation against the live
snapshot, record). No new motion, no semantic change. A refused Unitree motion request leaves the
Booster motion log unchanged (test).

## 10. Status / runtime flow

`GET /api/robots/booster_t2/status` → `RobotScope.status` → adapter `availability()`,
`data_source`, `execution_mode`, `runtime_status()` (Stage 07 models; no second schema):
`loaded`/`attached` true once attached, `physical_commands_enabled` false, detail names the
source. Unattached (no app): all false and every path `CAPABILITY_UNAVAILABLE`.

## 11. Legacy API compatibility

All Stage 06 legacy routes work unchanged and resolve through registry → adapter → Booster path;
there is no separate old implementation. Test
`test_legacy_and_canonical_routes_call_the_same_booster_path` spies on the Booster path methods
(`snapshot`, `ai_state`, `stop`, `cmd_vel`, `catalog`, `request`) and checks that the legacy and
the canonical route each call the same object once. Stage 06's
`test_canonical_reads_match_the_legacy_aliases` (identical bodies) still passes.

## 12. Cross-robot isolation

| Check (Stage 08 step 17) | Test |
|---|---|
| Booster telemetry calls the Booster path | `test_telemetry_reaches_only_the_booster_path` |
| Unitree telemetry does not call it | same |
| Booster teleop calls the Booster path | `test_teleop_reaches_only_the_booster_path` |
| Refused Unitree teleop leaves the Booster publisher unchanged | same (all four commands) |
| Booster motion request calls the Booster motion path | `test_motion_requests_reach_only_the_booster_path` |
| Refused Unitree motion leaves the Booster log unchanged | same |
| Booster attach leaves the Unitree runtime untouched | `test_booster_attach_leaves_unitree_untouched` (spy factory: 0 calls) |
| Booster paths cannot be reused by Unitree | `test_booster_paths_cannot_be_reused_by_unitree` |
| Packages do not import each other | `test_booster_and_unitree_packages_do_not_import_each_other` |

## 13. Startup / lifespan

* `create_app()` → `build_services()` builds one registry and calls `attach()` on one adapter.
  Building the app starts nothing; the lifespan starts the runtime once and stops it once (test
  with a counting feed).
* One app instance creates exactly one Booster attachment, one feed, one `StatusService`, one
  `TeleopService`, one `MotionService`, and zero Unitree attachments, across all requests (test
  with counters).
* `app.main` still creates the module-level `app` at import (uvicorn entry point); in ROS mode its
  `RosManager` is constructed but only started by that app's lifespan.
* No Unitree initialization and no physical command enabling at startup.

### Duplicate-ownership findings

* **In process:** one Booster attachment per app (test); the AST guard from Stage 07 (updated
  paths) shows the Booster services and feeds are constructed only in
  `robots/booster_t2/adapter.py`. Tests that build several apps get several independent
  attachments, one per app, by design.
* **Out of process (not changed, Stage 01 G13):** `booster_t2_bridge_node` and
  `booster_t2_teleop_node` each own a `BoosterT2Wrapper`; the dashboard's `RosManager` is a third
  ROS node that only subscribes and publishes teleop topics and owns no wrapper. Exactly one
  process may own physical backends; that decision belongs to Stages 14/43.

## 14. ROS import laziness

Tests run in fresh interpreters with an import blocker for `rclpy`, ROS message packages and
vendor SDKs:

* metadata, capability, availability and status reads for both robots load only
  `app.robots.booster_t2` and its `adapter` module: no service, feed or ROS module;
* mock mode serves health, telemetry, AI state and STOP without ROS; only the plain-Python
  `topic_cache` and `robot_msg_convert` modules of `ros/` load, never `ros_manager` or a bridge;
* ROS mode without `rclpy` starts, reports `ros_link: ERROR`, and maps command failures to
  `503 RUNTIME_UNAVAILABLE` (common body, `robot_id: booster_t2`).

## 15. Command-authority boundary

No new command manager, dispatcher, motor or joint path, controller or SDK call. The adapter
assembles the existing services; commands still go `TeleopService` → ROS teleop topics →
`RosTeleopCore` → `BoosterT2Wrapper` (dry run), and motions are validated only. The Stage 05
guard and the Stage 06 error model are unchanged. `test_architecture_rules.py` scans the new
package paths (coverage assertion updated) and still passes.

## 16. Remaining gaps

| Id | Status after Stage 08 |
|---|---|
| G4 | **RESOLVED**: Booster implementation is in its package behind `BoosterT2Adapter`; no common module imports it (test) |
| G34 | **REDUCED**: health, config, AI state and WebSocket no longer read the feed; they use the attached robot's paths / adapter. Still open: they report on the *attached* robot implicitly (`Services.status`, `feed_robot_id`), and `TelemetryHub.EventMonitor` observes Booster-shaped snapshot fields. Per-robot health and streaming: Stages 10, 11, 40 |
| G25 | **OPEN**: `app/config/settings.py` (common) still holds the Booster topic names, limits and stale thresholds (`DASHBOARD_*`), and `/api/config` still returns them plus the "T2 · 31 DoF" variant literal. Splitting settings per robot is the Stage 39 config split |
| G6 | **OPEN**: Booster/ROS-shaped snapshot unchanged |
| G13 | **OPEN** (out of process, §13) |
| G35 | **OPEN**: one attached robot per process (Stage 10) |
| G1 | **OPEN**: Unitree runtime (Stage 09). Resolved in Stage 09 |
| G29 | **OPEN** (Stages 10/43) |
| G21, G27, G30–G33 | unchanged |

## 17. Stage 09 entry criteria

* Green baseline: backend 239 passed; frontend 153 passed (26 files); `tsc -b` clean; build OK;
  `pyflakes` clean.
* Booster is the reference integration: a robot package under `app/robots/<robot>/`, an adapter
  whose `attach()` builds that robot's paths and returns `RobotPaths(…, runtime=…)`, no common
  import of the package, laziness checked in a fresh interpreter.
* Stage 09 gives `UnitreeR1Adapter` the same shape: a configured `network_interface`, explicit DDS
  ownership, fakes with the real `R1Robot` signature, typed paths that delegate to `R1Robot` /
  `R1CommandManager`, and an `attach()` that only runs when the Unitree runtime is the one this
  process hosts (G35 still limits a process to one attached runtime until Stage 10).
* Keep the guards: Booster and Unitree packages never import each other; Unitree metadata reads
  stay runtime-free.
