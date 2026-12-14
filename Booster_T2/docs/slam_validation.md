# Booster T2 SLAM validation results

Tests used Ubuntu 24.04.5 on WSL2, ROS 2 Kilted, Gazebo Ionic 9.7.0,
RTAB-Map core 0.23.14 and RTAB-Map ROS packages 0.23.13. The cart
provided native wheel odometry. Gazebo model poses were recorded
separately as ground truth. The tests did not use MuJoCo or a physical
robot.

## Measured results

| Check | Result | Evidence |
| --- | --- | --- |
| Isolated package build | PASS | `booster_t2_slam` built with colcon in a separate overlay |
| Installed SDK archive selection | PASS on x86-64; ARM64 build NOT TESTED | The x86-64 receive-only probe compiled and linked. A CMake check selected the vendored aarch64 archive for an aarch64 target |
| Gazebo RGB, depth, CameraInfo | PASS | 544 × 448 at 12 Hz. RGB `rgb8`, depth `32FC1`. The 90th-percentile input stamp skew was 0 ms. Depth sample contained 222,530 valid measurements with a median of 1.64 m |
| Joint states, IMU, odometry, clock | PASS | Native Gazebo wheel odometry about 19.2 Hz, IMU 50 Hz, head joint states 250 Hz, clock about 250 Hz |
| TF chain | PASS | Camera TF, `wheel_odom → base_footprint`, and `map → wheel_odom` resolved. One observed writer owned each of the two odometry edges |
| Direct RTAB-Map RGB-D processing | PASS | Approximately 1.0 update/s. One RTAB-Map node, no LaserScan or LiDAR cloud subscriptions |
| Occupancy grid | PASS | 2,589 free and 327 occupied cells in the sampled localization run |
| 3D point cloud | PASS | The initial volatile subscription missed the latched cloud. The transient-local rerun received 5,653 finite points in the map frame |
| Stationary | PASS for sensor data; quantitative drift NOT TESTED | RTAB-Map processed a stationary sequence. The benchmark started its stationary record before ground truth had arrived |
| Straight movement | PASS | The first commanded straight segment moved the Gazebo base 0.632 m |
| Rotation | PASS | The first commanded turn rotated the Gazebo base 0.957 rad |
| Head yaw | PASS | Joint measured 0.400 rad; camera TF rotated 0.400 rad |
| Head pitch | PASS | Joint measured −0.200 rad; camera TF rotated 0.200 rad |
| Closed route / loop closure | WARN / NOT TESTED | The timed four-leg run did not close. It ended 1.217 m from the first matched pose. No successful loop closure is claimed |
| Map save | PASS | SQLite quick check returned `ok`; the moving benchmark database contained 63 nodes |
| Map reload and localization | PASS with warning | Reopened a copy of the database and received seven `localization_pose` messages in the final eight-second QoS check. RTAB-Map logged a word-query diagnostic while opening the database |
| RViz2 | WARN | RViz2 started and subscribed to the map and cloud. The WSL renderer logged a GLSL error for the occupancy image shader. Full visual rendering remains unverified |
| ROS simulation clock | PASS after fix | Gazebo advanced while the combined bridge stopped delivering ROS clock samples. The dedicated wall-time clock bridge completed the benchmark with one ROS `/clock` publisher |
| Camera-only sensor interruption | NOT TESTED | The clock bridge regression does not establish camera interruption recovery |
| CPU, memory | PASS as samples | RTAB-Map reported 19.1% process-average CPU and 371.3 MiB resident memory during the moving run |
| Firmware interfaces, isolated hardware deployment, ARM64 execution | NOT TESTED | No physical T2 was connected |

## Trajectory comparison

The open four-leg run matched 305 ROS pose samples to Gazebo truth by
timestamp within 120 ms. After initial-pose alignment, planar position
ATE RMSE was **0.554 m**, yaw RMSE was **31.7°**, and planar relative
position error over 1-second intervals was **0.0135 m RMSE**. The large
absolute and yaw errors are reported as measured. This run does not
establish localization accuracy for a physical T2.

## Reproduce

Source ROS 2 Kilted, the Gazebo runtime, and the built SLAM workspace.
Start `simulation.launch.py` on a dedicated `ROS_DOMAIN_ID` and
`GZ_PARTITION`, then run:

```bash
ros2 run booster_t2_slam validate_slam --simulation --seconds 12
ros2 run booster_t2_slam benchmark_slam --output /tmp/t2_slam_benchmark.json
```

On the post-fix clock regression run, the benchmark collected 584 ground-truth
samples and 375 estimates, measured zero stationary drift over the sampled
interval, and processed about 0.97 RTAB-Map updates/s. This run also did
not close its trajectory.

The validator only subscribes to data. The benchmark uses Gazebo's own
transport channels for the simulated cart and head. Run it only in the
isolated Gazebo partition and leave the physical network disconnected.
