# Docker run guide: dashboard, SLAM, perception, and deployment

Run every command below in a **WSL host terminal** from `~/Booster_T2`, the directory containing `compose.yaml`. The source is bind mounted at `/workspace/Booster_T2` inside the `dev` container. ROS Kilted is inside that container, not on the WSL host. Use a second host terminal for a second long-running command. Omit `sudo` only if your host user has Docker socket access. These examples use the existing `dev` service; they do not create scripts.

## Build and check

```bash
cd "$HOME/Booster_T2"
sudo docker compose up -d --build dev
sudo docker compose exec dev bash -lc 'cd /workspace/Booster_T2 && cmake -S . -B build && cmake --build build --target booster_t2_core --parallel 2 && source /opt/ros/kilted/setup.bash && cd ros2_ws && CMAKE_BUILD_PARALLEL_LEVEL=2 colcon build --executor sequential --symlink-install --cmake-args -DBUILD_TESTING=OFF'
sudo docker compose exec dev bash -lc 'cd /workspace/Booster_T2/dashboard/frontend && npm ci && npm run build'
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 pkg list | grep booster_t2'
```

The full build procedure and package inventory are in [BUILD_AND_RUN_GUIDE.md](../../docker/BUILD_AND_RUN_GUIDE.md). If Docker cannot resolve its base image, resolve the image pull or network error before running ROS commands.

## Dashboard alone

For local demonstration data, run:

```bash
sudo docker compose exec dev bash -lc 'cd /workspace/Booster_T2/dashboard/backend && DASHBOARD_MOCK_MODE=true DASHBOARD_PROFILE=demonstration /opt/dashboard/bin/python -m uvicorn app.main:app --no-proxy-headers --host 0.0.0.0 --port 8000'
```

Open <http://localhost:8000>. For live ROS data, replace `--demo` with `--ros` and source the ROS overlay first:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && cd /workspace/Booster_T2/dashboard/backend && DASHBOARD_MOCK_MODE=false DASHBOARD_PROFILE=monitoring /opt/dashboard/bin/python -m uvicorn app.main:app --no-proxy-headers --host 0.0.0.0 --port 8000'
```

Use the dashboard only from this WSL computer. A `LOCAL_ONLY` API response means the browser request failed the backend's loopback/Host checks. Check <http://localhost:8000/api/health> before troubleshooting ROS topics.

## Gazebo SLAM cart

Create the persistent map directory on the WSL host first:

```bash
mkdir -p "$HOME/Booster_T2/Booster_T2/data"
```

Then launch the cart:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && export ROS_DOMAIN_ID=20 GZ_PARTITION=t2_cart_20 && ros2 launch booster_t2_slam simulation.launch.py gazebo_gui:=false rviz:=false keyboard:=false odometry:=gazebo database_path:=/workspace/Booster_T2/data/cart-map.db'
```

The default compose image has Gazebo/ROS packages, but Gazebo rendering, WSLg and GPU access still require a working display. Start headless as above. Inspect `/rtabmap/map` and camera topics with `ros2 topic list`; this cart is a sensor and odometry surrogate, not a physical T2.

## Virtual Booster T2 SLAM

The walking T2 simulator is a separate workflow from the cart. It requires the Booster Deploy checkout and `t2_walk.pt` policy under `/workspace/.booster-runtime/booster_deploy` by default. The current compose file mounts only `Booster_T2`, so that policy location is **not mounted**. Mount or copy these assets under the project and set `BOOSTER_T2_DEPLOY_DIR` to the container path before running. The simulator also needs a working MuJoCo, PyTorch and Gazebo Python environment; `/opt/vision` alone does not establish that the policy runner is ready. See [mujoco_walking.md](mujoco_walking.md) for asset requirements. Do not treat the cart command above as virtual T2 walking.

After providing those assets and dependencies, use the existing runner inside the container with `BOOSTER_T2_WALK_PYTHON` pointing to the verified Python environment. Check the command before enabling its `--dashboard` mode, which requires visible Gazebo and RViz windows.

## Cart SLAM with dashboard

