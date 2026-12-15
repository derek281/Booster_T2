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

For a first read-only inspection, set up the network and source the overlay in a hardware terminal following [physical_t2.md](physical_t2.md). If you use the backend-only launcher, rebuild the frontend after updating this project with `npm --prefix Booster_T2/dashboard/frontend run build` from the repository root, or transfer the updated `dist/` from staging. Start the backend with the existing ROS graph.

```bash
cd "$HOME/booster_t2_merged/Booster_T2/dashboard"
export BOOSTER_ROS_DISTRO=kilted
export BOOSTER_ROS_INSTALL="$PWD/../ros2_ws/install-project"
bash scripts/start_backend.sh --ros
```

Check `/api/health`, then select Booster T2 and inspect **Overview**, **Sensors** and **Safety**. Start any required project bridge using its documented profile if data is absent. This command starts the web backend. The full `start_dashboard.sh --ros` wrapper also starts bridge, teleop and action processes and currently requests an SDK-enabled teleop profile. Review the [physical bring-up procedure](physical_t2.md) before using that wrapper against a real robot. Set `BOOSTER_ROS_INSTALL` if using a non-default overlay and `BOOSTER_ROS_DISTRO=kilted` for this installation.

Important settings are in [settings.py](../dashboard/backend/app/config/settings.py). Use the robot ROS domain for telemetry discovery and the proper SDK DDS domain and Ethernet interface for SDK-backed functions. These are independent settings. Keep mock simulation and physical testing in separate terminals with the intended discovery settings.

## Show physical RViz and the head camera together

On the dashboard PC, open another graphical terminal with the same physical ROS overlay and `ROS_DOMAIN_ID` as the backend. With the physical camera and SLAM graph running, start the RViz capture:

```bash
cd "$HOME/booster_t2_merged"
bash Booster_T2/tools/run_t2_dashboard_rviz.sh
```

Select **Booster T2** and open **Navigation**. The camera pane uses the existing robot-scoped camera service and supports both raw and compressed head images. The RViz pane shows the local RViz window with the physical mapping profile, including `/rtabmap/cloud_map` when the SLAM graph publishes it. Keep RViz open on an X11 or WSLg display. The launcher uses the graphical session's `xwininfo`, `xprop` and Python with Pillow. Set `BOOSTER_T2_CAPTURE_PYTHON` if Pillow is in a separate environment. Close the RViz window or press Ctrl+C to stop the capture. The launcher starts only RViz and capture. The physical robot and SLAM processes are started separately as described in [physical_t2.md](physical_t2.md).

## What the main pages show

| Page | What to check |
| --- | --- |
| Overview and Sensors | Robot identity, connection, mode, joint or pose summaries, available cameras and IMU or battery when their feeds exist. |
| Safety | Freshness, command availability and the backend's decision reasons. Inspect this before using command pages. |
| Teleop and Motions | Velocity/deadman status, selected action and execution mode. The frontend submits requests through the backend, which applies robot identity and command policies. |
| Perception | Camera sources, object and segmentation outputs, and runtime status. Camera feeds and model processes need to be present for real results. |
| Faces | Face results and related dashboard controls. The standalone face demo has its own playback window and gallery workflow. |
| Navigation | Booster T2 head color camera and physical RViz alongside mapping status, a live 2D occupancy grid and saved maps. |
| Simulation | Live Gazebo and RViz previews, measured robot pose and ground speed, simulation time, activity and the task form. |
| Manipulation and AI | Adapter capabilities, supported actions and task status. Robot AI subtitles require the robot's service. Simulated typed requests have a separate route. |
| Replay, Logs and Settings | Recorded-session review, diagnostic events and configuration. Inspect actual runtime mode when switching between saved data, mock and live data. |

## View Gazebo and RViz side by side

Start the dashboard in mock mode, then launch the simulation in another terminal from the repository root:

```bash
export ROS_DOMAIN_ID=202
export GZ_PARTITION="t2_dashboard_$(date +%Y%m%d_%H%M%S)"
bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard
```

Open **Simulation**. On WSL this workflow needs a working WSLg/X11 display for both windows and capture. `--dashboard` expects visible windows. The walking launcher starts both displays, while [dashboard_simulation_capture.py](../tools/dashboard_simulation_capture.py) captures and updates JPEGs under `.booster-runtime/dashboard-simulation` at the repository root. [simulation.py](../dashboard/backend/app/api/simulation.py) serves these via MJPEG and reports each view's freshness. Point clouds are rendered by RViz, then streamed as frames to the browser. The walking runner writes the current MuJoCo pose and activity to `robot.json` in the same directory. The status endpoint drops the pose when it stops updating. The simulated state uses the MuJoCo world frame and remains available independently of the dashboard backend’s ROS domain.

The cart's `simulation.launch.py` opens its own Gazebo and RViz windows and supports hold-to-drive keyboard controls. The dashboard movement buttons control the walking T2. The cart uses Gazebo's stamped pose to align RGB-D frames during translation and turns. The cart's `/odom` remains available for wheel-odometry comparisons. Start a fresh mapping database when evaluating alignment so poses from previous runs are excluded. See the [SLAM package guide](../ros2_ws/src/booster_t2_slam/README.md).

The **Automation** checkbox controls the virtual T2. With Automation enabled, the launcher runs its selected survey, route, or exploration mode. With Automation disabled, hold **Forward**, **Backward**, **Left**, or **Right** to drive. Left and right turn in place. The simulator expires manual commands if the dashboard stops sending them. Enable Automation again to resume automatic movement. Choose `--explore --dashboard` in place of `--click-to-walk --dashboard` to use automatic frontier exploration.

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

## Send a Gazebo walking goal from the Navigation tab

Start the dashboard backend once, then start the corridor simulation from a second terminal.

```bash
cd "$HOME/booster_t2_merged"
ROS_DOMAIN_ID=150 GZ_PARTITION="t2_map_$(date +%s)" \
  bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard
```

1. Select **Booster T2** in the dashboard and open **Navigation**. The **Gazebo · Virtual Booster T2** view opens when the walking simulation starts sending data. **Show robot mapping** switches to the dashboard's separate mapping view.
2. Wait for the survey to finish and leave **Automation** enabled in the Simulation tab. The map shows observed free cells, obstacles, unknown areas, and the robot's pose in the RTAB-Map `map` frame.
3. Click a free cell to place a target, or enter **X**, **Y**, and **Yaw** and select **Set Goal**. Use **Switch to pan** to drag the map.
4. Select **Start Navigation**. The dashed blue route comes from the Gazebo walker's planner. The red cross marks the target. A free cell can still be unreachable if the walker's obstacle-clearance check rejects the route.
5. To change the destination during a walk, select another target and press **Start Navigation** again. **Pause** stops and retains the destination, **Resume Navigation** plans from the current pose, and **Cancel** stops and clears the active destination. **Clear Draft** only clears the target you are editing.
6. The Gazebo controls send goals to the simulated walker. The physical mapping view still provides mapping, pose, and saved map controls.

The walker writes its navigation snapshot and occupancy grid under `.booster-runtime/dashboard-simulation`. The backend serves them at `GET /api/simulation/navigation` and `GET /api/simulation/navigation/grid`. It forwards `POST /api/simulation/navigation` to the local simulator socket. A successful POST confirms delivery to the socket. The status panel waits for the walker to acknowledge the request.
