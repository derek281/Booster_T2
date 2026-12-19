# Booster T2 Docker build and run guide

Dockerfile: `~/Booster_T2/docker/Dockerfile` on the WSL host. Run `docker compose` from `~/Booster_T2`, where `compose.yaml` lives. The project is bind mounted from `~/Booster_T2/Booster_T2` into `/workspace/Booster_T2`; edits remain on the host.

## Models included in the image

Compose supplies the repository's `offline_pkg/05_MODELS` directory as a separate build context. The image copies these files to `/opt/booster-t2/models/`:

| Model files | Purpose |
| --- | --- |
| `yolov8n.pt`, `yolov8n-seg.pt` | Object detection and segmentation |
| `yolo26m-objv1-150.pt` | Project-specific object detection |
| `fastener_yoloe11s_prompts.npy` | Fastener prompts |
| `PP-OCRv5_mobile_det/`, `PP-OCRv5_mobile_rec/` | OCR detection and recognition |

The checkout does not contain YuNet/SFace face weights, a MediaPipe Pose Landmarker `.task` file, or `yolov8n-pose.pt`. Place those under the bind-mounted `Booster_T2/data/perception/models/` directory when available; they will then be visible at `/workspace/Booster_T2/data/perception/models/` without rebuilding the image. Point the relevant launch parameters at those paths. Model weights alone do not install their corresponding Python runtimes.

## Build image and all project packages

On the **WSL host**:

```bash
cd "$HOME/Booster_T2"
sudo docker compose up -d --build --force-recreate dev
```

All subsequent commands in this guide are run on the **host** using `sudo docker compose exec dev bash -lc '...'`. If your user already has Docker socket permission, omit `sudo`. There is no Docker password inside the container; `sudo` asks for the WSL account password.

Build the C++ core first. The ROS bridge links against its library. Then build the entire ROS workspace, including both interface packages and every node package:

```bash
sudo docker compose exec dev bash -lc 'cd /workspace/Booster_T2 && cmake -S . -B build && cmake --build build --target booster_t2_core --parallel 2 && source /opt/ros/kilted/setup.bash && cd ros2_ws && CMAKE_BUILD_PARALLEL_LEVEL=2 colcon build --executor sequential --symlink-install --cmake-args -DBUILD_TESTING=OFF'
```

Build the dashboard frontend; the backend serves `frontend/dist`:

```bash
sudo docker compose exec dev bash -lc 'cd /workspace/Booster_T2/dashboard/frontend && npm ci && npm run build'
```

Check installed packages and executables:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && colcon list --base-paths /workspace/Booster_T2/ros2_ws/src && ros2 pkg list | grep booster && ros2 pkg executables booster_t2_perception'
```

After changing source, repeat the core build if C++ core changed, then repeat `colcon build`. Each new ROS shell needs both `source` commands. A container rebuild installs system dependencies; it does not build the bind-mounted project automatically.

## Run ROS packages

Use this template from a **host terminal**, substituting a package and launch file from the table:

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch PACKAGE FILE.launch.py'
```

Use a separate host terminal for each long-running launch. Stop it with Ctrl+C. Inspect arguments before running a launch:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception face_video_demo.launch.py --show-args'
```

| Package | Launch files or run method |
| --- | --- |
| `booster_ros2_interface` | Message/interface package; no node to run. Build it with `colcon build`. |
| `booster_sdk_msgs` | Message/interface package; no node to run. Build it with `colcon build`. |
| `booster_t2_bringup` | `full_system.launch.py` |
| `booster_t2_native_adapter` | `ros2 run booster_t2_native_adapter input_monitor` |
| `booster_t2_ros_bridge` | `booster_t2_bridge.launch.py`, `booster_t2_teleop.launch.py`; binaries: `booster_t2_bridge_node`, `booster_t2_teleop_node`, `booster_t2_actions_node` |
| `booster_t2_perception` | `combined_perception.launch.py`, `face_detector.launch.py`, `face_recognition.launch.py`, `face_video_demo.launch.py`, `fake_camera.launch.py`, `fake_camera_debug.launch.py`, `fake_camera_object_detection.launch.py`, `fastener_perception.launch.py`, `human_pose.launch.py`, `image_debug.launch.py`, `object_detection.launch.py`, `ocr_perception.launch.py`, `yolo_perception.launch.py` |
| `booster_t2_retarget` | `bvh_retarget.launch.py`, `human_pose_mujoco.launch.py` |
| `booster_t2_sim2real` | `ros2 run booster_t2_sim2real capture` or `ros2 run booster_t2_sim2real stationary_scan` |
| `booster_t2_slam` | `camera_tf.launch.py`, `gazebo_corridor.launch.py`, `gazebo_rgbd_mapping.launch.py`, `physical_dashboard.launch.py`, `physical_exploration.launch.py`, `physical_navigation_preview.launch.py`, `physical_robot.launch.py`, `rgbd_mapping.launch.py`, `rgbd_navigation.launch.py`, `rgbd_odometry.launch.py`, `simulation.launch.py`, `slam.launch.py`, `slam_simulation.launch.py` |

Any installed executable can be run with the same shell prefix and `ros2 run PACKAGE EXECUTABLE`. List all executables first:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && for p in booster_t2_native_adapter booster_t2_ros_bridge booster_t2_perception booster_t2_retarget booster_t2_sim2real booster_t2_slam; do ros2 pkg executables "$p"; done'
```

