# Shared dashboard — Stage 11: global health / status system

| | |
|---|---|
| Built on | Stage 10 ([stage10_runtime_connection_manager.md](stage10_runtime_connection_manager.md)), same working session |
| Scope | robot-neutral health model, health aggregation, stale/degraded/error semantics, shell status, selector status, health API |
| Out of scope | Overview page (12), new robot functionality, WebSocket redesign (40) |

Code: `app/models/health.py`, `app/services/health_service.py`, `app/api/health.py`,
`app/api/robot_scoped.py` (`/health`), `app/models/api.py` (`HealthResponse`); frontend
`types/health.ts`, `stores/healthStore.ts`, `layouts/TopStatusBar.tsx`,
`components/RobotSelector.tsx`, `app/App.tsx` (one poller). Tests: `tests/test_health_status.py`,
`stores/healthStore.test.ts`, `layouts/Shell.test.tsx` (Stage 11 block).

## Audit: health before Stage 11

| Place | What it did | Booster-specific? |
|---|---|---|
| `GET /api/health` | `status: ok`, version, uptime, `mode` and `ros_link` of the attached feed | `ros_link` |
| `GET /api/status` / WS snapshot | `health: SystemHealth[]` from `derive_health()`, `alerts` | yes: ROS, bridge, `/low_state` |
| `/api/robots/{id}/status` | metadata + `RobotRuntimeStatus`; no connection or health | no |
| top bar | Robot / ROS 2 hops from `snapshot.connections`, pills from the snapshot, counts from `snapshot.alerts` | yes |
| selector | integration state only | no |
| freshness | `Freshness` per topic, thresholds from Booster settings; frontend `frozenReason()` for the snapshot | thresholds (G25) |
| Unitree | runtime detail string only | – |
| WS hello | schema version, source, feed robot id | – |

There was no robot-level connection state, no health level, and no Unitree health. The shell
showed Booster/ROS hops even when another robot was active.

## 1. Health / status goals

* One robot-neutral health snapshot per robot, built from the Stage 10 manager (lifecycle and
  connection truth) and the robot's adapter (evidence, issues).
* Offline, stale, degraded, error, unsupported and integration pending stay distinct.
* The shell shows the backend plus the active robot. It never shows an aggregate that pretends
  every registered robot is connected.
* One frontend source of truth, one poller.

## 2. Runtime vs connection vs health

| Layer | Vocabulary | Owner |
|---|---|---|
| runtime | `RuntimeState` (`UNLOADED` … `FAILED`) | Stage 10 manager |
| connection | `ConnectionState` (Stage 01 §11) | adapter evidence, while `RUNNING` |
| health | `HealthLevel`: `HEALTHY`, `DEGRADED`, `UNHEALTHY`, `UNKNOWN` | `HealthService` |
| display | `RobotSummaryState`: the connection state, or `INTEGRATION_PENDING` / `UNAVAILABLE` | `HealthService` |

`RobotSummaryState` adds two words to the connection vocabulary and nothing else. It is the one
word the shell shows.

## 3. Health snapshot schema

`RobotHealthSnapshot` (`GET /api/robots/{robot_id}/health`, `"active"` allowed):

| Field | Meaning |
|---|---|
| `robot_id`, `name`, `integration_state`, `selectable`, `selected` | identity and selection |
| `status` | `RobotSummaryState` |
| `level` | `HealthLevel` |
| `detail` | one line, from the runtime snapshot |
| `runtime` | the full Stage 10 `RobotRuntimeSnapshot`: runtime state, connection, hops, telemetry `Freshness`, commands, physical execution, data source, execution mode |
| `capabilities` | nine areas: `key`, `support`, `available` (path now; `null` for areas without a path), `detail` |
| `issues` | `RobotIssue`: `code`, `severity`, `message`, `subsystem`, `retryable`, `timestamp`, most severe first |
| `extensions` | robot-specific detail (Booster: `subsystems`, `application_state`, `execution`; Unitree: interface, DDS, `physical_state_reception: test_later`) |

