# ROS 2 packages, topics and code reference

Build and source the workspace using the [project guide](project_guide.md). These are source defaults. Launch arguments, YAML parameters and remaps can change the names on your running graph.

## Packages

| Package name | Directory under `ros2_ws/src` | Responsibility |
| --- | --- | --- |
| `booster_interface` | `booster_ros2_interface` | Robot messages such as LowState, Odometer, FallDownState and Subtitle, plus RpcService and other services. Read `msg/`, `srv/` and `CMakeLists.txt`. |
| `booster_msgs` | `booster_sdk_msgs` | RpcReqMsg, RpcRespMsg and audio IDL. Read `msg/`, `audio/` and `CMakeLists.txt`. |
| `booster_t2_ros_bridge` | Same as package | C++ status, teleop and action executables. The bridge builds against `booster_interface`. |
| `booster_t2_perception` | Same as package | Python camera, OCR, object, face, pose, segmentation, fastener and fusion nodes. |
| `booster_t2_retarget` | Same as package | BVH motion to T2 joint states and live visual pose playback. |
| `booster_t2_slam` | Same as package | Gazebo and RTAB-Map launch, navigation helpers, playback, validation and benchmarking. |

The interface packages define payload types. Nodes or robot drivers create the endpoints. Python executables are registered under `console_scripts` in each `setup.py`. C++ executables are declared in [bridge CMakeLists.txt](../ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt). Use `ros2 pkg executables <package>` to inspect the current installation.

## Original Booster T2 inputs

| Hardware name used by the project | Type or purpose | Consumer |
| --- | --- | --- |
| `/boostercamera/head/rgb` | Head color, `sensor_msgs/msg/Image` | Shared SLAM, fasteners, sensor preflight and configurable perception nodes. |
| `/boostercamera/head/depth` | Head depth, `sensor_msgs/msg/Image` | SLAM and fasteners. Use depth registered to the color image and check encoding and units. |
| `/boostercamera/head/rgb/camera_info` | Head intrinsics and optical frame, `sensor_msgs/msg/CameraInfo` | SLAM and fasteners. Must match their image stream and dimensions. |
| `/camera/waist/color/image_raw` and other discovered feeds | Optional waist and other camera data | Dashboard classification in `dashboard/backend/app/robots/booster_t2/cameras.py`. The project fake-camera launch can use the same waist name. |
| `/low_state`, `/robot_states`, `/odometer_state`, `/fall_down` | `booster_interface/msg/LowState`, `RobotStatesMsg`, `Odometer` and `FallDownState` | Dashboard `app/robots/booster_t2/ros/robot_state_bridge.py`, configured by `app/config/settings.py`. |
| `/ai_subtitle` | `booster_interface/msg/Subtitle` while the robot's AI service runs | Dashboard state bridge and subtitle log. |
| `rt/battery_state` | Battery data on the Booster SDK DDS network | C++ actions node can relay it as `/booster_t2/battery_state` using ROS `sensor_msgs/msg/BatteryState`. |
| `rt/booster/audio/…` | Booster audio RPC and dynamically selected capture stream | Dashboard `app/robots/booster_t2/ros/audio_bridge.py`. |

Robot firmware and drivers determine which publishers exist. An SDK name such as `rt/low_state` can use the ROS graph name `/low_state` when the message types and DDS setup match. The dashboard's `/odometer_state` type is different from the standard `nav_msgs/msg/Odometry` expected on a SLAM odometry input topic. Hardware `/odom`, `/tf`, `/tf_static`, `/joint_states` and `/imu/data` depend on the driver or relay configuration. Check the actual hardware graph using the [physical guide](physical_t2.md).

Gazebo and dataset playback can use the same names as the head camera. `ros2 topic info -v /boostercamera/head/rgb` identifies the publisher in the selected domain. `/clock` and `/booster_rgbd/ground_truth` belong to the simulated workflow. The project remaps RTAB-Map's built-in GPS subscription to a hidden unused topic because this setup has no GPS.

## SLAM and navigation output ownership

Source paths below are relative to [the SLAM package](../ros2_ws/src/booster_t2_slam/). Short Python filenames refer to its `booster_t2_slam/` module directory.