The perception package additionally installs `yolo_node`, `fake_camera_node`, `extended_camera_node`, `opencv_perception_node`, `ocr_node`, `image_sequence_camera_node`, `image_debug_node`, `face_detector_node`, `face_recognition_node`, `human_pose_node`, `fastener_perception_node`, `object_detection_node`, `yolo_segmentation_node`, `perception_fusion_node`, `perception_runtime_manager_node`, `debug_image_saver_node`, `objects_json_saver_node`, and `save_segmentation_image_once`. Retarget installs `bvh_retarget_node`, `bvh_batch`, `t2_trajectory`, and `live_pose_viewer`. SLAM installs `physical_frontier`, `native_body_odometry`, `physical_dashboard`, `autonomy_permit`, `sim_depth_filter`, `sim_cart_pose`, `cart_keyboard`, `validate_slam`, `benchmark_slam`, `gazebo_camera_route`, `gazebo_corridor_mission`, `gazebo_corridor_odometry`, `gazebo_path_follower`, `corridor_apriltags`, `rgbd_navigation_goal`, and `rgbd_playback_node`. Some need hardware, topics, models, Gazebo, or launch parameters; use their launch files and `--show-args` where available.

For complete Docker scenarios covering cart SLAM, virtual T2, dashboard, face, YOLO and physical deployment, see [DOCKER_SCENARIOS.md](../Booster_T2/docs/DOCKER_SCENARIOS.md).

## Fake camera, video, and dashboard

For the image sequence fake camera, start this in one host terminal:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception fake_camera.launch.py'
```

For fake camera with object detection use `fake_camera_object_detection.launch.py` instead. For face recognition from an MP4, put a real file under the host project tree and pass its matching container path. Check that the file exists first:

```bash
sudo docker compose exec dev bash -lc 'test -f /workspace/Booster_T2/data/perception/demo.mp4 && echo video-found'
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception face_video_demo.launch.py video_path:=/workspace/Booster_T2/data/perception/demo.mp4 models_dir:=/workspace/Booster_T2/data/perception/models gallery_dir:=/workspace/Booster_T2/data/perception/gallery'
```

Replace `demo.mp4` with the actual filename. A literal placeholder such as `YOUR_VIDEO.mp4` fails with `FileNotFoundError`. Model and gallery directories must contain the files expected by the selected perception node; the Dockerfile installs libraries, not trained model weights.

In a second host terminal, start the dashboard backend. The frontend must have been built above:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && cd /workspace/Booster_T2/dashboard/backend && /opt/dashboard/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8000'
```

Open `http://localhost:8000` on the WSL computer. Compose publishes only on host loopback. Check ROS image topics with:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 topic list | grep -E "image|face|detect"'
```

The dashboard displays a camera or perception result only if its configured ROS topic matches the topic published by the selected launch. Use the dashboard camera/perception settings and the topic list to match them. A `LOCAL_ONLY` response means the dashboard request did not pass its loopback peer and Host checks; use `http://localhost:8000` from this computer and ensure the current `app/local_only.py` includes its Docker gateway handling.

## Existing scripts and environment notes

`docker/start.sh` already automates image, core, and workspace builds. `docker/run-face-dashboard.sh` starts a face demo and backend. Dashboard scripts under `Booster_T2/dashboard/scripts/` support backend and frontend development. The commands above expose each step without adding another `.sh` file.

Some scripts under `Booster_T2/tools/` and `Booster_T2/config/booster_env.sh` refer to host virtual environments, `install-physical`, or the old `$HOME/robot_project/booster_t2` path. Inspect and update those paths before using them in this container. `tools/onboard_arm64_preflight.sh` checks a native Ubuntu 24.04 ARM64 system and is intended for Jetson, not an amd64 WSL container.

ROS bridge and physical robot launches require the Booster SDK and a reachable robot. Gazebo/RViz need a working WSLg/X display; a shell can run correctly while a GUI cannot connect to the display. On Jetson Thor, rebuild the image for ARM64 and provide the required device, GPU, and network access for the particular node.
