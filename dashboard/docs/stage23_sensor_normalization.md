# Shared dashboard — Stage 23: Sensors page and robot-neutral sensor model

| | |
|---|---|
| Built on | Stage 22 (`3d95bb0`), [stage11](stage11_global_health_status.md), [stage21](stage21_runtime_command_guard.md), [stage22](stage22_physical_execution_policy.md) |
| Scope | one common sensor snapshot for Booster T2 and Unitree R1, robot-neutral Sensors page, G6 / G41 |
| Result | **PASS** (software). Real-robot observations `[IMPLEMENTED — TEST LATER]` |

## 1. Audit (before this stage)

| Item | Finding |
|---|---|
| Data path | Sensors page read the WebSocket `DashboardSnapshot` (`useSensorView` → `robot_state`): Booster/ROS-shaped, produced only for the runtime owner's robot |
| Joints | `JointState{index, q, dq, tau, temp_c, lost}` from `/low_state`; names only for the 29-joint T2 SDK layout |
| Temperatures | frontend grouped by **T2 index ranges** (Head 0–1 … Right Leg 23–28) hard-coded in `TemperaturePanel` |
| IMU | `ImuSummary{roll, pitch, yaw, gyro[], acc[]}`; attitude view drew `roll ?? 0` / `pitch ?? 0` (a level body when nothing was reported) |
| Battery | static N/A panel with a Booster-specific note |
| Cameras / LiDAR / microphone | hard-coded "Head Stereo", "Waist Stereo" panels and "If equipped" slots |
| Topics | `RobotTopicsPanel` listed ROS topic keys (`low_state`, `robot_states`, `odometer`, `fall_down`) |
| Freshness | per ROS topic (Stage 11 `Freshness`), extrapolated in `useLiveView` |
| Unitree | no sensor data at all: the WebSocket only carries Booster; with Unitree active the page showed nothing but the identity reason |
| Booster-specific assumptions | ROS topic names, T2 layout and index ranges, `lost` counters, fall detector, `motors` summary, "bridged to ROS 2" wording, the two stereo cameras |

## 2. Common sensor snapshot

`app/models/sensors.py`, `GET /api/robots/{robot_id}/sensors` (`active` accepted for reads; the
response names its robot). Twelve groups, always present: `joints`, `imu`, `battery`,
`temperatures`, `compute`, `network`, `odometry`, `contact`, `cameras`, `depth`, `lidar`, `audio`,
plus `robot_specific[]` (sensors with no common group), `sources[]` (the topics / streams behind the
groups, each with its own freshness) and `extensions[<robot_id>]`.

Snapshot fields: `robot_id`, `server_time`, `capability` (the adapter's sensors support state),
`origin` (`ROBOT` / `MOCK` / `NONE`), `detail`.

## 3. Sensor group model

| Field | Meaning |
|---|---|
| `supported` | the robot's integration has a source for this group |
| `available` | values present now (state LIVE or STALE) |
| `state` | `LIVE`, `STALE`, `NO_DATA`, `ERROR`, `UNAVAILABLE` (supported, no source in this backend now), `NOT_REPORTED` (no interface brings it to the dashboard), `INTEGRATION_PENDING`, `UNSUPPORTED` |
| `freshness` | the source's Stage 11 `Freshness` (None = no live source) |
| `timestamp` | wall-clock ms of the newest data (None when the source keeps monotonic time only) |
| `source`, `origin`, `reason` | where, robot or mock, why not LIVE |
| `devices` | hardware the integration knows about (e.g. camera names), no data implied |
| `values` | typed per group; None unless available |

A validator makes made-up data unrepresentable: values exist exactly for LIVE / STALE,
`available` equals that, and `supported` is false exactly for NOT_REPORTED / INTEGRATION_PENDING /
UNSUPPORTED. A missing quantity is `None` (non-finite robot values too), never zero.

## 4. Joints

`JointReading{name, index, group, reported, position, velocity, effort, temperature_c, extensions}`,
`JointValues{joints, layout, expected_count, units}` (units `rad`, `rad/s`, `N·m`, `°C`). Any count,
any names; `expected_count` comes from the robot's own layout (None when unknown) and is never
assumed equal between robots. `group` (body part) comes from the robot's layout, never from the
frontend.

## 5. IMU

`orientation{roll, pitch, yaw, unit "rad"}`, `quaternion{w, x, y, z}`, `angular_velocity`
(`rad/s`), `linear_acceleration` (`m/s²`), `frame`. Each component is `None` when not reported;
the attitude view is drawn only when roll and pitch are reported.

## 6. Battery

Neither robot reports one to the dashboard: `NOT_REPORTED`, values None, with the reason
(Booster: no battery topic in `booster_interface`, the SDK's DDS `BatteryState` is not bridged;
R1: the runtime reads only `rt/lowstate` and `rt/secondary_imu`). The page shows "Not reported",
never a percentage or voltage.

## 7. Freshness

No new timer. Booster groups carry the translator's topic `Freshness` (`robot_stale_ms`, event
topics never stale); R1 groups carry `stream_freshness()` of the runtime's own stream health
(1.0 s timeout; Stage 11 `lifecycle`). Sensor-level freshness is finer than the robot level: R1
joints (`rt/lowstate`) and IMU (`rt/secondary_imu`) age separately. The frontend extrapolates the
age between reads (`sensorAge`) against the same `stale_after_ms`, so a LIVE group that outlives
its threshold reads Stale before the next response; a read failure or no update for 3 s marks the
page not live.

## 8. Booster mapping (`app/robots/booster_t2/sensors.py`)

