# Booster T2 RGB-D SLAM audit

Audit baseline is `dev2` at `38b1b8c`. Four uncommitted corridor/task
edits were present in `Booster_T2/tools`; this refactor keeps them intact.
The ROS workspace is `Booster_T2/ros2_ws`. Perception is
`Booster_T2/ros2_ws/src/booster_t2_perception`. The requested top-level
`perception_ws` was absent in this checkout.

## Installed environment

- Ubuntu 24.04.5, x86-64, Python 3.12.3, ROS 2 Kilted
- Gazebo Ionic 9.7.0 and `ros_gz_bridge` in the workspace-local runtime
- RTAB-Map core 0.23.14, ROS 2 packages 0.23.13, rclpy 9.1.8,
  robot_state_publisher 3.4.4, NumPy 1.26.4
- Xacro, `boosteros`, and `booster_robotics_sdk_python` were absent in
  system Python or the system ROS install checked here. The RGB-D
  pipeline does not require these packages. The intended physical
  ARM64 / JetPack configuration was unavailable for validation.

## Existing components

| File or component | Current function | Problem | Proposed action |
| --- | --- | --- | --- |
| `rgbd_mapping.launch.py` | Includes official RTAB-Map launch and produces map, cloud and TF | Defaults to visual odometry; raw inputs always pass through a separate sync process | SIMPLIFY for new entry points with configurable external odometry, mode and direct synchronization; preserve legacy defaults |
| `rgbd_odometry.launch.py` | Standalone official RGB-D odometry | Starting it alongside the mapping launch in visual mode would start two VO sources | KEEP as a diagnostic standalone launch; omit from default path |
| `camera_tf.launch.py` | ROS optical-frame rotation | Only appropriate when the parent camera link is owned elsewhere | KEEP for legacy rigs; new jointed rig uses robot_state_publisher for the complete head chain |
| `gazebo_rgbd_mapping.launch.py`, `gazebo_camera_route.py`, `booster_rgbd_room.sdf` | Scripted room rig with camera pose service and optional legacy navigation | Static head on a camera rig; default uses visual odometry despite existing external odometry paths elsewhere | KEEP legacy demo, outside the new benchmark path |
| `gazebo_corridor.launch.py`, `gazebo_corridor_odometry.py` | Cart mapping and navigation; custom wheel travel plus IMU integration publishes fused odometry and TF | Extra odometry computation, extra bridge and navigation dependencies | KEEP legacy mission; REPLACE the odometry path in the new passive profile with native Gazebo DiffDrive odometry and TF |
| `gazebo_rgbd_bridge.yaml`, `corridor_cart/model.sdf`, `booster_rgbd_corridor.sdf` | Rendered head RGB-D, IMU, native wheel odometry and ground truth | Rigid head, 640 × 480 at 12 Hz, split legacy bridges | KEEP existing assets and derive the jointed sensor rig from them for the new launch; camera and state share a bridge, with a separate wall-time clock bridge for reliability |
| `gazebo_corridor_mission.py`, `gazebo_path_follower.py`, `rgbd_navigation.launch.py`, `rgbd_navigation_goal.py`, navigation YAML and corridor survey YAML | Survey and path following | Unrelated to testing SLAM output | KEEP installed for existing demos, exclude from validation launch |
| `corridor_apriltags.py` | Maps visual tags for corridor missions | Additional semantic workload during a SLAM-only test | KEEP optional legacy feature |
| `slam_simulation.launch.py`, `rgbd_playback_node.py`, `tum_dataset.py` | Dataset playback | Dataset playback does not establish Gazebo or physical sensor compatibility | KEEP for regression checks |
| `gazebo_rgbd.rviz`, `gazebo_corridor.rviz`, `gazebo_t2_walk.rviz` | Legacy camera, route and map displays | Demo-dependent topics and viewpoints | KEEP; use a mapping-only RViz profile |
| T2 31-DOF URDF and vendor state package | Supplies head joint names, axes and SDK message definitions | Native TF ownership and upstream ROS topic availability depend on firmware | KEEP as reference; physical streams and transforms remain UNVERIFIED |
| RealSense, laser scans, ICP VO and custom EKF | No active dependency in the shared RGB-D launch | Official RTAB-Map supports them, which can obscure the selected inputs in a large launch | REMOVE from the active configuration by setting scan/ICP options false; keep the official packages intact |

## Topic and TF ownership

In the existing corridor, Gazebo publishes head images, calibration, wheel
odometry, IMU and ground truth. The custom odometry node consumes wheels and
IMU and owns `wheel_odom → base_footprint`. Separate static broadcasters
provide the rigid camera mount and optical rotation. RTAB-Map owns
`map → wheel_odom`. The legacy wheel TF channel is not bridged in that
profile. Bridging it while the custom odometry is running would duplicate
ownership of the base transform.

In the simplified Gazebo profile, Gazebo bridges the native `/odom`,
`/imu/data`, `/joint_states`, base TF, camera data and simulation clock.
Gazebo's estimator publishes `wheel_odom → base_footprint`;
robot_state_publisher publishes the simulated head chain beneath
`base_footprint`, and RTAB-Map owns `map → wheel_odom`. RTAB-Map uses
external TF by default, so it does not launch separate RGB-D odometry.
This profile uses a wheeled Gazebo sensor surrogate with the T2 head
joint geometry. It does not verify humanoid locomotion or robot-state
estimation. Ground truth is a separate comparison stream.

The local SDK and vendor ROS message definitions identify `rt/odometer_state`
as planar `Odometer` (`x`, `y`, `theta`) and `rt/low_state` as
`LowState` with embedded IMU. These are not wire-compatible with ROS
`Odometry` and `Imu`. The SDK lists `rt/joint_states`; the installed
firmware's ROS exposure, joint set, timestamps, and TF ownership are
UNVERIFIED. Booster documents head color and aligned depth. The live
head RGB/depth topics, CameraInfo name and frames remain UNVERIFIED on
this robot. Examples are configurable defaults. The passive launch
expects already-compatible ROS inputs from the robot or a separately
validated adapter and does not guess missing covariance, TF or calibration.

[Booster camera hardware](https://docs.booster.tech/docs/developer-guide/cpp/low-level-topics/cameras/t2/camera-hardware/) · [Booster motion-control topics](https://docs.booster.tech/docs/developer-guide/cpp/low-level-topics/motion-control-topics/) · [RTAB-Map ROS 2 odometry and output documentation](https://github.com/introlab/rtabmap_ros/blob/ros2/rtabmap_slam/doc/rtabmap.md)

## Refactor boundary

The implementation changes the existing `booster_t2_slam` package:
`rgbd_mapping.launch.py`, shared and passive launch wrappers, the
Gazebo simulation wrapper, simulator model assembly, ROS package setup
and dependencies, RViz configuration, and the validation entry point.
Existing navigation, perception, hand-control and SDK code remain outside
the refactor.
