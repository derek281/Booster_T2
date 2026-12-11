# Booster T2 Dashboard

Browser-based supervisory dashboard for the Booster T2 project, being extended into one shared
dashboard for the Booster T2 and the Unitree R1 (ASIMOV is excluded). Architecture, safety rules,
per-subsystem status and known gaps are locked in
[docs/stage01_dashboard_architecture.md](docs/stage01_dashboard_architecture.md).

```
Booster SDK / robot → C++ core → ROS 2 (booster_t2_ros_bridge) → FastAPI backend → REST + WebSocket → React frontend
```

The browser never talks to ROS 2 or the Booster SDK. The dashboard observes and forwards
high-level operator requests to the existing ROS teleop topics. It is **not** a motion
controller and **not** a safety system. Execution authority stays in the C++ core / ROS 2 layer.

## Status

| Area | State |
|---|---|
| Backend: health, status, capabilities, teleop, logs, config, `/ws/telemetry` | implemented |
| Mock mode (`DASHBOARD_MOCK_MODE=true`) with demo scenario | implemented |
| ROS 2 mode (Section 34 bridge + Section 35 teleop topics) | implemented, verified against the real nodes |
| Robot state read directly from the robot (`/low_state`, `/robot_states`, `/odometer_state`, `/fall_down`) | implemented, verified with real `booster_interface` messages over DDS; not yet on the physical robot |
| Shell: sidebar, top status bar | implemented |
| Overview page | removed from navigation (2026-10-04); code kept, unrouted |
| Local-only access (loopback bind + request guard) | implemented |
| Teleop page: keyboard-only teleoperation (dry-run via the ROS teleop core) | implemented; camera panels are placeholders (no stream yet) |
| Motions page: T2 built-in actions/postures from the project catalog, dry-run validation only | implemented; no action execution path to the robot yet |
| Sensors, Perception, Navigation, Manipulation, AI, Settings pages | implemented for Booster T2 (read-only or dry-run); see the Stage 01 status matrix |
| Safety, Replay, Logs pages | placeholders (registered in `frontend/src/app/routes.tsx`) |
| Multi-robot: `/api/robots`, registry, active-robot selector in the top bar | selector works (Stage 04); Unitree R1 is listed as integration pending and not selectable; payloads name their robot (Stage 05) |
| Common API: `/api/robots/{robot_id}/...`, one error body, capability checks | Stage 06, see [docs/stage06_common_backend_api.md](docs/stage06_common_backend_api.md); pages still use the legacy Booster routes |

## Local-only by design

The dashboard runs on the robot workstation and is used **only from that computer**:

* one process (FastAPI) serves both the UI and the API at `http://127.0.0.1:8000`
* it binds to `127.0.0.1` only, so other computers cannot connect
* every HTTP and WebSocket request must come from a loopback address with a
  `localhost`/`127.0.0.1` Host header, otherwise it gets 403 (`backend/app/local_only.py`)
* no CORS: other web origins cannot call the API from the browser

Vite is only the build tool that turns the React/TypeScript source into static files
(`frontend/dist`). It does not need to run to use the dashboard.

## Install (once)

```bash
cd ~/robot_project/booster_t2/dashboard
./scripts/install.sh          # backend/.venv + frontend/node_modules
```

## Run

```bash
./scripts/start_dashboard.sh          # mock mode, no robot or ROS needed
./scripts/start_dashboard.sh --ros    # ROS 2 mode
```

Then open **http://127.0.0.1:8000** in Chrome or Firefox on this computer.
`start_dashboard.sh` rebuilds the UI automatically when frontend sources changed.

