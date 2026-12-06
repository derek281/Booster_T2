# Shared dashboard — Stage 24: Safety page and safety-state normalization

| | |
|---|---|
| Built on | Stage 23 (`1615bc7`), [stage21](stage21_runtime_command_guard.md), [stage22](stage22_physical_execution_policy.md), [stage19](stage19_unitree_motion_integration.md) |
| Scope | one read-only, robot-neutral safety status; Safety page (was a placeholder) |
| Result | **PASS** (software). No new safety authority; nothing enabled |

## 1. Audit of safety sources

| Source | Where | Kind |
|---|---|---|
| Command permissions (movement / stop / software) | `RobotRuntimeManager.snapshot().command_permissions` (Stage 21 policy) | dashboard policy |
| STOP semantics | Stage 21: teleop STOP, every link state while running; not an emergency stop | dashboard policy |
| Physical execution and its 12 prerequisites | `PhysicalExecutionService.evaluate` (Stage 22) | policy + runtime facts |
| Hardware acceptance | `PRODUCTION_ACCEPTANCE` (code only) | dashboard policy |
| Runtime, connection, telemetry freshness | runtime snapshot (Stages 10–11) | backend / runtime |
| Health issues | `HealthService.robot().issues` (Stage 11) | runtime / robot |
| Booster | `/fall_down`, `/robot_states`, teleop core status (stop required, watchdog, limits, deadman, dry-run only), bridge status (application state, execution enabled) | robot-reported |
| Unitree | physical facts: commands enabled (adapter), runtime loaded, initialized / armed (loaded runtime only), DDS owned; R1 command session (requested posture, last error) | policy / runtime / unknown |
| Hazardous actions | motion catalogs: `hazard` text, protection only implied by `mode_detail` text | dashboard policy |
| Safety page | placeholder ("planned") | — |

Not present in this project, so not invented: emergency-stop state, joint-limit authority, a
robot-reported R1 safety state (the R1 runtime exposes none).

## 2. Common safety snapshot (`app/models/safety.py`)

`GET /api/robots/{robot_id}/safety` (`active` accepted for reads). `observation_only: true`.
Sections: `summary`, `command_permissions`, `stop`, `connection`, `physical_execution`,
`physical_prerequisites`, `hardware_acceptance`, `robot_prerequisites`, `robot_reported`,
`hazardous_actions`, `issues`.

`SafetyFact{key, label, source, status, value, detail, freshness, simulated}`.

## 3. Policy vs robot fact

| `source` | Meaning |
|---|---|
| `POLICY` | decided by the dashboard's own policy (guard, physical policy, protection, acceptance, adapter command switch) |
| `RUNTIME` | observed by this backend (lifecycle, connection, configuration, session state) |
| `ROBOT` | reported by the robot or its own application |
| `UNAVAILABLE` | nobody reports it here |

`status`: `ALLOWED` / `DENIED` (permissions), `MET` / `NOT_MET` (prerequisites), `OK` / `WARNING` /
`FAULT` (reported conditions), `INFO`, `UNKNOWN`. A validator ties `UNAVAILABLE` ⇔ `UNKNOWN` and
forbids a value on an unknown fact. The summary lists movement, STOP, physical execution, hardware
acceptance and the unknown / warning / fault counts side by side: **there is no combined "safe"
value** (tested: no such key). Policy permissions use a neutral information tone on the page;
`UNKNOWN` is never in a healthy colour.

Guard prerequisites the Stage 21 guard did not evaluate (it stops at its first refusal) are now
shown `UNKNOWN` ("not evaluated: an earlier check refused") instead of met, in the Stage 22 status
as well. The physical decision and its `missing` reasons are unchanged.

## 4. Booster

`booster_safety_facts`: fall state (IS_READY normal, IS_FALLING / HAS_FALLEN fault), recovery
available, robot mode, teleop stop required / watchdog / limits, deadman, teleop dry-run only,
application state (ERROR fault, SHUTDOWN warning), bridge execution enabled (reported, not decided).
Missing or stale reports are `UNKNOWN`. Mock-feed facts carry `simulated: true` and "Simulated (mock
feed):". Robot prerequisites: action interface loaded (runtime), the port's physical switch (policy).

## 5. Unitree

