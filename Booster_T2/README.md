# Booster T2 workspace

Start with the [whole-project guide](docs/project_guide.md),
[ROS package and topic reference](docs/ros_packages_and_topics.md), and
[dashboard guide](docs/dashboard_guide.md).

See the [physical T2 bring-up guide](docs/physical_t2.md) for robot network setup,
receive-only checks, and live RGB-D mapping. For an isolated PC, use the
[offline package guide](docs/physical_t2_offline.md). The
[SLAM package guide](ros2_ws/src/booster_t2_slam/README.md) covers the shared
RTAB-Map launch, Gazebo sensor validation, and map loading.

## Build the workspace

```bash
# From the repository root, build the core library required by the ROS bridge.
cmake -S Booster_T2 -B Booster_T2/build
cmake --build Booster_T2/build --target booster_t2_core

# Build the shared ROS 2 workspace on Kilted.
cd Booster_T2/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build --symlink-install
```

All ROS perception nodes now live in `booster_t2_perception`. For example, run
`ros2 launch booster_t2_perception object_detection.launch.py` after sourcing the
workspace overlay. The former humanoid camera launch files use the image-sequence
profile. For direct execution, use
`ros2 run booster_t2_perception image_sequence_camera_node`.
Perception tools that write logs default to the `perception` subdirectory of the
ROS log directory.

The offline camera launch files read sample images from the installed package.
The OCR node loads the bundled PP-OCRv5 mobile models from the package. The
source assets are under `booster_t2_perception/offline_pkg/05_MODELS`.
The offline YOLO launch uses the bundled YOLOv8n checkpoint when no YOLO11n
offline model is available. To select a specific checkpoint, pass
`model_path:=/path/to/model.pt` when launching.

# Start the bridge and teleop nodes, then the dashboard:

```bash
# From the repository root
cd Booster_T2/ros2_ws

source /opt/ros/humble/setup.bash
source install/setup.bash

export ROS_DOMAIN_ID=20
export ROS_LOCALHOST_ONLY=0

export BOOSTER_IFACE="eth0"
export BOOSTER_SDK_DOMAIN=0

echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
echo "BOOSTER_SDK_DOMAIN=$BOOSTER_SDK_DOMAIN"
echo "BOOSTER_IFACE=$BOOSTER_IFACE"

ip addr show "$BOOSTER_IFACE"

ros2 run booster_t2_ros_bridge booster_t2_teleop_node \
  --ros-args \
  -p sdk_backend_enabled:=true \
  -p physical_execution_enabled:=true \
  -p sdk_domain_id:="$BOOSTER_SDK_DOMAIN" \
  -p sdk_network_interface:="$BOOSTER_IFACE"


# In a separate shell, from the repository root
cd Booster_T2/dashboard && ./scripts/start_dashboard.sh --ros
```
```
# Load ROS 2 and the overlay built above (needed in every new shell).
# Status bridge: publishes /booster_t2/bridge/status and /booster_t2/bridge/capabilities
# (every publish_period_ms, default 500 ms) and serves /booster_t2/bridge/get_status.
# Teleop bridge: listens on /booster_t2/teleop/cmd_vel, /deadman and /execute_enable,
# reports on /booster_t2/teleop/status, and stops the robot if no command arrives
# within watchdog_ms (default 500 ms).
# Dashboard (FastAPI + built frontend) at http://127.0.0.1:8000.
# --ros connects to ROS; without it the dashboard runs in mock mode.
# The script also starts the two nodes above if they are not already running.
```

Teleop accepts requests while Booster T2 is offline if the local ROS runtime
and command path are running. Robot telemetry still shows OFFLINE/STALE.
The SDK transport initializes without waiting for robot discovery; SDK RPCs
report errors/timeouts when the robot cannot respond. Offline acceptance does
not mean the robot executed a command. With `physical_execution_enabled:=true` (as above), teleop sends SDK commands when the deadman and execution request are held.


In `--ros` mode, the dashboard launcher also starts `booster_t2_actions_node`.
Motions → Execute sends an approved action through `/booster_t2/actions/rpc`
to the official `B1LocoClient` on `BOOSTER_SDK_DOMAIN` and `BOOSTER_IFACE`.
The local ROS domain can differ from the SDK domain. SDK acknowledgement is
shown as ACKNOWLEDGED; completion is not reported by the SDK. Timeouts and
robot refusals are shown without claiming success. Mock mode sends no SDK commands.

After updating the action bridge, rebuild and restart the dashboard and any
previously started teleop/action nodes:

```bash
# From the repository root
cd Booster_T2/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select booster_t2_ros_bridge --symlink-install
source install/setup.bash
export BOOSTER_IFACE=eth0
export BOOSTER_SDK_DOMAIN=0
cd ../dashboard
./scripts/start_dashboard.sh --ros
```

