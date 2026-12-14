# Booster T2 dashboard guide

The dashboard is a local web application for robot telemetry, cameras, mapping, perception, motion requests, simulation playback and task status. The browser normally opens at `http://127.0.0.1:8000`. Open `http://127.0.0.1:8000/docs` for the OpenAPI endpoints. Use the [project installation guide](project_guide.md) for ROS and the [topic reference](ros_packages_and_topics.md) to identify publishers.

## Start in mock mode

On a connected staging machine, install the backend and frontend dependencies once:

```bash
cd "$HOME/booster_t2_merged/Booster_T2/dashboard"
bash scripts/install.sh
bash scripts/start_dashboard.sh
```

`install.sh` creates `backend/.venv`, installs the Python requirements and installs frontend packages from the npm lockfile. `start_dashboard.sh` checks port 8000, builds the frontend if necessary and delegates to `start_backend.sh`. The mock backend supplies fixtures so you can open pages before connecting the robot. The selected robot and runtime mode determine what the page shows.

On an offline PC, copy the compatible backend wheels and a built `frontend/dist/` from staging, or transfer a complete node dependency cache and build there. Create a local venv and install from the wheel directory with `pip --no-index --find-links`. A prepared frontend can be served by `start_backend.sh` without rebuilding it.

## Connect to ROS

For a first read-only inspection, set up the network and source the overlay in a hardware terminal following [physical_t2.md](physical_t2.md). Then start the backend with the existing ROS graph:

```bash
cd "$HOME/booster_t2_merged/Booster_T2/dashboard"
export BOOSTER_ROS_DISTRO=kilted
export BOOSTER_ROS_INSTALL="$PWD/../ros2_ws/install-project"
bash scripts/start_backend.sh --ros
```

Check `/api/health`, then select Booster T2 and inspect **Overview**, **Sensors** and **Safety**. Start any required project bridge using its documented profile if data is absent. This command starts the web backend. The full `start_dashboard.sh --ros` wrapper also starts bridge, teleop and action processes and currently requests an SDK-enabled teleop profile. Review the [physical bring-up procedure](physical_t2.md) before using that wrapper against a real robot. Set `BOOSTER_ROS_INSTALL` if using a non-default overlay and `BOOSTER_ROS_DISTRO=kilted` for this installation.

Important settings are in [settings.py](../dashboard/backend/app/config/settings.py). Use the robot ROS domain for telemetry discovery and the proper SDK DDS domain and Ethernet interface for SDK-backed functions. These are independent settings. Keep mock simulation and physical testing in separate terminals with the intended discovery settings.

## What the main pages show

| Page | What to check |
| --- | --- |
| Overview and Sensors | Robot identity, connection, mode, joint or pose summaries, available cameras and IMU or battery when their feeds exist. |
| Safety | Freshness, command availability and the backend's decision reasons. Inspect this before using command pages. |
| Teleop and Motions | Velocity/deadman status, selected action and execution mode. The frontend submits requests through the backend, which applies robot identity and command policies. |
| Perception | Camera sources, object and segmentation outputs, and runtime status. Camera feeds and model processes need to be present for real results. |
| Faces | Face results and related dashboard controls. The standalone face demo has its own playback window and gallery workflow. |
| Navigation | Mapping status, live 2D occupancy grid and saved maps when using the dashboard mapping runtime. This is separate from the RViz 3D view in the Simulation tab. |
| Simulation | Live Gazebo and RViz previews from the local walking runner and its simulation task form. |
| Manipulation and AI | Adapter capabilities, supported actions and task status. Robot AI subtitles require the robot's service. Simulated typed requests have a separate route. |
| Replay, Logs and Settings | Recorded-session review, diagnostic events and configuration. Inspect actual runtime mode when switching between saved data, mock and live data. |

## View Gazebo and RViz side by side

Start the dashboard in mock mode, then launch the simulation in another terminal from the repository root:

```bash
export ROS_DOMAIN_ID=202
export GZ_PARTITION="t2_dashboard_$(date +%Y%m%d_%H%M%S)"
bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard
```

