# Shared dashboard — Stage 07: robot adapter framework normalization

| | |
|---|---|
| Built on | Stages 01–06 ([architecture](stage01_dashboard_architecture.md), [common API](stage06_common_backend_api.md)) |
| Baseline | `49b4ef6` (Stage 06): backend 198 passed, frontend 153 passed (26 files) |
| Goal | `RobotAdapter` is the authority for its robot's capabilities, paths, metadata and status (gap G28) |
| Out of scope | moving Booster code into a Booster package (08), Unitree runtime / G1 (09), connection manager (10), health (11), pages, physical execution |

Code: `app/robots/base.py`, `app/robots/paths.py`, `app/robots/capabilities.py`,
`app/robots/booster_t2.py`, `app/robots/unitree_r1.py`, `app/robots/registry.py`,
`app/services/robot_scope.py`, `app/services/container.py`. Tests: `tests/test_adapter_framework.py`.

## 1. Audit of the adapter boundary (at `49b4ef6`)

| Piece | Found | Robot-specific decision made outside the adapter? |
|---|---|---|
| `RobotAdapter` | `descriptor` (abstract), `selectable` | – (nothing to decide with) |
| `BoosterT2Adapter` | descriptor only | yes: all Booster behaviour lived in `services/` |
| `UnitreeR1Adapter` | descriptor; lazy `get_runtime()` (G1); dict `get_runtime_status()`; untyped `execute_command()` gated off | runtime construction is inside the adapter (good), but never reached |
| `RobotRegistry` | module-level singleton `registry` | used directly by tests; Booster runtime not bound to it (G3) |
| Capability truth | `robots/capabilities.capability_support(descriptor)` derived from descriptor bools | yes: no adapter owned it |
| Path ownership | `RobotScope` held `StatusService`, `TeleopService`, `MotionService` and compared their `robot_id` with the request | **yes (G28)**: the common lookup knew which services serve which robot |
| Runtime construction | `container.create_feed()` built `MockFeed` / `RosManager` (Booster) in common code | yes |
| Legacy routes | called `services.status/teleop/motions` directly | yes: bypassed every capability and path check |
| Command guard | `ensure_command_target(registry, …)` inside the services | no (common rule, unchanged) |

Placeholders: `UnitreeR1Adapter.get_runtime()` cannot construct the real `R1Robot` (G1);
`execute_command()` is reachable from nowhere in the dashboard.

## 2. Normalized `RobotAdapter` contract

Twelve members; only `descriptor` is abstract. Everything else has a safe default computed from
the adapter's own declarations.

| Group | Member | Meaning |
|---|---|---|
| Identity | `descriptor` | `RobotDescriptor` (id, name, manufacturer, model, integration state, capability bools) |
| | `robot_id`, `selectable` | from the descriptor |
| Capabilities | `capability_map` | the adapter's declared support per area (`supported \| unsupported \| integration_pending \| test_later`); `None` = derive from the descriptor |
| | `capability_support(key)`, `capabilities()` | the source of every capability answer |
| Paths | `attach(context)` | bind this robot's runtime and paths in this process; default refuses (`AdapterAttachError`) |
| | `paths` | `RobotPaths(telemetry, teleop, motions, feed)`, all `None` until attached |
| | `availability(key)` | `RobotPathStatus`: available, or the error code and reason |
| Status | `runtime_status()` | typed `RobotRuntimeStatus`; never creates a runtime |
| | `data_source`, `execution_mode` | from the attached paths, `None` without them |

`availability(key)` is the one rule, in this order:

```
capability_support(key) == unsupported      → CAPABILITY_UNSUPPORTED      (501)
integration_state pending / unavailable     → ROBOT_INTEGRATION_PENDING (409) / ROBOT_UNAVAILABLE (503)
capability_support(key) == integration_pending → ROBOT_INTEGRATION_PENDING
no path of this robot for key               → CAPABILITY_UNAVAILABLE      (503)
path.robot_id != adapter.robot_id           → CAPABILITY_UNAVAILABLE      (never serve another robot's path)
otherwise                                   → available
```

