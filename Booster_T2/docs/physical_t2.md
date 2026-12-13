# Physical Booster T2 bring-up

Use a fresh ROS shell for the robot. Keep the Gazebo stack in its existing shell and ROS domain. In the robot shell, use the network interface, IP configuration, ROS domain and DDS profile supplied for your robot and firmware. For WSL, the chosen network path must support DDS discovery and traffic to the robot. A successful ping only confirms IP reachability.

- [Booster C++ SDK quick start](https://docs.booster.tech/docs/developer-guide/cpp/quick-start/)
- [T2 camera hardware and streams](https://docs.booster.tech/docs/developer-guide/cpp/low-level-topics/cameras/t2/camera-hardware/)
- [T2 hand connection](https://docs.booster.tech/docs/developer-guide/cpp/low-level-topics/end-effectors/t2/connecting-to-a-hand/)
- [T2 safety instructions](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)

## Receive camera and telemetry

From the repository root, set `ROS_DOMAIN_ID`, `BOOSTER_IFACE`, and `BOOSTER_SDK_DOMAIN` from the robot configuration. Use a domain separate from any local simulation. For the Fast DDS robot profile, select `RMW_IMPLEMENTATION=rmw_fastrtps_cpp` and apply the supplied profile. Ensure that any inherited ROS discovery restrictions permit discovery over the robot network.

```bash
source /opt/ros/kilted/setup.bash
cd Booster_T2
ros2 topic list --no-daemon -t
python3 tools/t2_sensor_preflight.py
```

The preflight receives RGB, aligned depth, and camera calibration. It prints the message frame and dimensions for each stream and returns a nonzero status if a required sample is missing or invalid. Use `--rgb-topic`, `--depth-topic`, and `--camera-info-topic` to match the discovered streams. The default CameraInfo name follows this project's simulator convention. Use the robot's calibrated CameraInfo and pair it with the corresponding aligned RGB and depth streams.

The existing C++ SDK telemetry probe is also receive-only. From `Booster_T2`:

```bash
cmake -S . -B build
cmake --build build --target booster_real_readonly_probe
./build/booster_real_readonly_probe "${BOOSTER_IFACE:?Set the robot network interface}" "${BOOSTER_SDK_DOMAIN:?Set the robot SDK domain}" 10
```

## Map with the physical RGB-D camera

Build the workspace as described in the [project README](../README.md) if needed. In the same robot shell, from `Booster_T2`, set `T2_RGB_TOPIC`, `T2_DEPTH_TOPIC`, `T2_CAMERA_INFO_TOPIC`, and `T2_CAMERA_FRAME` from the streams confirmed by the preflight. For camera-only tracking, use the measured camera message frame. If the RGB and aligned depth messages use different frames, verify that the required transforms are available.

```bash
source ros2_ws/install/local_setup.bash
mkdir -p "$HOME/.ros"
ros2 launch booster_t2_slam rgbd_mapping.launch.py \
  use_sim_time:=false visual_odometry:=true rviz:=true \
  frame_id:="${T2_CAMERA_FRAME:?Set the measured camera frame}" \
  rgb_topic:="${T2_RGB_TOPIC:?Set the RGB topic}" \
  depth_topic:="${T2_DEPTH_TOPIC:?Set the aligned depth topic}" \
  camera_info_topic:="${T2_CAMERA_INFO_TOPIC:?Set the calibration topic}" \
  database_path:="$HOME/.ros/t2_physical_$(date +%Y%m%d_%H%M%S).db"
```

This starts camera odometry and RTAB-Map, which produces a 3D point cloud and a 2D occupancy projection as observations arrive. Check `/rtabmap/odom`, `/rtabmap/cloud_map` and `/rtabmap/map` in RViz2. An operator controls any movement independently of this launch. Face recognition and human pose can consume the same RGB stream through their camera launch arguments. Use an enrolled face gallery for identity labels.

## What needs a physical acceptance test

| Capability | Project readiness |
| --- | --- |
| Camera, telemetry, mapping, face and pose perception | Receive-only bring-up and live camera mapping entry points are available. Verify topic types, calibration, TF, timestamps, and frame rates on the robot. |
| Guarded teleoperation and SDK actions | The bridge builds on Kilted. Verify installed firmware, supported actions, mode transitions, and operator stop on the robot before enabling motion. |
| Explore unknown spaces, avoid obstacles, approach a person or object | Gazebo behavior is available. Hardware requires verified base TF and odometry, live obstacle sensing, and a locomotion adapter with stop and recovery behavior. |
| Fetch, Revo2, and whole-body motion replay | Simulation assets and previews are available. Physical execution requires verified hand hardware and feedback, grasp execution, and a controller that can execute retargeted motion while maintaining balance. |
| Voice tasks | Text task simulation remains available. Physical speech capture, recognition, and task dispatch require an end-to-end test and integration. |

The dashboard scripts select the currently sourced ROS distribution, then try Kilted and Humble when no distribution is sourced. Set `BOOSTER_ROS_DISTRO` and `BOOSTER_ROS_INSTALL` to choose an explicit underlay and overlay. Start with the receive-only commands above. The dashboard's existing `--ros` launcher starts command-capable bridges.

Continue to run the [Gazebo corridor](gazebo_corridor.md) and [MuJoCo walking demo](mujoco_walking.md) from their usual simulation environments.