Gripper actions require an installed compatible gripper. Dexterous-hand actions
use the Inspire six-axis profile (type 0); open = 1000, close = 350, and custom
grasp interpolates between them. Other hand models need their own profiles.
Custom trajectory load/activate/unload remain unavailable until a trajectory
artifact and its ID are configured. Unsupported T2 APIs remain unavailable.

## Gazebo RGB-D mapping on ROS 2 Kilted

The [rectangular corridor demo](docs/gazebo_corridor.md) adds a wheeled T2
camera cart, desks, benches, portraits, and AprilTags. It builds an RGB-D
map on one circuit, then uses Nav2 to plan and follow a new route.

The Gazebo scene uses a camera rig at the Booster T2 head camera's nominal
height of 1.362322 m, calculated from the URDF with all joints at zero. The
camera points about 35° below horizontal. Its resolution and field of view
are simulation settings. After an eight-second hold, the rig follows one
48-second circuit at fixed height, revisits the starting view, and stops.

Install Gazebo Ionic and the ROS bridge with `sudo apt install ros-kilted-ros-gz`.
Then build and run from the repository root.

```bash
cd Booster_T2/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_slam
source install/setup.bash

export ROS_DOMAIN_ID=123 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
mkdir -p "$HOME/.ros"
ros2 launch booster_t2_slam gazebo_rgbd_mapping.launch.py \
  database_path:="$HOME/.ros/booster_t2_gazebo_$(date +%Y%m%d_%H%M%S).db"
```

Add `gazebo_gui:=true rviz:=true` to watch the orange camera rig move through
the room in Gazebo while RViz shows its RGB image, depth image, visual odometry,
and the 3D map. Add `move_camera:=false` to inspect the camera streams with the
rig stationary. In a second shell, source the same setup files and set the same
ROS environment before checking the streams.

```bash
ros2 topic echo /clock --once
ros2 topic echo /boostercamera/head/rgb/camera_info --once
ros2 topic hz /boostercamera/head/rgb
ros2 topic hz /boostercamera/head/depth
ros2 run tf2_ros tf2_echo camera_link camera_optical_frame
```

During a moving run, check `/rtabmap/odom` for visual tracking,
`/rtabmap/mapData` for the map graph, `/rtabmap/cloud_map` for the 3D map,
and `/rtabmap/info` for
`loop_closure_id` when the rig revisits the starting view.
`/boostercamera/head/rgb`, depth, and camera info use exact timestamp
synchronization in this launch.
`/booster_rgbd/ground_truth` publishes the simulated rig pose separately
from TF and the RTAB-Map odometry input. Align the initial poses before
comparing the estimated trajectory with Gazebo ground truth.

### Map the room with six-degree-of-freedom RGB-D SLAM

Use `six_dof:=true` to run the Gazebo room survey with a camera that varies
height, roll, and pitch as it travels. RTAB-Map tracks `camera_link` from the
RGB-D stream and publishes the colored 3D scene on `/rtabmap/cloud_map`.
Gazebo's reference pose remains on `/booster_rgbd/ground_truth` for comparison.
The dedicated camera survey runs with Nav2 disabled.

```bash
cd "$HOME/booster_t2_merged/Booster_T2/ros2_ws"
source .gazebo-runtime/setup.bash
source install/local_setup.bash
mkdir -p "$HOME/.ros"
database="$HOME/.ros/booster_t2_6dof_$(date +%Y%m%d_%H%M%S).db"
ros2 launch booster_t2_slam gazebo_rgbd_mapping.launch.py \
  six_dof:=true gazebo_gui:=true rviz:=true database_path:="$database"
```

This command uses the workspace-local Gazebo runtime. For a system-wide
installation, source `/opt/ros/kilted/setup.bash` and `install/setup.bash`.
After **Camera circuit complete**, press Ctrl+C to save the database. Export
the colored point cloud and camera poses from the same shell:

```bash
rtabmap-export --cloud --poses_camera "$database"
```

### Plan a route on the RGB-D map

Install the planner, its NavFn plugin, and the lifecycle manager.

```bash
sudo apt install ros-kilted-nav2-planner ros-kilted-nav2-navfn-planner \
  ros-kilted-nav2-lifecycle-manager
```

Rebuild and source the SLAM package as above, then start mapping and planning
together. Use a new database so the map is built with the ground-level
`base_footprint` frame and the fixed head-camera transform.

```bash
ros2 launch booster_t2_slam gazebo_rgbd_mapping.launch.py \
  gazebo_gui:=true rviz:=true navigation:=true \
  database_path:="$HOME/.ros/booster_t2_nav_$(date +%Y%m%d_%H%M%S).db"
```

