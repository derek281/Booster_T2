# Shared dashboard — Stage 01: requirements and architecture lock

| | |
|---|---|
| Locked | 2026-10-02 |
| Audited baseline | `c5f5b72` (section 36B-03), branch `feature/shared-dashboard` |
| Baseline tests | backend 95 passed at audit, 98 with the Stage 01 architecture guard (pytest) · frontend 80 passed, 15 files (vitest) · `tsc -b` clean |
| Scope | audit, status classification, architecture and safety rules for stages 02–50 |

This document is authoritative for every later dashboard stage. A stage that needs to deviate
from it amends this document in the same commit (see §13).

---

## 1. Purpose

One browser dashboard, running on the robot workstation, for supervising and operating the
Booster T2 and the Unitree R1. It:

* shows each robot's state, health and connection;
* forwards high-level operator requests to each robot's **existing** command authority;
* shows, per robot, which functions are available, unsupported or not integrated yet.

It is **not** a motion controller and **not** a safety system. Execution authority and safety
stay in each robot's runtime and in the vendor factory controller.

Local-only by design (unchanged by this stage): one FastAPI process serves the UI and the API on
`127.0.0.1:8000`, `LocalOnlyMiddleware` rejects non-loopback peers and foreign `Host` headers, and
there is no CORS. No stage may bind a network-facing address.

## 2. Supported robots

| Id | Robot | Workspace | Adapter | Integration state today |
|---|---|---|---|---|
| `booster_t2` | Booster T2 | `~/robot_project/booster_t2` | `BoosterT2Adapter` | `active` (default robot) |
| `unitree_r1` | Unitree R1 | `~/robot_project/unitree_r1` | `UnitreeR1Adapter` | `integration_pending` (registered, not selectable) |

**ASIMOV is excluded.** It has its own dashboard. Do not add an ASIMOV id, adapter, page or
capability.

## 3. Existing implementation inventory

### 3.1 Dashboard backend (`dashboard/backend/app`)

| Area | What exists |
|---|---|
| App | `main.py` `create_app()`: `Services` container, `LocalOnlyMiddleware`, NaN-safe 422 handler, SPA serving of `frontend/dist` |
| REST | `/api/health`, `/api/status`, `/api/capabilities`, `/api/config`, `/api/logs`, `/api/ai/state`, `/api/teleop/{status,deadman,execute-request,cmd-vel,stop}`, `/api/motions/{catalog,{id}/request,log}`, `/api/robots`, `/api/robots/active`, `POST /api/robots/active/{id}` |
| WebSocket | `/ws/telemetry`: `hello` / `snapshot` / `logs` envelopes, one `TelemetryHub` loop, size-1 queue per client |
| Services | `StatusService` (builds `DashboardSnapshot`), `translator` + `robot_translator` (ROS JSON → models), `TeleopService` (finite/limit checks, deadman lease), `MotionService` (catalog dry-run), `LogService`, `SubtitleLog`, `MockFeed` |
| ROS | `RosManager` (rclpy context, node, executor thread), `StatusBridge` (Section 34 topics), `TeleopBridge` (the only ROS writer), `RobotStateBridge` (`/low_state`, `/robot_states`, `/odometer_state`, `/fall_down`, read-only), `TopicCache` |
| Models | `models/status.py` (`DashboardSnapshot`, `SCHEMA_VERSION = 1`, state enums), `api.py`, `motions.py`, `ai.py`, `robots.py` (`RobotDescriptor`, `RobotCapabilitySummary`, `RobotId`) |
| Catalog | `catalog/motion_catalog.py`: T2 actions classified from the C++ capability catalogs |
| Robots | `robots/base.py` `RobotAdapter` (ABC), `robots/registry.py` `RobotRegistry` (module-level singleton), `robots/booster_t2.py`, `robots/unitree_r1.py` |
| Config | `config/settings.py`, environment `DASHBOARD_*` (Booster topics, stale thresholds, limits) |

### 3.2 Dashboard frontend (`dashboard/frontend/src`)

| Area | What exists |
|---|---|
| Shell | `app/routes.tsx` (`PAGES` registry, 12 entries), `layouts/DashboardLayout.tsx`, `Sidebar.tsx`, `TopStatusBar.tsx`, `ErrorBoundary` |
| Shared components | `Panel`, `StatusBadge`, `StatePill`, `StatusDot`, `MetricCard`, `CapabilityCard`, `SubsystemCard`, `ConnectionIndicator`, `DataAgeIndicator`, `EmptyState`, `TelemetryChart`, `TelemetryValue`, `Icon` |
| Page components | `components/{overview,teleop,motions,sensors,perception,navigation,manipulation,ai,settings}/` |
| Services | `apiClient.ts` (typed REST, 5 s timeout, `ApiError`), `telemetrySocket.ts` (WS, jittered backoff, liveness), `robots.ts` (registry calls, raw `fetch`) |
| State | `stores/telemetryStore.ts` (zustand), `telemetryHistory.ts`, `odometryTrail.ts` |
| Types | `types/api.ts` (mirror of backend models), `robots.ts`, `motions.ts`, `ai.ts` |
| Styling | `styles/tokens.css` (dark default, light via `<html data-theme="light">`, `.tone-*` status colours), one CSS file per page |
| Robot selector | `components/RobotSelector.tsx` + `styles/robot-selector.css` (**not mounted** anywhere) |

### 3.3 Booster T2 runtime (outside the dashboard)

* **C++ core** (`include/booster_t2`, `src/core`): `BoosterT2Wrapper` (Section 33) is the
  application-facing API. It is dry-run by default, needs explicit execution enable, and binds
  operations (stop, posture, locomotion, built-in action, head, gripper, dexterous hand) to
  injectable backends. Backends are currently `unbound`. Official SDK use (`B1LocoClient`) lives
  in core modules such as `extended_action_capability.cpp` and `mode_status_service.cpp`.
* **ROS 2 bridge** (`ros2_ws/src/booster_t2_ros_bridge`):
  `booster_t2_bridge_node` (Section 34) publishes status and capabilities from its own wrapper
  with `SetExecutionEnabled(false)`. `booster_t2_teleop_node` (Section 35) validates
  `/booster_t2/teleop/*` through `RosTeleopCore` and calls its own wrapper with
  `request.execute = false`.
* **Official messages**: `ros2_ws/src/booster_ros2_interface` (`booster_interface`), read only.