A test pins the member list (`test_adapter_contract_is_small_and_only_descriptor_is_abstract`),
so the contract grows only on purpose.

## 3. Deliberately not added

* No generic `execute(command, **kwargs)` dispatcher, no per-command proxy methods: commands go
  through the typed paths into the robot's existing authority (§9).
* No methods for sensors, perception, navigation, manipulation, audio or AI: they have no backend
  path today. Sensors are part of the telemetry snapshot. Their capability state is still answered.
* No connection or health state (Stages 10–11) and no lifecycle (load/unload, Stage 10/48).

## 4. Path ownership (G28: resolved)

```
request ─▶ RobotScope.resolve(robot_id) ─▶ adapter.availability(key) ─▶ adapter.paths.<key>
```

* **Paths** (`app/robots/paths.py`): `TelemetryPath` (`robot_id`, `source`, `snapshot()`),
  `TeleopPath` (`cmd_vel`, `deadman`, `execute_request`, `stop`, `enforce_deadman_lease`),
  `MotionPath` (`catalog`, `log`, `request`). Typed protocols; the common backend sees nothing
  else.
* **`RobotScope`** now holds only the registry (test: its constructor takes `registry` alone and
  its state is `{_registry}`). It imports no robot service and no concrete adapter, and contains
  no robot id. It turns an unavailable `RobotPathStatus` into the Stage 06 `ApiProblem` (same
  codes, messages and `details`).
* **Legacy routes** (`/api/status`, `/api/capabilities`, `/api/teleop/*`, `/api/motions/*`) go
  through the same lookup with `services.feed_robot_id`. Test: detaching Booster's paths makes
  every legacy route answer `503 CAPABILITY_UNAVAILABLE` with nothing published.
* A Booster path can never serve Unitree: Unitree's adapter has no paths, and an adapter never
  reports another robot's path as available (identity check in `availability()`).
* A Unitree request can never fall into Booster logic: the lookup goes to Unitree's adapter, which
  answers `ROBOT_INTEGRATION_PENDING`; and a backend given a Unitree feed fails at startup
  (Unitree `attach()` refuses) instead of wiring it to Booster services.

## 5. Capability ownership

* Each registered adapter declares `capability_map` (all nine areas; `summary_from_support()`
  rejects a missing or extra area).
* The descriptor's `capabilities` bools are **derived** from that map (`true` unless
  `unsupported`), so the two cannot contradict. The bools stay for compatibility (Stage 04
  frontend type, `/api/robots`); they cannot express `test_later`, which reads as `true`.
* `GET /api/robots/{id}/capabilities` and every availability check read `adapter.capability_support()`.
  Test: an adapter declaring `motions: test_later` shows `test_later` in the API and still serves
  its catalog.
* `robots/capabilities.capability_support(descriptor)` remains as the fallback for adapters
  without a map (test variants) and as the consistency check: for Booster and Unitree, the derived
  state equals the declared state (`test_later` ↔ `supported`).
* The frontend makes no capability assumptions (it has no capability logic yet; G14).

| Area | Booster T2 | Unitree R1 |
|---|---|---|
| telemetry, teleop, motions, sensors | supported | integration_pending |
| manipulation | supported | unsupported |
| perception, navigation, audio, ai | unsupported | unsupported |

Unchanged from Stage 06 values.

## 6. Typed adapter results

| Result | Model | Notes |
|---|---|---|
| availability | `RobotPathStatus` (Stage 06) | reused, not duplicated |
| capability | `RobotCapabilityEntry` (Stage 06) | reused |
| runtime status | `RobotRuntimeStatus` (new): `loaded`, `attached`, `physical_commands_enabled`, `detail` | added to `RobotStatusResponse.runtime` (additive; frontend type mirrored) |
| telemetry | `DashboardSnapshot` | unchanged; Booster/ROS fields stay where they are until Stage 40 / §15 |
| commands | `CommandResult`, `MotionRequestRecord` (`CommandOutcome`, Stage 06) | unchanged |
| attach | `RobotPaths` | dataclass of the typed paths |

