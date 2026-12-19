# 33-point human pose estimation

The ROS 2 node uses MediaPipe Pose Landmarker Lite. The demo loops a local
full-body squat video through the fake camera publisher and opens the annotated
feed in ROS Image View. Green lines connect visible landmarks. Yellow dots
highlight the heels and forefeet when their visibility passes the drawing
threshold. [MediaPipe Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)

The demo clip is a six-second excerpt of [Taco Fleur's squat footage on Pexels](https://www.pexels.com/video/man-doing-squats-with-kettlebells-5547221/).

## Run in the current Docker container

Run these commands from the WSL host, where `~/Booster_T2/compose.yaml` lives. Build the image and workspace using the [Docker build guide](../../docker/BUILD_AND_RUN_GUIDE.md#build-image-and-all-project-packages). ROS 2 Kilted is inside the container.

The pose launch defaults to a demo clip, pose model, and Python interpreter under the container user's `.local/share/booster_t2` directory. Those demo assets and virtual environment are not bundled. Place an actual `.task` model and MP4 under the bind-mounted host project at `~/Booster_T2/Booster_T2/data/perception/`, then pass their container paths. The Docker image provides MediaPipe in `/opt/vision`.

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'test -s /workspace/Booster_T2/data/perception/models/pose_landmarker_lite.task && test -s /workspace/Booster_T2/data/perception/pose_demo/squat.mp4'
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception human_pose.launch.py python_executable:=/opt/vision/bin/python model_path:=/workspace/Booster_T2/data/perception/models/pose_landmarker_lite.task video_path:=/workspace/Booster_T2/data/perception/pose_demo/squat.mp4'
```

For a live camera, replace the last launch arguments with `video_path:='' camera_topic:=/camera/color/image_raw` while retaining `python_executable` and `model_path`. For Gazebo, use `camera_topic:=/boostercamera/head/rgb`. Set `viewer:=false` if you do not have a WSLg display.

To preview pose-driven MuJoCo retargeting, inspect the combined launch and supply the same model and interpreter paths:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_retarget human_pose_mujoco.launch.py --show-args'
```

This combined preview also needs the T2 MuJoCo XML model and a working display when the viewer is enabled.

## ROS output

- `/humanoid/perception/human_pose` publishes a `std_msgs/msg/String` containing
  JSON. For each detected person it contains 33 image landmarks and 33
  hip-relative model estimates, in the order of `landmark_names`. Every point
  contains `x`, `y`, `z`, `visibility`, and `presence`. Frames without a
  detection publish an empty `poses` list.
- `/humanoid/perception/human_pose/overlay` publishes a
  `sensor_msgs/msg/Image` with visible landmarks drawn on the camera frame.

Both outputs preserve the input frame ID and timestamp. Image `x` and `y` values
are normalized. The estimated 3D coordinates are centered on the person's hips.
Use aligned depth and camera calibration for positions in the Booster camera
frame. [MediaPipe coordinate definitions](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker#task_output)
