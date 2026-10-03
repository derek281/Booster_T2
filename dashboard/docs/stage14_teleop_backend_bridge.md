# Shared dashboard — Stage 14: Teleop backend bridge

| | |
|---|---|
| Built on | Stage 13 (`b55ef52`, on `655a9ac`), [stage06](stage06_common_backend_api.md), [stage07](stage07_robot_adapter_framework.md), [stage08](stage08_booster_t2_adapter_integration.md), [stage10](stage10_runtime_connection_manager.md), [stage13](stage13_teleop_page.md) |
| Scope | teleop command routing: frontend client, canonical robot-scoped routes, legacy aliases |
| Out of scope | STOP policy and a pointer STOP (Stage 43), Unitree command path (G2 / G37), motions routing (G45), physical execution |
| Behaviour changes | none for Booster commands; the frontend names its robot in every teleop request |

Code: backend `app/api/teleop.py` (legacy aliases now delegate), `app/api/robot_scoped.py`
(docstring); frontend `services/apiClient.ts` (`api.teleop(robotId)`, `teleopCommandUrl`),
`hooks/useKeyboardTeleop.ts`, `utils/keyboardTeleop.ts` (`retarget`, `commandTarget`),
`components/navigation/NavPanels.tsx` (Navigation STOP).
Tests: `backend/tests/test_teleop_bridge.py`; `frontend/src/services/teleopRouting.test.ts`,
`utils/keyboardTeleop.test.ts`, `architecture.test.ts`, `services/apiClient.test.ts`.

## 1. Stage goal

Close G43: the Teleop UI sends its commands to the common robot-scoped backend path for an
explicitly named robot, not to the legacy aliases that serve an implicit robot. Routing only:
guards, deadman, lease, watchdog, STOP, limits and execution mode are unchanged.

## 2. Previous teleop command flow (at `b55ef52`)

```
keyboard (useKeyboardTeleop)        Navigation STOP (NavControlsPanel)
  └─ api.teleop.{cmdVel,deadman,executeRequest,stop}()        (no robot id)
       └─ POST /api/teleop/{cmd-vel,deadman,execute-request,stop}   app/api/teleop.py
            └─ services.robots.teleop(services.feed_robot_id)        RobotScope (the runtime owner, Booster)
                 ├─ RobotRegistry.adapter(id)                         404 ROBOT_NOT_FOUND
                 ├─ adapter.availability("teleop")                    501 / 409 / 503
                 └─ adapter.paths.teleop                              Booster TeleopService
                      ├─ _guard → ensure_command_target               409 TARGET_MISMATCH (not active)
                      │           └─ RobotRuntimeManager.command_block 503 RUNTIME_UNAVAILABLE
                      ├─ limit check (cmd_vel)                        422 COMMAND_REJECTED
                      └─ feed.publish_* → RosManager → /booster_t2/teleop/{cmd_vel,deadman,execute_enable}
                                                          → ROS teleop core (dry run), or MockTeleopCore
```

The canonical routes `/api/robots/{robot_id}/teleop/*` already existed (Stage 06) and called the
same `services.robots.teleop(robot_id)`; the legacy handlers repeated that call with the feed
robot. Unitree: its `teleop` capability is `integration_pending`, so `availability()` refuses with
409 before any path or runtime is touched; the legacy aliases never reached Unitree (they serve
the feed robot) and, with Unitree active, were refused by the target guard (409 mismatch).

Every `/api/teleop/*` use found:

| Where | Kind | Stage 14 |
|---|---|---|
| `frontend/src/services/apiClient.ts` (`api.teleop.*`, used by `useKeyboardTeleop`, `NavPanels`) | frontend use | migrated to robot-scoped routes |
| `backend/app/api/teleop.py` (5 routes, `deprecated=True`) | legacy compatibility route | kept, now delegating (§13) |
| `test_api.py`, `test_command_target_guard.py`, `test_robot_identity.py`, `test_local_only.py`, `test_identity_contract.py`, `test_adapter_framework.py`, `test_common_api.py` | test-only (alias behaviour) | kept: they prove the aliases still behave |
| backend internal | none | `/booster_t2/teleop/*` in settings and the translator are ROS topic names, not routes |