| Source | Typical code path and input | Output and where to check |
| --- | --- | --- |
| `launch/simulation.launch.py`, `sim_sensor_rig.py`, `config/gazebo_rgbd_bridge.yaml` | `create_world()` builds the articulated-head cart world from the model SDF and the head URDF. The separate clock bridge and sensor bridge translate Gazebo Transport to ROS. | Head RGB, depth and CameraInfo, `/clock`, `/booster_rgbd/ground_truth`, `/odom`, `/imu/data`, `/joint_states`, TF. Look at topic rates, headers, TF and the RViz cloud. |
| `launch/physical_robot.launch.py`, `launch/slam.launch.py`, `launch/rgbd_mapping.launch.py` | Select camera remaps and TF, topic or visual odometry. The last launch includes the upstream RTAB-Map launch. | RTAB-Map publishes `/rtabmap/map`, `/rtabmap/cloud_map`, `/rtabmap/mapGraph`, `/rtabmap/mapData`, `/rtabmap/localization_pose` and `/rtabmap/info`. View the map in RViz or open the configured `database_path` with RTAB-Map's database viewer if installed. |
| `cart_keyboard.py` | Key press, release and focus events compute a simulated cart command. Available with `keyboard:=true`. | `/slam_validation/cart/cmd_vel` ROS Twist, bridged to Gazebo `/booster_corridor/cmd_vel`. Compare command and actual `/odom`. |
| `rgbd_playback_node.py` | Reads paired RGB and depth under `dataset_root`, matches timestamps and builds CameraInfo. | Same default head camera topics as the robot. Use a dedicated playback domain. |
| `gazebo_camera_route.py` | Calls the set-pose service to move the room demo rig through a route. | `/booster_rgbd/mapping_complete` Bool. |
| `gazebo_corridor_mission.py` | Legacy cart survey uses ground truth, the global costmap, TF and configured waypoints in `config/gazebo_corridor_survey.yaml`. | `/booster_corridor/cmd_vel`, `/goal_pose`, `/booster_rgbd/mapping_complete`. |
| `gazebo_corridor_odometry.py` | Handles the corridor wheel and IMU inputs and broadcasts the configured motion frame. | `/booster_corridor/odom` and TF. |
| `rgbd_navigation_goal.py` | Receives `/goal_pose` and calls Nav2's `/compute_path_to_pose` action. | `/rgbd_navigation/path` (`nav_msgs/msg/Path`), viewable in RViz. |
| `gazebo_path_follower.py` | Receives the path, cancellation, TF and obstacle data for the legacy cart. | `/booster_corridor/cmd_vel` and replanning requests on `/goal_pose`. |
| `corridor_apriltags.py` | Detects tags in the configured simulated camera. | `/booster_corridor/apriltags` JSON in a String. |
| `validate_slam.py` | Checks sensor and map samples, frames and TF writers. | Terminal PASS/FAIL report. |
| `benchmark_slam.py` | Commands simulation motion and compares truth, joint states and SLAM poses. | JSON at `--output`, with trajectory error, counts and update rate. |

In the new Gazebo cart, a level x/y/yaw pose graph places 3D depth points into the map. `/rtabmap/map` is a 2D grid for planning and `/rtabmap/cloud_map` is the accumulated 3D geometry. The shared launch normally creates a new timestamped database in `~/.ros`. Use Ctrl+C to end and close it. A late subscriber can request transient-local QoS for map topics:

```bash
ros2 topic echo /rtabmap/cloud_map --field header --once --qos-durability transient_local
ros2 topic echo /rtabmap/map --field info --once --qos-durability transient_local
ros2 run tf2_ros tf2_echo base_footprint head_booster_stereo_rgb_link
```

The TF example uses the new Gazebo cart frame. Substitute the actual hardware optical frame when checking physical data.

## Perception nodes

Python files are in [booster_t2_perception/booster_t2_perception](../ros2_ws/src/booster_t2_perception/booster_t2_perception/). Check [launch](../ros2_ws/src/booster_t2_perception/launch/) and [config](../ros2_ws/src/booster_t2_perception/config/) for overrides. Each filename in the table is also the executable name with the `.py` suffix removed.

