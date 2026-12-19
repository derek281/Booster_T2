# Run Booster T2 in the offline lab

This runbook describes a **separate offline lab** with a prebuilt Jetson image or native Ubuntu ROS installation. Its `booster_t2_merged` checkout and `booster-t2-jetson:24.04` image are not the current WSL Compose environment. For this checkout, use [the Docker guide](../../docker/BUILD_AND_RUN_GUIDE.md) and [Docker scenarios](DOCKER_SCENARIOS.md). Set `T2_ROOT` to the actual transferred source path when using this offline runbook.


Build and validate the cart first. It exercises the dashboard, RGB-D SLAM,
and navigation without requiring the walking policy or the physical robot.
Then run the virtual T2, and finally connect the physical robot for stationary
mapping. The commands below assume Ubuntu 24.04 and ROS 2 Kilted.

| Workflow | Launcher | Dashboard |
| --- | --- | --- |
| Gazebo cart | `tools/run_t2_cart_dashboard.sh` | Port 8003 |
| Gazebo virtual T2 | `tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard` plus the dashboard launcher | Port 8004 |
| Physical RGB-D SLAM | `tools/run_t2_physical_dashboard.sh` | Port 8000 |
| Physical frontier exploration | `physical_exploration.launch.py` | RViz for the supervised trial |

## 1. Prepare the lab checkout

Use the [offline installation guide](physical_t2_offline.md) for local APT and
pip setup. Bring the current project, complete deb dependency set for the
target architecture, compatible Python 3.12 wheels, prebuilt
`dashboard/frontend/dist/`, and the models and datasets you plan to use. If you need to build the
frontend in the lab, use the [offline npm list and setup guide](npm_offline.md).
Follow the [Docker build guide](docker_build.md) if using the ARM64 Jetson
container. The cart and physical launcher are included in that recipe. The
virtual walking demo below also needs the separate Booster Deploy policy
checkout and display session.

### Use the prebuilt Jetson container