No raw exceptions: runtime failures carry the exception class only ("start failed (OSError); see
the backend log"). Tests check that the message contains no exception text.

## 4. Global top-bar health rule

`GET /api/health` (global; no `robot_id`):
* the legacy fields (`status`, `version`, `mode`, `uptime_s`, `ros_link`);
* `backend` (`level`, version, uptime);
* `active_robot_id`, `runtime_owner_robot_id`;
* `level`: the active robot's level;
* `robots`: every robot's `RobotHealthSnapshot`.

Rule: the top bar shows
**backend + active robot**. The Robot indicator is the active robot's `status`, followed by the
hops its adapter reports and the browser↔backend socket. Other robots appear only in the selector
and never change the global state. A test shows Unitree's `UNKNOWN` leaves the global level at
Booster's `HEALTHY`, and that with Unitree active the global level is Unitree's.

## 5. Stale semantics

* `STALE`: the runtime runs and data arrived, but the newest data is older than its threshold.
  The summary is `STALE`, the level is `DEGRADED`, and the issue is `TELEMETRY_STALE` (WARN, retryable). It is
  never `ERROR`.
* Staleness comes from the existing `Freshness` (`stale`, `age_ms`, `stale_after_ms`, configured
  thresholds). Booster: robot topics, bridge and teleop status. Unitree:
  `get_stream_health()`, the runtime's own 1.0 s timeout. No second calculation.
* Health itself goes stale in the browser. Data older than 3 s (`HEALTH_STALE_MS`) shows `STALE`
  with "Status delayed", or `UNKNOWN` before the first read. Old values are never shown as current.

## 6. Degraded semantics

`DEGRADED` means working with partial data:
* a hop reports `DEGRADED`, e.g. the bridge or the teleop node is missing (Booster), or only one
  robot topic is live;
* the connection is `STALE` or `RECONNECTING`;
* a capability the adapter declares `supported` has no available path (`CAPABILITY_UNAVAILABLE`).

Warnings alone (e.g. teleop STOP_REQUIRED, mock mode) do not degrade the level; they are
listed as issues.

## 7. Error semantics

`UNHEALTHY` / `ERROR` only for faults:
* runtime `FAILED`;
* a hop `ERROR`, e.g. rclpy missing or a feed start error;
* an ERROR-severity issue, e.g. a robot fall or the application state machine in ERROR.

Not errors:

| Condition | Summary | Level |
|---|---|---|
| offline (no robot, no bridge) | `OFFLINE` | `UNKNOWN` |
| integration pending | `INTEGRATION_PENDING` | `UNKNOWN` (INFO issues only) |
| unavailable (configuration) | `UNAVAILABLE` / runtime `UNAVAILABLE` | `UNKNOWN` |
| unsupported capability | no issue at all | – |

## 8. Booster mapping

From `StatusService.snapshot()` through the adapter (`booster_t2/evidence.py`). Common code does
not import Booster.

| Booster | Common |
|---|---|
| `connections.backend_ros` `CONNECTED` / `DEGRADED` / `DISCONNECTED` / `ERROR` / `UNKNOWN` | ROS 2 hop `CONNECTED` / `DEGRADED` / `OFFLINE` / `ERROR` / `CONNECTING` (graph discovery); `STALE` if bridge or teleop status is received but stale |
| `robot_state.link` | Robot hop; `DISCONNECTED` after data was received → `STALE` |
| mock feed | one hop "Mock feed" `CONNECTED`; `data_source: MOCK`; `DATA_SIMULATED` INFO issue; top bar MOCK badge |
| `alerts` | issues, verbatim message and severity; code per subsystem (`ROS_TRANSPORT`, `ROBOT_STATE`, `APPLICATION_STATE`, `TELEOP_STATE`, `DATA_SIMULATED`) |
| `derive_health()` subsystems | `extensions.subsystems`, unchanged |
| `/low_state` freshness | `runtime.telemetry` |

Mock mode is `CONNECTED` / `HEALTHY` with `data_source: MOCK` and `execution_mode: MOCK`. Physical
execution is shown as disabled.

## 9. Unitree mapping

Never builds `R1Robot` (a test with a configured interface counts zero factory calls).

| Situation | Summary / level | Runtime | Issues (INFO unless noted) |
|---|---|---|---|
| default (no interface) | `INTEGRATION_PENDING` / `UNKNOWN` | `UNAVAILABLE`, `OFFLINE` | `INTEGRATION_PENDING`, `INTERFACE_NOT_CONFIGURED`, `RUNTIME_NOT_LOADED` |
| interface set, DDS not owned | same | `UNLOADED` | `INTEGRATION_PENDING`, `DDS_NOT_OWNED`, `RUNTIME_NOT_LOADED` |
| loaded, reader not started | same | `LOADED` | `STATE_READER_NOT_STARTED` |
| reader running | stream health → connection; streams `STALE` → `TELEMETRY_STALE` (WARN) | `RUNNING` | `PHYSICAL_TEST_LATER`, `RUNTIME_NOT_RELEASABLE` |

Hops: `R1 runtime`, `DDS`. Telemetry is `null` until the reader runs; no fake joint, IMU or
battery values.

## 10. Capability impact

`capabilities` lists all nine areas with their declared support and, for path areas, current
availability.

| Support | Effect on health |
|---|---|
| `unsupported` | none; never an issue (a test checks Booster's unsupported perception, navigation, audio and AI) |
| `integration_pending` | covered by the robot-level integration state |
| `test_later` | `CAPABILITY_TEST_LATER` INFO issue |
| `supported`, path unavailable | `CAPABILITY_UNAVAILABLE` WARN issue and `DEGRADED` |

## 11. Frontend state ownership

`stores/healthStore.ts` (Zustand, already the project's store library) is the one source.

* One poller: `startHealthPolling()`, mounted once in `App`, reads `GET /api/health` every
  1000 ms. Requests never overlap, and a failed read keeps the last good value with its error.
* The top bar and the selector select from it. Pages read it too (Stage 12); none polls on its
  own.
* G21: when the backend's `active_robot_id` differs from the robot store, the robot store reloads.
  This does not happen while a selection is in flight. Other tabs therefore follow a change within one poll.

## 12. Selector integration

* Selectable robots: "Booster T2 · Connected". The tooltip carries the status and detail.
* Blocked robots keep "Unitree R1 (integration pending)", disabled, with the Stage 04 reason.
  They never look selectable.
* Without health yet, the labels are unchanged from Stage 04.

## 13. API behaviour

| Route | Change |
|---|---|
| `GET /api/health` | additive: `server_time`, `backend`, `active_robot_id`, `runtime_owner_robot_id`, `level`, `robots`; legacy fields kept (test) |
| `GET /api/robots/{id}/health` | new: `RobotHealthSnapshot` (robot-scoped; route inventory contract passes) |
| `GET /api/status` / WS | unchanged (`health`, `alerts` still in the snapshot) |

## 14. WebSocket boundary

Unchanged. Health travels over REST polling (1 Hz), so the WebSocket protocol, its validator and
`SCHEMA_VERSION` stay as they are. Streaming health is Stage 40.

## 15. Visual semantics

Through `toneFor()` and the Stage 02 tokens. Every state has a text label.

| Status | Tone |
|---|---|
| Connected | ok (green) |
| Connecting | info |
| Reconnecting, Degraded | warn |
| Stale | stale |
| Offline, Unavailable | neutral (grey) |
| Error | error (red) |
| Integration pending | pending (indigo) |
| Test later | info |
| Unsupported | neutral |

The top bar's global status region: [MOCK] · Robot · *adapter hops* · Backend | App State ·
Execution · Teleop · Mode | warnings · errors. The counts come from the active robot's issues.
The pills still come from the active robot's telemetry snapshot (Booster-shaped until Stage 40)
and show N/A for a robot without telemetry.

## 16. Known gaps

| Id | Gap |
|---|---|
| G6 | snapshot still Booster/ROS-shaped; top-bar pills read it (Stage 40) |
| G21 | reduced: no persistence; restart resets to Booster |
| G25 | stale thresholds and topic names are Booster settings (Stage 39) |
| G34 | reduced: health no longer reads the attached feed directly. `TelemetryHub.EventMonitor` still logs Booster-shaped transitions (Stage 40) |
| G39 (new) | Booster alerts have no codes of their own; issue codes are per subsystem |
| G40 (new) | Visual validation not performed: no browser or automation tool on this workstation |

## 17. Stage 12 entry criteria

* Green baseline (§ Tests). The Unitree project is unchanged.
* The Overview reads the shared stores:
  * `useHealthStore`: active robot `RobotHealthSnapshot` with runtime, capabilities and issues;
  * `useRobotStore`: identity;
  * `useLiveView`: live metrics, identity-gated.

  It adds no endpoint and no poller.
* It keeps the rules: no Booster topics, no Unitree DDS, no command controls; Unitree renders
  its honest neutral state.

## Tests and results (Stages 10 and 11)

Backend `tests/test_health_status.py` (17):
* Booster mock connected and healthy, with simulated-data issue and subsystems preserved;
* ROS connected and fresh → healthy;
* stale robot telemetry → `STALE` / `DEGRADED` with `_ms` age;
* partial graph → `DEGRADED`;
* offline is not error;
* link error → `ERROR` / `UNHEALTHY`;
* failed runtime → structured issue without exception text;
* unsupported capabilities never unhealthy;
* Unitree pending with missing interface, no fake telemetry;
* Unitree health never builds the runtime;
* legacy `/api/health` fields kept;
* global level = active robot, not an aggregate;
* shell follows the active robot;
* selector states match the robot-scoped health;
* no cross-robot leakage;
* `active` alias;
* commands-unavailable issue.

Booster stale and degraded cases use the real translators, with real bridge/teleop payloads and
aged robot topics.

Frontend:
* `stores/healthStore.test.ts` (8): read, keep-on-error, no overlap, one timer, G21 reconcile,
  no reconcile while selecting, per-robot lookup, stale reason;
* `layouts/Shell.test.tsx` (+6): active Booster status, hops and MOCK; Unitree active shows
  pending and its own hops only; counts from issues; stale health; unknown before data;
  selector status.

`test/fixtures/health_mock.json` is the backend's real `/api/health` body (mock mode).

| Command | Result |
|---|---|
| backend `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest` (full) | **295 passed** (255 + 40) |
| `pyflakes app tests` | clean |
| frontend `vitest run` | **167 passed** (27 files) |
| `tsc -b` | clean |
| `npm run build` | success |
| `git -C ~/robot_project/unitree_r1 status --short` | empty (HEAD `c9479a5`) |
| visual validation | **not performed** (no browser available) |
