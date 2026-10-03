# Shared dashboard — Stage 18: Booster software motion execution

| | |
|---|---|
| Built on | Stage 17 (`4ff5f76`), [stage16](stage16_motion_execution_backend.md), [stage17](stage17_booster_action_interface.md) |
| Scope | the common motions API reaches the Booster action port; explicit `simulate` mode; full lifecycle; one motion at a time; request identity; Motions page Simulate |
| Result | **PASS** (software). G13 closed for the software architecture; physical acceptance `[IMPLEMENTED — TEST LATER]` |

## 1. Path

```
POST /api/robots/booster_t2/motions/{action_id}/request  {mode, request_id?, closure?}
  └─ MotionRequests (Stage 16)      explicit robot, request id, identity (same id → same request)
       └─ RobotScope → BoosterT2Adapter.paths.motions = Booster MotionService
            ├─ command guard (Stage 05 target, Stage 10 lifecycle)
            ├─ catalog lookup (404) · physical → 409 COMMAND_DISABLED
            ├─ Booster validation (unchanged Stage 15 checks) → REJECTED record, nothing dispatched
            ├─ dry_run → VALIDATED record, nothing dispatched
            └─ simulate → BoosterActionPort (Stage 17) → simulation backend
```

One request framework (Stage 16 `MotionRequests`), one Booster action authority (the port).

## 2. Modes

| Mode | Meaning | Result |
|---|---|---|
| `dry_run` | validate only | `VALIDATED` / `REJECTED`, backend `validation` |
| `simulate` | run through the Booster action authority in simulation; nothing reaches the robot | the port's lifecycle, backend `simulation` |
| `physical` | real robot motion | 409 `COMMAND_DISABLED` (`reason: physical_execution_disabled`) |

`execute` (Stage 16) is replaced by the explicit `physical` (no ambiguous term remains; an
`execute` body is now a 422 validation error). Per action the catalog reports `modes`
(`["dry_run"]` or `["dry_run", "simulate"]`) and `mode_detail` (protected, not approved, no
action interface). Execution facts: `dry_run`, `software_execution` (action interface present),
`simulation`, `real_adapter`, `physical_execution` (false), `cancel` (false).

## 3. Lifecycle

States: `VALIDATED`, `REJECTED`, `ACCEPTED`, `RUNNING`, `COMPLETED`, `ACKNOWLEDGED`, `FAILED`,
`TIMED_OUT`, `UNCONFIRMED` (active: `ACCEPTED`, `RUNNING`). Transitions as in the port
(Stage 17 §3). No `VALIDATING` (synchronous), no `CANCELLING` / `CANCELLED` (no cancel). Each
record carries `requested_at`, `started_at`, `updated_at`, `finished_at` (one clock per record:
the port's for dispatched requests), `events`, `backend`, `physical: false`.

## 4. Active motion, concurrency, robot switch

`GET …/motions/status` `active` is the request in `ACCEPTED` / `RUNNING`. One motion at a time per
robot: a second `simulate` while one is active is 409 `MOTION_CONFLICT`
(`details.active_request_id`); dry runs are not blocked; no queue. A robot switch transfers
nothing and sends nothing: the action stays with its robot and finishes there; requests for the
previous robot are refused (409 mismatch); the new robot never shows it.

## 5. Request identity (G30)

Same robot + client `request_id` + same action / mode / parameters → the existing request
(current state), nothing dispatched again; different request → 409 `REQUEST_ID_CONFLICT`. The
check and the dispatch are one step under a per-robot lock. Ids without a client value are
generated robot-scoped. In-memory and bounded; not kept across a restart (Stage 20).

## 6. Cancel

Not supported (the Booster SDK has no action cancel): `execution.cancel` false, no route, Stop
Action disabled ("Not supported"). Teleop STOP is not reused.

## 7. Frontend

Cards: "Dry run" always; "Simulate" only where the catalog offers it, disabled with a visible
reason while the backend refuses commands or another motion runs; protected actions show why;
no physical button. Execution Control: mode cards Dry Run / Simulate / Physical (disabled with
reasons), facts (dry run, action interface, simulation, hardware adapter, physical execution,
cancel), the active motion (label, state, request id, Simulation, elapsed) and the last request.
The status is read every second while a motion is active (same requests; 5 s otherwise).

## 8. Tests

Backend `test_booster_motion_simulation.py` (16, fake clock and scripted backend through HTTP):
dry run never dispatches, lifecycle RUNNING → COMPLETED, physical refused, catalog modes,
validation / policy refusals never reach the backend, failure / timeout / reject / no response /
contact lost end truthfully, unavailable simulation 503, one motion at a time, repeated id,
id conflict, Stage 10 guard, robot switch, Unitree unaffected. Updated Stage 15–16 tests to the
explicit modes and facts. Frontend +10: Simulate offering, protected explanation, busy, command
block, active / completed panels, log, routing (`simulate` body), stale simulation result
dropped, conflict message.

Results: backend 373, package 112, frontend 253 passed; `tsc -b`, build, pyflakes clean.
Break checks (restored, all caught): physical enabled in facts, duplicate id executes twice, dry
run dispatches, failed shown as completed, cancel shown as available, id collision accepted,
robot without a path falls through to Booster, frontend Dry run sends simulate, stale robot A
result reaches robot B.

Visual validation: **NOT PERFORMED** (no browser).

## 9. Gaps

G13 **closed (software)**: Booster has one common execution path through its own action
authority, exercised end to end in simulation. Physical execution remains disabled; the
hardware backend is unconfigured (G47). G30 reduced further (identity by robot + client id); its
final state is Stage 20's.
