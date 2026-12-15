# Booster T2 RGB-D SLAM on ROS 2 Kilted

RTAB-Map receives head RGB, aligned metric depth, camera calibration
and external odometry. The shared SLAM launch uses RTAB-Map's internal
RGB-D synchronization and publishes the occupancy grid, point cloud,
pose graph and map TF. It does not start a separate visual odometry
process by default. No LiDAR, external camera, custom fusion or
navigation process is needed for this launch. A dedicated standard Gazebo
clock bridge runs on wall time so camera transport and ROS simulation time
are independent.

See the [SLAM audit](../../../docs/slam_audit.md),
[validation results](../../../docs/slam_validation.md), and
[offline physical bring-up guide](../../../docs/physical_t2_offline.md).

## Build

Use Ubuntu 24.04 and ROS 2 Kilted with the installed official RTAB-Map
ROS packages, robot_state_publisher and RViz2. The Gazebo path needs
Gazebo Ionic and a compatible ros_gz_bridge. Source the workspace-local
Gazebo runtime before building if using that installation.

```bash
cd "$HOME/booster_t2_merged/Booster_T2/ros2_ws"
source /opt/ros/kilted/setup.bash
if [ -f .gazebo-runtime/setup.bash ]; then source .gazebo-runtime/setup.bash; fi
colcon build --symlink-install --packages-select booster_t2_slam
source install/local_setup.bash
```

## Launch

The shared Gazebo validation and physical-robot launches save depth in
millimeters using RVL compression by default. This affects RTAB-Map's
stored images. The live camera topics retain their original encoding.
For a deployment that needs to preserve floating-point depth or depths
beyond the 16-bit millimeter range (about 65 m), launch with
`compact_depth:=false`.

Gazebo starts stationary on an isolated DDS domain and transport partition.
Run only one validation launch per ROS domain and Gazebo partition. Stop
the old launch with Ctrl+C and wait for it to exit before restarting.
For parallel sessions, use different values for both `ROS_DOMAIN_ID`
and `GZ_PARTITION`. The validator and benchmark for a session must use
that session's values.
The existing corridor cart supplies native wheel odometry, IMU, and
rendered RGB-D. The rig uses the T2 head joint directions, limits, and
optical mounting geometry. The wheels are a test surrogate for the
humanoid base. No autonomous driving is loaded.

```bash
export ROS_DOMAIN_ID=149
export GZ_PARTITION=t2_slam_validation
ros2 launch booster_t2_slam simulation.launch.py gazebo_gui:=true rviz:=true
```

To drive the cart during mapping, add `keyboard:=true`.

```bash
ros2 launch booster_t2_slam simulation.launch.py \
  gazebo_gui:=true rviz:=true keyboard:=true
```

Click the **Gazebo SLAM Cart Controls** window to give it keyboard focus.
Hold **↑/W** to go forward, **↓/S** to reverse, **←/A** to turn left, or
**→/D** to turn right. Forward and turn keys can be held together.
Release the keys, press **Space**, or switch focus to request a stop.
The cart decelerates using its configured acceleration limits. Use a
separate launch with keyboard control disabled for the automated benchmark.

The default cart run uses the timestamped Gazebo model pose and the articulated head TF to place the RGB-D samples in the map. Wheel odometry remains on `/odom` for comparison. Use `odometry:=tf` to use wheel TF or `odometry:=rgbd` to test visual odometry. The cart launch supplies no ICP odometry topic. The accumulated map contains only the 3D surfaces observed by the simulated camera. RViz opens with the
point cloud visible and the 2D occupancy overlay disabled because the
overlay can trigger a GLSL error on WSLg. The occupancy data is still
available on `/rtabmap/map`. Start a fresh database to rebuild a map
whose saved poses already contain tilt.

The camera renders at 544 × 448 with an approximately 89° horizontal
FOV. The default Gazebo rate is 12 Hz to keep the load manageable.
`camera_rate:=30` selects the documented camera rate for a test when
resources permit. The configured depth cutoffs approximate the upper
range of the physical sensor. Gazebo does not reproduce its full noise
or calibration characteristics.

The physical launch starts with wall time and passive interfaces.
Supply the observed camera topics and robot frame IDs. Standard
ROS `/odom`, camera calibration and the physical TF chain must be
checked against the installed firmware.

