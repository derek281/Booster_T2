# Shared dashboard — Stage 16: common motion backend and execution boundary

| | |
|---|---|
| Built on | Stage 15 (`a493f46`), [stage06](stage06_common_backend_api.md), [stage07](stage07_robot_adapter_framework.md), [stage08](stage08_booster_t2_adapter_integration.md), [stage09](stage09_unitree_r1_adapter_integration.md), [stage10](stage10_runtime_connection_manager.md), [stage15](stage15_motions_page.md) |
| Scope | robot-neutral motion model, common motion service, execution facts, lifecycle state, motion status, request ids, Motions page on the new model |
| Out of scope | a Booster action authority (does not exist, see §2), Unitree motions, hardware acceptance, idempotency, cancel |
| Result | **PARTIAL**: G46 closed, G30 reduced, **G13 open** (no Booster action authority to connect to) |

Code: backend `app/models/motions.py` (rewritten), new `app/services/motion_requests.py`,
`app/robots/paths.py` (`MotionPath` contract), `app/robots/booster_t2/motion_service.py`,
`app/robots/booster_t2/motion_catalog.py` (`T2Support` moved here), `app/api/robot_scoped.py`,
`app/api/config.py`, `app/services/container.py`; frontend `types/motions.ts`, new
`utils/motionView.ts`, `services/apiClient.ts`, `services/robotMotions.ts`, `hooks/useMotions.ts`,
`components/motions/{ExecutionControlPanel,ActionCard,ActionLogPanel}.tsx`,
`components/manipulation/ManipPanels.tsx`, `pages/MotionsPage.tsx`, `styles/motions.css`, fixtures
regenerated from the backend. Tests: `backend/tests/test_motion_execution.py`; updated motion,
bridge, integration and common API tests; frontend `MotionsPage.test.tsx`,
`motionsRouting.test.ts`, `architecture.test.ts`.

## 1. Stage goal

A robot-neutral motion contract with truthful lifecycle and execution facts, and Booster
execution connected through its existing authority **if one exists**. Physical execution stays
disabled by policy.

## 2. Existing Booster motion authority (audit)

| Question | Finding (repository `booster_t2`) |
|---|---|
| High-level action API | `BoosterT2Wrapper::Request(WrapperOperationRequest)` (generic router; `include/booster_t2/booster_t2_wrapper.hpp`) — **no production backend bound** (`SetBackend` only in a unit test); `BuiltinActionService` / `PostureService` / `ActionSequenceExecutor` — **mock controllers / backends only** |
| Real SDK action calls | only in standalone CLI probes (`tools/booster_real_builtin_action_probe.cpp`, `booster_real_posture_probe.cpp`, …), each with its own `B1LocoClient` and `--execute` flag. No `LieDown` call anywhere |
| ROS surface | `/booster_t2/bridge/{status,capabilities,get_status}`, `/booster_t2/teleop/{cmd_vel,deadman,execute_enable,status}`. **No action request topic/service, no action status, no action server**; the bridge reports every command capability false |
| Validation | `ActionValidator` (Section 25, pure; caller-supplied booleans; mode acceptability not computed anywhere) and the Section 24 catalog (`executable_in_section24` false for all). **Not reachable** from ROS or the dashboard |
| Identifiers | C++ `UPPER_SNAKE` keys differ from dashboard ids; mapping only via the dashboard catalog's `catalog_key` (partial) |
| Sync / status / cancel | synchronous calls only; no accepted / running / completed reporting; **no cancel**. Read-only signal: `/robot_states.current_actions` (what the robot reports running) |
| Mock / dry run | mock = synthetic `Mock*` classes; dry run = wrapper `execute=false` / teleop `dry_run_only=true` |
| Physical gates | wrapper `execution_enabled_` forced false, teleop `request.execute=false`, bridge `SetExecutionEnabled(false)`, `BoosterSdkRobot` hardware path `HARDWARE_PENDING`, dashboard `COMMAND_DISABLED` |

Conclusion: there is no Booster action execution authority the dashboard can reach. Building one
(binding wrapper backends, an action ROS service, SDK calls) would be a second Booster execution
system or a new ROS command interface, both outside this stage's rules. **G13 stays open.**

## 3. Unitree motion authority findings