Open **Simulation**. On WSL this workflow needs a working WSLg/X11 display for both windows and capture. `--dashboard` expects visible windows. The walking launcher starts both displays, while [dashboard_simulation_capture.py](../tools/dashboard_simulation_capture.py) captures and updates JPEGs under `.booster-runtime/dashboard-simulation` at the repository root. [simulation.py](../dashboard/backend/app/api/simulation.py) serves these via MJPEG and reports each view's freshness. Point clouds are rendered by RViz, then streamed as frames to the browser.

The cart's newer `simulation.launch.py` opens its own Gazebo and RViz windows. The supported built-in dashboard capture command above belongs to the walking runner.

During the survey, the Simulation page reports progress. After the T2 returns and the task receiver is ready, use **Give me the task** for requests such as `Find the first person in the demo` or `Find the football and then fetch it`. The browser sends the request to a local endpoint. The endpoint checks that tasks are accepted, then relays text through a local Unix datagram socket to the walking process. The simulation looks up the target in the saved landmark list and plans an approach from observed free space. The pickup code runs the scripted Revo2 reach in simulation. Navigation acceptance, reaching and grasp completion are separate stages. Full survey and landmark recording were validated locally. The full click and fetch-and-return mission still needs an end-to-end pass.

```bash
curl -fsS http://127.0.0.1:8000/api/health
curl -fsS http://127.0.0.1:8000/api/simulation/status
curl -fsS http://127.0.0.1:8000/api/simulation/task
```

If one view is missing, check whether the corresponding desktop window exists and is still producing frames. Compare the two flags in simulation status and look at the walking and capture logs. The API returns 404 for a missing or stale view. Both streams returned live JPEG data in local validation, with an earlier RViz attempt failing the freshness check.

## Follow data through the code

1. [app/main.py](../dashboard/backend/app/main.py) constructs FastAPI, starts services in its lifespan, installs API routes and serves the built frontend.
2. `backend/app/robots/booster_t2/` defines the Booster adapter. Its `ros/robot_state_bridge.py`, camera modules and mapping bridge convert ROS data into backend snapshots. `ros/audio_bridge.py` handles the robot's PCM capture service when available.
3. [robot_scoped.py](../dashboard/backend/app/api/robot_scoped.py) exposes robot-specific endpoints such as `/api/robots/booster_t2/telemetry`, `/sensors`, `/cameras`, `/perception` and `/navigation/mapping` under the same robot prefix. [telemetry.py](../dashboard/backend/app/websocket/telemetry.py) provides live snapshots on `/ws/telemetry`.
4. `frontend/src/pages/` contains the views. `services/` calls the backend and `stores/` holds live UI state. For a Simulation change, start in [SimulationPage.tsx](../dashboard/frontend/src/pages/SimulationPage.tsx) and follow its status and MJPEG requests into [simulation.py](../dashboard/backend/app/api/simulation.py).
5. [mapping_runtime.py](../dashboard/backend/app/services/mapping_runtime.py) controls dashboard-owned mapping and saved maps. [mapping_bridge.py](../dashboard/backend/app/robots/booster_t2/ros/mapping_bridge.py) describes the dashboard mapping topic namespace. A standalone SLAM launch normally uses `/rtabmap`; the dashboard mapping runtime uses `/booster_t2/mapping`.

Dashboard data defaults to `~/.local/share/robot_dashboard`, or the path set in `DASHBOARD_DATA_DIR`. Its mapping runtime writes the active database to `mapping/rtabmap.db` and named maps under `mapping/maps/` inside that directory. Standalone SLAM database paths come from the launch argument. Simulation frame files are temporary. Survey database and landmark paths are printed by the walking runner.

## Dashboard validation

```bash
cd "$HOME/booster_t2_merged/Booster_T2/dashboard"
(cd backend && .venv/bin/python -m pytest -q)
(cd frontend && npm run typecheck && npm test)
```

Use the venv created by the installer. The most recent broad validation found one frontend architecture failure and backend failures involving dependencies and behavior contracts. The dashboard can render and stream locally while these tests remain open. See also the [dashboard development README](../dashboard/README.md) and [test dependencies](../dashboard/backend/requirements-dev.txt).
