# Physical Booster T2 bring-up

This is a **native Ubuntu commissioning procedure**. The current WSL host has ROS Kilted inside Docker, so host `source /opt/ros/kilted/setup.bash` commands below require a separate native ROS installation. For Jetson Docker deployment, use [the deployment guide](PHYSICAL_ROBOT_DEPLOYMENT.md). Replace any example checkout path with the actual repository location.


If the PC and robot are isolated from the internet, follow the
[offline installation and bring-up guide](physical_t2_offline.md) first.

Start by running the project on your Ubuntu 24.04 / ROS 2 Kilted development
computer and connecting it to the T2 over Ethernet. The robot supplies its
camera data and SDK telemetry. The computer runs the preflight and mapping
nodes. This procedure leaves the factory controller in place and starts
with receive-only checks. The existing Gazebo and MuJoCo workflows can keep
running in their own environments.

## 1. Record the robot settings before connecting

Collect this information from the delivery documents, the Booster App, or
Booster support. Save it in a local commissioning record.

| Setting | What to record |
| --- | --- |
| Robot | T2 variant, robot software and firmware versions, installed head camera and optional hands |
| Ethernet | Robot IP address, network prefix, and development computer IP address to use |
| ROS 2 | Robot's camera ROS domain ID, middleware, and any supplied DDS profile |
| C++ SDK | SDK release supported by the firmware, SDK DDS domain ID, and reachable host Ethernet interface |
| Operator controls | The supplied controller and the documented stop and recovery procedure for this firmware |

The camera ROS domain and SDK DDS domain serve different parts of this
project. Enter each value from the robot configuration. The SDK manual
shows domain 0 in its examples. The robot may use a different value.
The CMake build selects the vendored x86-64 or ARM64 SDK archive from
the target architecture. ARM64 and firmware compatibility still need
onboard validation.