Authority: `R1Robot.command` → `R1CommandManager.execute(name, **kwargs)` → `R1AuditedLocoClient` →
`R1LocoClient.check_execution_gate` (enable_commands ∧ initialized ∧ armed) → SDK `LocoClient`
(Stage 09). The adapter has `execute_command()` (refuses unless built with
`command_execution_enabled=True`, which nothing does), `initialize` / `arm` are not reachable (G2),
and the command set includes `zero_torque` / `damp` / `stand_to_lie` that need protection first
(G17). The adapter exposes **no motions path**; `motions` is `integration_pending`. Unitree stays
integration pending; nothing was added.

## 4. Old Booster-shaped schema

`MotionActionModel` required `support: T2Support`, `sdk_call`, `section`;
`MotionCatalogResponse` had one `execution_path` flag; records had `result: DRY_RUN_OK | REJECTED`
and `timestamp`; no status read; `request_id` only echoed when sent.

## 5. New common motion descriptor

`MotionActionModel`: `id`, `label`, `category`, `group`, `description`, `availability`
(`CapabilityState`), `availability_detail` (required); `requirement`, `hazard`, `param`
(optional); `extensions: dict` (robot-specific, optional). No confirmation field: no existing
policy defines one. `T2Support` now lives in the Booster package.

## 6. Robot-specific extensions

Booster actions carry `extensions = {t2_support, sdk_call, section}` (unchanged values). The UI
shows any extensions generically ("Sdk call: …" in card notes) and never reads one by name
(architecture guard).

## 7. Execution request model

Unchanged route, explicit mode: `POST /api/robots/{robot_id}/motions/{action_id}/request` with
`{mode: "dry_run" | "execute", closure?, request_id?}`. The frontend names action ids only, never a
vendor call. `active` is refused (400). The page only ever sends `dry_run`.

## 8. Motion lifecycle model

`MotionState` contains only what a path can report: `VALIDATED` (dry run passed, nothing executed)
and `REJECTED` (failed validation), both terminal; `requested_at` and `finished_at` (equal:
validation is synchronous). No `accepted` / `running` / `completed` / `cancelled`: no authority can
report them. A future path with an action authority adds the states that authority reports.

## 9. Active-motion model

`GET /api/robots/{robot_id}/motions/status` → `MotionStatusResponse`:
`execution` facts, `active` (latest dashboard request not in a terminal state; today always
null), `last` (latest request), `robot_reported` (the robot's own `/robot_states` actions with
received / stale; read-only, not a dashboard request). The page says "No active motion" from this
read, "Motion status not read yet" before it, and shows the robot's report separately.

## 10. Common execution service

`MotionRequests` (`app/services/motion_requests.py`): catalog / log / status (reads, `active`
allowed) and request (explicit id) through `RobotScope.motions()` → the robot's `MotionPath`. It
adds a request id to every request and builds the status; it implements no motion, validation or
guard and imports nothing robot-specific (tested).

## 11. Adapter contract changes

`MotionPath` gains `reported_actions()` and a documented contract: `catalog()` reports
`execution` facts; `request()` runs the command guard first, handles only the modes its facts
allow and refuses the rest with a common error. `RobotAdapter` is unchanged.

## 12. Booster dispatch path

`POST …/request` → `MotionRequests.request` → `RobotScope.motions("booster_t2")` → Booster
`MotionService.request`: command guard → unknown id 404 → `execute` refused (409
`COMMAND_DISABLED`, `details: {reason: "no_execution_path", software_execution: false,
physical_execution: false}`) → dry-run checks (unchanged) → record. Nothing is published.

## 13. Unitree behaviour

catalog / log / status / request (both modes): 409 `ROBOT_INTEGRATION_PENDING` from the
descriptor; `R1Robot` never built (tested with a failing loader). The page shows integration
pending and makes no request.

## 14. Dry run vs execute

Dry run: unchanged validation, now state `VALIDATED` / `REJECTED`, always sent by the page.
Execute: the API mode exists and is dispatched to the robot path, which refuses it. The page shows
"Execute Request — Not available: no software execution path, physical execution disabled" and
has no Execute button.

## 15. Physical execution boundary

`execution` facts are separate: `dry_run` true, `software_execution` false, `physical_execution`
false, `cancel` false. Health keeps `physical_commands_enabled` false, `/api/config` keeps
`physical_execution_enabled` false. Even with a software path, Execute stays unavailable while
physical execution is disabled (`executeBlockReason`, tested). No switch enables it.

## 16. Runtime / command guards

Unchanged and not duplicated: `ensure_command_target` → `RobotRuntimeManager.command_block` inside
the robot path, before the execute refusal (an execute while connecting is 503
`RUNTIME_UNAVAILABLE`, FAILED likewise; switching and mismatch as in Stage 15).

## 17. Request-id behaviour

