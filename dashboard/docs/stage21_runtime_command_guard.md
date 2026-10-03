# Shared dashboard — Stage 21: runtime command guard hardening

| | |
|---|---|
| Built on | Stage 20 (`7af5691`), [stage10](stage10_runtime_connection_manager.md), [stage11](stage11_global_health_status.md), [stage20](stage20_motion_lifecycle_recovery.md) |
| Scope | one command-permission policy for every command path; G49 |
| Result | **PASS** — G49 closed |

## 1. Previous bug (G49)

`RobotRuntimeManager._lifecycle_block` refused a command while switching, when the runtime was not
RUNNING, and — for anything but STOP — only while the robot-level connection was CONNECTING or
RECONNECTING. With a RUNNING runtime, OFFLINE, STALE, DEGRADED and ERROR links passed: e.g. the
Booster robot hop OFFLINE (the robot sends nothing) still accepted teleop velocity. It also judged
dry runs and simulations by the robot link, although neither reaches the robot.

Audit of the old guard: `ensure_command_target` checked the active robot = target (selection is
not command authority), then `command_block`: switching, runtime state, transitional link. It did
not look at capability (RobotScope does that before), execution mode, or command kind beyond the
`"stop"` name.

## 2. Final permission matrix (`app/services/command_policy.py`)

First refusal wins; `details.reason` in the common error (503 `RUNTIME_UNAVAILABLE`).

| Condition | movement | stop | software |
|---|---|---|---|
| switching | `switching` | `switching` | `switching` |
| runtime FAILED | `runtime_failed` | `runtime_failed` | allowed |
| runtime UNLOADED / LOADING / LOADED / STARTING / STOPPING / UNAVAILABLE | `runtime_unavailable` | `runtime_unavailable` | allowed |
| command path CONNECTED | allowed | allowed | allowed |
| DEGRADED | `command_path_degraded` | allowed | allowed |
| CONNECTING | `connecting` | allowed | allowed |
| RECONNECTING | `reconnecting` | allowed | allowed |
| STALE | `telemetry_stale` | allowed | allowed |
| OFFLINE | `robot_offline` | allowed | allowed |
| ERROR | `connection_error` | allowed | allowed |

Kinds: **movement** = teleop `cmd_vel`, `deadman`, `execute_request` and motion `physical`;
**stop** = teleop STOP; **software** = motion `dry_run` and `simulate`. Runtime state and
connection state are separate inputs. All 420 cells are tested; the same matrix is tested through
HTTP for teleop movement, teleop STOP, dry run, simulate and physical for every runtime × connection
state.

## 3. Degraded semantics

The link is the worst state of the hops **on the command path** (`ConnectionHop.command_path`,
default true). A degraded hop off the command path (e.g. a future optional stream) does not refuse
movement; a degraded command-path hop does (`command_path_degraded`). Today every Booster hop (ROS 2,
robot; mock feed) and Unitree hop (R1 runtime, DDS) is on the command path. Booster's robot hop is
DEGRADED when `low_state` is stale but `/robot_states` is not, STALE when all robot data stopped
(Stage 11 thresholds: 1000 ms / 3000 ms; boundaries tested with a fake cache clock).

## 4. Teleop policy

CONNECTED → movement allowed (then deadman, lease, limits, watchdog as before); CONNECTING,
RECONNECTING, STALE, OFFLINE, ERROR, DEGRADED → movement refused; STOP allowed in every link state
while the runtime runs (existing Stage 10 policy: it only restricts motion; a ROS publish failure is
reported by the path), refused while switching or with no running runtime. Not an E-STOP.

## 5. Motion mode policy

`dry_run` and `simulate`: software kind — need the target robot (active), its capability / path and
no switch; no runtime, no link. `physical`: movement kind (RUNNING + CONNECTED), then refused by the
physical execution policy in every state (Stage 22 makes that policy explicit). A future physical
backend must pass both.

Consequence: a selected Unitree R1 in a Booster-owned process can now be validated and simulated
(its runtime is not needed); its physical requests stay refused (`runtime_unavailable`). The R1
simulation (real `R1CommandManager` chain, simulated RPC) coexists with a live rclpy node in one
process (tested); its first use imports the Unitree SDK modules, no DDS.

## 6. Prerequisites kept

Unitree: commands enabled, initialized, armed (its own gate in `R1LocoClient`, tested through
HTTP in a Booster-owned process: disabled session → REJECTED, armed → ACKNOWLEDGED), runtime and
capability. Booster: validation, deadman lease, watchdog, limits, runtime ownership, adapter
authority — unchanged and still tested.

## 7. One guard API

`ensure_command_target(source, robot_id, command, kind)` → target check → `command_block(robot_id,
command, kind)` → `command_policy.command_refusal` with **that robot's** record and evidence only.
Teleop passes `stop` / `movement`, motions pass `command_kind(mode)`. The runtime snapshot reports
`command_permissions` (movement, stop, software) with `allowed`, `code`, `reason`, `message`;
`commands_enabled` = movement. Architecture tests: every command method calls the guard with an
explicit kind; no command path compares connection states itself; the manager delegates to the
policy.

## 8. Recovery and cross-robot

OFFLINE → CONNECTING → CONNECTED and CONNECTED → STALE → RECONNECTING → CONNECTED: permission
recomputed at every read (no cached permission). RECONNECTING is not produced by any adapter today
(tested by forcing the hops). A Booster command never reads Unitree's evidence (spy) and vice versa.

## 9. Frontend

Availability follows `command_permissions` for the page's kind (Teleop: movement + stop; Motions:
software); "(robot … : software only)" when software is accepted without a connected robot;
fallback to `commands_enabled` for older health data. Backend stays authoritative.

## 10. Tests and results

`tests/test_command_policy.py` (360), updated tests across Stages 10–20 (movement tests now use a
connected robot, `FakeRosFeed.robot_live()` with an always-fresh cache; software tests no longer
expect runtime / link refusals; reasons renamed), frontend +3 and updated page tests. Backend 866,
package 114, frontend 281 passed; build, `tsc -b`, pyflakes clean. Break checks (restored): OFFLINE,
STALE, ERROR movement allowed; physical allowed when connected; simulate blocked by the link; robot A
judged by B's state; Teleop and motion paths bypassing the guard — all caught.

Visual validation: **NOT PERFORMED**.

## 11. G49

**Closed.** OFFLINE / STALE / ERROR / DEGRADED / CONNECTING / RECONNECTING links never run movement;
simulation and dry runs work without hardware; physical stays refused.