After completing the offline image build, use the container commands in
the [Docker run guide](docker_build.md#3-verify-the-image-and-run-the-features)
for the cart and physical dashboard. The image already includes the
dashboard backend, YOLO, pose, MuJoCo, and the Booster Python SDK
environments. The default dashboard starts with physical motion disabled.

For ROS node commands in sections 5–8, enter the container shell and
match the ROS domain of the selected camera or robot. The example
attaches to the cart's domain 203. For physical tasks, substitute the
verified physical ROS domain and use the robot's DDS settings.

```bash
docker run --pull=never --rm -it --init --network host \
  -e ROS_DOMAIN_ID=203 -v booster-tools-data:/data \
  booster-t2-jetson:24.04 bash
```

Then set the runbook paths inside the container.

```bash
export T2_ROOT=/opt/Booster_T2
source /opt/ros/kilted/setup.bash
source "$BOOSTER_ROS_INSTALL/local_setup.bash"
export T2_YOLO_PYTHON=/opt/t2-yolo/bin/python
export T2_POSE_PYTHON=/opt/t2-pose/bin/python
export T2_MUJOCO_PYTHON=/opt/t2-pose/bin/python
export T2_POSE_MODEL=/opt/t2-assets/models/pose_landmarker_lite.task
export T2_MJCF="$T2_ROOT/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml"
cd "$T2_ROOT"
```

For headless CLI sessions, use `viewer:=false` for pose or retargeting and
`exploration_rviz:=false` for route previews. BVH clips copied into the
image are under `/opt/t2-assets/datasets/`. To give a tools container access
to saved maps or captures from another container, mount that container's
named data volume at `/data`. Use `/opt/booster-sdk-python/bin/python` for
standalone Booster Python SDK programs.

### Set up a native Ubuntu terminal

Set these paths in each terminal. Adjust the root if your copy is elsewhere.

```bash
export T2_ROOT="$HOME/Booster_T2/Booster_T2"
export BOOSTER_ROS_INSTALL="$T2_ROOT/ros2_ws/install-physical"
export DASHBOARD_USE_PREBUILT=1
export YOLO_OFFLINE=true YOLO_AUTOINSTALL=false

source /opt/ros/kilted/setup.bash
source "$BOOSTER_ROS_INSTALL/local_setup.bash"
cd "$T2_ROOT"
```

If the overlay has not been built on this machine, source Kilted and build
from source after installing the offline dependencies. Use a fresh shell
for this first build and leave the second `source` above until it completes.

```bash
cmake -S "$T2_ROOT" -B "$T2_ROOT/build"
cmake --build "$T2_ROOT/build" --target booster_t2_core --parallel 2

cd "$T2_ROOT/ros2_ws"
colcon --log-base log-physical build --symlink-install \
  --build-base build-physical --install-base install-physical \
  --packages-up-to booster_t2_bringup booster_t2_retarget booster_t2_ros_bridge booster_msgs
source install-physical/local_setup.bash

for pkg in booster_t2_slam booster_t2_ros_bridge booster_t2_perception \
    booster_t2_retarget booster_t2_sim2real booster_t2_bringup; do
  ros2 pkg prefix "$pkg"
done
```

For Gazebo, also verify `ros2 pkg prefix ros_gz_bridge` and
`gz sim --versions`. Use Kilted's `ros-kilted-ros-gz` from the offline debs.
An existing WSL checkout may use its local `ros2_ws/.gazebo-runtime/setup.bash`.
The simulator launchers already source it when present. A ROS terminal used
for the simulators must match their ROS domain. Keep physical ROS discovery
on the robot's configured domain and middleware.

For perception, set paths to locally rebuilt Python environments. The
dashboard backend uses its own `dashboard/backend/.venv`.

```bash
export T2_YOLO_PYTHON="$HOME/booster_t2_yolo_venv/bin/python"
export T2_POSE_PYTHON="$HOME/.local/share/booster_t2/pose_venv/bin/python"
export T2_MUJOCO_PYTHON="$HOME/booster_t2_venv/bin/python"
export T2_POSE_MODEL="$HOME/.local/share/booster_t2/models/pose_landmarker_lite.task"
export T2_MJCF="$T2_ROOT/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml"
export DASHBOARD_PERCEPTION_PYTHON="$T2_YOLO_PYTHON"
```

Set `T2_WHEELS` to your target wheelhouse and use
`pip --no-index --only-binary=:all: --find-links "$T2_WHEELS"` to install
the requested packages. The YOLO settings above disable Ultralytics'
normal network probe and dependency auto-installation. The YOLO interpreter needs Torch, TorchVision, and
Ultralytics. The pose interpreter needs MediaPipe, and the MuJoCo interpreter
needs MuJoCo. Each interpreter used by a ROS node must import `rclpy` and
`cv_bridge` after sourcing ROS. Check the compatible local OpenCV and NumPy
versions when creating those environments. Use the paths inside the
container from the Docker build guide when running there.

## 2. Gazebo cart with SLAM and dashboard

From a terminal set up in section 1, run the following. It uses the built
overlay and starts both the simulator and its backend in domain 203.

```bash
ROS_DOMAIN_ID=203 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST \
GZ_PARTITION=t2_offline_cart GZ_IP=127.0.0.1 DASHBOARD_PORT=8003 \
BOOSTER_T2_LANDMARK_PYTHON="$T2_YOLO_PYTHON" \
bash "$T2_ROOT/tools/run_t2_cart_dashboard.sh"
```

Open `http://127.0.0.1:8003`. In **Teleoperation**, enable manual control
and drive to reveal more floor. In **Navigation**, click observed free floor
to send a goal and use **State console** to check the commanded `vx`, `vy`,
`vyaw` alongside measured velocity. Enable **Detections** in **Perception**
to see live YOLO boxes and recognized map landmarks.

On a machine without a display, set `T2_CART_GUI=false T2_CART_RVIZ=false`
before running the same launcher. Camera and map data can still appear in
the dashboard. Gazebo rendering remains a requirement for the camera feeds.

## 3. Gazebo virtual Booster T2 with SLAM and dashboard

The walking runner uses the Booster Deploy policy in MuJoCo. Gazebo
renders the corridor and publishes RGB-D images that RTAB-Map maps.
Bring the Booster Deploy source tree with
`tasks/locomotion/robots/t2/models/t2_walk.pt` and the Torch and MuJoCo
dependencies for the machine running the demo. The stock cart image does
not stage that external policy. See [the walking guide](mujoco_walking.md).

Open two terminals with the setup from section 1. Run the following shared
block in both before starting their separate processes. Use the same
settings and an available X11 or WSLg display for the Gazebo and RViz windows.

```bash
export ROS_DOMAIN_ID=150 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export GZ_PARTITION=t2_offline_walker GZ_IP=127.0.0.1 DASHBOARD_PORT=8004
export BOOSTER_DASHBOARD_SIM_DIR="$(dirname "$T2_ROOT")/.booster-runtime/dashboard-walk-150"
export BOOSTER_T2_DEPLOY_DIR="$(dirname "$T2_ROOT")/.booster-runtime/booster_deploy"
export BOOSTER_T2_WALK_PYTHON="$T2_YOLO_PYTHON"
export BOOSTER_T2_MUJOCO_PYTHON="$T2_MUJOCO_PYTHON"
```

**Terminal 1** runs the simulator and SLAM.

```bash
bash "$T2_ROOT/tools/run_t2_walk.sh" --gazebo --click-to-walk --dashboard
```

**Terminal 2** serves the dashboard from the shared runtime directory.

```bash
bash "$T2_ROOT/dashboard/scripts/start_dashboard.sh" --simulation-ros
```

Open `http://127.0.0.1:8004`. In **Simulation**, watch the robot, head
feeds, and survey progress. RViz shows the map and point clouds. For
click-to-walk, let the initial survey finish, select a free goal in
**Navigation**, and press **Start Navigation**. To use simulated frontier
exploration, restart the walker with `--explore --dashboard` in place of
`--click-to-walk --dashboard`. The walking runner prints the map database
path on exit.

## 4. Physical Booster T2 with SLAM and dashboard

Use a separate physical terminal with the section 1 setup. Connect Ethernet
and use the robot's camera ROS domain and vendor DDS settings. Clear any
simulator-only discovery override in this terminal if the vendor profile
expects LAN discovery. Verify the RGB, aligned depth, CameraInfo, and
timestamped transform to the camera. Keep the robot stationary for the
first mapping test. [Physical T2 bring-up](physical_t2.md)

```bash
unset GZ_PARTITION GZ_IP ROS_AUTOMATIC_DISCOVERY_RANGE
read -r -p 'Physical camera ROS domain ID: ' T2_ROS_DOMAIN
export ROS_DOMAIN_ID="$T2_ROS_DOMAIN"
ros2 topic list --no-daemon -t
python3 "$T2_ROOT/tools/t2_sensor_preflight.py" --timeout 20
```

The preflight uses the standard head topics. Check
`python3 "$T2_ROOT/tools/t2_sensor_preflight.py" --help` for overrides.
Once the inputs are available, start the physical dashboard and mapping.

```bash
DASHBOARD_PORT=8000 bash "$T2_ROOT/tools/run_t2_physical_dashboard.sh" \
  hardware_motion:=false
```

Open `http://127.0.0.1:8000` on the machine running the backend. The
physical dashboard starts a fresh RTAB-Map database and shows camera
and map data. The command keeps movement disabled. If using native
six-axis `/odom`, use the verified body child frame and calibrated camera
chain as described in the [body-motion setup](physical_t2.md#match-the-cart-controls-and-preserve-biped-body-motion).
Use the robot's actual topic names with `rgb_topic:=`, `depth_topic:=`
and `camera_info_topic:=` if needed.

## 5. YOLO and pose perception

### Use the dashboard

Start any one of the three camera workflows above, then enable
**Detections** and **Pose Skeletons** in **Perception**. The worker uses
`yolov8n.pt` for detections and `yolov8n-pose.pt` for dashboard pose.
Stage the latter in `$HOME/.local/share/booster_t2/models/` or point
`DASHBOARD_PERCEPTION_MODELS` to the directory containing your weights
before starting the backend. Dashboard pose and the 33-point MediaPipe
node below are separate inference paths.

### Run standalone YOLO

In a sourced terminal on the camera's ROS domain, run the installed
node with the head RGB topic. The example uses CPU. For a Gazebo camera,
set `use_sim_time:=true` in the same ROS arguments so the image freshness
check uses the simulator clock.

```bash
T2_PERCEPTION_PREFIX="$(ros2 pkg prefix booster_t2_perception)"
T2_PERCEPTION_SHARE="$T2_PERCEPTION_PREFIX/share/booster_t2_perception"
"$T2_YOLO_PYTHON" "$T2_PERCEPTION_PREFIX/lib/booster_t2_perception/yolo_node" \
  --ros-args --params-file "$T2_PERCEPTION_SHARE/config/yolo.yaml" \
  -p image_topic:=/boostercamera/head/rgb \
  -p model_path:="$T2_PERCEPTION_SHARE/models/yolov8n.pt" \
  -p device:=cpu -p half_precision:=false
```

Check `ros2 topic echo /yolo/results` and use `rqt_image_view` on
`/yolo/image` if you want the annotated stream.

### Run the 33-point pose node

Use your real or simulated head camera in the same ROS domain. On a
headless machine, use `viewer:=false` and consume the published overlay
from a separate viewer.

```bash
ros2 launch booster_t2_perception human_pose.launch.py \
  python_executable:="$T2_POSE_PYTHON" model_path:="$T2_POSE_MODEL" \
  'video_path:=' camera_topic:=/boostercamera/head/rgb viewer:=true
```

For a local demo clip, pass `video_path:=/absolute/path/to/clip.mp4` and
`camera_topic:=/pose_demo/video`. The annotated stream is
`/humanoid/perception/human_pose/overlay`. See the
[pose guide](human_pose.md) for the dual camera and MuJoCo view.

## 6. BVH retargeting in MuJoCo

Use a simulation terminal and point to the offline CMU BVH data. Keep
dataset files outside the generated ROS overlay.

```bash
read -r -e -p 'Path to a local BVH clip: ' T2_BVH
ros2 launch booster_t2_retarget bvh_retarget.launch.py \
  python_executable:="$T2_MUJOCO_PYTHON" model_path:="$T2_MJCF" \
  bvh_path:="$T2_BVH" mode:=whole viewer:=true
```

Choose `mode:=upper` or `mode:=lower` to focus on part of the body.
Use `dataset_dir:=/absolute/path/to/CMU` in place of `bvh_path:=...` to
browse local clips. The node publishes
`/booster_t2/retarget/joint_states` for preview. This workflow sends no
motor commands to the physical robot.

## 7. Sim2Real recording and shadow preview

For the running virtual walker, source the integration overlay in another
terminal and match domain 150. Use its measured simulated joint states.
You can substitute the BVH joint topic from section 6 when recording
a retarget preview. If that source uses wall time, use
`ros2 run booster_t2_sim2real capture` with `mode:=SIM` and the joint
topic as ROS parameters, leaving `use_sim_time` false.

```bash
export ROS_DOMAIN_ID=150 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
ros2 launch booster_t2_bringup full_system.launch.py mode:=SIM \
  start_simulator:=false enable_slam:=false enable_rviz:=false \
  joint_topic:=/booster_t2/gazebo/joint_states \
  motion_directory:="$HOME/.ros/booster_motions"
```

In another sourced terminal on the same domain, start recording, let the
simulator move, then save. The save service returns the JSON file path.

```bash
ros2 service call /sim2real/start_recording std_srvs/srv/Trigger '{}'
ros2 service call /sim2real/save_recording std_srvs/srv/Trigger '{}'
```

Stop the simulation recorder. Switch to the verified physical ROS domain
using the setup in section 4, and start the comparison with the physical
robot's measured joint topic. If SLAM is already running, the following
keeps it as the only mapping process.

```bash
ros2 launch booster_t2_bringup full_system.launch.py mode:=SHADOW \
  enable_slam:=false enable_rviz:=false joint_topic:=/joint_states
```

In a second physical terminal, select the saved file and preview it.
SHADOW requires fresh physical joint feedback and matching joint names
and order.

```bash
read -r -e -p 'Path returned by the save_recording service: ' T2_MOTION_FILE
ros2 param set /sim2real_motion_capture preview_file "$T2_MOTION_FILE"
ros2 service call /sim2real/preview std_srvs/srv/Trigger '{}'
ros2 topic echo /sim2real/motion_status
```

The project publishes the preview on `/sim2real/preview/joint_states`
and reports differences against physical feedback. Treat the recording as
observed motion data. The Sim2Real preview has no hardware execution path.
[Sim2Real bring-up](SIM2REAL_DEVELOPMENT_GUIDE.md)

## 8. Physical autonomous frontier exploration

Start with a route preview using a live RGB-D map. If section 4 is still
running, reuse its map. Set `base_frame:=` and `depth_topic:=` to the same
verified settings as the mapper if they differ from the defaults.

```bash
ros2 launch booster_t2_slam physical_exploration.launch.py \
  start_slam:=false hardware_motion:=false exploration_rviz:=true
```

In another physical terminal on the same domain, check the planner.

```bash
ros2 topic echo /booster_t2/autonomy/status --qos-durability transient_local
# Run this separately to inspect the planned path.
ros2 topic echo /booster_t2/autonomy/path --qos-durability transient_local
```

### Supervised powered trial

After verifying the read-only route, use the
[physical exploration checklist](physical_t2.md#supervised-hardware-trial).
Verify the vendor standing and walking-mode procedure and the robot-side
stop before arming. Use a clear level test area with the calibrated head
camera facing forward. Stop the physical dashboard launcher and the
preview explorer before using the standalone bridge. Keep all terminals
on the same verified physical ROS domain.
[Booster T2 safety instructions](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)

**Terminal 1** starts standalone mapping and frontier navigation. This
example uses RGB-D odometry. Supply the verified tracking frame if it
differs from the default.

```bash
ros2 launch booster_t2_slam physical_exploration.launch.py \
  start_slam:=true odometry:=rgbd hardware_motion:=true exploration_rviz:=true
```

**Terminal 2** starts the SDK bridge using the verified SDK interface and
DDS domain. This SDK domain is configured independently from the ROS
camera domain.

```bash
read -r -p 'Robot Ethernet interface: ' T2_SDK_INTERFACE
read -r -p 'Verified Booster SDK DDS domain ID: ' T2_SDK_DOMAIN
ros2 run booster_t2_ros_bridge booster_t2_teleop_node --ros-args \
  -p sdk_backend_enabled:=true -p physical_execution_enabled:=true \
  -p sdk_network_interface:="${T2_SDK_INTERFACE:?}" -p sdk_domain_id:="${T2_SDK_DOMAIN:?}"
```

**Terminal 3** checks command ownership and opens the permit window.
Confirm that `physical_frontier` is the sole velocity publisher and the
SDK bridge is subscribed before using the hold button.

```bash
ros2 topic info -v /booster_t2/teleop/cmd_vel
ros2 run booster_t2_slam autonomy_permit
```

Start with a short supervised hold. Release to stop. The front-depth
guard is intended for level-floor commissioning. Walking performance and
obstacle handling still need validation on the physical robot.

## 9. Common offline checks

- **Dashboard missing.** Check `dashboard/frontend/dist/index.html`, the
  backend venv, and the selected port with `ss -ltnp`. If another dashboard
  is running, stop it in its own terminal or select another port.
- **Camera or map missing.** Compare ROS domains in both terminals. Check
  `ros2 topic list --no-daemon -t`, then inspect the publishers on the
  camera topics and `/rtabmap/map`. Inspect `/clock` for simulation and camera
  timestamps and TF for both modes.
- **Inference unavailable.** Confirm the desired interpreter can import its
  inference library and see the exact local model file. Rebuild missing
  environments from the offline wheelhouse.
- **Virtual T2 dashboard waiting.** Check the walker and dashboard share
  `BOOSTER_DASHBOARD_SIM_DIR`, and that the Gazebo and RViz windows are open.
- **Explorer waiting.** Read `/booster_t2/autonomy/status` for the reason.
  Check fresh map, TF, depth and known-free clearance before a motion trial.
