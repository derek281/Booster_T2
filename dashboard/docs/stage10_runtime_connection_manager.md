# Shared dashboard — Stage 10: connection and runtime lifecycle manager

| | |
|---|---|
| Built on | Stage 09 (`5af445f`), [stage09_unitree_r1_adapter_integration.md](stage09_unitree_r1_adapter_integration.md) |
| Scope | one lifecycle owner, runtime and connection state models, one-runtime policy, switching, command isolation during transitions, runtime snapshot |
| Out of scope | health aggregation (Stage 11), Overview (12), teleop (13–14), streaming redesign (40), command protection (43), hardware acceptance (46–47) |

Code: `app/models/runtime.py`, `app/services/runtime_manager.py`, `app/robots/base.py`
(lifecycle members), `app/robots/paths.py` (`RuntimeUnavailable`, `RuntimeNotReleasable`),
`app/robots/booster_t2/evidence.py`, `app/robots/unitree_r1/lifecycle.py`,
`app/services/command_guard.py`, `app/api/robot_scoped.py` (`/runtime`).
Tests: `tests/test_runtime_manager.py`.

## Audit: what started at boot before Stage 10 (`5af445f`)

| Step | Where | What happened |
|---|---|---|
| `create_app()` | `main.py` | `build_services()` builds one `RobotRegistry` (Booster + Unitree adapters) and one `LogService` |
| attach | `services/container.py` | the default robot (or the injected feed's robot) is attached: `BoosterT2Adapter.attach()` builds the feed (`MockFeed` or `RosManager`, nothing started) and the three services |
| lifespan start | `main.py` | `services.runtime.start()` (the feed), then the telemetry hub |
| lifespan stop | `main.py` | hub stop, then `services.runtime.stop()` |
| Unitree | adapter only | adapter and factory exist; no `R1Robot`, no SDK import, no DDS |
| selection | `api/robots.py` | integration check, then `registry.select()`; metadata only |
| commands | `command_guard.py` | Stage 05 target check only (active robot = path robot) |
| status | `RobotScope.status()` | `RobotRuntimeStatus(loaded, attached, physical, detail)` from the adapter |
| health / WS | `api/health.py`, `websocket/` | the attached robot's snapshot (`Services.status`) |

Findings:
* lifecycle state lived nowhere: whether the feed had started was implicit in the lifespan;
* a failed feed start aborted the app;
* nothing could say "loading", "failed" or "cannot be released";
* the one-runtime-per-process limit (G35) was an accident of `build_services`.

## 1. Lifecycle goals

1. One owner of lifecycle state per process: `RobotRuntimeManager` (`Services.runtime_manager`).
2. Robot differences are stated, not hidden: Booster's feed starts and stops. Unitree's runtime
   can only start state reception and has no shutdown.
3. `R1Robot.start()` (a locomotion command) is never a lifecycle step.
4. DDS and the R1 state reader start only at one explicit boundary, with DDS ownership.
5. The manager is not a command authority. It implements no command. It only refuses commands, through the
   existing guard, while a robot cannot take them.

## 2. Connection state model

`ConnectionState` (Stage 01 §11, unchanged meaning): `OFFLINE`, `CONNECTING`, `CONNECTED`,
`RECONNECTING`, `DEGRADED`, `STALE`, `ERROR`. A robot's state is its worst hop by the Stage 01
precedence `ERROR > OFFLINE > RECONNECTING > CONNECTING > STALE > DEGRADED > CONNECTED`
(`worst_connection`). `MOCK` is a data source, not a connection state.

Five facts stay separate in every snapshot:

| Fact | Field |
|---|---|
| runtime loaded | `runtime_loaded` |
| transport initialized | `transport_initialized` (`null` = not applicable, e.g. mock feed) |
| robot connected | `connection_state` + `hops` |
| telemetry fresh | `telemetry` (`Freshness`, `null` = no stream) |
| commands enabled | `commands_enabled` (+ `command_block_code`, `command_block_reason`); physical execution separately: `physical_commands_enabled` |

## 3. Runtime state model

`RuntimeState`, owned by the manager:

| State | Meaning |
|---|---|
| `UNLOADED` | no runtime object in this process |
| `LOADING` | being constructed / attached |
| `LOADED` | exists; transport / state reception not running |
| `STARTING` | transport / state reception starting |
| `RUNNING` | started |
| `STOPPING` | being stopped |
| `UNAVAILABLE` | cannot be loaded here (missing configuration, cannot be hosted) |
| `FAILED` | load, start or stop raised |

Transitions: `UNLOADED → LOADING → LOADED | UNAVAILABLE | FAILED`; `LOADED → STARTING → RUNNING |
LOADED (refused) | FAILED`; `RUNNING → STOPPING → LOADED | RUNNING (not releasable) | FAILED`;
`LOADED → UNLOADED` (release). Each transition is logged (subsystem `runtime`) and timestamped
(`last_transition`, epoch ms).

A snapshot reports `UNAVAILABLE` for an untouched robot whose adapter already knows it
cannot load (Unitree without an interface). It reports `LOADED` for a runtime the adapter
built outside the manager (the gated `execute_command`). Neither case constructs anything.

## 4. Manager ownership

`RobotRuntimeManager` coordinates:

* adapter resolution (`RobotScope`);
* loading (`load`, once; serialized);
* start / stop (`start`, `stop`; never raise);
* release (`release`);
* switching (`select`);
* the lifecycle refusal for commands (`command_block`);
* snapshots (`snapshot`, `observe`).

It holds no second active-robot state: `active()` delegates to the registry, and the registry
stays the single store of the active robot.

The adapter contract gains three lifecycle members (`RobotAdapter`, 15 members in all):

| Member | Default | Booster | Unitree |
|---|---|---|---|
| `load_runtime(context)` | `attach(context)` | default | builds `R1Robot` once via the factory; paths = `runtime` only (state reception); refuses an injected feed like `attach()` |
| `release_runtime()` | refuse once attached | refuses (services bound to its paths) | drops an `R1Robot` that holds no DDS resources; refuses otherwise |
| `runtime_evidence()` | `OFFLINE`, "no runtime" | maps the existing snapshot | configuration + `get_stream_health()` of a loaded runtime |

`RobotRuntimeStatus` gains `releasable`, `release_detail`, `unavailable_reason` (additive;
`/status` shows them).

## 5. Active-runtime policy (G35)

**One robot runtime per backend process.**

* The first robot whose runtime is loaded owns the process runtime slot (`owner_robot_id`).
  In the dashboard that is Booster (the default robot, or the injected feed's robot), loaded
  by `build_services`.
* Loading another robot is refused while the slot is taken (`RuntimeOwnershipConflict`). The
  refused robot is not touched: no factory call, no construction.
* Every other robot is metadata-only in this process. Its snapshot says "Metadata only: this
  backend process owns the booster_t2 runtime (one robot runtime per process)".
* Booster's ROS 2 transport and Unitree's DDS therefore never run in the same process.

This is a policy, not an accident. Two runtime transports in one process are unproven (rclpy and
the R1's process-global `ChannelFactoryInitialize`, G18). The R1 cannot release its DDS, so
handing the slot back would be impossible anyway. Hosting the R1 means starting a backend
process whose owner is the R1. That needs R1 dashboard paths (G37) and comes in a later stage.

## 6. Booster lifecycle

Unchanged behaviour, now through the manager:

* `build_services` → `manager.load("booster_t2", feed)` → `attach()`: one attachment, one feed, one
  set of services (Stage 08 counters pass).
* lifespan → `manager.start()` → feed `start()` once; shutdown → `manager.stop()` → feed `stop()`
  once (Stage 08 test passes).
* Mock mode stays independent of ROS. ROS mode without rclpy still starts: it reports
  `ros_link: ERROR` and commands answer `503 RUNTIME_UNAVAILABLE` (Stage 08 test passes).
* Physical commands off; teleop still ends in the dry-run teleop core.
* New: a feed whose `start()` raises no longer aborts the app. The runtime is `FAILED`,
  `connection_state` is `ERROR`, commands are refused, and the reason has no exception text
  ("start failed (OSError); see the backend log").
* `releasable: false`: the feed can be stopped, but the backend's services are bound to its
  paths. Another robot's runtime needs a backend restart.

## 7. Unitree lifecycle

| Step | Code | Rule |
|---|---|---|
| metadata, status, health | adapter | never construct; `UNAVAILABLE` without an interface, `UNLOADED` with one |
| load | `manager.load` → `load_runtime` → factory | only with a free slot; once (8 concurrent loads → 1 construction); missing interface → `UNAVAILABLE`, nothing loaded |
| start | `manager.start` → `UnitreeStateReception.start()` → `R1Robot.start_state_reader()` | only with DDS ownership (`DASHBOARD_UNITREE_R1_INITIALIZE_DDS=true`); otherwise refused, stays `LOADED` |
| stop | `UnitreeStateReception.stop()` | `RuntimeNotReleasable` once DDS is initialized or the reader started; state stays `RUNNING`, "Held until process exit" |
| release | `release_runtime()` | only before any DDS resource exists (`initialize_dds=false`, reader not started) |

`R1Robot.start()` is never called. An AST test checks that the only method called on the R1
runtime by the lifecycle code is `start_state_reader`, and the stand-in's `start()` fails the
test if called. `enable_commands` stays `False`; no environment variable changes that.

In the running dashboard, Booster owns the slot, so the R1 runtime is never built. Physical
state reception is `[IMPLEMENTED — TEST LATER]`.

## 8. DDS ownership

* `DASHBOARD_UNITREE_R1_INITIALIZE_DDS=true` declares that this process owns DDS for the R1
  interface. `R1Robot`'s constructor then runs `ChannelFactoryInitialize(0, iface)` (process-global).
* State reception needs that ownership: without a participant there is nothing to subscribe on,
  so the boundary refuses instead of trying.
* Without it, a loaded `R1Robot` holds no DDS resource (verified: the audited client is built
  with `initialize_dds=False`, and the SDK `LocoClient` only in `initialize()`), and it can be
  released.

## 9. Unitree no-shutdown limitation (G18)

`R1Robot` has no stop, close or shutdown for its reader or DDS (checked against the real source).
The dashboard does not invent one and kills no threads. Policy:

* once DDS is initialized or the reader started, this backend process owns them until it exits;
* `stop` leaves the runtime `RUNNING` with the note "Held until process exit: …";
* `release` raises `RuntimeNotReleasable`; the slot stays with the R1;
* the snapshot shows `releasable: false` and `release_detail`. Health shows
  `RUNTIME_NOT_RELEASABLE` (Stage 11).

Before DDS starts, an R1 runtime can be released (`UNLOADED`, slot freed). The audit session
it wrote stays in the Unitree logs (G36).

## 10. Switching behaviour

`POST /api/robots/active/{id}` → `manager.select()`:

1. resolve (404), integration check (409 / 503); nothing changes on error;
2. same robot → no-op;
3. mark the switch (`from → to`); while it lasts, every command is refused;
4. `registry.select()`; on failure the previous active robot stays, the error is recorded on
   the target, and the answer is `503 ROBOT_UNAVAILABLE`;
5. clear the switch, log `Active robot: A -> B (runtime owner: …; no runtime moved)`.

During a switch, nothing is sent to either robot: no STOP and no deadman release. No runtime is
loaded, started or stopped. Command state does not carry over, because the previous robot's
commands now fail the Stage 05 target check and its deadman lease releases by itself. A test
shows that a switch that tried to load the target would fail: no `unitree_r1 runtime`
transition may appear.

## 11. Runtime snapshot

`GET /api/robots/{robot_id}/runtime` → `RobotRuntimeSnapshot` (`"active"` allowed):

`robot_id`, `server_time`, `selected`, `runtime_owner`, `adapter_attached`, `runtime_state`,
`runtime_loaded`, `transport_initialized`, `state_reception_started`, `connection_state`, `hops`,
`telemetry`, `commands_enabled`, `command_block_code`, `command_block_reason`,
`physical_commands_enabled`, `data_source`, `execution_mode`, `releasable`, `release_detail`,
`detail`, `last_transition`, `error`.

Unknown fields are `null`, never guessed. Hops and telemetry are reported only while the runtime is
`RUNNING`. Otherwise hops take the lifecycle state (`CONNECTING` while loading or starting,
`ERROR` when failed, `OFFLINE` otherwise) and telemetry is `null`.

Hops per robot (Stage 01 §11):

| Robot | Hops |
|---|---|
| Booster, ROS mode | `ROS 2` (graph + bridge/teleop status freshness), `Robot` (robot topic freshness; data that stopped = `STALE`) |
| Booster, mock mode | `Mock feed` |
| Unitree | `R1 runtime` (loaded or not), `DDS` (`get_stream_health()`: `OK` → connected, `STALE` → stale, `WAITING` → connecting) |

## 12. Command isolation during transitions

Same guard (`ensure_command_target`), same error model. After the Stage 05 target check, the
guard asks the manager (`command_block`) when the active-robot source is the manager. Every
attached path's source is the manager, set by `build_services`.

| Condition | Refused commands | Error |
|---|---|---|
| switching | all, including STOP | `503 RUNTIME_UNAVAILABLE`, `details.reason = "switching"` |
| runtime not `RUNNING` (loading, loaded, starting, stopping, unavailable, failed) | all | `503 RUNTIME_UNAVAILABLE`, `reason = "runtime_state"` |
| connection `CONNECTING` / `RECONNECTING` | all but STOP | `503 RUNTIME_UNAVAILABLE`, `reason = "connection"` |

STOP stays accepted while connecting (Stage 01 §7, §11). This is the one deliberate Booster
behaviour change: during ROS graph discovery, with live robot data, non-STOP teleop is now refused.
Without robot data the robot is `OFFLINE` (outranks `CONNECTING`), and Booster behaves as before.

STOP semantics (G29): a STOP names its robot. During a switch it is refused, never redirected.
After a switch, STOP to the previous robot is refused (409 target mismatch) as before. Unitree's
own armed/enabled/session checks are untouched: the dashboard sends it nothing.

## 13. API behaviour

| Route | Change |
|---|---|
| `GET /api/robots/{id}/runtime` | new: `RobotRuntimeSnapshot` |
| `POST /api/robots/active/{id}` | now via `manager.select()`; same codes, plus `503` when another switch is in progress or the registry fails |
| `GET /api/robots/{id}/status` | `runtime` gains `releasable`, `release_detail`, `unavailable_reason` |
| robot commands | may answer `503 RUNTIME_UNAVAILABLE` with `details.reason` (§12) |

No `/connection` route: connection state is part of the runtime snapshot (no redundant API).
There are no lifecycle POST routes. The browser cannot load, start or release a runtime.

## 14. Physical execution boundary

Unchanged. `physical_commands_enabled` is `false` for every robot. Booster: dry-run teleop core,
motions validated only. Unitree: `enable_commands=False`, command execution disabled. No setting or
environment variable enables physical motion (test sets the R1 interface and DDS variables and checks).

## 15. Gaps

| Id | Status |
|---|---|
| G35 | **RESOLVED** as policy: one runtime per process, owner slot, metadata-only others, refusal tested |
| G18 | **RESOLVED** as policy (still a runtime limitation): no in-process R1 shutdown; represented as `releasable: false` / "held until process exit", never hidden; release refused |
| G21 | **REDUCED** (Stage 11): still process memory (no persistence layer exists; no database added). A restart resets to Booster. Other tabs now pick up a change within one health poll |
| G29 | **REDUCED**: switching cannot send or redirect STOP; STOP to the previous robot still refused (Stage 43) |
| G36 | unchanged: the dashboard never builds `R1Robot` in a Booster process |
| G37 | unchanged: Unitree has no dashboard paths, so it cannot own a dashboard process yet |
| G38 (new) | Changing the runtime owner needs a backend restart; there is no owner setting yet (only Booster can own a dashboard process until G37) |

## 16. Stage 11 input contract

* Per robot, `manager.observe(id)` → `(RobotRuntimeSnapshot, RuntimeEvidence)`. It never loads or
  connects anything.
* `RuntimeEvidence.issues` (`RobotIssue`: `code`, `severity`, `message`, `subsystem`,
  `retryable`, `timestamp`) and `extensions` carry robot detail; Booster maps its alerts and
  keeps `derive_health` subsystems under `extensions.subsystems`.
* `telemetry` is the existing `Freshness` (`_ms` conventions, configured thresholds; no second
  stale calculation).
* `owner_robot_id` and the registry's active robot give the shell rule its inputs.

## Tests and results

`tests/test_runtime_manager.py` (23):
* connection precedence;
* initial state;
* Booster `LOADED → RUNNING → LOADED`, with the exact transition log;
* failed start reported, not fatal, no exception text;
* failed load frees the slot;
* Unitree metadata state with zero factory calls;
* missing interface → `UNAVAILABLE`;
* one-runtime refusal;
* one construction under 8 concurrent loads;
* the state reader needs DDS ownership, starts once, and only at the boundary;
* the lifecycle code never calls `R1Robot.start()` (AST plus a failing stand-in);
* no-shutdown represented;
* release before DDS;
* switching moves selection, not runtime, and sends nothing;
* switching failure keeps the previous robot;
* all commands refused while switching (held switch, real threads);
* commands refused before `RUNNING`;
* only STOP while connecting;
* Booster commands unchanged when connected;
* Unitree reads never call the Booster snapshot;
* Booster requests never build an R1 runtime;
* no environment variable enables physical commands.

Also updated:
* the adapter contract test (15 members);
* two Stage 07/08 assertions that read `Services.runtime`, which is replaced by
  `Services.runtime_manager` as the one lifecycle owner.

Break checks:
* removing the lifecycle gate from the guard fails 4 tests;
* making `select()` attempt to load the target fails the switching test.

Results are in [stage11_global_health_status.md](stage11_global_health_status.md) (§ Tests),
run once for both stages.
