# Shared dashboard: dual-robot mock mode (Booster T2 and Unitree R1)

| | |
|---|---|
| Built on | Stage 32 (`e21ea9f`) and the UI polish branch |
| Scope | in mock mode, a simulated Unitree R1 runs beside the Booster mock feed; the live stream follows the robot selected in the top bar |
| Result | **PASS** (software). Real R1 data and commands still need a Unitree-owned backend (G48) |

## 1. What the operator sees

| Selected | Live stream | Pages |
|---|---|---|
| Booster T2 | Booster mock feed (unchanged) | as before |
| Unitree R1 | simulated R1 snapshot, `source = MOCK` | top bar CONNECTED (mock feed hop); Sensors: 26 joints, IMU, temperatures LIVE (origin MOCK), battery / odometry / cameras / LiDAR / audio NOT REPORTED; Safety: R1 session facts, physical execution DENIED; Motions: R1 catalog through the real `R1CommandManager` chain with the simulated RPC (Stage 19); Teleop and Manipulation: integration pending (no R1 path is faked); Navigation, Perception, AI: unsupported |

## 2. How

* `SimulatedR1Robot` (`app/robots/unitree_r1/mock_runtime.py`) answers the read-only `R1Robot`
  interface (`start_state_reader`, `get_stream_health`, `get_joint_states`, `get_imu_state`,
  `get_diagnostics`, `get_command_status`, `get_system_status`) in the real reader's formats, so the
  existing R1 mappings (sensors, safety, physical facts) run unchanged on it. Joint names come from
  `<UNITREE_R1_ROOT>/config/r1_joint_mapping.json`, read only (26 generic joints without it). The
  session is never enabled, initialized or armed. No Unitree module, SDK or DDS is imported (tested
  in a fresh process).
* `UnitreeMockTelemetry` builds the common snapshot: links MOCK, no bridge and no teleop stream
  (`Freshness(received=False, stale_after_ms=0)` = "no such stream"), teleop UNAVAILABLE, velocity
  limits 0, an INFO alert "all R1 data is simulated".
* `RobotAdapter.simulated_runtime(settings)` (default False). The Unitree adapter returns True only in
  mock mode with `DASHBOARD_UNITREE_R1_MOCK` and for the production adapter (an adapter around an
  injected runtime factory tests the real path and never simulates).
* `RobotRuntimeManager`: one runtime per process stays the rule; the one exception is a simulated
  runtime co-hosted while the owner is a mock feed (`hosted_robot_ids`, `start_all`, `stop_all`).
  A real runtime is never co-hosted (refused before anything is built). The simulation is releasable.
* `TelemetryHub`: every hosted robot's snapshot each tick, transitions logged under each robot; the
  streamed snapshot is the selected robot's when it has a telemetry path here, else the owner's (the
  browser then hides it as another robot's data, as before).

## 3. Settings

`DASHBOARD_UNITREE_R1_MOCK` (default `true` from the environment; the `Settings` dataclass default is
`false`, so tests opt in). Only effective with `DASHBOARD_MOCK_MODE=true`; ROS mode never builds it.

## 4. Tests and break checks

`tests/test_dual_robot_mock.py` (17): hosting, stream follows the selection, MOCK labels, joint names
from the mapping, sensors, teleop pending and physical denied, health, per-robot logging, no vendor
modules, switch off, ROS mode, a real runtime never co-hosted, a mock owner required, release, mapping
fallback, reader lifecycle, path ownership. Adapter contract updated (`simulated_runtime`).

Break checks (restored after each; all caught): stream ignores the selection; real R1 co-hosted;
simulation in ROS mode; simulated sensors labelled as robot data; simulated session armed; R1 teleop
claimed; R1 snapshot not labelled MOCK; "no bridge" logged as a missing topic.

## 5. Still open

Real R1 telemetry and commands from the UI need a Unitree-owned backend process and a runtime-owner
setting (G48, G38); R1 teleop and arm actions need their integration (G53). Real R1 observations stay
`[IMPLEMENTED — TEST LATER]`.
