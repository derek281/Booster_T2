# Booster T2 project guide

Use this page to install the project and select a workflow. The [ROS package and topic reference](ros_packages_and_topics.md) identifies each publisher, consumer, source file and output. The [dashboard guide](dashboard_guide.md) describes the local web application and its connections.

## What runs where

| Directory | Responsibility |
| --- | --- |
| `ros2_ws/src/` | ROS 2 Kilted packages, message interfaces, launches and configurations |
| `src/core/`, `include/`, `sdk/` | Native C++ robot abstraction, mock and SDK backends, command validation, telemetry and vendored Booster SDK |
| `python/` | Python action catalog, execution adapters and SDK contract tests |
| `tools/` | Native probes, Gazebo and MuJoCo runners, dashboard capture, sensor preflight and hand-motion utilities |
| `assets/booster_assets/`, `data/cmu_bvh/` | Robot models and local motion clips, when present in the checkout |
| `revo2_setup/` | BrainCo sources, local dependency bundles and bundle validation |
| `dashboard/` | FastAPI backend and React frontend |
| `docs/` | Workflow guides and detailed subsystem documentation |

The cart in `simulation.launch.py` is a wheeled RGB-D platform with an articulated T2-style head. It is useful for testing SLAM, camera geometry and keyboard driving. The Gazebo–MuJoCo runner uses the humanoid walking policy in MuJoCo and mirrors the robot into Gazebo for rendering and RGB-D. The physical SLAM launch consumes robot data on ROS 2. The physical dashboard also uses project bridges for selected SDK functions.

## 1. Build the ROS workspace in Docker

Run these commands on the WSL host. `~/Booster_T2/compose.yaml` defines the container; the inner `Booster_T2/` project is bind mounted at `/workspace/Booster_T2`. ROS 2 Kilted is inside Docker. The [Docker build and run guide](../../docker/BUILD_AND_RUN_GUIDE.md) lists every package and launch file.

```bash
cd "$HOME/Booster_T2"
sudo docker compose up -d --build dev
sudo docker compose exec dev bash -lc 'cd /workspace/Booster_T2 && cmake -S . -B build && cmake --build build --target booster_t2_core --parallel 2 && source /opt/ros/kilted/setup.bash && cd ros2_ws && CMAKE_BUILD_PARALLEL_LEVEL=2 colcon build --executor sequential --symlink-install --cmake-args -DBUILD_TESTING=OFF'
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && colcon list --base-paths /workspace/Booster_T2/ros2_ws/src && ros2 pkg list | grep booster'
```

Run each long-lived launch from a separate WSL terminal using this template:

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch PACKAGE FILE.launch.py'
```

Replace `PACKAGE` and `FILE.launch.py` with entries in the Docker guide. A Docker image rebuild installs dependencies; the `colcon build` step compiles the bind-mounted workspace. Use `docker compose exec` on the host; do not run it from inside the container.

## 2. Set up models and Python environments

| Feature | Runtime needs | Details |
| --- | --- | --- |
| RGB-D SLAM | ROS Kilted RTAB-Map packages and RGB-D streams. Gazebo requires the ROS–Gazebo packages. | [SLAM validation](slam_validation.md) and [SLAM package README](../ros2_ws/src/booster_t2_slam/README.md) |
| OCR | PaddleOCR and PaddlePaddle in a compatible Python environment, plus local detection and recognition model directories | See the OCR command below. Model assets and the image fixture live under the perception package's `offline_pkg`. |
| Object detection and fasteners | Ultralytics, PyTorch, OpenCV and the chosen weights. The default fastener launch also expects the packaged prompts. | [Perception setup in the project README](../README.md) |
| Faces | OpenCV YuNet and SFace ONNX models, reference gallery and optional MobileFaceNet expression model | [Face setup and demo](face_recognition.md) |
| Human pose | MediaPipe Pose Landmarker `.task` file, OpenCV and the pose interpreter | [33-point pose guide](human_pose.md) |
| BVH and walking | MuJoCo and SciPy. Walking also uses PyTorch and the local Booster Deploy T2 policy. | [Walking guide](mujoco_walking.md) |
| Revo2 | Robot model assets and BrainCo sources. Recorded hand-motion fitting uses DuckDB. | [Revo2 guide](revo2_simulation.md) |

Those historical host virtual environments are not mounted into this container. Check `/opt/dashboard` and `/opt/vision` for the installed runtimes and stage any additional runtime or model assets under the bind-mounted project. A package can build and register its ROS executables while a model or its Python dependencies are still missing. [WSL package inventory](../../WSL_PACKAGE_INVENTORY.md)

### Install on the internet-isolated PC

For a build that runs directly on the robot instead of the PC, see the
[onboard installation guide](physical_t2_onboard.md).

1. Identify the installation target with `dpkg --print-architecture` and `python3 --version`. The WSL PC can be AMD64 even when a separate onboard target is ARM64.
2. Copy the source, local Debian dependencies, compatible Python wheels, model files, policies and fixtures onto the offline PC. For a dashboard install, also transfer the built frontend or a complete local npm cache that matches the lockfile.
3. Follow the [offline physical T2 procedure](physical_t2_offline.md) for the local apt dry run, Debian installation and ROS build. Use `apt-get --no-download` for the installation from the local bundle.
4. For each Python runtime, resolve wheels first using `pip install --dry-run --no-index --find-links /absolute/path/to/wheels -r requirements.txt`. Install with the same options after the dry run succeeds. A successful wheel resolution covers dependencies in that requirements file. Model files are a separate part of the deployment.
5. Build the overlay and launch with the locally installed assets. A wired connection to the robot is sufficient for the ROS and SDK network traffic when the network settings match. Follow the [physical connection guide](physical_t2.md) to discover the camera ROS domain and configure the SDK DDS domain and network interface.

## 3. Run a workflow

Run each command below from a separate WSL host terminal after the build in section 1. Start the dashboard using [the Docker guide](../../docker/BUILD_AND_RUN_GUIDE.md#fake-camera-video-and-dashboard). For available launch arguments, append `--show-args` after the launch filename.

### Gazebo SLAM cart

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_slam simulation.launch.py gazebo_gui:=true rviz:=true keyboard:=true'
```

Gazebo and RViz require a working WSLg display. The cart is a simulation; its keyboard control requires focus in the Gazebo window.

### Physical RGB-D mapping

Connect the robot and confirm its camera, TF, and odometry topics first. Match the robot's ROS domain and network settings in `compose.yaml` before starting a physical launch. Check the arguments and run the physical launch in the container:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_slam physical_robot.launch.py --show-args'
```

See the [physical connection guide](physical_t2.md) for the sensor and SDK prerequisites.

### Perception

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception fake_camera.launch.py'
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception fake_camera_object_detection.launch.py'
```

Run those examples separately. Object detection requires the selected weights and Python runtime. For face recognition, use the [Docker face demo steps](face_recognition.md#current-docker-workspace-and-video-demo); the demo video and YuNet/SFace models must be supplied. For pose, use the [pose guide](human_pose.md). For OCR, inspect the `ocr_perception.launch.py` arguments and stage a PaddleOCR runtime if the image's Python environments do not contain it.

### Retargeting and walking

List launch arguments before running BVH retargeting. Supply an actual BVH clip, robot XML model, and a Python interpreter with MuJoCo:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_retarget bvh_retarget.launch.py --show-args'
```

Walking scripts may require a separate policy checkout, simulator assets and hardware access. See the [walking guide](mujoco_walking.md) before running them in this container.

## 4. Confirm the results

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 node list && ros2 topic list -t'
```