### 3.4 Unitree R1 runtime (`~/robot_project/unitree_r1/src/unitree_r1`, not modified by this stage)

| File | Role (verified) |
|---|---|
| `robot.py` | `R1Robot(network_interface, enable_commands=False, initialize_dds=True, audit_enabled=True)`: facade with `.state` (`R1StateReader`), `.command_client` (`R1AuditedLocoClient`), `.command` (`R1CommandManager`) |
| `command_manager.py` | `R1CommandManager`: declared single application-level command authority. `execute(command, **kwargs)` dispatches `damp`, `stance`, `start`, `lie_to_stand`, `stand_to_lie`, `zero_torque`, `move`, `set_velocity`, `stop_motion`, `wave_hand`, `shake_hand` (+ aliases). `initialize`, `arm`, `disarm`, `set_fsm_id`, `set_task_id`, `stop_move` are methods but not reachable through `execute()` |
| `audited_loco_client.py` | `R1AuditedLocoClient(R1LocoClient)`: audit record per command and session |
| `loco_client.py` | `R1LocoClient`: wraps `unitree_sdk2py` `LocoClient` (high-level RPC). Gate `check_execution_gate` = `enable_commands` ∧ `initialized` ∧ `armed`; velocity, posture, stop and task policies; `ChannelFactoryInitialize(0, iface)` when `initialize_dds` |
| `state_reader.py` | `R1StateReader`: read-only subscribers on `rt/lowstate` (`LowState_`) and `rt/secondary_imu` (`IMUState_`); joints (incl. temperature), IMU, stream health, diagnostics (`lowcmd_used: False`) |
| `arm_action_dashboard_adapter.py` | Builds a validated read-only view model (`UNAVAILABLE`/`STALE`/`NO_DATA`/`OFFLINE_ONLY`/`OK`/`DEGRADED`/`ERROR`) from the arm-action consumer export file. Not used by the dashboard yet |

No `LowCmd`, `rt/lowcmd` or `rt/arm_sdk` publisher exists in these files; every mention is in a
"does not implement" docstring or a diagnostic flag.

## 4. Current implementation status matrix

`DONE` = complete for the shared-dashboard goal at its stage · `PARTIAL` = works, but is incomplete
or single-robot · `NOT STARTED` · `NEEDS REFACTOR` = exists, but its structure conflicts with the
locked architecture and must change before it can be extended.

### 4.1 Infrastructure

| # | Subsystem | Status | Evidence |
|---|---|---|---|
| 1 | Application shell | DONE (Stage 03) | Frame, sidebar, top-bar regions, content viewport, shared `PageHeader` on every page, robot identity area; see [stage03_application_shell.md](stage03_application_shell.md) |
| 2 | Frontend design system | DONE (Stage 02) | Tokens incl. `--state-*` and `pending` tone, shared buttons/inputs/chip/layout primitives, `CapabilityStateBadge`, guard test; see [stage02_design_system.md](stage02_design_system.md). Page-local control families remain (G20) |
| 3 | Sidebar / navigation | DONE | Generated from `PAGES`; collapse persisted. No capability badges yet (later stage) |
| 4 | Top bar / header | PARTIAL | Since Stage 03: brand / active robot / global status / clock regions, no hard-coded robot. Stage 11: Robot status, adapter hops and warning/error counts come from the active robot's health (shared store); App State / Execution / Teleop / Mode pills still read the Booster-shaped snapshot (Stage 40) |
| 5 | Robot selector | DONE (Stage 04) | Mounted in the top-bar robot area; one store (`robotStore`); selection via `POST /api/robots/active/{id}` without reload; pending/unavailable robots blocked with a reason; see [stage04_multi_robot_selector.md](stage04_multi_robot_selector.md). Pages are not robot-aware yet (Stage 05+) |
| 6 | Robot registry | DONE (Stage 07) | Lists, gets and selects with an integration-state gate. One registry per app inside `Services` (no module singleton); `default_robot_id` names the robot whose runtime is attached. Routes reach it through `services.registry` / `RobotScope` |
| 7 | Common Robot model | PARTIAL | `RobotDescriptor`, `RobotCapabilitySummary`, `RobotId` mirrored in backend and frontend. Capabilities are bools only (see §9) |
| 8 | `RobotAdapter` abstraction | DONE (Stage 07) | Identity, capability map/support, `attach()` + typed paths (telemetry, teleop, motions), `availability()`, typed `runtime_status()`; see [stage07_robot_adapter_framework.md](stage07_robot_adapter_framework.md). Stage 10 adds `load_runtime()`, `release_runtime()`, `runtime_evidence()` (15 members) |
| 9 | `BoosterT2Adapter` | DONE (Stage 08) | Owns the Booster package `app/robots/booster_t2/` (feed, `StatusService`, `TeleopService`, `MotionService`, translators, T2 catalog, `ros/`); `attach()` assembles it once per app; no common module imports it; see [stage08_booster_t2_adapter_integration.md](stage08_booster_t2_adapter_integration.md) |
| 10 | `UnitreeR1Adapter` | PARTIAL | Stage 09: package `app/robots/unitree_r1/`; one lazy `UnitreeR1RuntimeFactory` builds the real `R1Robot` with its real signature, an explicit interface (`DASHBOARD_UNITREE_R1_INTERFACE`) and explicit DDS ownership; contract tests use the real source; commands route to `R1Robot.command` (`R1CommandManager`) and stay disabled. Stage 10: lifecycle boundary (state reception only with DDS ownership, never `R1Robot.start()`, no shutdown represented); Stage 11: honest health. Still integration pending: no dashboard paths, `attach()` refuses; see [stage09_unitree_r1_adapter_integration.md](stage09_unitree_r1_adapter_integration.md) |
| 11 | REST API | PARTIAL | Stage 06 common contract: canonical `/api/robots/{robot_id}/...` routes (status, capabilities, telemetry, teleop, motions), one error body (`ApiErrorBody`), capability checks; legacy Booster routes kept as deprecated aliases; see [stage06_common_backend_api.md](stage06_common_backend_api.md). R1 routes answer metadata and refuse data/commands (integration pending) |
| 12 | WebSocket infrastructure | DONE | Hub loop, newest-only queues, `schema_version` hello, log streaming; client backoff and liveness. Payload is Booster-shaped (row 13) |
| 13 | Telemetry model | NEEDS REFACTOR | `DashboardSnapshot` is Booster/ROS-shaped (`bridge`, `teleop`, `robot_state` from `booster_interface`, `connections.backend_ros`) and has no `robot_id` |
| 14 | Command model | PARTIAL | Stage 06: common `CommandRequestBase` (`request_id`) and `CommandOutcome` (`robot_id`, `command`, `accepted`, `execution_mode`, `request_id`, `message`), base of `CommandResult` and `MotionRequestRecord`. Command bodies are still Booster teleop/motion types; R1 adapter still takes untyped `execute_command(str, **kwargs)` |
| 15 | Health / status model | DONE (Stage 11) | Robot-neutral `RobotHealthSnapshot` (status, level, runtime, capabilities, structured issues, extensions) via `HealthService`; `/api/health` (backend + all robots) and `/api/robots/{id}/health`; one frontend store and poller; see [stage11_global_health_status.md](stage11_global_health_status.md). Booster `derive_health()` kept under extensions |
| 16 | Connection management | DONE (Stage 10) | `RobotRuntimeManager`: `RuntimeState` lifecycle, robot-level `ConnectionState` from adapter hops, one runtime per process, switching, command refusal during transitions, `/api/robots/{id}/runtime`; see [stage10_runtime_connection_manager.md](stage10_runtime_connection_manager.md). Browser socket states unchanged |
| 29 | Backend tests | DONE | 95 pass. Caveat: R1 adapter fakes do not match the real `R1Robot` signature (G1) |
| 30 | Frontend tests | DONE | 80 pass (15 files), typecheck clean. No tests for the selector or `robots.ts` |
| 31 | Build / deployment | PARTIAL | `install.sh`, `start_dashboard.sh` (auto-rebuild), `start_backend.sh --ros`, single local process. No service unit or packaging; absolute `/home/member1/...` paths in adapters |

