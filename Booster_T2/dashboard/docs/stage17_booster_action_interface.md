# Shared dashboard — Stage 17: Booster high-level action interface

| | |
|---|---|
| Built on | Stage 16 (`002942e`), [stage16](stage16_motion_execution_backend.md) audit |
| Scope | the Booster application-level action authority (`BoosterActionPort`), its backends, allowlist, contracts and tests; the dashboard loader |
| Out of scope | wiring into the motions API (Stage 18), Unitree (Stage 19), hardware acceptance |
| Result | **PASS** (software); hardware activation `[IMPLEMENTED — TEST LATER]` |

Code: `python/booster_t2_actions/` (new, Booster application side: `catalog.py`, `lifecycle.py`,
`backends.py`, `rpc_backend.py`, `port.py`, `__init__.py`), `python/tests/` (112 tests);
dashboard `app/robots/booster_t2/actions.py` (loader), `tests/test_booster_action_interface.py`.
Run the package tests: `cd python && PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q -p no:cacheprovider tests`.

## 1. Existing Booster action sources (inventory)

| Source | What it is | Class |
|---|---|---|
| `B1LocoClient` (SDK, C++ only, `sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp`) | built-in action methods (ChangeMode, GetUp, GetUpWithMode, LieDown, WaveHand, Handshake, HandOnChestGreeting, WholeBodyDance, RotateHead, …); each returns an RPC status (0 = accepted, not finished) | SDK built-in high-level action |
| `booster_interface/srv/RpcService` (vendored official ROS 2 interface) | `{api_id, body}` → `{status, body}`: the same `LocoApiId` + JSON request `B1LocoClient` sends | robot's own high-level RPC service |
| Python SDK binding (`booster_robotics_sdk_python`) | not in the repository, not installed | unavailable |
| `BoosterT2Wrapper` (C++ core) | request router; no production backend bound | validation-only / unbound |
| `ActionValidator`, Section 24 catalog (C++) | pure validation, caller-supplied booleans; not reachable from Python or ROS | validation-only |
| `tools/booster_real_*_probe.cpp` | standalone CLIs with their own client and `--execute` flag | probe-only (read for signatures only; never launched) |
| `Mock*Controller` / `Mock*Backend` (C++) | synthetic results | mock |
| Stop / cancel | none generic; per-action toggles only; `ChangeMode(kDamping)` can drop the robot | unsafe as cancel / not exposed |

Per dashboard catalog action: 16 approved (below); gripper, dexterous hand, trained trajectories,
configuration-dependent and non-T2 actions stay validation-only; locomotion velocity belongs to
teleop. Everything physical requires real hardware confirmation.

## 2. Authority boundary

```
dashboard (later: MotionRequests → Booster MotionService)
  └─ app/robots/booster_t2/actions.py      lazy loader (no ROS / SDK import)
       └─ <booster_t2>/python/booster_t2_actions.BoosterActionPort   ← the Booster action authority
            ├─ allowlist (catalog.APPROVED): action id → LocoApiId + ToJson body
            ├─ policy: protected hazards, physical gate, one action at a time, request identity
            ├─ MockActionBackend      simulation (deterministic, clock-driven)
            └─ RosRpcActionBackend    robot RPC service via booster_interface/RpcService (hardware)
```

The port lives in the Booster workspace, outside the dashboard, like `R1Robot` for Unitree. The
dashboard's architecture rule (no vendor SDK under `dashboard/backend/app`) is unchanged and still
enforced; the dashboard names no API id or SDK method (tested).

## 3. Interface contract

`submit(request_id, action_id, mode)` with `mode ∈ {simulate, physical}` → `ActionRecord`
(request id, action, label, mode, backend, state, reason, code, requested / started / updated /
finished times, events). Refusals before any backend: `ActionNotApproved`, `ActionProtected`,
`PhysicalExecutionDisabled`, `RequestIdConflict`, `ActionBusy`, `ActionInterfaceUnavailable`.
`get`, `active`, `records`, `poll`, `facts()` (action interface, simulation, real adapter,
hardware reason, physical enabled, cancel). `cancel()` raises `CancelNotSupported` (the SDK has no
cancel).