## 3. Canonical robot-scoped routes

Existing Stage 06 routes and vocabulary; nothing new was invented.

| Route | Body | Implementation |
|---|---|---|
| `POST /api/robots/{robot_id}/teleop/cmd-vel` | `{vx, vy, vyaw, request_id?}` | `robot_cmd_vel` |
| `POST /api/robots/{robot_id}/teleop/deadman` | `{held, request_id?}` | `robot_deadman` |
| `POST /api/robots/{robot_id}/teleop/execute-request` | `{requested, request_id?}` | `robot_execute_request` |
| `POST /api/robots/{robot_id}/teleop/stop` | optional `{request_id?}` | `robot_stop` |
| `GET /api/robots/{robot_id}/teleop/status` | — | `robot_teleop_status` (reads accept `active`) |

The Teleop page reads its teleop status from the identity-gated WebSocket snapshot, as before; it
issues no status request.

## 4. Explicit robot-id rule

* Backend (unchanged, Stage 06): `RobotScope.resolve(robot_id, allow_active=False)` refuses
  `active` for commands with 400 `EXPLICIT_ROBOT_REQUIRED` before any lookup or side effect.
  Reads pass `allow_active=True`.
* Frontend (new): `api.teleop(robotId)` refuses `active` (and an empty id) itself with an
  `ApiError` `EXPLICIT_ROBOT_REQUIRED` and sends nothing, so no request depends on the server's
  notion of the active robot. `teleopCommandUrl` encodes the id as one path segment.

## 5. Frontend client changes

* `api.teleop` is now a factory: `api.teleop(robotId)` returns a `TeleopClient` whose four
  methods post to `/api/robots/{robotId}/teleop/...`. The id is fixed when the client is made.
* `useKeyboardTeleop` takes the robot id from the one shared robot store
  (`useRobotStore(s => s.active?.id)`); the page does not resolve a robot of its own.
* `NavControlsPanel` STOP posts to the active robot's robot-scoped STOP; it is disabled while no
  robot is loaded. For a robot without a teleop path the backend refuses it with its reason
  (shown under the button, as before).
* No component, style or text of the Teleop page changed (Stage 13 presentation kept).
* `request_id`: the frontend sent none before and sends none now; the backend still echoes it
  when given (G30, no idempotency added).

## 6. Adapter routing

`robot_id → RobotScope.teleop(id) → RobotRegistry.adapter(id) → adapter.availability("teleop") →
adapter.paths.teleop`. The route modules import nothing from `app.robots` and name no robot
implementation (`test_teleop_routes_know_no_robot_implementation`, plus the Stage 06 rule over all
route modules). There is one implementation per teleop command: the canonical handler.

## 7. Booster execution path

Unchanged. The canonical route reaches the same `TeleopService` instance the adapter exposes
(`adapter.paths.teleop`), which runs the target guard, the Stage 10 block, the limit check and
publishes to the existing ROS teleop topics (or the mock core). Tests check the instance, the
method calls and the published messages (`test_explicit_booster_commands_reach_the_existing_booster_teleop_service`).

## 8. Unitree unavailable behaviour

`teleop` support is `integration_pending`: every Unitree teleop command and the teleop status read
return 409 `ROBOT_INTEGRATION_PENDING` (`details: {capability: "teleop", integration_state}`).
The capability check runs on the descriptor; `R1Robot` is not loaded or built (the test uses a
loader that fails on any load), no SDK module is imported, and the Booster path is never used.
The UI shows integration pending and the keyboard sends nothing (`enabled` false →
`commandTarget` null). The Stage 01 R1 STOP note (R1 `stop_motion` passes the armed-session gate)
stays relevant for the later Unitree command stage: today the dashboard has no R1 teleop path, so
no R1 STOP is offered.