### 4.2 Pages

| # | Page | Booster T2 | Unitree R1 | Evidence |
|---|---|---|---|---|
| 17 | Overview | DONE (Stage 12) | DONE (Stage 12, neutral state) | Robot-neutral summary of the active robot from the Stage 10/11 health store: identity, six status cards, attention issues, nine capability areas, live values (identity-gated snapshot), adapter subsystems, command chart, logs; Unitree shows integration pending / unavailable honestly with no fake data; see [stage12_overview_page.md](stage12_overview_page.md) |
| 18 | Teleop | PARTIAL | DONE (Stage 13, unavailable state) | Stage 13: robot-neutral UI from the Stage 10/11 health (availability, execution mode, keyboard legend from the mapping, deadman, request vs reported command, limits, camera slots); keyboard gated by the teleop path and the backend's command block; Stage 14: commands go to `/api/robots/{robot_id}/teleop/*` for the explicitly named active robot (legacy `/api/teleop/*` aliases delegate to the same handlers; the frontend no longer uses them), ending at the dry-run teleop core; cameras have no source; Unitree shows integration pending with no controls and its teleop routes refuse (409); see [stage13_teleop_page.md](stage13_teleop_page.md), [stage14_teleop_backend_bridge.md](stage14_teleop_backend_bridge.md) |
| 19 | Motions | PARTIAL | DONE (Stage 15, unavailable state) | Stage 15: robot-neutral page from the Stage 10/11 health (shared availability summary, execution badges) and the robot's own catalog through `/api/robots/{robot_id}/motions/*` (legacy aliases delegate; the frontend no longer uses them); T2 catalog and dry-run validation only, no execution path; Stage 16: robot-neutral motion model (Booster facts as extensions), separate execution facts, lifecycle state and motion status, execute refused (G13); Unitree shows integration pending, makes no request and builds no runtime; see [stage15_motions_page.md](stage15_motions_page.md), [stage16_motion_execution_backend.md](stage16_motion_execution_backend.md) |
| 20 | Sensors | PARTIAL | NOT STARTED | IMU, joints, temperatures, odometry, topics; battery and cameras N/A |
| 21 | Safety | NOT STARTED | NOT STARTED | Placeholder (`planned` in `routes.tsx`) |
| 22 | Perception | PARTIAL | NOT STARTED | Layout only; no streams or detections |
| 23 | Navigation | PARTIAL | NOT STARTED | Odometry pose, trail and STOP; no navigation stack |
| 24 | Manipulation | PARTIAL | NOT STARTED | Arm joint state, end-effector and grasp dry-runs |
| 25 | AI | PARTIAL | NOT STARTED | Read-only robot conversation (`/ai_subtitle`); no AI integration |
| 26 | Replay | DONE (Stage 29) | DONE (Stage 29) | Recorded sessions (Booster Section 30 JSONL, dashboard format) from approved roots, bounded frames, seek, data-only import, deterministic timeline; `source = REPLAY`, isolated from live state, no command path; see [stage29_replay_page.md](stage29_replay_page.md) |
| 27 | Logs | DONE (Stage 30) | DONE (Stage 30) | Structured entries with explicit robot ownership, categories, correlation (request / task / session), server-side redaction, bounded `seq`-ordered queries, every forwarded command audited, read-only Unitree native audit; Logs page; see [stage30_logs_audit.md](stage30_logs_audit.md) |
| 28 | Settings | DONE (Stages 31–32) | DONE (Stages 31–32) | Robot-neutral configuration schema (dashboard, common, robot sections from adapters, protected facts), validated revisioned changes, schema-driven page; Stage 32: atomic versioned persistence, startup precedence, previewed import, safe export, rollback; see [stage31_settings_configuration.md](stage31_settings_configuration.md), [stage32_configuration_persistence.md](stage32_configuration_persistence.md) |

No page reads robot capabilities yet; every page assumes Booster T2.

## 5. Final architecture

```
Browser UI (React/TS)              pages → panels → shared components
  │ common frontend services       apiClient.ts · telemetrySocket.ts · robots.ts
  │ REST /api/*  ·  WebSocket /ws/telemetry          (127.0.0.1 only)
Common FastAPI backend             api/ · websocket/ · robot-neutral services · models/
  │
RobotRegistry                      owns the adapters and the active robot
  │
RobotAdapter (contract)            descriptor · capabilities · connection · telemetry · commands
  ├─ BoosterT2Adapter ─▶ existing Booster runtime ─▶ official Booster SDK ─▶ Booster factory controller
  └─ UnitreeR1Adapter ─▶ existing R1Robot runtime  ─▶ official Unitree SDK2 ─▶ Unitree factory controller
```