Lifecycle (`lifecycle.py`): `ACCEPTED`, `RUNNING` (non-terminal); `COMPLETED`, `ACKNOWLEDGED`,
`FAILED`, `REJECTED`, `TIMED_OUT`, `UNCONFIRMED` (terminal). Transitions: ACCEPTED → RUNNING /
COMPLETED / FAILED / TIMED_OUT / UNCONFIRMED; RUNNING → COMPLETED / FAILED / TIMED_OUT /
UNCONFIRMED; nothing leaves a terminal state. An impossible backend report becomes UNCONFIRMED;
late, duplicate and foreign reports are ignored and counted.

## 4. Mock backend

Scenarios: success (RUNNING → COMPLETED after the action's simulated duration), immediate,
reject (502), fail, hang (→ TIMED_OUT by the port), no response (UNCONFIRMED), contact lost,
unavailable (nothing sent), error (UNCONFIRMED), malformed, duplicate result, late result. Reports
are scheduled on the injected clock and released by `drain(now)`; nothing sleeps. `starts` records
every request that reached the backend.

## 5. Real adapter boundary

`RosRpcActionBackend(call)`: sends the approved `api_id` and body; status 0 → ACKNOWLEDGED
(accepted, completion not reported), 100 → UNCONFIRMED, 400/409/429/501/502 → REJECTED,
others → FAILED; service down → nothing sent; no response → UNCONFIRMED. `rclpy_rpc_call(node,
service_name)` builds the transport on a host-owned rclpy node and imports `booster_interface`
only when called; the service name has no default. Contract tests check every API id, body key,
enum value, RPC status code and the `RpcService` / message fields against the vendored headers.

## 6. Validator integration

The C++ `ActionValidator` is not reachable from Python (no binding, no ROS interface). The port
receives only requests that passed the dashboard's existing Booster validation (Stage 15
`MotionService` checks: catalog support from Section 24, parameters, robot link, mode) — wired in
Stage 18 — and adds policy only (allowlist, protection, physical gate, concurrency, identity).
No rule is duplicated.

## 7. Physical policy

`physical_enabled` is a constructor argument; `create_port()` and the dashboard loader pass
`False` and no environment variable or setting changes it (tested). Even then the hardware
backend needs a configured RPC service. Facts keep `action interface`, `simulation`, `real
adapter`, `physical enabled` separate.

## 8. Hardware-test requirements `[IMPLEMENTED — TEST LATER]`

The Booster RPC service name and an rclpy host node; each approved action's RPC status on a real
T2; acknowledgement timing; refusal codes (501 / 502) from real states; WaveHand stop refused on
T2; GetUp / mode changes from real postures; no completion signal (polling `GetStatus` would be
a later addition).

## 9. Tests

Package: allowlist (forbidden SDK names, low-level and parameterised actions refused), mapping,
protected actions, physical refused even with a configured RPC, every scenario, timeouts, late /
duplicate / foreign reports, unavailable backend, duplicate request id (no second start), id
conflict, one action at a time, no cancel, metadata reads never reach a backend, 81 transition
cases, RPC status mapping and transport contract with fakes, SDK header / interface contracts,
fresh-interpreter import (no ROS / SDK), AST guard (no LowCmd / MotorCmd, no process launch, ROS
imports only lazily in the RPC backend). Dashboard: port outside the dashboard, allowlist ⊆
supported catalog entries (labels and SDK names agree), physical off, fresh-interpreter load,
dashboard names no API id or SDK method.

Results: package 112 passed; dashboard backend 356 passed; frontend 243 passed; pyflakes clean;
build OK. Break checks (restored): dashboard SDK import (architecture rule), arbitrary SDK name
accepted, LowCmd in the package, physical enabled by default, duplicate id starts twice,
metadata read performs a hardware start — all caught.

## 10. Stage 18 entry criteria

Port and loader committed; the Booster `MotionService` may dispatch validated `simulate` requests
to the port; physical stays refused. Gaps: G13 reduced (authority exists, not yet wired);
G47 (new): the robot's RPC service name / host node are not configured, so the hardware backend
is unconfigured; the C++ `ActionValidator` remains unreachable from Python.