Let the camera finish its mapping circuit. In RViz, enable **SLAM occupancy
grid** and use **2D Goal Pose** to click and drag on a mapped free cell.
**Planned route** shows the path from the SLAM-estimated robot footprint.
Nav2 uses the 2D occupancy grid, inflates obstacles, and avoids unknown space.
The camera rig stays parked after the mapping circuit. The planner publishes
the path on `/rgbd_navigation/path` for inspection.

### Follow a route in Gazebo

Launch with `navigation:=true follow_path:=true gazebo_gui:=true rviz:=true`.
Wait for `Camera circuit complete`, then set a **2D Goal Pose** in mapped free
space. The Gazebo rig turns and moves along the yellow path using the SLAM
pose. It stops on arrival, loss of fresh pose or costmap data, or an obstacle
on the next step. Send a new goal to request a new plan.

```bash
ros2 topic pub --once /rgbd_navigation/cancel std_msgs/msg/Empty '{}'
```

The follower drives the fixed-height Gazebo camera rig through the simulator
pose service. Physical Booster T2 walking requires its locomotion controller
and must be validated on the robot with the live camera and existing teleop
execution controls.

## ROS 2 face recognition

For interactive camera playback, photo enrollment, and troubleshooting, see the
[face recognition guide](docs/face_recognition.md).

`face_recognition_node` reads a color image topic and compares detected faces
against local reference photos. It uses the same YuNet and SFace model files
as the dashboard. Reuse your existing copies or download them from OpenCV Zoo.
[YuNet model](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet)
· [SFace model](https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface)

Put `face_detection_yunet_2023mar.onnx` and
`face_recognition_sface_2021dec.onnx` in your model directory. Arrange
reference photos as `<gallery>/<identity>/*.jpg` or `*.png`. Use photos with
one visible face each. The node loads the gallery at startup.

From the repository root, build and launch with an OpenCV version that supports
the 2023 YuNet model. On this WSL setup, the existing OCR environment provides
OpenCV 4.10. The launch argument selects its Python while using the sourced
Kilted ROS packages.

```bash
cd Booster_T2/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_perception
source install/setup.bash

ros2 launch booster_t2_perception face_recognition.launch.py \
  python_executable:="$HOME/booster_t2_ocr_venv/bin/python" \
  models_dir:="$HOME/.local/share/booster_t2/models" \
  gallery_dir:="$HOME/.local/share/booster_t2/face_gallery" \
  camera_topic:=/camera/color/image_raw \
  playback:=true
```

Use `camera_topic:=/boostercamera/head/rgb` for the Gazebo RGB-D launch. In
another ROS terminal on the same domain, inspect
`ros2 topic echo /humanoid/perception/face_recognition`. Each JSON result
preserves the camera timestamp and frame ID and reports each face's bounds and
similarity. A result with `"name": null` means the face did not match an
enrolled identity at the default cosine similarity threshold of 0.55.

### Score facial expressions