```bash
ros2 launch booster_t2_slam physical_robot.launch.py rviz:=true \
  frame_id:=base_footprint odom_frame_id:=odom
```

Choose `odometry:=tf` for external TF (default), `odometry:=topic`
for a synchronized standard `nav_msgs/msg/Odometry` input, or
`odometry:=rgbd` for the official RGB-D odometry fallback. If selecting
the fallback, give it a frame and TF chain that do not already have an
external odometry owner. Gazebo drops the native odometry TF bridge
in fallback mode. Input RGB, depth, calibration, odometry, and IMU topic
names are configurable. IMU input is off by default. Set `imu_topic`
only when the chosen RTAB-Map configuration expects it.

Localization uses a previously saved nonempty database. Back up the map
before opening it for another session. Every default mapping run has a
timestamped database filename.

```bash
ros2 launch booster_t2_slam slam.launch.py localization:=true \
  database_path:=/path/to/map.db rviz:=true
```

## Simulated inputs and TF

| ROS interface | Gazebo source |
| --- | --- |
| `/boostercamera/head/rgb`, `/boostercamera/head/depth`, `/boostercamera/head/rgb/camera_info` | Real Gazebo RGB-D sensor and generated intrinsics |
| `/odom` | Native DiffDrive wheel odometry |
| `/imu/data` | Gazebo body IMU |
| `/joint_states` | Native Gazebo joint state publisher for the two head joints |
| `/clock` | Gazebo world clock |
| `/booster_rgbd/ground_truth` | Gazebo model pose used by the default cart mapping TF |

The external TF path is:

```text
map                    RTAB-Map
└── gazebo_cart_odom   Stamped Gazebo model pose
    └── base_footprint robot_state_publisher below this frame
        └── trunk
            └── head_yaw_link
                └── head_pitch_link
                    └── head_booster_stereo_rgb_link
```

The default cart tracks the full Gazebo model attitude while retaining planar wheel odometry on `/odom`. If using the wheel TF fallback, pass `--tf-odom-frame wheel_odom` to the validator. The vendor C++ SDK's
`rt/odometer_state` and `rt/low_state` use Booster message types. A
future physical adapter must be justified by the installed firmware's
available ROS topics. Do not remap those vendor types to incompatible
standard topics.

## Outputs and checks

In RViz2, use `map` as the fixed frame. The mapping profile includes
`/rtabmap/map` and `/rtabmap/cloud_map`. The validator also checks
`/rtabmap/info`, `/rtabmap/mapGraph`, `/rtabmap/mapData`, and
`/rtabmap/localization_pose` when emitted.

Run the receive-only validator in a second shell with the same overlay
and ROS domain. The benchmark sends only native Gazebo Transport
commands within the explicitly selected partition.

```bash
ros2 run booster_t2_slam validate_slam --simulation --seconds 12
ros2 run booster_t2_slam benchmark_slam --output /tmp/t2_slam_benchmark.json
```

If the benchmark reports a clock error, check that Gazebo is playing and
compare the ROS and Gazebo clock streams. Run these checks in the same
domain and partition as the launch.

```bash
ros2 topic info /clock
timeout 6s ros2 topic echo /clock --once --qos-reliability best_effort
timeout 6s gz topic -e -t /world/booster_rgbd/clock -n 2
```

If you see repeated `TF_OLD_DATA` or backward time jumps, look for
overlapping simulation sessions. Each simulator starts at time zero,
and mixing their clocks or TF invalidates the result. The launch checks
for a running Gazebo world in the selected transport partition and for an
existing ROS clock or camera publisher in the selected domain. A Gazebo
server can survive after its ROS launch exits. Stop that server or choose
a fresh transport partition before restarting. The local lock prevents
simultaneous use of the same domain or partition by two validation launches.

A running validation launch should show one ROS clock publisher named
`slam_clock_bridge`. After updating from an older version, stop the old
launch and rebuild or re-source the validation overlay before relaunching.

Stop the simulator with Ctrl+C so RTAB-Map can save the database.
Treat the benchmark as Gazebo integration evidence. Wheel odometry is a
simulated input and robot firmware, ARM64 deployment and physical motion
remain unverified. The legacy launch files still run their existing
navigation and playback demos.