`UnitreeR1Adapter.get_runtime_status()` (dict) is kept for its existing tests; the common backend
uses only the typed `runtime_status()`.

## 7. Booster T2 adapter

* Declares `BOOSTER_T2_SUPPORT` and derives its descriptor from it.
* `attach(context)` creates the Booster feed (`create_booster_feed`: `MockFeed`, or `RosManager`
  imported lazily so rclpy loads only in ROS mode) unless one is injected, checks the feed's
  declared `robot_id`, and binds the **existing** `StatusService`, `TeleopService` and
  `MotionService`. Attaching twice or attaching a foreign feed raises.
* No Booster code was rewritten: same services, same feed, same teleop topics, same dry run, same
  Stage 05 guard. The services still live in `app/services` and `app/ros`; moving them into a
  Booster package is Stage 08.
* `runtime_status()`: loaded and attached when the feed is bound; `physical_commands_enabled`
  false (teleop ends in the dry-run teleop core; motions are validated only).
* Test (AST): `StatusService`, `TeleopService`, `MotionService`, `MockFeed`, `RosManager` are
  constructed only in `robots/booster_t2.py`.

## 8. Unitree R1 adapter

* Declares `UNITREE_R1_SUPPORT` (four areas `integration_pending`, rest `unsupported`); descriptor
  derived from it (same bools as before).
* `attach()` refuses with the G1 reason; it never guesses a `network_interface` and never
  constructs `R1Robot`.
* Every data and command path answers `ROBOT_INTEGRATION_PENDING`.
* `runtime_status()` reads adapter state only: `loaded = runtime_loaded` (false), `attached`
  false, `physical_commands_enabled = command_execution_enabled` (false).
* Test with a spy runtime factory: descriptor, capabilities, availability, status and the refused
  attach make **zero** factory calls; `unitree_r1.robot` and `unitree_sdk2py` are not imported.
* `get_runtime()`, `execute_command()` and `R1CommandManager` are unchanged and unreachable from
  the dashboard. `~/robot_project/unitree_r1` is untouched.

## 9. Runtime laziness and command authority

* Identity, capability, availability and status queries never connect, open DDS or ROS
  transport, or create clients, for either robot. Only `attach()` may, and the backend calls it
  once at startup for one robot: the Booster feed is created there, exactly as the container did
  before (`MockFeed` in mock mode; `RosManager` starts in the app lifespan as before).
* No new command authority. Booster: `TeleopService` → ROS teleop topics → `RosTeleopCore` →
  `BoosterT2Wrapper` (dry run). Motions: `MotionService` dry-run validation. Unitree:
  `UnitreeR1Adapter` → `R1Robot` → `R1CommandManager` → `R1AuditedLocoClient` → `R1LocoClient` →
  `unitree_sdk2py`, still unreachable (Stage 09/14).
* The Stage 05 command target guard is unchanged and reads the app's registry
  (`AdapterContext.active`).

## 10. Registry and wiring (G3: resolved)

* The module-level `registry` singleton is gone. `build_services()` builds one `RobotRegistry`
  per app (`Services.registry`); tests inject `FixedActiveRegistry`, a real registry subclass.
* `RobotRegistry.default_robot_id` (Booster T2) names the robot attached when no feed is injected;
  with an injected feed, its declared robot is attached.
* The container is the composition root: it builds the registry, calls `attach()` on one adapter,
  and wires the hub, logs and `RobotScope` to the returned paths. It imports no concrete adapter
  and contains no robot id (test).
* Production behaviour is unchanged: one process, one app, one registry, active robot in memory
  (G21 unchanged).

## 11. Compatibility

* Every route, request and response is unchanged except the additive
  `RobotStatusResponse.runtime`.