The **Simulation** tab shows the live Gazebo corridor and RViz side by side
when the walking simulation is started with `--dashboard`. See the
[walking simulation guide](../docs/mujoco_walking.md#watch-gazebo-and-rviz-in-the-dashboard).

### ROS 2 mode

ROS mode reads the robot directly through the official `booster_interface` messages
(`ros2_ws/src/booster_ros2_interface`), so build the workspace first:

```bash
cd ~/robot_project/booster_t2/ros2_ws && source /opt/ros/humble/setup.bash && colcon build
```

The robot must be reachable from this computer (on WSL2: mirrored networking plus an IP on
the robot's subnet) and use the same `ROS_DOMAIN_ID`. The dashboard only subscribes to robot
state; it never uses `LowCmd`, `MotorCmd` or `/joint_ctrl`.

```bash
source /opt/ros/humble/setup.bash && source ~/robot_project/booster_t2/ros2_ws/install/setup.bash
ros2 run booster_t2_ros_bridge booster_t2_bridge_node &
ros2 run booster_t2_ros_bridge booster_t2_teleop_node &
./scripts/start_dashboard.sh --ros
```

### UI development (optional)

`./scripts/dev_frontend.sh` starts the Vite dev server with hot reload at
`http://127.0.0.1:5173` (also this computer only). It needs the backend running.

## Configuration (environment)

| Variable | Default | Meaning |
|---|---|---|
| `DASHBOARD_MOCK_MODE` | `true` | `false` = ROS 2 mode |
| `DASHBOARD_MOCK_SCENARIO` | `demo` | `demo` cycles through every teleop state; `idle` = no simulated operator |
| `DASHBOARD_PORT` | `8000` | backend port (the address is always `127.0.0.1`) |
| `DASHBOARD_TELEMETRY_HZ` | `5` | WebSocket snapshot rate (0.5–20) |
| `DASHBOARD_ROS_NAMESPACE` | empty | namespace of the dashboard ROS node |
| `ROS_DOMAIN_ID` | `0` | standard ROS 2 domain (must match the robot) |
| `DASHBOARD_ROBOT_LOW_STATE_TOPIC` | `/low_state` | robot IMU + joint state (`booster_interface/LowState`) |
| `DASHBOARD_ROBOT_STATES_TOPIC` | `/robot_states` | robot mode / body control / actions |
| `DASHBOARD_ROBOT_ODOMETER_TOPIC` | `/odometer_state` | odometry x, y, θ |
| `DASHBOARD_ROBOT_FALL_DOWN_TOPIC` | `/fall_down` | fall state (event topic, never marked stale) |
| `DASHBOARD_ROBOT_STALE_MS` / `DASHBOARD_ROBOT_STATES_STALE_MS` | `1000` / `3000` | robot topic stale thresholds |
| `DASHBOARD_UNITREE_R1_INTERFACE` | empty | Unitree R1: network interface connected to the robot. Empty = R1 runtime unavailable (never guessed) |
| `DASHBOARD_UNITREE_R1_INITIALIZE_DDS` | `false` | Unitree R1: this process initializes DDS on that interface (as the Unitree CLI's `--initialize-dds`) |
| `DASHBOARD_DATA_DIR` | `~/.local/share/robot_dashboard` | dashboard data: saved configuration, imported replay sessions (never inside a robot project) |
| `DASHBOARD_UNITREE_R1_MOCK` | `true` | Mock mode only: also run a simulated Unitree R1 (labelled MOCK) so selecting the R1 shows R1 data. `false` = Booster only |
| `UNITREE_R1_ROOT` | `~/robot_project/unitree_r1` | Unitree R1 workspace (Unitree project convention) |

The Settings page edits the dashboard's configurable fields (validated, revisioned) and saves them to
`$DASHBOARD_DATA_DIR/config/dashboard_config.json` (default `~/.local/share/robot_dashboard`), with export,
previewed import and rollback (Stage 32). Environment variables win over saved values. No setting can widen
limits or enable execution; runtime and safety facts are never configurable. The Unitree
R1 settings only describe how its runtime would be built. A backend process owns one robot runtime
(Booster), so the dashboard never builds the real R1 runtime; `GET /api/robots/unitree_r1/runtime` and
`/health` report what these settings would do (Stages 10–11).

**Both robots in mock mode.** With `DASHBOARD_UNITREE_R1_MOCK=true` (default) mock mode also runs a
simulated Unitree R1 (its 26 joints from the R1 project's joint mapping, IMU, stream health), and the
live stream follows the robot chosen in the selector: Booster T2 shows Booster data, Unitree R1 shows
R1 data. All R1 data is labelled MOCK; no DDS, Unitree SDK or robot is involved; R1 teleop and
manipulation stay integration pending and physical execution stays disabled. ROS mode is unchanged
(one real runtime per process). See [docs/dual_robot_mock_mode.md](docs/dual_robot_mock_mode.md).

## Tests

```bash
cd backend && python3 -m pytest      # 1286 tests: translation, robot topics and joints, AI subtitles, motion catalog, mock core, API, WebSocket, ROS mode, local-only guard, robot registry and selection, Unitree R1 adapter, architecture rules, robot identity and command target guards, common API contract (robot-scoped routes, errors, capability checks), adapter framework (capability and path ownership), Booster adapter integration (ownership, isolation, ROS laziness), Unitree R1 runtime contract (real R1Robot signature, lazy factory, command chain), runtime manager (lifecycle, one-runtime policy, switching, command isolation, R1 state-reader boundary and no-shutdown), robot-neutral health (stale/degraded/offline/error, shell rule), teleop backend bridge (robot-scoped teleop routes, legacy aliases delegating, guards unchanged), robot-scoped motions (catalog, dry runs, log, legacy aliases delegating, Unitree laziness), common motion service (robot-neutral model, execution facts, status, request ids, physical refusal), Booster simulated execution (lifecycle, one motion at a time, request identity), Unitree motions through the real R1CommandManager chain (simulated RPC, contracts, laziness), motion lifecycle and recovery (state machine, identity, failure injection, guard table), command permission policy (movement / stop / software matrix, link transitions, cross-robot), physical execution policy (truth table, default deny, bypass prevention, enable path with fake RPC), robot-neutral sensor snapshot (Booster / Unitree normalization, freshness, no fake data, isolation, no DDS on reads), robot-neutral safety status (policy vs runtime vs robot facts, unknown stays unknown, read-only, hazardous actions protected), robot-neutral perception contract (frame validation, deterministic fixtures, no perception stack), robot-scoped navigation (state, goal / cancel through the command guard and physical policy, no teleop fallback), robot-neutral manipulation (capability, catalog from the adapter, requests through the motion path's guards, perception targets, no low-level arm control), AI task orchestration (common context, strict plan schema, allowlisted resolution, protected / physical refusal, robot switch, simulate lifecycle, no SDK in AI code), recorded-session replay (Section 30 / dashboard formats, validation, bounded frames, seek, data-only import, live isolation, no command path), structured logs and audit (explicit robot ownership, categories, correlation, redaction, bounded queries, every forwarded command, read-only Unitree audit), robot-neutral configuration (domains, robot-owned fields, protected facts, validated revisioned changes, live / restart semantics), configuration persistence (atomic file writes, backup / rollback, startup precedence, migration, future schema refused, revision conflicts, previewed all-or-nothing import, export without secrets or runtime facts, no writes into a robot project), dual-robot mock mode (simulated R1 beside the Booster mock, stream follows the selection, MOCK labels, no vendor stack, real runtimes never co-hosted)
cd ../python && PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q -p no:cacheprovider tests  # 114 tests: Booster action interface (allowlist, lifecycle, simulation, RPC adapter, SDK contracts)
cd frontend && npm test              # 420 tests: utils, keyboard teleop rules, telemetry history, chart gaps, page rendering, design tokens, shell, robot selector, robot identity and cache isolation, architecture, API error model, health store and global status, robot-neutral Overview, Teleop availability and keyboard gating, robot-scoped teleop client and robot-switch isolation, robot-neutral Motions page and robot-scoped motions client, motion status and execution facts, robot-neutral Sensors page and robot-scoped sensor reads, read-only Safety page, robot-neutral Perception page, robot-neutral Navigation page and robot-scoped navigation commands, robot-neutral Manipulation page and robot-scoped manipulation requests, robot-neutral AI page and robot-scoped AI tasks, Replay page (deterministic timeline, replay / live isolation), Logs page (filters, ownership, correlation, escaping), schema-driven Settings page
cd frontend && npm run typecheck
```

## Sensors page

Every group shows its data or says why it has none:

| Group | Source |
|---|---|
| Joints, IMU, temperatures, odometry, fall detection | the robot's `/low_state`, `/odometer_state`, `/fall_down` |
| Battery | the SDK's `rt/battery_state`, republished by `booster_t2_actions_node` as `sensor_msgs/BatteryState` on `/booster_t2/battery_state` (`DASHBOARD_ROBOT_BATTERY_TOPIC`; stale after 5 s, `DASHBOARD_ROBOT_BATTERY_STALE_MS`). Charging is "unknown": the SDK does not report it. |
| Cameras, depth | the camera streams the dashboard relays (Teleop / Perception): resolution, rate, state |
| Microphone | the robot's audio service; it streams only while someone clicks Listen in the Microphone panel |
| Compute | the robot does not report its load, so this is the **dashboard computer** (CPU, memory, NVIDIA GPU via `nvidia-smi`, perception worker share), labelled as such; `DASHBOARD_HOST_STATS=0` turns it off |
| Contact, LiDAR | not reported: the T2 has no source |

The battery relay needs the rebuilt bridge (stop the dashboard first):

```bash
cd ~/robot_project/booster_t2/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select booster_t2_ros_bridge
```

## Mapping (Navigation page)

The Navigation page builds a map with **RTAB-Map** (ROS 2 Humble, 0.23) from the robot's **head
RGB-D camera** and its **IMU**. The dashboard runs RTAB-Map on this computer only while mapping;
it reads the robot's sensors and never commands the robot (no goals, no navigation stop).

* **Start New Map** / **Continue Map** (the working map) / **Continue** (a saved map) start
  `backend/mapping/t2_rtabmap.launch.py`; **Stop** lets RTAB-Map write its database first.
* **Save Map** (when stopped) keeps the map under a name: `rtabmap.db`, `map.pgm` + `map.yaml`
  (loadable by Nav2's map_server) and the grid the page draws.
* Files: `$DASHBOARD_DATA_DIR/mapping` (default `~/.local/share/robot_dashboard/mapping`):
  the working `rtabmap.db`, `maps/<name>/`, `rtabmap.log`.

Inputs are picked from the ROS 2 graph (topics with a publisher) and shown in the Inputs panel:

| Input | Source |
|---|---|
| Head colour, head depth | the head camera's `sensor_msgs/Image` topics; depth must be **registered to colour** (`aligned_depth_to_color`); compressed streams are read through image_transport. Override: `DASHBOARD_MAPPING_RGB_TOPIC`, `DASHBOARD_MAPPING_DEPTH_TOPIC`, `DASHBOARD_MAPPING_CAMERA_INFO_TOPIC` |
| IMU | the robot's `/imu/data` when it publishes one, otherwise `/low_state`'s IMU (converted) |
| Camera TF | the robot's `/tf` where it places the head camera; the T2 URDF (`assets/.../T2_31dof.urdf`) and the head joint angles from `/low_state` fill in the rest |
| Ground | a gravity-aligned frame on the floor under the trunk (IMU roll / pitch, leg joint angles): obstacles are 0.08–1.9 m above the floor |
| Robot clock | `/low_state` has no time stamp; it is stamped from the camera's clock. Sync the robot and this computer (chrony) for best results |

It needs ROS 2 mode (`./scripts/start_dashboard.sh --ros`), `ros-humble-rtabmap-ros` and the
built `ros2_ws` (`booster_interface`). By hand, without the dashboard:

```bash
source /opt/ros/humble/setup.bash && source ~/robot_project/booster_t2/ros2_ws/install/setup.bash
ros2 launch ~/robot_project/booster_t2/dashboard/backend/mapping/t2_rtabmap.launch.py \
  rgb_topic:=/camera/head/color/image_raw \
  depth_topic:=/camera/head/aligned_depth_to_color/image_raw \
  camera_info_topic:=/camera/head/color/camera_info new_map:=true
```

Tested end to end with a synthetic T2 (`backend/tests/sim_t2_room.py`, on an isolated
`ROS_DOMAIN_ID`): 2.5 cm position error over a 21 m walk. Not yet run on the physical robot.

## Perception functions (Perception page)

The Display Options checkboxes switch the dashboard's own perception functions on and off.
A checked function runs on the active robot's camera frames; an unchecked one is not loaded
and never runs. With nothing checked no perception process exists (no CPU, no memory).
Everything is off when the backend starts.

| Checkbox | Function | Input | Model file |
|---|---|---|---|
| Detections | YOLO object detection | colour camera (head first) | `yolov8n.pt` |
| Face Names | YuNet face detection + SFace recognition | colour camera | `face_detection_yunet_2023mar.onnx`, `face_recognition_sface_2021dec.onnx` |
| Pose Skeletons | YOLO pose estimation, IoU track ids | colour camera | `yolov8n-pose.pt` |
| Obstacles | near surfaces in the depth image, zones < 1.0 m / 1.0–2.0 m | depth camera (waist first) | none |

The functions run in one worker process (`backend/perception_worker`, nice 10), never in
the API process. Models are read from the offline bundle
`~/robot_project/offline_packages/models/perception` (checksums in
`offline_packages/manifests/perception`), then `~/.local/share/robot_dashboard/perception/models`;
a missing file shows as an error on that function only. Environment: `DASHBOARD_PERCEPTION_MODELS`,
`DASHBOARD_PERCEPTION_THREADS` (default 4), `DASHBOARD_PERCEPTION_MAX_HZ` (default 10).
Worker output goes to `~/.local/share/robot_dashboard/perception/worker.log`.

### Face Recognition tab (Faces)

While Face Names is checked, every new face seen clearly (3 times within 4 s, detection
score ≥ 0.85, at least 60 px wide) is saved as Person 1, Person 2, … in
`~/.local/share/robot_dashboard/perception/faces.db` (SQLite). The Faces tab renames them
(the Perception page shows the new name within a second), merges a person saved twice
("Same person as…"), deletes a person, or deletes one wrong face sample. "Save unknown
faces" switches saving off. A face is a known person at cosine similarity ≥ 0.55
(`DASHBOARD_FACE_MATCH`); known people get extra samples only from confident matches
(0.65–0.9). Photos in `~/.local/share/robot_dashboard/perception/faces/<Name>/*.jpg` are
imported once when Face Names starts (`DASHBOARD_PERCEPTION_FACES`, `DASHBOARD_PERCEPTION_FACES_DB`).

Perception nodes started by hand outside the dashboard (for example
`ros2 run booster_t2_perception object_detection_node`) are not controlled by these checkboxes.

## Keyboard teleop (Teleop page)

| Key | Action |
|---|---|
| **Z (hold)** | Deadman. Release, window blur, hidden tab or leaving the page all release it |
| W / S, A / D, Q / E | Forward / backward, left / right, rotate left / right |
| Shift (hold) / C (hold) | Fast ×2 / slow ×0.5, always clamped to the limits. Ctrl is not used: Ctrl+W closes the browser tab |
| Space / Esc | STOP (latched until Z is released and pressed again) |
| X | Toggle execute request (operator intent only; the core stays dry-run) |
| F1 / F2 / F3 | Slow / Normal / Fast preset (F4 custom: later) |
| R / H | Reset to Normal preset / show-hide help |

While Z or a motion key is held the page streams `cmd-vel` at 10 Hz and refreshes the deadman
every 300 ms (backend lease 1 s). Nothing is sent while the backend link is down, the page has
no focus, STOP is latched or the teleop status is unavailable or stale. The ROS teleop core
validates every request and remains the authority.

## Robot image

The T2 picture on the Overview page is rendered from the official BSD-licensed model in
`assets/booster_assets/robots/T2/T2_31dof` (URDF + STL meshes). Regenerate it with:

```bash
python3 scripts/render_t2_image.py      # numpy + Pillow only; writes frontend/src/assets/booster_t2.png
python3 scripts/render_t2_poses.py      # Motions card thumbnails (illustrative poses) -> frontend/src/assets/poses/
python3 scripts/render_t2_arms.py       # Manipulation arm pictures -> frontend/src/assets/t2_arm_{left,right}.png
```

Icons come from `lucide-react` (ISC licence).

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for design details.