## 9. Runtime / connection guard

Not changed and not duplicated: `ensure_command_target` → `RobotRuntimeManager.command_block`.
Through the canonical routes, non-STOP commands are refused with 503 `RUNTIME_UNAVAILABLE` while
switching (`reason: switching`, STOP too), while the runtime is not RUNNING
(`reason: runtime_state`, e.g. FAILED, STOP too), and while CONNECTING / RECONNECTING
(`reason: connection`, STOP passes).

## 10. STOP behaviour

Unchanged: the same high-level STOP (zero `cmd_vel`, deadman released, execute request released)
through the robot's teleop path; never called E-STOP. The keyboard sends it on Space / Esc while
the robot has a teleop path, also when motion is blocked; it goes to the robot the keyboard state
belongs to. No pointer STOP was added to Teleop (G44, Stage 43).

## 11. Deadman behaviour

Unchanged semantics: hold Z, refreshed every 300 ms while held; the backend lease
(`deadman_lease_ms` = 1000) releases a deadman that stops being refreshed, and the teleop core's
watchdog (`teleop_watchdog_ms` = 500) stops motion. No automatic activation.

Robot switch (UI state cleanup only): keyboard state belongs to the robot it was built for
(`owner`). When the active robot changes the hook dispatches `retarget`, which clears held keys,
deadman, execute request, modifiers and the STOP latch locally and sends nothing to either robot.
Until then `commandTarget(owner, active, enabled)` is null, so no timer tick, key effect or unmount
STOP goes out. The previous robot's commands are refused by the backend anyway once it is not
active (409), and its lease releases its deadman; Stage 10's switch also sends nothing. Backend
lease semantics are unchanged.

## 12. Speed-limit preservation

No values changed. The keyboard still clamps to the robot's limits (snapshot or config);
`TeleopService.cmd_vel` still rejects any axis above `limits` with 422 `COMMAND_REJECTED`, through
the canonical routes and the aliases alike.

## 13. Legacy compatibility routes

`/api/teleop/{status,deadman,execute-request,cmd-vel,stop}` stay (deprecated in OpenAPI) for
external callers. Each handler is one line: it names `services.feed_robot_id` and calls the
canonical handler (`robot_scoped.robot_*`), so lookup, capability, guards and path are shared.
`test_legacy_aliases_delegate_to_the_canonical_handlers` patches the canonical handlers and sees
every alias call them; `test_legacy_alias_module_has_no_command_logic_of_its_own` checks that the
module only delegates. The frontend may not use them (architecture guard).

## 14. Error / status-code behaviour

Common Stage 06 body `{detail: {code, message, robot_id, retryable, details}}`; no raw exceptions.

| Situation | Code | HTTP |
|---|---|---|
| `active` as command target | `EXPLICIT_ROBOT_REQUIRED` | 400 |
| unknown robot | `ROBOT_NOT_FOUND` | 404 |
| integration pending (Unitree) | `ROBOT_INTEGRATION_PENDING` | 409 |
| robot is not the active robot (incl. a request built before a switch) | `ROBOT_COMMAND_TARGET_MISMATCH` | 409 |
| capability unsupported | `CAPABILITY_UNSUPPORTED` | 501 |
| no teleop path in this backend | `CAPABILITY_UNAVAILABLE` | 503 |
| switching / runtime not running / connecting | `RUNTIME_UNAVAILABLE` (retryable) | 503 |
| robot unavailable | `ROBOT_UNAVAILABLE` (retryable) | 503 |
| axis over limit | `COMMAND_REJECTED` | 422 |
| malformed body / non-finite value | `INVALID_REQUEST` | 422 |