Client ids are kept; a request without one gets `"{robot_id}-{12 hex}"` from the common service
(legacy aliases too). The record, log and status `last` carry the same id. **No idempotency**: a
repeated id is a new request. G30 reduced, not closed.

## 18. Status / log normalization

Records: `robot_id`, `request_id`, `action_id`, `label`, `category`, `mode`, `state`,
`requested_at`, `finished_at`, `execution_mode`, `accepted`, `message`, `checks`, `source`,
`closure`. Robot-specific validation detail stays in check text. The Action Log shows state and
request id.

## 19. Cancellation / stop

Booster has no action cancel (§2) and nothing can be running: `execution.cancel` is false, no
cancel route exists (tested), Stop Action stays disabled ("Not supported"). Teleop STOP is not
reused (different semantics); nothing is called E-STOP.

## 20. Cross-robot isolation

Requests keep their robot; a request for a robot that is no longer active is refused (409); a
robot without a motions path never gets another robot's status or records; request ids name
their robot. Robot switch policy: selection may change; a robot's requests and status stay with
it; nothing is cancelled, stopped or transferred; the page drops late status / log / results of
the previous robot (`services/robotMotions`, tested) and shows the new robot's own status.

## 21. Tests

Backend `test_motion_execution.py` (18) covers the 20 listed items (neutral descriptor,
extensions, explicit id, `active` refused, dry run unchanged, execute dispatched to the Booster
path and refused there, physical disabled everywhere, guards before the refusal, unknown action,
rejected record, status and request-id linkage, robot-scoped ids, no cancel, Unitree pending
without runtime, no cross-robot state, common code naming no robot / SDK). Existing motion,
bridge, integration and common API tests updated to `state` / `execution`.

Frontend: `MotionsPage.test.tsx` (+5 net: execution facts, Execute unavailable with a software
path, no active motion vs not read, rejected reason, request id, extensions optional),
`motionsRouting.test.ts` (status route, dry-run body, stale status dropped), `architecture.test.ts`
(+1: no `sdk_call` / `t2_support` / `T2Support` / `DRY_RUN_OK` / `execution_path` in source; the
only motion request is a dry run).

Results: backend 350 passed; frontend 243 passed; `tsc -b` clean; build OK; pyflakes clean.

Break checks (each restored):

| Mutation | Caught by |
|---|---|
| required `support` field back in the common descriptor | 24 backend tests |
| common service imports the Booster `MotionService` | 1 backend test |
| Unitree request falls through to the active (Booster) path | 7 backend tests |
| Booster `physical_execution` true | 3 backend tests |
| Booster path accepts execute | 3 backend tests |
| `active` accepted for requests | 2 backend tests |
| page Dry run sends `execute` | 2 frontend tests |
| stale robot A status updates robot B | 1 frontend test |
| Unitree status read builds the runtime | 1 backend test |
| frontend reads a vendor field by name | 1 frontend test |

Visual validation: **NOT PERFORMED** (no browser).

## 22. Gaps closed / reduced

* **G46 closed**: no Booster field is required; lifecycle state and motion status exist.
* **G30 reduced**: every motion request has a (robot-scoped) id linking record, log and status;
  no idempotency.

## 23. Remaining gaps

| Id | Gap |
|---|---|
| G13 | No Booster action authority the dashboard can reach; execute refused |
| G2 / G17 / G37 | No Unitree motion path; session commands unreachable; unprotected commands |
| G30 | No duplicate suppression / idempotency |
| G6 / G41 | Booster-shaped telemetry snapshot (robot model joint summary) |
| G42 | Visual validation not performed |
| G44 | Teleop pointer STOP |

Physical acceptance: Booster software motion execution — **not available** (dry-run validation
only; execute refused, no authority); Booster physical execution — **disabled**; Unitree software
motion execution — **integration pending**; Unitree physical execution — **unavailable**. Nothing
is hardware validated.

## 24. Stage 17 entry criteria

* Stage 16 committed; backend pytest, frontend vitest, `tsc -b`, build and pyflakes green.
* Motion model robot-neutral; execute refused; physical execution disabled; Unitree integration
  pending without runtime construction.
* For G13 (any later stage, a decision for the project owner): a Booster-side action interface
  owned by the Booster application (e.g. a bridge-node action service binding a
  `BoosterT2Wrapper` backend, gated by the existing wrapper / validator), reporting
  acceptance and completion; the dashboard's `MotionPath` then sets `software_execution` and adds
  the states that interface reports. Physical execution remains a separate, explicit policy step.
* `~/robot_project/unitree_r1` unchanged.