Download `facial_expression_recognition_mobilefacenet_2022july.onnx` to your
model directory and add this argument to the face recognition launch command.
[OpenCV Zoo expression model](https://github.com/opencv/opencv_zoo/tree/main/models/facial_expression_recognition)

```bash
expression_model:="$HOME/.local/share/booster_t2/models/facial_expression_recognition_mobilefacenet_2022july.onnx"
```

Each detected face then includes an `expression` object with the leading
expression label and a numeric `score` from **0** (sadness) to **100**
(happiness). The score is `50 + 50 × (P(happy) − P(sad))`. Equal happy and
sad probabilities produce **50**, including when the model mostly predicts
another expression. The object also includes `happy_probability` and
`sad_probability`. Faces are scored even when their name is unknown. Treat
the score as an estimate of the visible expression.

## ROS 2 human pose estimation

The [33-point pose guide](docs/human_pose.md) covers the MediaPipe squat demo,
live camera input, and ROS landmark and overlay topics.

## RGB-D fastener perception

`fastener_perception_node` segments bolts, hex nuts, and flat washers into
individual instances. The package includes visual prompts prepared from the
bundled fastener photo for the official YOLOE-11s segmentation checkpoint.
[YOLOE documentation](https://docs.ultralytics.com/models/yoloe/)

Download the checkpoint once, then build and launch from the repository root.
Use the existing YOLO Python environment on WSL.

```bash
mkdir -p "$HOME/.local/share/booster_t2/models"
curl -fL https://github.com/ultralytics/assets/releases/download/v8.3.0/yoloe-11s-seg.pt \
  -o "$HOME/.local/share/booster_t2/models/yoloe-11s-seg.pt"

cd Booster_T2/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_perception
source install/setup.bash
ros2 launch booster_t2_perception fastener_perception.launch.py \
  python_executable:="$HOME/booster_t2_yolo_venv/bin/python" \
  model_path:="$HOME/.local/share/booster_t2/models/yoloe-11s-seg.pt"
```

Set `image_topic`, `depth_topic`, and `camera_info_topic` to the workcell
camera's rectified RGB, registered depth, and RGB calibration topics. The
images must share the color optical frame and resolution and have timestamps
within 30 ms. Depth can be `16UC1` in millimeters or `32FC1` in meters.
Use an overhead camera for size measurements. The reported length and width
describe the visible outline at the observed depth. Caliper measurements and
a part catalog are needed to validate nominal thread sizes.

- `/perception/fasteners/results` publishes JSON with class, confidence,
  visible length and width in millimeters, and a surface point in the
  camera frame when usable depth is available.
- `/perception/fasteners/instances` publishes a `16UC1` image. Each visible
  instance has the ID shown in the JSON. Background and ambiguous overlap
  pixels have value 0.
- `candidate_id` selects the nearest measured instance with visible
  clearance from other detected parts and the image edge. A null value
  means no instance passed those checks. Use `clearance_px` to tune the
  image-space separation filter for the camera.

For a custom bolt, nut, and washer segmentation checkpoint, pass its
`model_path` and set `prompt_embeddings:=""`. A physical sorting controller
can consume the candidate after transforming it to the robot frame and
validating the grasp. Validate the model and metric estimates against your
parts, pile conditions, and camera before using those outputs for picking.

## Preview CMU BVH motion on the T2 in MuJoCo

Copy your extracted CMU dataset into `Booster_T2/data/cmu_bvh/`. Keep its
subject folders, for example `Booster_T2/data/cmu_bvh/013/13_26.bvh`. Git
ignores this directory so large datasets can live beside the project.

For whole-body playback, the MuJoCo window includes a **CMU action categories**
panel. The preview combines the head, arms, legs, and pelvis height on one
timeline. It also applies the BVH clip's forward and sideways travel and
heading, scaled to the T2's proportions. The camera follows the robot.
It animates 22 joints and retains the model defaults for the wrists
and waist. Use `mode:=lower` to preview the legs alone. Select a category and a clip to play it automatically. Use **Pause**,
**Replay**, or **Loop** to control playback. Drag the viewport to orbit the T2
and scroll to zoom.

```bash
project="$HOME/booster_t2_merged/Booster_T2"
cd "$project/ros2_ws"
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_retarget
source install/setup.bash

ros2 launch booster_t2_retarget bvh_retarget.launch.py \
  python_executable:="$HOME/booster_t2_venv/bin/python" \
  dataset_dir:="$project/data/cmu_bvh" \
  model_path:="$project/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml" \
  mode:=whole viewer:=true loop:=true speed:=0.75
```

The browser searches subject folders recursively. Include
`cmu-mocap-index-text.txt` at the dataset root for CMU action descriptions
and categories. Descriptive filenames and folder names can also supply
categories. The included local sample IDs are `07_01` (walk), `09_01` (run),
`16_01` (jump), `13_29` (exercises including squats), and `10_01` (soccer).
[CMU motion capture library](https://mocap.cs.cmu.edu/) · [BVH conversion and index](https://github.com/una-dinosauria/cmu-mocap)

Lower-body playback moves the hips, knees, and ankles and adjusts the pelvis
height to show squats and jumps. The T2 plays the motion in place. MuJoCo applies
the poses kinematically, so the preview does not evaluate balance, ground
reaction forces, or safe execution on hardware.

For upper-body playback, start with a short waving or reaching clip. From the repository root, set
`bvh_file` to a file you copied. This WSL installation has MuJoCo in
`~/booster_t2_venv`.

```bash
project="$(pwd)/Booster_T2"
bvh_file="$project/data/cmu_bvh/013/13_26.bvh"
model="$project/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml"

cd "$project/ros2_ws"
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_retarget
source install/setup.bash

ros2 launch booster_t2_retarget bvh_retarget.launch.py \
  python_executable:="$HOME/booster_t2_venv/bin/python" \
  bvh_path:="$bvh_file" model_path:="$model" \
  viewer:=true loop:=true speed:=0.5
```

The retargeter uses the Y-up CMU skeleton. It fits both arm chains in
torso-relative coordinates and converts head orientation into T2 yaw and
pitch. The MuJoCo viewer shows a fixed-base T2 with shoulder, elbow, and
head motion. The preview enforces the model's joint ranges and limits
pose changes to 4 radians per source second to reduce abrupt jumps. Use
`viewer:=false loop:=false` for a single headless playback and inspect
`/booster_t2/retarget/joint_states` in a second ROS terminal.

This preview applies joint positions kinematically. Collision clearance,
actuator behavior, and balance need separate validation before a physical
playback.
