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

## 1. Build the ROS workspace on Ubuntu 24.04 or WSL

Use a fresh Bash terminal. These examples assume the repository is under `$HOME/booster_t2_merged`. Set `T2_ROOT` to the actual checkout if it differs. The example uses a dedicated overlay so it can coexist with earlier builds.

```bash
export T2_ROOT="$HOME/booster_t2_merged/Booster_T2"
# The ROS bridge links this archive from the native build directory.
cmake -S "$T2_ROOT" -B "$T2_ROOT/build"
cmake --build "$T2_ROOT/build" --target booster_t2_core -j2

cd "$T2_ROOT/ros2_ws"
source /opt/ros/kilted/setup.bash
if [[ -f .gazebo-runtime/setup.bash ]]; then
  source .gazebo-runtime/setup.bash
fi

colcon --log-base log-project build --symlink-install \
  --build-base build-project --install-base install-project \
  --packages-select booster_interface booster_msgs booster_t2_ros_bridge \
                    booster_t2_perception booster_t2_retarget booster_t2_slam
source install-project/local_setup.bash

for pkg in booster_interface booster_msgs booster_t2_ros_bridge \
           booster_t2_perception booster_t2_retarget booster_t2_slam; do
  ros2 pkg prefix "$pkg"
done
```

The example assumes the ROS build tools and dependencies are installed. On the internet-connected staging machine, install them from the configured Ubuntu and ROS Kilted repositories. Use the package manifests with rosdep to resolve the full list.

```bash
sudo apt-get update
sudo apt-get install python3-colcon-common-extensions python3-rosdep \
  python3-venv python3-tk ros-kilted-ros-gz
# Run sudo rosdep init once on a fresh machine if rosdep has no source list.
rosdep update
rosdep install --from-paths src --ignore-src --rosdistro kilted -y
```

For Gazebo, verify `command -v gz`, `gz sim --versions` and `ros2 pkg prefix ros_gz_bridge`. Check with the same shell setup you will use for launch. The optional workspace-local `.gazebo-runtime/setup.bash` exposes the extracted packages on this WSL installation. Start from a clean shell if an old overlay refers to temporary install paths that no longer exist. Use the system ROS-compatible Python to build, and pass model-specific interpreters at runtime where the node supports them.

For the native C++ target on this checkout, ensure the matching architecture SDK archive is present under `sdk/booster_robotics_sdk`. The ROS bridge is built by colcon. If building the separate native suite and the keyboard test cannot find `booster/robot/common/robot_shared.hpp`, the local validation used an explicit include directory. From anywhere after setting `T2_ROOT`:

```bash
cmake -S "$T2_ROOT" -B "$T2_ROOT/build-project"
CPLUS_INCLUDE_PATH="$T2_ROOT/sdk/booster_robotics_sdk/include" \
  cmake --build "$T2_ROOT/build-project" -j2
```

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

The WSL environments used during validation included `$HOME/booster_t2_ocr_venv`, `$HOME/booster_t2_yolo_venv`, `$HOME/booster_t2_venv` and `$HOME/.local/share/booster_t2/pose_venv`. Check their Python executable and assets before using them. A package can build and register its ROS executables while a model or its Python dependencies are still missing. [WSL package inventory](../../WSL_PACKAGE_INVENTORY.md)

### Install on the internet-isolated PC

For a build that runs directly on the robot instead of the PC, see the
[onboard installation guide](physical_t2_onboard.md).

1. Identify the installation target with `dpkg --print-architecture` and `python3 --version`. The WSL PC can be AMD64 even when a separate onboard target is ARM64.
2. Copy the source, local Debian dependencies, compatible Python wheels, model files, policies and fixtures onto the offline PC. For a dashboard install, also transfer the built frontend or a complete local npm cache that matches the lockfile.
3. Follow the [offline physical T2 procedure](physical_t2_offline.md) for the local apt dry run, Debian installation and ROS build. Use `apt-get --no-download` for the installation from the local bundle.
4. For each Python runtime, resolve wheels first using `pip install --dry-run --no-index --find-links /absolute/path/to/wheels -r requirements.txt`. Install with the same options after the dry run succeeds. A successful wheel resolution covers dependencies in that requirements file. Model files are a separate part of the deployment.
5. Build the overlay and launch with the locally installed assets. A wired connection to the robot is sufficient for the ROS and SDK network traffic when the network settings match. Follow the [physical connection guide](physical_t2.md) to discover the camera ROS domain and configure the SDK DDS domain and network interface.

## 3. Run a workflow

### Gazebo SLAM with keyboard driving

Run this after sourcing the ROS and project overlay. Use the same domain in the terminal that inspects topics. Choose a fresh partition for each run.

```bash
export ROS_DOMAIN_ID=202
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export GZ_PARTITION="t2_cart_$(date +%Y%m%d_%H%M%S)"

ros2 launch booster_t2_slam simulation.launch.py \
  gazebo_gui:=true rviz:=true keyboard:=true \
  database_path:="$HOME/.ros/${GZ_PARTITION}.db"
```