| Source | Typical code and input | Produced result |
| --- | --- | --- |
| `fake_camera_node.py` | Timer publishes a local image as a camera stream. | `/camera/image_raw` by default. |
| `extended_camera_node.py` | Opens image, video or configured source. `image_topic` selects the publisher. | Launch examples use `/camera/image_raw`, `/face_demo/video`, `/pose_demo/video`. |
| `image_sequence_camera_node.py` | Loads and cycles configured images. | Bare default `/camera/color/image_raw`. `fake_camera.launch.py` uses a config that selects `/camera/waist/color/image_raw`. |
| `opencv_perception_node.py` | Converts `/camera/image_raw` to grayscale and edges through CvBridge. | `/camera/image_gray`, `/camera/image_edges`. |
| `image_debug_node.py` | Reads a camera and produces a debug image. | `/perception/debug_image`. |
| `ocr_node.py` | Receives the latest image, rate-limits processing and calls PaddleOCR via `ocr_engine.py`. Starts with `/camera/image_raw`. | `/ocr/results` JSON and optional annotated `/ocr/image`. |
| `yolo_node.py` | Detects objects with `yolo_engine.py` and the configured checkpoint. Starts with `/camera/image_raw`. | `/yolo/results` JSON, optional `/yolo/image`. |
| `object_detection_node.py` | Runs YOLO and labels the selected color stream, normally `/camera/color/image_raw`. | `/perception/objects` and `/perception/debug_image`. |
| `yolo_segmentation_node.py` | Builds instance masks and JSON from the configured color stream. | `/perception/segmentation/mask_image`, `/perception/segmentation/debug_image`, `/perception/segmentation/result_json`. |
| `fastener_perception_node.py` | Pairs aligned head RGB and depth, uses CameraInfo, calls `infer()` and `fastener_geometry.py` for metric geometry and separation. | `/perception/fasteners/results` JSON with label, size and candidate. `/perception/fasteners/instances` carries pixel instance IDs. |
| `face_detector_node.py` | Finds bounding boxes in the configured color camera. | `/humanoid/perception/faces`, `/humanoid/perception/face_detection/image`. |
| `face_recognition_node.py` | `load_gallery()`, `detect()`, `embed()` and matching map a crop to an identity. `face_enrollment.py` handles names and gallery records. | `/humanoid/perception/face_recognition` carries boxes, labels, similarity and expression when enabled. The local playback window and gallery show the results. |
| `human_pose_node.py` | `on_image()` runs MediaPipe Pose Landmarker and serializes 33 image and world landmarks per detected person. | `/humanoid/perception/human_pose` JSON and `/humanoid/perception/human_pose/overlay`. |
| `perception_fusion_node.py` | Combines configured recent object and segmentation results with optional detection streams. Compare its parameter defaults before wiring face or OCR. | `/perception/fused/result` and `/perception/fused/image/compressed`. |
| `perception_runtime_manager_node.py` | Starts, stops and monitors segmentation and fusion subprocesses. | Services `/perception/runtime/segmentation/start`, `/perception/runtime/segmentation/stop` and `/perception/runtime/segmentation/status`. |
| `debug_image_saver_node.py` | Subscribes to the debug image topic and saves images. | Configurable output directory, normally `~/.ros/log/perception/yolo_debug_images` with default ROS log paths. |
| `objects_json_saver_node.py` | Subscribes to `/perception/objects` and writes each JSON payload. | `yolo_objects.jsonl` and `latest_objects_pretty.json`, normally under `~/.ros/log/perception/yolo_object_json`. |
| `save_segmentation_image_once.py` | Waits for one segmentation debug image and writes it. | File selected by its `output_path` parameter. |

Use `ros2 topic echo <json-topic> --once --full-length` to inspect fields. Use `rqt_image_view` for image streams. Check the storage parameters on saver nodes when you need persistent results. ROS topic output alone is live. A `String` JSON payload is assembled near `publish()`, where you can identify the current schema and add a field in the producer.

## Retargeting, walking and Revo2