### Layer rules

| Layer | May depend on | Must not depend on |
|---|---|---|
| Frontend | backend REST and WebSocket only | ROS, DDS, vendor SDKs, robot addresses |
| `api/`, `websocket/` | services, models, registry | `ros/`, robot runtimes, vendor SDKs |
| Common services | models, the `RobotAdapter` contract | a specific robot's modules |
| `robots/<robot>.py` (+ its own subpackage) | that robot's existing runtime, imported lazily | vendor SDK modules directly; the other robot |
| Robot runtime | that vendor's high-level SDK | (governed by its own project) |

**Today vs target.** Booster requests go `api/` → `services/` → `TelemetryFeed` (`RosManager` or
`MockFeed`) directly; the adapter is skipped. Stages 07–08 move the Booster services behind
`BoosterT2Adapter` **without behaviour change**. (Done: Stage 07 moved ownership, Stage 08 moved the code into
`app/robots/booster_t2/`.) `ros/` then becomes part of the Booster
adapter's implementation, not common code.

**Mock mode is per adapter.** Booster keeps `MockFeed` (same raw JSON, same translator). Unitree
gets a fake `R1Robot` runtime with the real constructor signature. Mock data is always labelled
`source = MOCK` and shows the MOCK badge.

## 6. Robot-specific command paths

### 6.1 Booster T2

Today (dry-run end to end):

```
Teleop page (keyboard hook, deadman Z, STOP)
 → POST /api/teleop/{cmd-vel | deadman | execute-request | stop}
 → TeleopService            finite + limit check, deadman lease 1 s
 → RosManager → TeleopBridge
 → ROS 2 /booster_t2/teleop/{cmd_vel (Twist), deadman (Bool), execute_enable (Bool)}
 → booster_t2_teleop_node   RosTeleopCore: deadman, watchdog, limits, finite
 → BoosterT2Wrapper.Request(execute = false)      backends "unbound"
 ✕ Booster SDK not reached
```

Motions: `POST /api/motions/{id}/request` → `MotionService` validates against the catalog and
current state, then records the result. Nothing leaves the backend.

Target (stages 08, 14, 16, 29):

```
Browser → FastAPI → BoosterT2Adapter → ROS 2 teleop / action interface (existing nodes)
 → BoosterT2Wrapper with bound backends (C++ core) → B1LocoClient (official SDK) → factory controller
```

**Command authority:** `BoosterT2Wrapper`, with `RosTeleopCore` as the teleop gate. The dashboard
adds no Booster command logic of its own beyond early input rejection.

### 6.2 Unitree R1

```
Browser → FastAPI (R1 endpoints: not yet exposed)
 → UnitreeR1Adapter.execute_command(name, **kwargs)
       PermissionError unless command_execution_enabled (registry default: False)
 → R1Robot                     lazy; enable_commands passed through
 → R1CommandManager.execute()  single application-level authority
 → R1AuditedLocoClient         audit record
 → R1LocoClient                gate: enable_commands ∧ initialized ∧ armed; policies
 → unitree_sdk2py LocoClient   official high-level RPC
 → Unitree factory controller
```

Read path: `R1Robot.start_state_reader()`, then `get_snapshot()`, `get_joint_states()`,
`get_imu_state()`, `get_stream_health()`, `get_diagnostics()`, `get_command_status()`.

Session commands (`initialize`, `arm`, `disarm`) are `R1Robot` methods
(`initialize_commands()`, `arm()`, `disarm()`), not `execute()` names. The adapter must call
those methods. **Do not** add a dashboard command manager, dispatcher or locomotion layer to get
around this.

## 7. Safety and control rules (mandatory)

The dashboard (backend, frontend and any AI code) must **not**:

* implement a motion, gait or balance controller;
* control motors or joints directly, or create any joint-level command path;
* publish Unitree `LowCmd` / `rt/lowcmd`, Booster `LowCmd` / `MotorCmd` / `/joint_ctrl`, or `rt/arm_sdk`;
* bypass the official high-level SDK APIs or the vendor factory controllers;
* replace or weaken vendor safety systems;
* let frontend code talk to a robot SDK, ROS or DDS;
* let AI code invoke vendor SDKs or robot transports (§12);
* duplicate an existing command authority (`R1CommandManager`, `BoosterT2Wrapper`);
* enable physical commands at startup, silently, or as a side effect of selecting a robot.

The common dashboard layer must never import `unitree_sdk2py`, `booster_robotics_sdk*`,
`LowCmd` / `LowCmd_` / `MotorCmd`, or any motor or joint command API. Read-only state is allowed
through the existing runtime: Booster `booster_interface` state topics, Unitree `LowState_` via
`R1StateReader` only.

Positive rules:

* **Off by default at every layer.** Adapter flag, runtime `enable_commands`, session arm.
  Enabling is an explicit operator action per session and is always visible in the UI.
* **STOP uses the robot's own high-level stop.** Booster: zero Twist, deadman release, execute
  false. R1: `stop_motion`, mode `primary` (StopMove) or `fallback` (two zero-velocity
  requests). STOP is offered whenever any command path is connected. On R1, `stop_motion` passes
  the same gate as every other command (enabled ∧ initialized ∧ armed), so it only works inside
  an armed session. Stage 14 must show this clearly.
* **The backend rejects early; the robot authority decides.** Backend checks (finite values,
  limits) never replace runtime validation.
* **Every forwarded command is logged** in `LogService`. R1 also writes its own audit log.
* **Mock vs live is always visible.**
* **Physical execution ships disabled until Stage 43.** Stages 14, 16, 29 and 30 build execution
  paths in dry-run or mock. Command protection (Stage 43) and that robot's hardware acceptance
  (Stage 46/47) come before physical execution is enabled from the dashboard.
* **Commands that remove support need protection before exposure.** `zero_torque`, `damp` and
  `stand_to_lie` (R1) and damping/posture changes (Booster) need confirmation and a state
  precondition (Stage 43).