"Deadman required" and "command not accepted" are teleop-core decisions reported in the teleop
status, not backend refusals (unchanged). The frontend keeps `code`, `robot_id`, `retryable` and
the message on `ApiError`; the hook shows the message as before.

## 15. Cross-robot isolation

* A request is built with its robot id and keeps it: switching selection never rewrites it.
* A request for robot A that arrives after B became active is refused (409 mismatch); it is
  never redirected to B, and B's path never serves A's request.
* Requests for B never reach A's path (Unitree commands never touch the Booster feed).
* The keyboard drops A's held state on a switch and sends nothing until its state belongs to B;
  a late response to A's request does not update B's view.

## 16. Tests

Backend `test_teleop_bridge.py` (21): explicit Booster commands reach the existing
`TeleopService` (instance, calls, published messages, `request_id` echo); `active` refused for each
command; unknown robot 404; Unitree integration pending with no runtime built; unsupported 501;
connecting refuses motion and passes STOP; FAILED refuses everything; switching refuses
everything; no cross-robot execution; legacy aliases delegate; alias module has no logic; route
modules know no robot implementation.

Frontend: `teleopRouting.test.ts` (7): robot-scoped URLs and bodies for all four commands, `active`
refused without a request, a request built for one robot stays on it after a switch and later
requests follow the selection, path-segment encoding, and the connecting / integration pending /
target mismatch refusals keep the common error fields. `keyboardTeleop.test.ts` (+3): `retarget`
clears held state and sends nothing, `commandTarget` rules, unchanged key transitions.
`architecture.test.ts` (+1): no `/api/teleop` and no hand-built teleop command path in frontend
source; `api.teleop` only in the keyboard hook and Navigation STOP, both bound to the shared active
robot id, never a literal id.

Results: backend 316 passed; frontend 214 passed (29 files); `tsc -b` clean; build OK; pyflakes
clean.

Break checks (each restored afterwards):

| Mutation | Caught by |
|---|---|
| frontend URL back to `/api/teleop/*` | 5 frontend tests (routing, architecture) |
| backend accepts `active` for commands | 10 backend tests |
| frontend client lets `active` through | 1 frontend test |
| Booster command routed around `RobotScope` (adapter path taken directly) | 5 backend tests |
| route module imports the Booster `TeleopService` | 2 backend tests |
| a Unitree teleop request builds the runtime | 1 backend test |
| legacy alias re-implements a command | 2 backend tests |
| keyboard sends to a newly selected robot before re-owning its state | 1 frontend test |

Visual validation: **NOT PERFORMED** (no browser). No component or style changed.

## 17. Gaps resolved

* **G43** fixed: the frontend sends every teleop command to `/api/robots/{robot_id}/teleop/*` for
  the explicitly named active robot; the legacy aliases delegate to the same handlers.

## 18. Remaining gaps

| Id | Gap |
|---|---|
| G44 | No pointer STOP on Teleop (Space / Esc only); Stage 43 |
| G45 (new) | The Motions page still calls the legacy `/api/motions/*` aliases (robot implicit); the robot-scoped motion routes exist |
| G2 / G37 | Unitree has no dashboard teleop path; `initialize` / `arm` not reachable; Unitree teleop stays integration pending |
| G13 | Booster physical execution not bound; teleop core forces `execute = false` |
| G30 | `request_id` is echo-only; the frontend sends none |
| G14 | Navigation STOP is not capability-aware (a robot without a teleop path refuses it with its reason) |
| G42 | Visual validation not performed (no browser) |

## 19. Stage 15 entry criteria

* Stage 14 committed; backend pytest, frontend vitest, `tsc -b`, build and pyflakes green.
* No frontend source uses `/api/teleop/*`; teleop commands name their robot.
* Booster command semantics, guards, deadman, lease, watchdog and STOP unchanged; physical
  execution disabled; Unitree teleop integration pending with no runtime built by a request.
* `~/robot_project/unitree_r1` unchanged.