| Source | Typical code path | Where results appear |
| --- | --- | --- |
| [bvh_retarget_node.py](../ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | `bvh.py` parses a CMU clip. Upper-, lower- or whole-body solver maps angles to T2 joints. `advance()` interpolates and publishes. | `/booster_t2/retarget/joint_states` and optional MuJoCo viewer. |
| [live_pose_viewer.py](../ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py) | Subscribes to the pose JSON and overlay to update the model. | Local side-by-side camera and MuJoCo playback. |
| [run_t2_walk.py](../tools/run_t2_walk.py) | Runs Torch walking policy and MuJoCo control. With `--ros`, reads `/booster_t2/mujoco/cmd_vel`. | MuJoCo window or travel summaries, optional `/booster_t2/mujoco/odom`. |
| [run_t2_gazebo_walk.py](../tools/run_t2_gazebo_walk.py) | Mirrors MuJoCo poses to Gazebo, bridges RGB-D and starts mapping. `t2_frontier_explorer.py` computes paths using observed free space and live obstacles. | Gazebo, RViz, `/booster_t2/gazebo/depth_view`, `/booster_t2/gazebo/cloud`, RTAB-Map database and `.landmarks.json` when enabled. |
| [dashboard_simulation_tasks.py](../tools/dashboard_simulation_tasks.py) | Matches commands with stored landmarks and can use `t2_simulated_pickup.py` to calculate the scripted Revo2 reach and ball attachment. | Dashboard task status and simulated action. See the [dashboard workflow](dashboard_guide.md). |
| [t2_revo2_motion.py](../tools/t2_revo2_motion.py) | Reads a LeRobot recorded episode with DuckDB and fits motion for twelve named hand channels. | Output `.npz` path supplied by the caller, plus optional MuJoCo preview. |

## C++ ROS bridge

| Source file | Consumed inputs and implementation | Project-created endpoint |
| --- | --- | --- |
| [booster_t2_bridge_node.cpp](../ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp) | Application profile and available backend state. | `/booster_t2/bridge/status`, `/booster_t2/bridge/capabilities` and `/booster_t2/bridge/get_status` service. |
| [booster_t2_teleop_node.cpp](../ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | Reads `/booster_t2/teleop/cmd_vel`, `/booster_t2/teleop/deadman` and `/booster_t2/teleop/execute_enable`. `ros_teleop_core.cpp` evaluates deadman, limits and watchdog. | `/booster_t2/teleop/status`. Verify the active profile before connecting the bridge to hardware. |
| [booster_t2_actions_node.cpp](../ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp) | Exposes the action service and optionally subscribes to SDK battery telemetry. | `/booster_t2/actions/rpc` service and configurable `/booster_t2/battery_state`. |

When a topic is missing, check launch first, then `ros2 node info <name>` and `ros2 topic info -v <topic>`. Search the source for the topic string, `declare_parameter`, `create_subscription` and `create_publisher`. The official RTAB-Map, Nav2 and robot-state publishers live in the installed ROS packages, with their arguments and remaps configured by the project launch files.

## Follow a frame through a node

**OCR.** In `launch/ocr_perception.launch.py`, find the camera and OCR actions and their parameter files. In `ocr_node.py`, `__init__()` creates the image subscription and the results publisher. The callback and worker are decoupled so a slow inference can work on the latest frame while the camera continues publishing. `ocr_engine.py` loads and executes the local detection and recognition models. The node adds the image timestamp and frame information to the result. Connect a different stream through the `image_topic` parameter.

**Fastener perception.** In `fastener_perception_node.py`, `load_model()` checks that the model produces instance masks and supports the three requested classes. The RGB-D callback checks alignment and calibration, then calls `infer()` and passes masks, depth and intrinsics to `fastener_geometry.separate()`. A feature can read the selected instance ID or inspect why an instance was blocked. The reported size is the visible part of the mask projected into millimeters.

**Face and expression.** In `face_recognition_node.py`, the detector supplies each box and landmarks. The recognizer aligns the crop and compares its embedding with enrolled references. An expression model can score the aligned crop on the project’s 0–100 sadness-to-happiness scale. The gallery provides durable identity data for later launches. The playback window switches its label display between identity and expression.

**Pose to MuJoCo.** `human_pose_node.py` emits the JSON and overlays. In the same ROS graph, `live_pose_viewer.py` listens to both outputs, updates the displayed camera frame, and applies the retargeted pose to the MuJoCo view. For BVH playback, the source is a file and `bvh_retarget_node.py` additionally publishes the resulting named joints for external ROS consumers.

**SLAM.** To change a transform or camera position, start with `config/gazebo_head.urdf` and `sim_sensor_rig.py`. For an input name, start with the shared launch and bridge YAML. For global map behavior, read the RTAB-Map arguments in `rgbd_mapping.launch.py`. Fix timing or frame mismatches at the publisher or launch configuration. Use the validator to check the streams before tuning mapping parameters.

### Record a topic result for later inspection

Where rosbag2 is available, record a small set of results with ROS tooling. Stop recording with Ctrl+C and inspect the output folder to confirm its messages.

```bash
bag="$HOME/t2_pose_$(date +%Y%m%d_%H%M%S)"
ros2 bag record -o "$bag" /humanoid/perception/human_pose
ros2 bag info "$bag"
```

For map sessions, retain the RTAB-Map database as well. A bag stores the ROS messages you chose to record. The database stores SLAM's internal graph and keyframes for map reuse.