[Booster C++ SDK quick start](https://docs.booster.tech/docs/developer-guide/cpp/quick-start/) · [SDK and firmware changelog](https://docs.booster.tech/docs/developer-guide/cpp/changelog/)

## 2. Prepare the T2 and connect Ethernet

1. Read the product manual's startup and shutdown procedures. Power on
   the T2 in the supported position and let it finish initializing while
   still. Use the orientation and support described in the manual.
2. Plug an Ethernet cable into the T2 and the development computer.
   Apply the host IP and prefix supplied for your robot to that wired
   adapter. The manual's example uses host `192.168.10.10/24` and T2
   `192.168.10.102`. Use those addresses only if they match your robot.
3. Keep the T2 stationary for the connection, camera, and telemetry
   checks. Use the supplied controller for any later powered movement.

[Booster T2 quick start](https://docs.booster.tech/docs/product-manual/t2/getting-started/quick-start/) · [Wired terminal connection](https://docs.booster.tech/docs/product-manual/t2/basic-operations/terminal-connection/) · [T2 safety instructions](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)

Open a fresh terminal on the development computer. Start at the repository
root and check the route from the same Linux environment that will run ROS.

```bash
cd "$HOME/Booster_T2"
git status -sb
git rev-parse --short HEAD
uname -m
ip -br addr

read -r -p "Robot Ethernet IP: " T2_IP
ip route get "$T2_IP"
ping -c 3 "$T2_IP"
```

Read the `dev` and `src` fields from `ip route get`. They identify the
interface and source IP that Linux will use for the robot. For WSL, also
check the Windows wired adapter configuration. IP reachability and DDS
discovery are separate checks. If Windows reaches the robot but WSL cannot
discover its ROS topics after the configuration below, use native Ubuntu on
the robot network or a WSL network configuration that supports your DDS setup.

## 3. Prepare ROS 2 and the project on the computer

Use the repository's Kilted setup on the development computer. If Kilted is
already installed, source it and check the tools. The following first block
runs on the development computer.

```bash
source /opt/ros/kilted/setup.bash
printf 'ROS distribution: %s\n' "$ROS_DISTRO"
command -v ros2 cmake colcon
dpkg-query -W ros-kilted-rtabmap-launch ros-kilted-rtabmap-slam ros-kilted-rviz2
```

In the isolated lab, follow [the local APT setup](physical_t2_offline.md#2-set-up-apt-for-a-large-offline-bundle)
before building. The command below is for a connected staging computer
with the Kilted APT repository configured.

```bash
sudo apt install build-essential cmake python3-colcon-common-extensions \
  ros-kilted-rtabmap-ros ros-kilted-rviz2 ros-kilted-tf2-ros
```

For this project's first connection, use the SDK bundled with the
checkout. Build the receive-only probe and a separate ROS overlay from
the repository root. The overlay contains the mapping launch and C++ ROS
bridge for later integration. Building the bridge does not start it.

```bash
cmake -S Booster_T2 -B Booster_T2/build
cmake --build Booster_T2/build --target booster_t2_core booster_real_readonly_probe

cd Booster_T2/ros2_ws
colcon --log-base log-physical build --symlink-install \
  --build-base build-physical --install-base install-physical \
  --packages-up-to booster_t2_slam booster_t2_ros_bridge
source install-physical/local_setup.bash
ros2 pkg prefix booster_t2_slam
ros2 pkg prefix booster_t2_ros_bridge
```

The C++ bridge expects the core library under `Booster_T2/build`.
If CMake reports a missing SDK archive or a cached path from another
computer, check the SDK checkout and rebuild for your current computer
with a local build directory. If ROS package prefixes point to a stale
simulation overlay, open a fresh terminal and source Kilted and
`install-physical/local_setup.bash` in that order. Keep any Gazebo local
runtime in the simulation shell.

## 4. Configure discovery in the hardware terminal

Enter the three settings from step 1. Use the Linux interface confirmed by
`ip route get` for `BOOSTER_IFACE`. In each additional hardware terminal,
source Kilted and the hardware overlay and repeat this environment setup.

```bash
read -r -p "Robot camera ROS domain ID: " ROS_DOMAIN_ID
read -r -p "Booster C++ SDK DDS domain ID: " BOOSTER_SDK_DOMAIN
read -r -p "Linux Ethernet interface used for the robot: " BOOSTER_IFACE
export ROS_DOMAIN_ID BOOSTER_SDK_DOMAIN BOOSTER_IFACE
ip -br addr show dev "$BOOSTER_IFACE"

printf 'ROS discovery range: %s\n' "${ROS_AUTOMATIC_DISCOVERY_RANGE:-default}"
printf 'ROS localhost-only: %s\n' "${ROS_LOCALHOST_ONLY:-unset}"
printf 'ROS middleware: %s\n' "${RMW_IMPLEMENTATION:-default}"
```

Apply any middleware settings and DDS profile supplied by Booster. For a
Fast DDS profile, source the supplied setup and select
`RMW_IMPLEMENTATION=rmw_fastrtps_cpp` if required. If your simulation
shell used `LOCALHOST`, remove that inherited restriction in the physical
terminal when the robot profile calls for discovery over the network.

```bash
# For subnet discovery, when consistent with the supplied robot profile
unset ROS_LOCALHOST_ONLY
export ROS_AUTOMATIC_DISCOVERY_RANGE=SUBNET

ros2 topic list --no-daemon -t
```

**Pass** when the ROS graph shows the expected robot camera streams.
A list containing only `/rosout` and `/parameter_events` means the ROS
command ran, but discovery of the robot still needs attention. Check the
Ethernet route, ROS domain, middleware, DDS profile, and any firewall or
WSL discovery restrictions. A successful ping alone is insufficient.

[Booster camera hardware and discovery instructions](https://docs.booster.tech/docs/developer-guide/cpp/low-level-topics/cameras/t2/camera-hardware/)

## 5. Validate the head RGB-D camera without motion

In the hardware terminal, use `ros2 topic list --no-daemon -t` to identify
the head color and aligned depth topics (`sensor_msgs/msg/Image`) and
their calibration topic (`sensor_msgs/msg/CameraInfo`). Use the three
topics from the same head-camera setup. The project's default names are
`/boostercamera/head/rgb`, `/boostercamera/head/depth`, and
`/boostercamera/head/rgb/camera_info`. The camera preflight accepts
overrides for all three.

Run from `$HOME/Booster_T2/Booster_T2`:

```bash
read -r -p "Head RGB topic: " T2_RGB_TOPIC
read -r -p "Head aligned depth topic: " T2_DEPTH_TOPIC
read -r -p "Head RGB camera calibration topic: " T2_CAMERA_INFO_TOPIC
export T2_RGB_TOPIC T2_DEPTH_TOPIC T2_CAMERA_INFO_TOPIC

ros2 topic info -v "$T2_RGB_TOPIC"
ros2 topic info -v "$T2_DEPTH_TOPIC"
ros2 topic info -v "$T2_CAMERA_INFO_TOPIC"

python3 tools/t2_sensor_preflight.py --timeout 20 \
  --rgb-topic "$T2_RGB_TOPIC" \
  --depth-topic "$T2_DEPTH_TOPIC" \
  --camera-info-topic "$T2_CAMERA_INFO_TOPIC"
```

**Pass** when all three lines say `PASS`. Record the frame IDs and
dimensions from the output. The preflight proves samples arrived and
passed basic checks. Check the timestamps, alignment, and framing before
mapping. The commands below print only the headers.

```bash
ros2 topic echo "$T2_RGB_TOPIC" --once --field header --qos-reliability best_effort
ros2 topic echo "$T2_DEPTH_TOPIC" --once --field header --qos-reliability best_effort
ros2 topic echo "$T2_CAMERA_INFO_TOPIC" --once --field header --qos-reliability best_effort
```

If depth is missing or the image and calibration are from different
cameras, verify the streams enabled on your T2. If the image timestamps
are far apart or come from a different clock, resolve that before SLAM.
If the robot provides different RGB and depth frame IDs, verify the
corresponding camera TF before launching mapping.

## 6. Validate C++ SDK telemetry without motion

From `$HOME/Booster_T2/Booster_T2`, run the probe on the
interface and SDK domain entered in step 4.

```bash
./build/booster_real_readonly_probe \
  "${BOOSTER_IFACE:?Set the robot network interface}" \
  "${BOOSTER_SDK_DOMAIN:?Set the robot SDK domain}" 10
```

Check `dds_writer_detected=1`, `low_state_received=1`,
`robot_discovered=1`, and a nonzero `low_state.count`. The probe prints
battery and odometry counters separately. A working camera alone does
not establish that SDK telemetry or locomotion services work. If the
low-state count is zero, confirm the interface, SDK domain, firmware
compatibility and expected telemetry channels before proceeding. For
later navigation, odometry needs its own acceptance test.

## 7. Start live RGB-D mapping

Choose a verified tracking frame with X forward and Z up, for example a
camera body frame or the robot base if the robot publishes its calibrated
transform to the head camera. The RGB image header identifies the optical
frame. Confirm the TF connection from your tracking frame to that optical
frame with `ros2 run tf2_ros tf2_echo TRACKING_FRAME OPTICAL_FRAME`, using
the actual names. Use the camera calibration and robot geometry supplied
with your T2 to establish any missing TF. Open RViz2 from the hardware
terminal and keep the camera preflight topics in that shell.

```bash
cd "$HOME/Booster_T2/Booster_T2"
source /opt/ros/kilted/setup.bash
source ros2_ws/install-physical/local_setup.bash

read -r -p "Verified camera or base tracking frame: " T2_CAMERA_FRAME
mkdir -p "$HOME/.ros"
T2_DATABASE="$HOME/.ros/t2_physical_$(date +%Y%m%d_%H%M%S).db"
printf 'Mapping database: %s\n' "$T2_DATABASE"

ros2 launch booster_t2_slam rgbd_mapping.launch.py \
  use_sim_time:=false visual_odometry:=true rviz:=true \
  frame_id:="${T2_CAMERA_FRAME:?Set the measured camera frame}" \
  rgb_topic:="${T2_RGB_TOPIC:?Set the RGB topic}" \
  depth_topic:="${T2_DEPTH_TOPIC:?Set the aligned depth topic}" \
  camera_info_topic:="${T2_CAMERA_INFO_TOPIC:?Set the calibration topic}" \
  database_path:="$T2_DATABASE"
```

1. With the T2 stationary, verify the RGB view and depth and look for a
   stable camera pose. Point the camera at a textured part of the room
   using only an approved operator procedure.
2. In RViz2, set the fixed frame to `map`. If needed, add a
   **PointCloud2** display for `/rtabmap/cloud_map` and a **Map**
   display for `/rtabmap/map`. The point cloud shows observed surfaces
   in 3D. The occupancy grid is the 2D projection.
3. From a second hardware terminal on the same domain, inspect the live
   odometry and map topics. If display configuration differs on your
   installation, check the actual names using `ros2 topic list -t`.

```bash
ros2 topic info -v /rtabmap/odom
ros2 topic info -v /rtabmap/cloud_map
ros2 topic info -v /rtabmap/map
ros2 run tf2_ros tf2_echo map "$T2_CAMERA_FRAME"
```

Set `T2_CAMERA_FRAME` in that second terminal to the same verified frame
before running `tf2_echo`. Look for stable TF, fresh observations, and
map growth as an operator moves the T2 in a later supervised test.
Repeated time jumps or TF extrapolation errors need investigation.
Check for mixed simulation and hardware topics, clock alignment, and
camera or TF timestamps. For a fresh trial, stop the launch with
**Ctrl+C**, wait for RTAB-Map to save, and use a new database filename.

This launch builds a map from the camera. It publishes mapping outputs
and leaves physical motion under the operator's control.

## Preview click-to-walk on the physical map

With the camera and TF checks above complete, the following launch adds
the Nav2 planner and an RViz route display. Check that the selected
overlay can find `nav2_planner`, `nav2_navfn_planner`, and
`nav2_lifecycle_manager`. Include their matching Kilted packages and
dependencies in the offline bundle if needed. The current base frame in the
planner configuration is `base_footprint`. If your measured tracking
frame has a different name, supply a copy of
`ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml` with
`robot_base_frame` updated. Supply the verified camera topic overrides
from the previous step.

```bash
ros2 launch booster_t2_slam physical_navigation_preview.launch.py \
  frame_id:=base_footprint odometry:=tf odom_frame_id:=odom \
  rgb_topic:="$T2_RGB_TOPIC" depth_topic:="$T2_DEPTH_TOPIC" \
  camera_info_topic:="$T2_CAMERA_INFO_TOPIC" \
  database_path:="$HOME/.ros/t2_physical_preview_$(date +%Y%m%d_%H%M%S).db"
```

Use the actual odometry frame or select the RGB-D fallback when hardware
odometry is unavailable. Verify that `map` remains connected to the
tracking frame before clicking. In **2D Goal Pose**, select an observed
floor point and look for the **Route preview** path. The planner uses
observed occupancy, inflates mapped obstacles and excludes unknown
cells. The launch publishes paths only. This planner uses a 2D map and
consequently cannot verify a drop-off, determine stair traversability or
react to an obstacle before it has entered the map.

### Compensate for head motion in the map

The camera pose depends on the measured head yaw and pitch, plus any
body rotation reported by the tracking odometry and TF. Use the robot's
existing calibrated, timestamped TF when available. If a driver supplies
timestamped measured `sensor_msgs/msg/JointState` and the head chain has
no TF publisher, add these arguments:

```bash
head_urdf:=/absolute/path/to/calibrated_t2_head.urdf
head_joint_states:=/joint_states
```

Pass both assignments on the launch command line. The URDF must connect the real
tracking frame to the real optical frame. Joint names, signs and axes
must agree with the measured angles. Keep a single publisher for each
transform. The preview uses robot_state_publisher to build TF from
measured joints, which lets RTAB-Map project each observation at its
timestamp. This compensates camera pose in the map. Active head
stabilization and body attitude estimation are separate functions.
Check that the optical angle changes with the measured head while the
base is stationary. The simulated cart URDF contains a synthetic mount
offset and is intended for Gazebo.

### Match the cart controls and preserve biped body motion

The physical dashboard uses the T2 firmware's walking controller through the
C++ SDK. In Teleoperation, W/S request forward/backward body velocity and A/D
request left/right yaw. W+D combines forward velocity and right yaw. The
physical path retains the manual arm and deadman and applies lower limits.
Navigation previews a route on a click. Hold **Walk to target** to execute it.

First inspect the native odometry and joint feeds with hardware motion disabled.

```bash
source /opt/ros/kilted/setup.bash
ros2 topic info -v /odom
ros2 topic echo /odom --once --qos-reliability best_effort
ros2 topic echo /joint_states --once --qos-reliability best_effort
```

If the robot already publishes the measured body TF, use `odometry:=tf`.
If it publishes the measured six-axis body pose only as ROS Odometry, use
`odometry:=native`. Use the actual ROS message frame names in this example.

```bash
cd "$HOME/Booster_T2"
T2_ODOM_FRAME=odom
T2_BODY_FRAME=trunk
bash Booster_T2/tools/run_t2_physical_dashboard.sh \
  odometry:=native odom_topic:=/odom \
  odom_frame_id:="$T2_ODOM_FRAME" base_frame:="$T2_BODY_FRAME"
```

The native adapter preserves the sample timestamp, vertical translation and
full quaternion. RTAB-Map uses that pose together with the calibrated
timestamped body-to-camera chain. The route controller uses the horizontal
position and yaw from the same map pose. If odometry only reports planar pose,
use `odometry:=rgbd` with the measured body frame and calibrated head TF to
estimate six-axis motion from RGB-D. Planar odometry alone cannot measure trunk
height. Joint readings drive the calibrated head transforms when `head_urdf`
is supplied. Use the built-in camera TF or the URDF publisher for each link.

Check the camera chain with
`ros2 run tf2_ros tf2_echo map <head_optical_frame>`. During a recorded or
supervised walking pass, verify that the optical transform follows body height
and tilt and that a fixed wall aligns in successive point clouds. Use a fresh
map database for each odometry configuration during this comparison.

Enable **Detections** or live **Face Names** in the dashboard to add map
labels. Projection needs aligned RGB and depth, camera intrinsics, and map TF
at the depth timestamp. Detections without matching data stay in the camera
view. The label archive is written beside the RTAB-Map database as
`*.landmarks.json`.

The simulated 25 cm staircase uses five steps down, a two-meter landing,
and five steps back up. Start it with
`bash Booster_T2/tools/run_t2_walk.sh --gazebo --stairs` from the
repository root. The current gait recognizes the drop and holds at the
edge. The 6 cm variant provides a traversable simulation test. The
original wheeled cart continues to use the flat corridor.

## 8. Validate powered motion and other features in order

1. **Verify the factory controller first.** Follow Booster's preparation
   and standing procedure in a clear, level test area. Confirm that the
   operator knows and can use the stop and recovery procedure before
   sending commands through this project. Keep people and obstacles
   outside the operating area. The dashboard launcher `--ros` starts
   command-capable nodes, so use the receive-only tools above first.
2. **Repeat mapping under operator control.** Start with a short,
   supervised movement in open floor space. Check that the map stays
   aligned and that the robot stops under operator control. Keep one
   source of movement commands active at a time.
3. **Commission autonomy separately.** Verify robot base TF, odometry,
   obstacle sensing, command limits, and stop behavior when data or
   communication is lost. This project still needs a physical
   locomotion adapter and acceptance tests for click-to-walk, corridor
   survey, and person or object approach.
4. **Commission perception on the live RGB stream.** Start with
   [face recognition](face_recognition.md) and [human pose](human_pose.md)
   pointed at the verified head RGB topic. Check their outputs on the
   development computer before connecting them to any task dispatcher.
5. **Commission Revo2, speech, and whole-body control individually.** Verify
   which hands and firmware are installed, then validate feedback before
   issuing hand commands. Test speech capture and recognition end to
   end before linking it to task execution. Grasping, BVH replay, and
   stair traversal each require a suitable physical controller and
   their own validation.

[Booster T2 safety instructions](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/) · [T2 hand connection](https://docs.booster.tech/docs/developer-guide/cpp/low-level-topics/end-effectors/t2/connecting-to-a-hand/)

## 9. Decide whether to install anything onboard

Keep the development computer connected for the first hardware trials.
For a later onboard deployment, use the SSH and access procedure supplied
with the T2. Check the onboard OS and CPU architecture with
`cat /etc/os-release` and `uname -m`. If the onboard computer is ARM64,
rebuild for ARM64 with a compatible ROS 2 environment. CMake selects
the vendored ARM64 archive, which must match the robot firmware.
Confirm the supported application install location and startup procedure
with Booster before installing onboard components. Keep the vendor
controller and its services in place during initial commissioning.

Record the project commit, SDK and firmware versions, interface and
domains, camera topics and frame IDs, telemetry counters, map database
path, and results of each operator test. The first session is complete
when RGB, depth, and calibration pass, SDK low-state messages arrive,
and the live map can be saved. Keep using the [Gazebo corridor](gazebo_corridor.md)
and [MuJoCo walking demos](mujoco_walking.md) to test actions before
physical acceptance.

[Booster T2 terminal connection](https://docs.booster.tech/docs/product-manual/t2/basic-operations/terminal-connection/)

## Automatic exploration on a single level

`physical_exploration.launch.py` adds frontier exploration to the physical
RGB-D mapping launch. The explorer chooses a reachable approach to the edge
of known free space, publishes a route, and follows it while RTAB-Map extends
the map. Each candidate route is checked against the known-free footprint
clearance. If there is no reachable frontier, the robot stands. Preview
does not move the robot to observe additional space by itself.

The offline ARM64 bundle needs `python3-scipy` and its matching dependencies
in addition to the existing SLAM and C++ SDK bridge requirements. Build the
source workspace as described in the onboard installation guide. Use the
calibrated camera topics and timestamped camera-to-base TF verified earlier.

### Preview the routes

From the sourced physical ROS terminal, with the sensor graph running:

```bash
ros2 launch booster_t2_slam physical_exploration.launch.py
```

The launch starts a new mapping session unless you supply an existing
`database_path`. If RTAB-Map is already running, pass `start_slam:=false`
to avoid two mapping nodes publishing the same frames and topics. Set
`base_frame`, `depth_topic`, and `clearance_m` for the measured setup.
Adjust the camera mounting TF through the calibrated description or the
robot's existing measured transform publisher. The clearance is the radius
of the known-free area required around the base center. Use a radius that
accounts for the full walking footprint and expected localization error.

Check these topics in the same ROS domain:

```bash
ros2 topic echo /booster_t2/autonomy/status --qos-durability transient_local
ros2 topic echo /booster_t2/autonomy/path --qos-durability transient_local
ros2 topic echo /booster_t2/autonomy/preview_cmd_vel
```

In RViz, look for **Frontier exploration route** over the RGB-D map.
Watch the route change as the operator moves the robot and reveals more
space. Start the permit interface only during a supervised hardware test.
The preview mode creates no publisher on the SDK velocity command topic.

### Supervised hardware trial

The motion gate is intended for a supervised trial on a level indoor floor
with a calibrated forward-facing depth camera. Keep the head looking forward
during the trial so the front depth window stays aligned with the travel
direction. The depth gate checks only that window. Stairs, drop-offs, blind
spots and narrow gaps require different sensing and a separately validated
controller.

1. Stop other command publishers, including a ROS dashboard backend that has
   opened its teleop publishers. Use RViz to observe the test. Confirm the
   robot-side stop procedure before arming the SDK bridge.
2. Run the existing C++ teleop bridge with the measured hardware SDK
   interface and domain. Use your site's verified walking mode and physical
   execution configuration. The autonomy launch does not start or arm it.
3. Restart the exploration launch with `hardware_motion:=true`. Keep any
   existing SLAM process by also passing `start_slam:=false`. Confirm
   `ros2 topic info -v /booster_t2/teleop/cmd_vel` reports one publisher,
   the `physical_frontier` node, and the expected SDK bridge subscriber.
4. On the supervising PC's graphical session using the same ROS domain,
   run `ros2 run booster_t2_slam autonomy_permit`. Its hold button refreshes
   the autonomy permit and the bridge deadman and execute inputs. Releasing
   the button, leaving the button, or losing focus releases the permit.
5. Use a short first trial and confirm the route, motion direction, and
   response to permit release. Check that stale TF, missing depth and loss of
   command ownership each stop movement before extending the trial. A stall
   requires releasing the permit before retrying.

The explorer limits its requested forward and turn speeds and sends zero
when it gives up an active command. The SDK bridge retains its independent
execution gates and watchdog. These checks were designed for commissioning.
They do not establish collision avoidance or walking performance on a
physical Booster T2.