* All 198 Stage 06 tests pass. Changes to existing tests: three files read the app's registry
  (`services.registry`) instead of the removed singleton; one Stage 05 test was renamed
  (`test_rejection_does_not_change_the_active_robot`) and now checks the app's registry plus a
  fresh real registry for the Stage 04 rule.
* Frontend: one type added (`RobotRuntimeStatus`); no page or service change; 153 tests pass.
* `Services.status/teleop/motions/feed` still exist for the global endpoints and the hub. They are
  the same objects as the Booster adapter's paths (test).

## 12. Tests

`tests/test_adapter_framework.py` (20):

* contract is exactly the twelve members; only `descriptor` abstract; both adapters implement it;
* descriptor bools derived from the adapter map; map must name all nine areas; API capability
  answers come from the adapter (`test_later` case);
* unattached Booster has no paths; attached Booster owns exactly the paths the backend serves;
  `RobotScope` holds no service; attach once, own feed only; a Unitree feed fails at startup
  instead of falling into Booster; another robot's path is never available; legacy routes ask
  the adapter;
* Unitree answers everything with zero runtime-factory calls; `/status` reports adapter runtime;
* one registry and one Booster adapter per app, no module singleton; command guard reads the app's
  registry;
* AST: `RobotScope` / container know no concrete robot; only the Booster adapter constructs
  Booster paths and feeds.

Break checks run during the stage: disabling the path identity check fails
`test_a_path_of_another_robot_is_never_available`; pointing `/api/status` back at
`services.status` fails `test_legacy_routes_ask_the_adapter`.

## 13. Results

| Command | Result |
|---|---|
| backend `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest` (full) | **218 passed** (198 + 20) |
| frontend `vitest run` | 153 passed, 26 files |
| `tsc -b` | clean |
| `npm run build` | success |
| `pyflakes app tests` | clean |

## 14. Gap status

| Id | Status |
|---|---|
| G28 | **RESOLVED**: adapters own path ownership and availability; `RobotScope` and legacy routes ask the adapter |
| G3 | **RESOLVED**: registry per app inside `Services`; no module singleton |
| G5 | **RESOLVED** for the current API: adapter contract covers identity, capabilities, paths, status |
| G7 | **REDUCED**: adapter declares support per area (incl. `test_later`); descriptor bools derived; frontend type still bool |
| G4 | **REDUCED**: Booster paths are owned and attached by `BoosterT2Adapter`; the code still lives in `services/` and `ros/` (Stage 08). Resolved in Stage 08 |
| G34 (new; reduced in Stage 08) | `Services.status` is the attached robot's `StatusService` and also carries backend uptime used by `/api/health`; `/api/health`, `/api/config`, `/api/ai/state` and the WebSocket still read the attached robot's feed directly (global/legacy endpoints). Split in Stage 08 (Booster package) / 10 (connection manager) / 40 (WebSocket) |
| G35 (new) | One attached robot per process; a second attached runtime needs the Stage 10 load/unload policy (G18) |
| G1, G2, G21, G14, G25, G27, G29–G33 | unchanged |

## 15. Stage 08 entry criteria

* Green baseline above; `test_adapter_framework.py` and the Stage 05/06 contract tests pass.
* Stage 08 moves `StatusService` / `TeleopService` / `MotionService`, `MockFeed`, `ros/` and the
  T2 motion catalog behind `BoosterT2Adapter` (a Booster package) **without behaviour change**;
  `attach()` keeps returning the same typed paths, so `RobotScope`, routes and the frontend do not
  change.
* Keep the rules: only `descriptor` abstract; capability truth in `capability_map`; every path
  declares `robot_id`; no generic dispatcher; route modules and `RobotScope` import no concrete
  adapter.
* Stage 09 implements `UnitreeR1Adapter.attach()` (configured `network_interface`, explicit DDS
  ownership, fakes with the real `R1Robot` signature) and its paths; until then it refuses.