From `StatusService.snapshot()` (no new subscription): joints / IMU / temperatures from `/low_state`,
odometry from `/odometer` (`x`, `y`, `yaw`, frame `odom`), network from the Booster `network`
health subsystem, fall detector from `/fall_down` (`robot_specific`). T2 names and body groups only
when the 29-joint SDK layout is recognised; per-joint `lost` under joint `extensions`; the motors
summary and joint layout under `extensions.booster_t2`. Not reported: battery, compute, contact,
cameras (devices: head and waist stereo cameras), depth, LiDAR, audio. Mock feed: `origin MOCK`,
labelled "MOCK DATA" / "(simulated)". Feed not attached: supported groups UNAVAILABLE.

## 9. Unitree mapping (`app/robots/unitree_r1/sensors.py`)

From an already loaded `R1Robot` whose state reader is already started: `get_stream_health()`,
`get_joint_states()` (26 joints from `config/r1_joint_mapping.json`: `q`, `dq`, `tau_est`,
`temperature[2]` → the higher one, raw pair kept), `get_imu_state()` (quaternion w-first, rpy,
gyroscope, accelerometer), `get_diagnostics()` (decoder error → ERROR). Joints the mapping names
but the message lacks: `reported: false`, no values. Without a runtime: joints / IMU / temperatures
/ network UNAVAILABLE ("R1Robot runtime not loaded … (G48)"); loaded but not started: UNAVAILABLE.
Never builds `R1Robot`, starts the reader, initializes DDS or imports the SDK (tested in a fresh
process: no `unitree_sdk2py`, `unitree_r1` or `cyclonedds` module after the read). Not reported:
battery, compute, odometry, contact, cameras, depth, LiDAR, audio. Capability `sensors` is now
`test_later` (mapping implemented and contract-tested; hardware observation pending). No
mock/simulated R1 sensor data exists; nothing is labelled as such.

## 10. Frontend

`useRobotSensors` polls `api.sensors(robotId)` every 500 ms while Auto Refresh is on (REST; Stage
40 owns streaming), through `services/robotSensors` (late reply for a previous robot dropped,
reply naming another robot refused) into `stores/sensorStore` (reset on every robot switch), and
gates the snapshot on its `robot_id`. Page: PageHeader → Sensor Availability (origin, capability,
per-group state) → Sensor Freshness (sources: age, stale threshold, rate) → Joint States → IMU →
Power / Battery → Temperatures → Network & Compute → Other Sensors (odometry, contact,
robot-specific) → Cameras, Depth, LiDAR & Audio (inventory, no frames). A group without values
shows its state ("Not available", "Not reported", "Integration pending", "No data", "Error") and the
backend's reason, plus "hardware test later" for a test-later robot. Removed: the Booster-only
stereo camera, camera list, LiDAR / microphone slots and ROS topic panels.

## 11. Cross-robot isolation

Backend: a robot's read reaches only its adapter (spy test); `SensorService` refuses a snapshot
naming another robot (503 `CAPABILITY_UNAVAILABLE`); with Unitree active, `active/sensors` carries
no Booster value, topic or extension. Frontend: store reset on switch, late replies dropped,
identity gate (`Data belongs to Booster T2 …`).

## 12. Tests (A = pure software, B = hardware-absent contract)

Backend `tests/test_sensors.py` (38): model invariants (A); Booster mock / ROS normalization, T2
layout vs unknown layout (31 joints), missing velocity / effort, stale IMU, no data, malformed
topic, no feed, foreign snapshot (A); no battery for both robots (A); Unitree from the state-reader
shape: 26 joints, temperature pair, quaternion, stale IMU with fresh joints, unreported joints,
waiting streams, decoder error, reader failure, not loaded / not started builds and starts nothing
(B); the real `R1StateReader` (no DDS, never started) fed decoded messages (B, subprocess); fresh
process imports no SDK (B); isolation and foreign-snapshot refusal (A); architecture: common code
imports nothing robot-specific, the R1 mapping calls no runtime builder / starter, no mapping keeps
a timer (A). Frontend: Sensors page (11), sensor reads / store / client / freshness (10),
architecture (3), isolation tests now feed the sensor store. Backend 941, package 114, frontend 305
passed; `tsc -b`, build, pyflakes clean.

**C — `[IMPLEMENTED — TEST LATER]`**: Booster sensor values from a real T2 (`/low_state`,
`/odometer`, `/fall_down`); R1 sensor values, rates, temperature-pair semantics and IMU frame from
a real R1 in a Unitree-owned backend (G48).

## 13. Break checks (code restored after each)

All caught: hard-coded joint count 29 (Booster mapping; page), fake battery 0 % (made effective
after a first dead mutation that a later dict entry overrode), Unitree mapped Booster-shaped
(`tau` instead of `tau_est`), stale Booster data after a switch (store not reset; identity gate
removed), Unitree sensor read building the runtime, robot-specific import in common sensor code,
stale shown fresh (frontend ageing removed; backend ignoring `Freshness.stale`), robot A's snapshot
served as B, a Booster-only extension made required by the page.

Visual validation: **NOT PERFORMED** (no browser). G42 open.

## 14. Gaps

- **G6 reduced**: sensors are robot-neutral; the WebSocket snapshot stays Booster-shaped (Stage 40).
- **G41 reduced**: battery explicit (not reported); Overview still reads the Booster-shaped snapshot.
- G14: Sensors is capability-aware.
- G48: R1 sensor data needs a Unitree-owned backend process.

Stage 24 may start when this stage is committed and green.
