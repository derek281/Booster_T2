# 33-point human pose estimation

The ROS 2 node uses MediaPipe Pose Landmarker Lite. The demo loops a local
full-body squat video through the fake camera publisher and opens the annotated
feed in ROS Image View. Green lines connect visible landmarks. Yellow dots
highlight the heels and forefeet when their visibility passes the drawing
threshold. [MediaPipe Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)

The demo clip is a six-second excerpt of [Taco Fleur's squat footage on Pexels](https://www.pexels.com/video/man-doing-squats-with-kettlebells-5547221/).

## Watch the T2 follow the pose in MuJoCo

```bash
cd "$HOME/booster_t2_merged/Booster_T2/ros2_ws"
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_perception booster_t2_retarget
source install/setup.bash
ros2 launch booster_t2_retarget human_pose_mujoco.launch.py
```

The left pane shows the camera with its 33-point overlay. The right pane shows
the T2 rendered in MuJoCo. Both are fixed at 640 × 480 pixels. The viewer
pairs results by the original image stamp and uses the first detected person's
visible landmarks to fit the T2's arms and legs. It adjusts pelvis height to
keep the lower foot at the floor. When the required landmarks disappear, the
affected joints hold their preceding pose.

To use the six-second lunge demo, append
`video_path:="$HOME/.local/share/booster_t2/pose_demo/lunge.mp4"`.
[Lunge footage by Rene S Manzanero on Pexels](https://www.pexels.com/video/person-exercising-in-the-gym-5802495/)

The demo is an in-place kinematic preview. For a live camera, append
`video_path:='' camera_topic:=/camera/color/image_raw`. Set
`mujoco_model_path:="/path/to/T2_31dof.xml"` if the project is in a different
checkout. The MuJoCo viewer uses the existing `$HOME/booster_t2_venv` by default.

## Run the demo in WSL

```bash
cd "$HOME/booster_t2_merged/Booster_T2/ros2_ws"
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_perception
source install/setup.bash
ros2 launch booster_t2_perception human_pose.launch.py
```

The default launch uses `$HOME/.local/share/booster_t2/pose_demo/squat.mp4`.
Pass `video_path:="/path/to/your/full-body.mp4"` to use another clip or
`viewer:=false` to run without the window.

For a live camera, set `video_path` to an empty string and point the node at
the color image topic. For a Gazebo camera, substitute `/boostercamera/head/rgb`.

```bash
ros2 launch booster_t2_perception human_pose.launch.py \
  video_path:='' camera_topic:=/camera/color/image_raw
```

## Set up another WSL installation

With ROS 2 Kilted and `ros-kilted-rqt-image-view` installed, create the
separate Python environment and download the model.

```bash
data="$HOME/.local/share/booster_t2"
mkdir -p "$data/models"
python3 -m venv --system-site-packages "$data/pose_venv"
"$data/pose_venv/bin/python" -m pip install \
  'mediapipe==0.10.32' 'opencv-contrib-python==4.11.0.86' 'numpy<2'
model_url="https://storage.googleapis.com/mediapipe-models/pose_landmarker"
curl -fL "$model_url/pose_landmarker_lite/float16/latest/pose_landmarker_lite.task" \
  -o "$data/models/pose_landmarker_lite.task"
```

Use `model_path:="/path/to/model.task"` to try another Pose Landmarker bundle.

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