Robot prerequisites from the adapter's physical facts: commands enabled (policy, off in the
registry), runtime loaded, initialized and armed (`UNKNOWN` without a loaded runtime; from
`get_command_status()` of an already loaded one), DDS owned. `unitree_safety_facts`: robot-reported
safety state `UNKNOWN` (the runtime exposes none); with a loaded runtime, the requested posture
("requested, not physically confirmed") and the last command error (warning). Nothing builds,
starts, initializes or arms anything (AST-tested).

## 6. STOP

Unchanged (Stage 21). Presented as "STOP semantics" / "Teleop STOP": stops teleop motion; "not an
emergency stop: the robot's own safety systems remain the authority". No "E-STOP" wording anywhere
(tested, API and page). G44 stays for Stage 43.

## 7. Hazardous actions

`MotionActionModel.protected` (new, additive): the robot's own Stage 19 classification as a field
(Booster: action-port hazard `protected`; Unitree: catalog `protected`), equal to the old
"Protected…" `mode_detail` (tested). The safety snapshot lists every action with a hazard or
protection: Booster `mode_damping`, `lie_down` (protected), the dances (hazard noted); Unitree
`zero_torque`, `damp`, `stand_to_lie` (protected), `stance`, `start`, `lie_to_stand`. Protected
actions offer `dry_run` only and simulate / physical requests are refused (tested). Nothing enables
them.

## 8. Frontend

`useRobotSafety` (1 s, shared `useRobotScopedSnapshot`: robot-scoped read, store reset on switch,
late reply dropped, identity gate). Page: PageHeader → Policy & Status Summary (OBSERVATION ONLY,
statement, four tiles, counts) → Command Permission (incl. STOP semantics) → Connection & Runtime →
Physical Execution (+ prerequisites) → Hardware Acceptance → Robot-Specific Prerequisites →
Robot-Reported State → Active Warnings & Faults → Hazardous Actions. Each row: status, value,
source ("Dashboard policy", "Backend / runtime", "Robot-reported", "Not reported"), detail. **No
control on the page** (no button, input, select, switch or handler; architecture-tested).

Refactor shared with Stages 25–26: `stores/robotScopedStore`, `services/robotScopedRead`,
`hooks/useRobotScopedSnapshot` (the Sensors page now uses them; behaviour unchanged).

## 9. Tests

Backend `tests/test_safety.py` (29, A = software, B = contract): unknown cannot be shown known (A);
no combined safe value (A); connected / offline / stale / error (A, fake ROS feed); fallen robot
fault (A); Booster facts only existing ones, mock marked simulated (A); Booster without reports
unknown (A); physical denied and acceptance NOT_ACCEPTED for both (A); Unitree without runtime keeps
unknowns, not-evaluated link checks (A); Unitree uninitialized / unarmed never ready, session error
(B, R1 contract stand-in); hazardous actions protected and refused (A); catalog flag equals the
classification (A); read-only API, no write route about safety / acceptance / arming / physical /
policy / bypass (A, OpenAPI scan); STOP wording (A); isolation (A); architecture (A). Frontend:
Safety page (10), architecture (3). Backend 970, package 114, frontend 318 passed; `tsc -b`,
build, pyflakes clean.

**C — `[IMPLEMENTED — TEST LATER]`**: Booster robot-reported facts from a real T2 (fall detector,
teleop core, bridge); R1 initialized / armed / posture from a real R1 session in a Unitree-owned
backend (G2, G48).

## 10. Break checks (restored after each)

All caught: unknown shown as normal (page tone / label; backend unknown prerequisite shown met),
physical enable button on the page, hardware acceptance editable through a POST route (first
missed: the route scan read `app.routes`, which does not list included routers in this FastAPI
version; fixed to scan the OpenAPI operations, then caught), Unitree unarmed shown met, STOP
relabelled E-STOP (API; page), physical shown allowed regardless of policy, hazardous action shown
unprotected (safety service; catalog flag), Booster facts on Unitree.

Visual validation: **NOT PERFORMED** (no browser). G42 open.

## 11. Gaps

G44 unchanged (read-only STOP labelling only). G17: protection now visible on the Safety page;
still Stage 43. G14: Safety is capability-aware. G2 / G48 / G50 unchanged.

Stage 25 may start when this stage is committed and green.