Focus **Gazebo SLAM Cart Controls**. Use the arrow keys or WASD. Left and right turn the differential-drive cart. Releasing the keys, pressing Space, or switching focus requests a stop. The RViz window displays the accumulated point cloud. The 2D occupancy overlay starts unchecked because it triggered a WSLg shader error in local testing. `/rtabmap/map` still carries the 2D grid. Drive through the scene to increase coverage. End the launch with Ctrl+C to close the database. Use the same ROS domain and Gazebo partition for the [SLAM validator and benchmark](slam_validation.md), and leave keyboard control disabled during the automated benchmark.

### Physical RGB-D mapping

Follow the [physical and offline guides](physical_t2.md) before running mapping. Open a hardware terminal with the robot's camera ROS domain and working network discovery. A simulation terminal configured with `LOCALHOST` will only discover local traffic. Confirm the actual RGB, aligned depth and matching CameraInfo publishers. Check the base-to-camera transform at the camera timestamp. If the robot exposes `/odometer_state` as `booster_interface/msg/Odometer`, the `odom_topic` launch argument expects a standard `nav_msgs/msg/Odometry` topic. Use a valid odometry TF, a confirmed ROS odometry relay, or the RGB-D fallback described in the physical guide.

```bash
cd "$T2_ROOT"
python3 tools/t2_sensor_preflight.py --timeout 15
ros2 launch booster_t2_slam physical_robot.launch.py --show-args
```

The physical launch starts RTAB-Map with hardware time. The SLAM launch itself is passive. Movement on the real robot is a separate workflow with its own readiness checks. See [physical mapping instructions](physical_t2.md) for the launch command and frame and topic overrides.

### OCR with the local test image or a live camera

`ocr_perception.launch.py` uses the executable's default interpreter. If system Python cannot import PaddleOCR, use the OCR virtual environment explicitly. Run a project camera publisher in one terminal or verify a hardware RGB stream. Run the following in another sourced terminal on the same ROS domain:

```bash
ros2 run --prefix "$HOME/booster_t2_ocr_venv/bin/python" \
  booster_t2_perception ocr_node --ros-args \
  -p image_topic:=/boostercamera/head/rgb
```

Set `image_topic` to the actual publisher. For a local image test, use the same interpreter with `-p image_topic:=/camera/image_raw` and run the shipped `ocr_perception.launch.py` fake-camera workflow under an environment with PaddleOCR, or start `extended_camera_node` by itself:

```bash
fixture="$T2_ROOT/ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/ocr/ocr_02_bilingual.jpg"
ros2 run booster_t2_perception extended_camera_node --ros-args \
  -p mode:=image -p source:="$fixture" -p image_topic:=/camera/image_raw
```

Inspect `/ocr/results` and view `/ocr/image`. The bilingual fixture passed OCR validation with the OCR environment.

### Face, pose and BVH demos

```bash
ros2 launch booster_t2_perception face_video_demo.launch.py \
  python_executable:="$HOME/booster_t2_ocr_venv/bin/python"

ros2 launch booster_t2_perception human_pose.launch.py

ros2 launch booster_t2_retarget bvh_retarget.launch.py \
  bvh_path:="$T2_ROOT/data/cmu_bvh/009/09_01.bvh" \
  model_path:="$T2_ROOT/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml" \
  python_executable:="$HOME/booster_t2_venv/bin/python" \
  mode:=whole viewer:=true loop:=true
```

Run these separately. The face demo uses local video, models and gallery under `$HOME/.local/share/booster_t2`. Pose playback uses the installed pose interpreter and demo clip from that same data root. Copy CMU clips beneath `data/cmu_bvh/` or supply their absolute path. Use `dataset_dir` instead of `bvh_path` for the graphical lower- or whole-body clip browser. The [human pose guide](human_pose.md) includes the two-pane camera and MuJoCo demo.

### Walk, survey and build a map

Run from the repository root. The walking runner uses its own launch path and simulator process group.

```bash
cd "$T2_ROOT/.."
bash Booster_T2/tools/run_t2_walk.sh --headless
bash Booster_T2/tools/run_t2_walk.sh --gazebo --headless --landmarks
```

The first command runs the stand, forward, stop and turn sequence on a flat floor. The second surveys the corridor with Gazebo RGB-D and MuJoCo physics. The run prints the RTAB-Map database path and puts the landmark JSON beside it. The full 46-waypoint survey and the 6 cm staircase passed local validation. The 25 cm staircase was recognized and the gait held at the approach. The survey, free-space exploration, click-to-walk, dynamic desk and simulated pickup options are described in the [walking guide](mujoco_walking.md). The complete click and fetch-and-return workflows still need an end-to-end pass.

## 4. Confirm the results

```bash
ros2 node list --no-daemon
ros2 topic list --no-daemon -t
ros2 topic info -v /boostercamera/head/rgb
ros2 topic echo /boostercamera/head/rgb --field header --once --qos-reliability best_effort
ros2 topic echo /ocr/results --once --full-length
ros2 run rqt_image_view rqt_image_view
```

Use only the commands for the workflow currently running. Check the publisher count and message type before reading a topic. For an image, use image view, a header sample or a saver node. For navigation and SLAM, use the RViz displays, the database, and the sidecar files. ROS logs default to `~/.ros/log` and can be redirected with `ROS_LOG_DIR`. The [topic reference](ros_packages_and_topics.md) lists concrete viewers, files and producer locations.