Run the cart SLAM launch above in one host terminal. In a second terminal run the live ROS dashboard command from **Dashboard alone**. Both commands use ROS domain 20 inside the same container. Open <http://localhost:8000>, choose Booster T2 and inspect the map in Navigation. The dashboard mapping runtime uses `/booster_t2/mapping`, while a standalone SLAM launch publishes `/rtabmap`; check the ROS topic list if the dashboard map is empty. The cart-specific wrapper `run_t2_cart_dashboard.sh` assumes a host-style dashboard bind configuration and defaults to port 8003, which the current compose file does not publish. Its integrated view requires adapting the compose service and dashboard bind policy. The standalone launch still provides ROS mapping and camera topics for inspection.

## Virtual Booster T2 SLAM with dashboard

First satisfy the walking simulator assets and dependencies above. The existing walking runner can then publish its simulator views and navigation state for the dashboard. Run the walker in one container terminal:

```bash
sudo docker compose exec dev bash -lc 'export BOOSTER_T2_DEPLOY_DIR=/workspace/Booster_T2/data/booster_deploy BOOSTER_T2_WALK_PYTHON=/opt/vision/bin/python; bash /workspace/Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard'
```

In another host terminal start the live ROS dashboard command shown above, setting `DASHBOARD_PROFILE=simulation_ros` instead of `monitoring`. This mode needs WSLg GUI access and a Python environment that can import the walking policy dependencies. Check the runner's asset path and imports before launching; the current Dockerfile does not install a T2 walking policy.

## Face detection with dashboard

The standalone `face_detector.launch.py` uses InsightFace `buffalo_l`, which is not included in the Docker image. Provide its model files and an InsightFace-enabled Python environment before selecting that launch. For the existing video face recognition demo, provide a real MP4, YuNet/SFace models and gallery as described in [face_recognition.md](face_recognition.md). The default `YOUR_VIDEO.mp4` placeholder is not a real file.

To display available face camera imagery, start the `--ros` dashboard in one terminal and the face demo in another:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception face_video_demo.launch.py video_path:=/workspace/Booster_T2/data/perception/demo.mp4 models_dir:=/workspace/Booster_T2/data/perception/models gallery_dir:=/workspace/Booster_T2/data/perception/gallery'
```

The dashboard discovers image topics by default; `/face_demo/video` is the input stream. Confirm the face result topic with `ros2 topic list` and `ros2 topic echo --once` before expecting recognized names in the UI. Face playback may open a GUI window in WSLg. A camera image appearing in the dashboard alone does not prove face recognition succeeded.

## YOLO with dashboard

The image fixture and YOLO weights are bundled. On an amd64 WSL system without a container GPU, select CPU. Start the `--ros` dashboard, then:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception yolo_perception.launch.py python_executable:=/opt/vision/bin/python device:=cpu model_path:=/opt/booster-t2/models/yolov8n.pt'
```

The node subscribes to `/camera/image_raw`, publishes results on `/yolo/results`, and annotated images on `/yolo/image`. Verify those topics with `ros2 topic list`. The dashboard can discover `/yolo/image` as an image feed; its Perception page has a separate runtime and may need its own model selection. An annotated image feed alone does not populate every Perception widget.

## Physical Booster T2 on Jetson Thor

Build the image for `linux/arm64` on the Jetson or an ARM64 builder. Copy the project tree and the `compose.yaml`/`docker` directory to the Jetson; rebuild there so architecture-specific wheels and ROS packages match ARM64. Mount the project outside the container as compose does on WSL. Review [PHYSICAL_ROBOT_DEPLOYMENT.md](PHYSICAL_ROBOT_DEPLOYMENT.md) and [physical_t2.md](physical_t2.md) for camera alignment, TF, DDS domain, network interface, and motion commissioning.

The current `compose.yaml` publishes only the local dashboard port and does not provide Jetson GPU devices or robot network access. Adapt the Jetson compose configuration to the actual camera, network and NVIDIA runtime before physical bring-up. First verify passive camera/TF/odometry data and mapping. Do not copy an amd64 image to ARM64 or assume the WSL cart simulation validates robot motion.
