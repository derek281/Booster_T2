# Gazebo corridor mapping and navigation

The corridor has a 12 × 8 m rectangular centerline around a central block and
four side passages. The world spans about 29 × 25 m before the ground border.
The south, east, and north passages each make two turns before their terminal
exhibits come into view. The west sports passage makes three turns after
the cart enters it.
Walls, desks, benches, and storage crates have physical collision geometry.
A differential-drive cart carries the RGB-D camera 1.362322 m above the floor,
at the Booster T2's nominal head camera height.

Three freestanding barriers block the original centerline on the south,
east, and north sides. The survey follows preset detours around them, and Nav2
uses the mapped obstacle positions. In the west passage, the cart drives
through the first section's 1.50 m wide doorway with 1.95 m of vertical
clearance and a 5.5 cm ramped threshold. It pauses in the second section
to view a football, a volleyball, and a basketball. After the third turn
it stops at a desk that spans the passage and turns back. The corridor floor
and walls continue beyond the desk, with space visible above its desktop.

| Side | Dead-end exhibit |
|---|---|
| South | Two workbenches with bolts, nuts, and washers in three scales |
| East | A portrait of the first person from the face demo |
| North | A portrait of the second person from the face demo |
| West | A three-ball display and a desk blocking the continuing passage |

The loop also has three fictional expression portraits. The loop and side
passages have six AprilTag landmarks in total.

For the walking T2 variant, see [the five-step staircase course](mujoco_walking.md#cross-a-five-step-staircase-in-gazebo).

## Run the corridor demo

For a system-wide Gazebo Ionic and Nav2 installation on ROS 2 Kilted, run:

```bash
sudo apt install ros-kilted-ros-gz ros-kilted-nav2-planner \
  ros-kilted-nav2-navfn-planner ros-kilted-nav2-lifecycle-manager
```

```bash
cd "$HOME/booster_t2_merged/Booster_T2/ros2_ws"
source /opt/ros/kilted/setup.bash
colcon build --base-paths src --symlink-install --packages-select booster_t2_slam
source install/setup.bash
```

If the workspace has a local Gazebo runtime, source it before loading the
workspace instead. The packages live in `ros2_ws/.gazebo-runtime` and persist
across WSL restarts.

```bash
cd "$HOME/booster_t2_merged/Booster_T2/ros2_ws"
source .gazebo-runtime/setup.bash
source install/local_setup.bash
```

Once the environment is loaded, start Gazebo and RViz in the same terminal:

```bash
ros2 launch booster_t2_slam gazebo_corridor.launch.py \
  gazebo_gui:=true rviz:=true \
  database_path:="$HOME/.ros/booster_t2_corridor_$(date +%Y%m%d_%H%M%S).db"
```

Use `gz sim --versions`, `ros2 pkg prefix ros_gz_bridge`, and
`ros2 pkg prefix nav2_planner` to check the runtime. If an existing
`install/setup.bash` still tries to source an old prefix from `/tmp`, open a
fresh terminal and rebuild with just `/opt/ros/kilted/setup.bash` sourced, as
shown above. Then load the runtime and workspace for the demo.

### Use six-degree-of-freedom SLAM in the corridor

Add `six_dof:=true` to the launch command and use a new database. In this
mode the odometry combines wheel travel with all three IMU orientation axes
and estimates elevation as the cart crosses the threshold. RTAB-Map can
register the RGB-D map in six degrees of freedom. RViz shows the 3D map
and the 2D occupancy grid that Nav2 uses for ground navigation.

The corridor uses the simulated wheel/IMU estimate as the motion input. The
separate room demo estimates motion from the RGB-D camera.

1. The cart follows a scripted survey circuit, drives into each branch, and
   pauses facing the exhibit. Gazebo ground truth guides this first pass.
   By default, RTAB-Map uses wheel travel and simulated IMU heading for motion between
   RGB-D frames. It builds the occupancy grid from the camera and restricts
   loop-closure candidates to nearby poses with similar headings so distant
   look-alike passages stay distinct. The full survey takes several minutes
   in real time.
2. At **Corridor survey complete**, the cart stops at the start and requests
   a Nav2 route to a waypoint it recorded in the SLAM map.
3. Nav2 plans around the central block. The cart follows that path using
   the SLAM transform and the inflated costmap, then stops within its waypoint
   tolerance. If the costmap blocks its next step, the cart stops and can
   request up to two new plans for the same goal. RViz shows **SLAM occupancy
   grid** and **Planned route**.

Use `auto_navigate:=false` to keep the automatic survey and choose your
own **2D Goal Pose** in RViz. To move the cart manually during mapping, use
`survey:=false` and publish velocity commands on `/booster_corridor/cmd_vel`.
Send a zero `Twist` when you finish driving. To cancel a planned route:

```bash
ros2 topic pub --once /rgbd_navigation/cancel std_msgs/msg/Empty '{}'
```

## Preview the Booster T2 model in Gazebo

From the repository root, run:

```bash
source Booster_T2/ros2_ws/.gazebo-runtime/setup.bash
python3 Booster_T2/tools/run_t2_gazebo_preview.py
```

The preview places the 31-joint T2 in a fixed standing pose in the corridor.
The preview runs separately from the wheeled SLAM and Nav2 demo. To run the
T2's walking policy under physics, see the [MuJoCo walking guide](mujoco_walking.md).

## Inspect what the robot sees

| Topic | Output |
|---|---|
| `/boostercamera/head/rgb` and `/boostercamera/head/depth` | Aligned camera streams |
| `/booster_corridor/apriltags` | Detected tag IDs and their image corners |
| `/rtabmap/map` | RGB-D occupancy grid |
| `/rgbd_navigation/path` | Nav2's planned route |
| `/booster_corridor/odom` | Wheel travel with IMU heading |
| `/booster_corridor/wheel_odom` and `/booster_corridor/imu` | Raw simulated motion inputs |

The tag observer reports image detections. The workbench objects and the
sports balls are visual simulation targets. The demo runs RGB-D SLAM and occupancy
mapping. A new database path starts a fresh map.

## Portrait textures

To show the two people from the face demo, place two reference PNGs from that
demo in the local Gazebo resource directory:

```text
$HOME/.local/share/booster_t2/face_video_demo/corridor_assets/
└── corridor_demo_portraits/
    ├── person-1.png
    └── person-2.png
```

Use `portrait_assets:=/path/to/corridor_assets` to point Gazebo at a different
resource directory with the same layout. The original demo photos are local
assets. The other three portrait textures ship with the project.

The built-in ImageGen tool created fictional, front-facing, photorealistic
head-and-shoulders portraits with even light, natural skin texture, and room
around each face. The prompts used these subjects:

- Cheerful East Asian man, short neat dark hair, broad open smile, teal shirt,
  muted blue background.
- Sad Southeast Asian man, slightly wavy black hair, downturned mouth and
  drawn eyebrows, burgundy shirt, muted sand background.
- Surprised East Asian man, closely cropped hair, raised eyebrows and
  slightly open mouth, dark mustard shirt, muted slate background.

The scene uses the three `portrait-*.png` textures in
[`booster_t2_slam/models/corridor_textures/`](../ros2_ws/src/booster_t2_slam/models/corridor_textures/).

Update the geometry and survey together by editing
[`generate_gazebo_corridor.py`](../tools/generate_gazebo_corridor.py) and
running it with Python 3. Rebuild `booster_t2_slam` before launching again.