**Enforcement.** `backend/tests/test_architecture_rules.py` parses every `app/` module (AST, so
docstrings don't count). It fails on vendor SDK imports, `LowCmd`/`MotorCmd` names, and
low-level topic strings. Anything the test cannot see (e.g. a new runtime calling a low-level
API) is a review rule.

## 8. Telemetry architecture

**Today:** `StatusService` builds one `DashboardSnapshot` per tick. `TelemetryHub` pushes it on
`/ws/telemetry`, and it is also served by `GET /api/status`. Existing rules stay: unknown values
are `null` and render as UNAVAILABLE (never inferred), and every live source carries `Freshness`.

**Target:** a robot-neutral snapshot, keyed by robot:

* top level: `robot_id`, `source` (`MOCK` | `LIVE` | `REPLAY`), `schema_version`, `server_time`;
* one optional section per common category below, each with `Freshness`;
* robot-specific data only under `extensions.<robot_id>`, never in a common section.

Units are SI (rad, rad/s, m, m/s, °C, V, A, %). A breaking change bumps `SCHEMA_VERSION`, and the
backend models and `types/api.ts` change in the same commit.

| Category | Booster T2 source today | Unitree R1 source available | Dashboard state |
|---|---|---|---|
| Connection | per-hop `Link` + topic freshness | `get_stream_health()` | Booster only |
| Runtime state | bridge `application_state`, `/robot_states` mode | `get_system_status()` | Booster only |
| Command state | teleop status (dry-run, deadman, watchdog), bridge `execution_enabled` | `get_command_status()` (enabled, initialized, armed, posture, last command/result/error) | Booster only |
| Joints | `/low_state` motors (q, dq, tau, temp, lost) | `get_joint_states()` | Booster only |
| IMU | `/low_state` IMU | `get_imu_state()` (`rt/secondary_imu`) | Booster only |
| Battery / power | not bridged | not in inspected runtime | none |
| Compute | none | none | none |
| Temperatures | motor temperatures | joint temperature field | Booster only |
| Network | link states only | interface name only | partial |
| Camera | none (placeholders) | none | none |
| LiDAR | none | none | none |
| Audio | `/ai_subtitle` text | none | Booster text only |
| Perception | none | none | none |
| Localization | `/odometer_state` x, y, θ | none | Booster only |
| Navigation | none | none | none |
| Manipulation | arm joints from `/low_state`; end-effector dry-run | arm-action view model (file based) | Booster only |
| Safety / faults | `/fall_down`, alerts, teleop `stop_required` | command `last_error`, stop policy | Booster only |

Mapping when the model changes: Booster `bridge`, `teleop` and raw topic status go to
`extensions.booster_t2` plus the common command and connection sections. R1
`get_snapshot()` fills joints, IMU and connection, and `get_command_status()` fills command.

## 9. Robot capability model

Capability areas, locked to the existing nine keys: `telemetry`, `teleop`, `motions`, `sensors`,
`perception`, `navigation`, `manipulation`, `audio`, `ai`. `ai` means dashboard AI integration
(§12), not the robot's built-in assistant; Booster's read-only `/ai_subtitle` is robot data shown
on the AI page.

There are two levels, and both stay:

1. **Descriptor capability** (`RobotDescriptor.capabilities`): what the robot plus its
   integration supports at all. It is static and comes from the adapter.
2. **Runtime capability** (`CapabilityStatus` list in the snapshot): whether the function can be
   used now.

UI states, locked. Every capability-dependent panel shows exactly one of these:

| UI state | Meaning | Derived from |
|---|---|---|
| Available | supported and usable now | descriptor yes + runtime `AVAILABLE` / `ACTIVE` |
| Dry run | supported; requests are validated only | runtime `DRY_RUN` |
| Unavailable | supported, but not usable now (stale, not configured) | runtime `UNAVAILABLE` / `NOT_CONFIGURED` / `STALE` |
| Offline | robot or link down | connection `OFFLINE` / `ERROR` (§11) |
| Unsupported | the robot does not have it | descriptor: unsupported |
| Integration pending | robot has it; the dashboard does not yet | descriptor: integration pending |
| Test later | implemented, not hardware-tested | runtime `TEST_LATER` |

Unsupported functions render one of these states. They never throw, hide data silently or show
fake values.

**Gap:** descriptor capabilities are `bool`, which cannot tell "unsupported" from "integration
pending" or "test later". Stage 05/06 changes each area to a state:
`supported | unsupported | integration_pending | test_later`. Until then, `true` means "the
runtime supports it" and the robot's `integration_state` covers the rest.

## 10. Page structure

Eleven primary pages, in this order (amended 2026-10-04: the Overview page was removed from
navigation at the operator's request; `/` and unknown paths, including the old `/overview`, land
on the first page, Teleop. The Overview components stay in the code base, unrouted). No extra primary pages. Robot-specific functions are
conditional panels inside these pages, not separate dashboards.

| Page | Path | Capability key(s) |
|---|---|---|
| Teleop | `/teleop` | `teleop` |
| Motions | `/motions` | `motions` |
| Sensors | `/sensors` | `sensors` |
| Safety | `/safety` | always shown |
| Perception | `/perception` | `perception` |
| Navigation | `/navigation` | `navigation` |
| Manipulation | `/manipulation` | `manipulation` |
| AI | `/ai` | `ai`, `audio` |
| Replay | `/replay` | always shown |
| Logs | `/logs` | always shown |
| Settings | `/settings` | always shown |

Rules:

* `app/routes.tsx` `PAGES` stays the single page registry.
* The sidebar always lists all eleven pages, so navigation doesn't jump when the robot changes.
  An unsupported page renders the §9 state, not an error and not a blank page.
* Robot identity and the active robot are visible on every page (top bar).
* The page list changes only through an amendment to this document.

## 11. Connection-state model

| State | Meaning |
|---|---|
| `OFFLINE` | no connection and not trying (never connected, or disconnected) |
| `CONNECTING` | first attempt in progress |
| `CONNECTED` | link up and data fresh |
| `RECONNECTING` | link lost; retrying with backoff |
| `DEGRADED` | link up, but part of the data is missing or slow |
| `STALE` | link nominally up, but newest data is older than its threshold |
| `ERROR` | failed with a reported error (bad config, runtime exception) |

The existing `UNKNOWN` value means "not reported by this runtime" (e.g. Booster ROS↔robot today).
It renders as UNAVAILABLE, never as CONNECTED. `MOCK` is a data source, not a connection state.

Mapping from existing code:

| Existing | → Locked |
|---|---|
| frontend `SocketState` `CONNECTING` / `CONNECTED` / `RECONNECTING` | same |
| frontend `SocketState` `DISCONNECTED` | `OFFLINE` |
| backend `LinkState` `CONNECTED` / `DEGRADED` / `ERROR` | same |
| backend `LinkState` `DISCONNECTED` | `OFFLINE` |
| `Freshness.stale == true` | `STALE` |

Hops per robot:

| Robot | Hop 1 | Hop 2 | Hop 3 |
|---|---|---|---|
| Booster T2 | browser ↔ backend | backend ↔ ROS 2 | ROS 2 ↔ robot (topic freshness) |
| Unitree R1 | browser ↔ backend | backend ↔ `R1Robot` runtime (loaded / not loaded / error) | DDS ↔ robot (`get_stream_health()`) |

* Robot connection state = worst hop, by precedence
  `ERROR > OFFLINE > RECONNECTING > CONNECTING > STALE > DEGRADED > CONNECTED`.
* Commands other than STOP are sent only while the robot is `CONNECTED` and its command state is
  fresh. When that stops being true, the UI releases held inputs and sends STOP. This generalises
  the existing Teleop rule (`sendBlockReason()` in `utils/keyboardTeleop.ts`).
* Implementing the connection manager is Stage 10.

## 12. AI integration boundary

```
AI (planner / LLM / perception, Stage 31+)
 → task/action request   { robot_id, action, params, rationale, requester: "ai" }
 → dashboard validation  (same path and permissions as an operator request)
 → RobotAdapter
 → existing robot command authority (R1CommandManager / BoosterT2Wrapper)
 → vendor high-level SDK → factory controller
```

* AI requests use the adapter's command catalog (the same names the UI uses). They are dry-run by
  default and never bypass operator arming or confirmation.
* AI code lives in its own backend module. It may import models and the registry/adapter
  contract only. It may not import `ros/`, robot runtimes, vendor SDKs, or DDS/ROS command topics.
* AI reads robot state from the common telemetry model, not from robot transports.
* Existing read-only `/api/ai/state` (robot conversation subtitles) is robot data and stays
  allowed.

## 13. Stage dependency rules

1. **Start from this matrix.** Each stage reads §4, updates the rows it changes, and does not
   rebuild anything marked DONE.
2. **Order:** the common models (05 frontend, 06 backend) come before the adapter framework (07),
   which comes before the robot integrations (08 Booster, 09 Unitree), which come before the
   connection manager (10) and health (11). A page's backend comes before its UI.
3. **Booster must not regress** while R1 is added. Booster stays the default active robot until
   Stage 48.
4. **Contract changes** update backend models and frontend types in the same commit and bump
   `SCHEMA_VERSION` on breaking changes.
5. **Unitree runtime changes** happen in the `unitree_r1` project with its own commits, never as a
   side effect of a dashboard stage. The dashboard adapts to the runtime, not the reverse.
6. **Every stage:** backend pytest, frontend vitest and `tsc -b` pass, and the stage gets its own
   git commit.
7. **Amendments:** a stage that must break a rule here edits this document in the same commit and
   says why in the commit message.
   *Stage 19 amendment:* Unitree R1 is `available` (selectable) for its motions path; its other
   capabilities stay integration pending and no physical command is possible (see
   [stage19_unitree_motion_integration.md](stage19_unitree_motion_integration.md) §10).

## 14. Known gaps

| Id | Gap | Resolve in |
|---|---|---|
| G1 | `UnitreeR1Adapter.get_runtime()` calls `R1Robot(enable_commands=…)`, but `R1Robot` requires `network_interface`, so the real call raises `TypeError`. Its default `initialize_dds=True` would also run `ChannelFactoryInitialize(0, iface)` inside the backend process. Tests pass only because `FakeRuntime` has a different signature | 09 (configurable interface, explicit DDS ownership, fakes matching the real signature); fixed in Stage 09 (real-signature factory, configured interface, opt-in DDS, contract tests against the real source) |
| G2 | `initialize` and `arm` are not reachable through `R1CommandManager.execute()`, and the adapter exposes only `execute_command()` | 09 / 14 (adapter calls `R1Robot.initialize_commands()` / `arm()` / `disarm()`); still open after Stage 09; not changed by Stage 14 (routing only: Unitree teleop stays integration pending) |
| G3 | `RobotRegistry` is a module-level singleton outside `Services`; the active robot drives nothing | fixed in Stage 07 (one registry per app in `Services`) |
| G4 | `BoosterT2Adapter` is descriptor-only; Booster services bypass it | fixed in Stage 08 (Booster package behind the adapter; common code does not import it) |
| G5 | `RobotAdapter` defines only `descriptor` and `selectable` | fixed in Stage 07 for the current API (identity, capabilities, paths, status) |
| G6 | Telemetry snapshot is Booster/ROS-shaped and has no `robot_id` | `robot_id` fixed in Stage 05 (every robot-specific payload names its source robot). Stage 06 added the robot-scoped telemetry route but kept the Booster/ROS shape (no page refactor); common sections + `extensions.<robot_id>` in 07/08 and 40; **reduced in Stage 23**: sensor data has a robot-neutral model (`SensorSnapshot`, `GET /api/robots/{robot_id}/sensors`, robot detail under `extensions.<robot_id>`) and the Sensors page reads only it; the WebSocket `DashboardSnapshot` stays Booster/ROS-shaped for Overview / Teleop / Navigation / Manipulation (Stage 40), see [stage23_sensor_normalization.md](stage23_sensor_normalization.md) |
| G7 | Descriptor capabilities are bools (§9) | fixed at API level in Stage 06 (`GET /api/robots/{id}/capabilities` → `supported \| unsupported \| integration_pending \| test_later`, used by every capability check); descriptor field stays bool until 07; since Stage 07 the adapter's `capability_map` is the source and the bools are derived from it |
| G8 | Page content still has 12 "Booster T2" strings (the shell has none since Stage 03; selector mounted in Stage 04); API title "Booster T2 Dashboard API" (renamed "Robot Dashboard API" in Stage 06) | per page (G14) |
| G9 | `robots.ts` uses raw `fetch` (no timeout, no `ApiError`, ignores `VITE_BACKEND_URL`); switching reloads the page | fixed in Stage 04 |
| G10 | `robot-selector.css` uses undefined tokens and hard-coded colours (wrong in light theme) | fixed in Stage 02 |
| G11 | No tests for `RobotSelector` / `robots.ts` | fixed in Stage 04 |
| G12 | Absolute `/home/member1/...` paths in both adapters, although `unitree_r1` made its own paths portable (phase 06J) | 07 / 09; Unitree reduced in Stage 09 (`UNITREE_R1_ROOT` / home-relative); Booster literal remains |
| G13 | Booster: the bridge node and the teleop node each own a `BoosterT2Wrapper`; no physical backend is bound; teleop forces `execute = false`. Exactly one process may own physical backends | 08 / 14; still open after Stage 16: the audit found no Booster action authority the dashboard can reach (no ROS action interface, no bound wrapper backend, SDK action calls only in standalone probes). The common motion path is ready (`MotionRequests`, `MotionPath`, `execution` facts) and refuses execute; a Booster-side action interface outside the dashboard is the prerequisite, see [stage16_motion_execution_backend.md](stage16_motion_execution_backend.md) §24; reduced in Stage 17: the Booster action authority exists (`python/booster_t2_actions`, `BoosterActionPort`: allowlist, simulation and RPC backends, physical disabled), not yet wired, see [stage17_booster_action_interface.md](stage17_booster_action_interface.md); **closed (software) in Stage 18**: the common motions API reaches the port (`simulate` mode, full lifecycle); physical execution disabled, hardware backend unconfigured (G47), see [stage18_booster_motion_execution.md](stage18_booster_motion_execution.md) |
| G14 | No page is capability-aware; all assume Booster | 12 onward, per page; Sensors robot-neutral in Stage 23 (every group says supported / not reported / unavailable / integration pending); Safety robot-neutral in Stage 24 (policy vs runtime vs robot facts, unknown stays unknown); Perception robot-neutral in Stage 25 (only published outputs, labelled mock fixtures in tests); Stage 26: Navigation robot-neutral and its STOP capability-aware (navigation cancel only, never the teleop STOP: **navigation part closed**); Stage 27: Manipulation robot-neutral (capability, catalog from the adapter, requests through the motion path's guards: **manipulation part closed**); Stage 28: AI robot-neutral (common context, robot-scoped tasks through the common services: **AI part closed**); Overview (G41), Teleop, the Motions robot-model panel and Settings still read the Booster-shaped telemetry snapshot (reduced) |
| G15 | Safety, Replay and Logs pages are placeholders | 22, 36, 37; Safety done in Stage 24; **Replay done in Stage 29**; **Logs done in Stage 30** (closed) |
| G16 | No camera, LiDAR, audio, battery or compute data for either robot | 17–21 |
| G17 | `R1CommandManager.execute()` exposes `zero_torque`, `damp`, `stand_to_lie`; these need protection before any UI exposure | 43; reduced in Stage 19: zero_torque, damp, stand_to_lie are protected (dry run only) on the Motions page, see [stage19_unitree_motion_integration.md](stage19_unitree_motion_integration.md); Stage 24: the protection is a catalog field (`protected`) and shown on the Safety page, nothing enabled |
| G18 | One backend process with both runtimes would host rclpy (Booster) and `unitree_sdk2py` DDS (R1). `R1Robot` has no stop or close for its state reader or DDS, so robot switching needs a load/unload policy | 10 / 48; confirmed in Stage 09; policy in Stage 10: one runtime per process, R1 DDS held until process exit and shown as not releasable |
| G19 | README status table was stale | fixed in Stage 01 |
| G21 | Active robot is backend process memory: resets to Booster on restart, and other open tabs learn of a change only on reload (no push) | 06 / 10; reduced in Stage 11 (tabs follow within one health poll); persistence still open (no persistence layer) |
| G22 | The "pages are not robot-aware" banner identifies the data-feed robot from `/api/config` `identity.robot_model` (Booster-only) because the snapshot has no `robot_id` | fixed in Stage 05 (banner uses `snapshot.robot_id`, no config fallback) |
| G23 | Teleop and motion commands did not check the active robot | fixed in Stage 05.05 (backend 409 `ROBOT_COMMAND_TARGET_MISMATCH`, no side effect) |
| G24 | Robot-scoped caches survived a robot change | fixed in Stage 05.04 for the identified caches |
| G25 | `/api/config` mixes global and Booster feed settings | labelled in Stage 05.03 (`feed_robot_id`); **reduced in Stage 31**: the robot-neutral `/api/config/schema` puts Booster and Unitree settings in their own robot sections and the Settings page uses it; the legacy `/api/config` (Sidebar, Teleop) stays mixed for compatibility; see [stage31_settings_configuration.md](stage31_settings_configuration.md) |
| G27–G33 | Stage 06 API gaps: AI route without a canonical form and capability, path ownership per service, explicit commands still need the active robot, `request_id` echo only (reduced in Stage 16: every motion request carries one, robot-scoped when generated; Stage 18: same robot + client id returns the same request, a different request with that id is 409; **G30 closed for motions in Stage 20** (concurrency-safe, frontend reuses the id on retry; teleop ids echo-only by design), see [stage20_motion_lifecycle_recovery.md](stage20_motion_lifecycle_recovery.md) §3), plain 500 / no WS error frames, validation before lookup, logs without `robot_id`; **G27 closed in Stage 28**: robot-scoped `/api/robots/{robot_id}/ai/...` routes (legacy `/api/ai/state` kept), see [stage28_ai_task_orchestration.md](stage28_ai_task_orchestration.md); **logs without `robot_id` closed in Stage 30** (explicit per-entry ownership), see [stage30_logs_audit.md](stage30_logs_audit.md) | see [stage06_common_backend_api.md](stage06_common_backend_api.md) §17 |
| G34–G35 | Stage 07: global endpoints still read the attached robot's feed / `StatusService`; one attached robot per process | G34 reduced in Stage 08 and 11 (health is robot-neutral), rest in 40; G35 resolved as policy in Stage 10 (one runtime per process); see [stage10_runtime_connection_manager.md](stage10_runtime_connection_manager.md) §5 |
| G36–G37 | Stage 09: building `R1Robot` writes an audit session into the Unitree project's `logs/`; Unitree has no dashboard paths yet | see [stage09_unitree_r1_adapter_integration.md](stage09_unitree_r1_adapter_integration.md) §10; G37 reduced in Stage 19: Unitree has its motions path (R1CommandManager, simulated RPC), see [stage19_unitree_motion_integration.md](stage19_unitree_motion_integration.md) |
| G43–G44 | Stage 13: the keyboard still uses the legacy `/api/teleop/*` routes; no pointer STOP button on Teleop | G43 fixed in Stage 14 (every frontend teleop command names its robot: `/api/robots/{robot_id}/teleop/*`; legacy aliases delegate); G44 open (Stage 43; Stage 24 only labels STOP read-only as teleop STOP, not an emergency stop); see [stage14_teleop_backend_bridge.md](stage14_teleop_backend_bridge.md) §18 |
| G45 | Stage 14: the Motions page still called the legacy `/api/motions/*` aliases (robot implicit) | fixed in Stage 15 (every frontend motion read and request names its robot: `/api/robots/{robot_id}/motions/*`; legacy aliases delegate); see [stage15_motions_page.md](stage15_motions_page.md) §19 |
| G46 | Stage 15: the common motion model was Booster-shaped (`support: T2Support`, `sdk_call`, `section`) and had no motion lifecycle state | fixed in Stage 16 (Booster facts are optional `extensions`; lifecycle `state` VALIDATED / REJECTED, `GET /api/robots/{robot_id}/motions/status` with active / last request, execution facts and the robot's own action report); see [stage16_motion_execution_backend.md](stage16_motion_execution_backend.md) |
| G47 | Stage 17: the Booster RPC service name and the rclpy host node for the hardware action backend are not configured (hardware backend unconfigured); the C++ `ActionValidator` is not reachable from Python | hardware acceptance stage; see [stage17_booster_action_interface.md](stage17_booster_action_interface.md) §10 |
| G48 | Stage 19: Unitree commands from the UI need a Unitree-owned backend process (runtime-owner setting, Unitree telemetry path); in a Booster-owned process a selected Unitree's commands are refused by the Stage 10 guard (runtime not loaded) | later stage (with G38); see [stage19_unitree_motion_integration.md](stage19_unitree_motion_integration.md) §6; Stage 23: R1 sensor data likewise needs a backend that owns the R1 runtime (mapping done and contract-tested; in a Booster-owned process R1 sensor groups are UNAVAILABLE); **reduced 2026-10-04 for mock mode**: a simulated R1 runs beside the Booster mock and the stream follows the selection ([dual_robot_mock_mode.md](dual_robot_mock_mode.md)); real R1 data and commands still need a Unitree-owned backend |
| G49 | Stage 20: with a RUNNING runtime the Stage 10 guard refused only CONNECTING / RECONNECTING; OFFLINE, STALE, DEGRADED and ERROR still accepted commands | **closed in Stage 21**: one command policy (movement needs RUNNING + CONNECTED command path; STOP RUNNING; dry run / simulate software-only), see [stage21_runtime_command_guard.md](stage21_runtime_command_guard.md) |
| G50 | Stage 22: physical execution needs hardware acceptance per robot (both `NOT_ACCEPTED`) and the project policy (disabled); the acceptance checklist is defined, not run | hardware-acceptance stage on real robots; see [stage22_physical_execution_policy.md](stage22_physical_execution_policy.md) §14 |
| G51 | Stage 25: no perception source exists for either robot (Booster: no ROS 2 image topic, SDK VisionClient K1/T1 only; Unitree R1: none); the frame contract and normalizer exist, tested with fixtures | robot-side perception publisher (later stage); image transport Stage 40; see [stage25_perception_page.md](stage25_perception_page.md) |
| G52 | Stage 26: no robot has a navigation interface (map, localization, planner, goal / cancel); navigation commands are refused (501) for both robots; the robot-scoped flow (Stage 21 guard, Stage 22 policy, offered modes, cancel support) is tested with a navigation path double | robot-side navigation interface (later stage); see [stage26_navigation_page.md](stage26_navigation_page.md) |
| G53 | Stage 27: Unitree R1 manipulation is integration pending: the R1 project's arm action service (preset / custom actions, `GetActionList`) runs only through its own C++ gates and its state topic (`rt/arm/action/state`) has no allowed subscriber; the dashboard shows no R1 catalog, arm state or requests. Booster hand / gripper state (`rt/booster_hand_data`) is not bridged | Unitree arm action integration (later stage); see [stage27_manipulation_page.md](stage27_manipulation_page.md) |
| G54 | Stage 28: no LLM / VLM planner or model provider is integrated (the deterministic mock planner is the only planner); AI tasks live in process memory (20 per robot, lost on restart); no operator confirmation step before a task runs | planner provider (later stage); confirmation and command protection Stage 43 (G44); see [stage28_ai_task_orchestration.md](stage28_ai_task_orchestration.md) |
| G41–G42 | Stage 12: Overview live values still read the Booster-shaped snapshot (robot mode, application state, SDK, fall state) and have no battery source; Overview responsive and theme rendering not visually validated (no browser) | see [stage12_overview_page.md](stage12_overview_page.md) §16; G41 **reduced in Stage 23**: battery is explicit in the common sensor model (NOT_REPORTED with the reason for both robots, never a value) and the Sensors page no longer reads Booster-shaped fields; Overview still reads the Booster-shaped snapshot (robot mode, application state, SDK, fall state); G42 open |
| G38–G40 | Stages 10–11: changing the runtime owner needs a restart and has no setting; Booster alert issue codes are per subsystem; visual validation not performed (no browser) | see [stage10_runtime_connection_manager.md](stage10_runtime_connection_manager.md) §15, [stage11_global_health_status.md](stage11_global_health_status.md) §16 |
| G20 | Page-local control families (`.mbtn`, `.navctl__btn`, `.acard__btn`, …), `.imu__table`, varied breakpoints (Stage 02 doc §5) | 44 |

## 15. Stage 02 entry criteria

Stage 02 (frontend design system) may start when:

* this document is committed and the user has reviewed §4 and §14;
* the baseline is green: backend pytest (including `test_architecture_rules.py`), frontend
  vitest, `tsc -b`;
* the Stage 02 scope is understood as design system only:
  * audit `tokens.css` and the shared components;
  * add one shared capability-state component covering the §9 states;
  * fix G10;
  * document which component to use for status, capability and connection display;
* the existing theme strategy is kept: dark default, light via `data-theme`, no new theme system.

Stage 02 does not redesign pages, change backend contracts or touch the Unitree runtime.
