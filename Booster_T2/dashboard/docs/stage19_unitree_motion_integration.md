# Shared dashboard — Stage 19: Unitree R1 high-level motion integration

| | |
|---|---|
| Built on | Stage 18 (`7da6833`), [stage09](stage09_unitree_r1_adapter_integration.md), [stage10](stage10_runtime_connection_manager.md), [stage18](stage18_booster_motion_execution.md) |
| Scope | the Unitree R1 motions path through `R1CommandManager`: catalog, validation, simulated commands, session prerequisites, Motions page |
| Result | **PASS** (software); physical R1 commands disabled, hardware `[IMPLEMENTED — TEST LATER]` |
| Rule change | Unitree R1 becomes selectable (`available`); see §10 (Stage 01 amendment) |

## 1. Real command catalog (audit of `~/robot_project/unitree_r1`, unchanged)

`R1CommandManager.execute(name, **kwargs)` dispatches: `damp`, `stance`, `start`, `lie_to_stand`,
`stand_to_lie`, `zero_torque` (posture FSM ids 1, 4, 811, 701, 702, 0), `move`, `set_velocity`,
`stop_motion` (locomotion), `wave_hand(continuous)` (task 1 / task 0 "WaveHandStop"),
`shake_hand(stage)` (tasks 2, 3). Gate in `R1LocoClient`: enable_commands ∧ armed ∧ initialized
(`RuntimeError "Robot command blocked: …"`); posture transitions and task ids validated by the
project's policies (`ValueError`); non-zero RPC → `RuntimeError "… Unitree RPC code N"` (3104 =
timeout). Calls are synchronous acknowledgements; no completion, no cancel. `R1Robot.start()` is
the `start` posture command. Not in the brief's list because they do not exist in the code:
SpeedMode, StandUp (`lie_to_stand` is the stand-up command).

| Command | Dashboard class |
|---|---|
| stance, start, lie_to_stand | ordinary motion (posture) |
| wave_hand (continuous / stop), shake_hand stage 2 / 3 | ordinary motion (gesture) |
| zero_torque, damp, stand_to_lie | hazardous: protected, dry run only until Stage 43 |
| move, set_velocity, stop_motion | teleop-related: not on the Motions page |
| initialize, arm, disarm (not `execute()` names) | session: not exposed (G2) |

## 2. Path

```
MotionRequests → RobotScope → UnitreeR1Adapter.paths.motions = UnitreeMotionPath
  ├─ command guard (Stage 05 target, Stage 10 lifecycle)
  ├─ catalog (404) · physical → 409 · protected (simulate) → 409
  ├─ dry_run → VALIDATED (command, arguments, session prerequisites as information)
  └─ simulate → R1CommandManager.execute (REAL) → R1LocoClient (REAL: gate, posture, task policies)
                  → SimulatedR1Rpc (the only simulated part: SetFsmId / SetTaskId / SetVelocity)
```

`bind()` (new optional adapter hook, called once by the runtime manager) gives the path its command
guard without a runtime. The simulated chain is built on the first simulated request from the
Unitree workspace: `R1LocoClient(network_interface="simulation", initialize_dds=False)` — no DDS,
no SDK `LocoClient`, no audit file (not the audited client), no `R1Robot`. Physical commands would
go through `R1Robot.command` (`execute_command`); they are refused by policy.

## 3. Lifecycle and outcomes

ACKNOWLEDGED (accepted by the R1 controller; completion is not reported), REJECTED (gate, posture
or task policy), FAILED (RPC error code), UNCONFIRMED (RPC timeout 3104 or a transport exception:
outcome unknown). No running state, no cancel, no concurrency conflict (synchronous; calls are
serialized).

## 4. Session prerequisites

`GET …/motions/status` `prerequisites`: Commands enabled, Initialized, Armed (from the real
`R1CommandManager.get_status()` once built, otherwise the configured simulated session) and
Accepted posture (information). The simulated session starts `disabled` (as the dashboard's
policy) unless `DASHBOARD_UNITREE_R1_SIM_SESSION` sets `enabled` / `initialized` / `armed` (and
`DASHBOARD_UNITREE_R1_SIM_POSTURE` the starting posture); it affects the simulation only and is
never shown as a real robot's state. Nothing can enable physical commands.

## 5. Laziness

Catalog, status, prerequisites and dry runs import nothing from the Unitree project (fresh
interpreter test). Building the simulation imports `unitree_r1` (and with it its SDK modules) but
starts no DDS: DDS initialization and `R1Robot` construction are patched to fail in the
simulation tests. `R1Robot.start()` is never used as a lifecycle call (AST guard).

## 6. Runtime guard in this process

Booster owns this backend's runtime (one per process, Stage 10). A selected Unitree has no
running runtime here, so every Unitree request is refused with 503 `RUNTIME_UNAVAILABLE`
(`reason: runtime_state`): the catalog, prerequisites and refusal reason are shown, nothing runs.
Running Unitree commands from the UI needs a Unitree-owned backend process (G48). The full
command path is tested with a Unitree-active guard.

## 7. Frontend

The Motions page renders the R1 catalog (Posture, Gestures), protected commands with their
reason and no Simulate, the session prerequisites (never shown as met when they are not), TEST
LATER and PHYSICAL DISABLED badges, no Booster renders. A `test_later` capability with a path is
usable (shared availability mapping). Overview shows Unitree as Offline with pending
capabilities and Motions TEST LATER.

## 8. Tests

Backend `test_unitree_motion_path.py` (19): real-source contracts (dispatch names and keyword
arguments, FSM / task ids, gate and RPC messages, `R1Robot.start` body, no SDK import, no audited
client), protected / ordinary classification, laziness in a fresh interpreter, the real chain in
fresh interpreters (acknowledged path and RPC calls, three gate states, posture policy, RPC
failure / timeout / exception, protected and physical never reach the chain), common-service dry
run and identity, the default process refusing Unitree by the Stage 10 guard, catalogs disjoint
from Booster's. Updated tests for the selectable Unitree. Frontend +5 Unitree tests; updated
selector, shell, health, Overview and teleop-availability tests.

Results: backend 392, package 112, frontend 258 passed; build, `tsc -b`, pyflakes clean. Break
checks (restored): common backend importing the Unitree SDK, `R1Robot.start()` as lifecycle, the
catalog building the chain, binding building the runtime, hazardous command not protected,
simulated session armed by default, RPC failure shown as acknowledged, physical request
dispatched — all caught (the first session check mutated an unused default; repeated on
`from_env`, caught).

Visual validation: **NOT PERFORMED** (no browser).

## 9. Hardware `[IMPLEMENTED — TEST LATER]`

Real `R1Robot` construction with an interface and DDS ownership; initialize / arm (not reachable
from the dashboard, G2); each command's RPC on a real R1; posture policy against real postures;
wave / shake behaviour; RPC timing.

## 10. Stage 01 amendment and gaps

Rule change (Stage 01 rule 7): Unitree R1 `integration_state` becomes `available` (selectable) so
its motions can be shown and validated; its other capabilities stay integration pending, and a
selected Unitree in a Booster-owned process has no running runtime, so commands are refused by the
existing guard. G37 reduced (Unitree has its motions path); G17 reduced (hazardous commands
protected, never executable); G2 open; **G48 (new)**: Unitree commands from the UI need a
Unitree-owned backend process (runtime-owner setting and a Unitree telemetry path; related G38).
