# Perception · Ros2 Nodes And Topics

These are line-numbered endpoint or parameter registration candidates. Follow multiline calls and profiles in source. A declaration can be inactive at runtime.

| Source | Line | Declaration |
|---|---:|---|
| [debug_image_saver_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py) | 30 | `self.declare_parameter("image_topic", "/perception/debug_image")` |
| [debug_image_saver_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py) | 31 | `self.declare_parameter("output_dir", str(perception_log_dir() / "yolo_debug_images"))` |
| [debug_image_saver_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py) | 32 | `self.declare_parameter("filename_prefix", "yolo_debug")` |
| [debug_image_saver_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py) | 33 | `self.declare_parameter("save_every_n_frames", 1)` |
| [debug_image_saver_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py) | 34 | `self.declare_parameter("max_images", 5)` |
| [debug_image_saver_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py) | 54 | `self.subscription = self.create_subscription(` |
| [extended_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py) | 81 | `self.mode = self.declare_parameter("mode", "synthetic").value` |
| [extended_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py) | 82 | `self.source = self.declare_parameter("source", "").value` |
| [extended_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py) | 83 | `self.width = self.declare_parameter("width", 640).value` |
| [extended_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py) | 84 | `self.height = self.declare_parameter("height", 480).value` |
| [extended_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py) | 85 | `self.sequence_interval = self.declare_parameter("sequence_interval", 3.0).value` |
| [face_detector_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py) | 26 | `self.declare_parameter(` |
| [face_detector_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py) | 31 | `self.declare_parameter(` |
| [face_detector_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py) | 36 | `self.declare_parameter(` |
| [face_detector_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py) | 41 | `self.declare_parameter(` |
| [face_detector_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py) | 46 | `self.declare_parameter(` |
| [face_detector_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py) | 51 | `self.declare_parameter(` |
| [face_detector_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py) | 56 | `self.declare_parameter(` |
| [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) | 46 | `self.camera_topic = self.declare_parameter('camera_topic', '/camera/color/image_raw').value` |
| [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) | 47 | `output = self.declare_parameter(` |
| [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) | 50 | `models_dir = self.declare_parameter('models_dir', '').value` |
| [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) | 51 | `gallery_dir = self.declare_parameter('gallery_dir', '').value` |
| [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) | 52 | `expression_model = self.declare_parameter('expression_model', '').value` |
| [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) | 53 | `self.playback = self.declare_parameter('playback', False).value` |
| [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) | 54 | `detection_threshold = self.declare_parameter('detection_threshold', 0.70).value` |
| [fake_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py) | 28 | `self.publisher = self.create_publisher(` |
| [fake_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py) | 34 | `self.timer = self.create_timer(` |
| [fake_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py) | 44 | `fps = self.declare_parameter("fps", 10.0).value` |
| [fake_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py) | 45 | `topic = self.declare_parameter("image_topic", "/camera/image_raw").value` |
| [fake_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py) | 142 | `self.publisher.publish(message)` |
| [fastener_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py) | 30 | `color = self.declare_parameter('image_topic', '/boostercamera/head/rgb').value` |
| [fastener_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py) | 31 | `depth = self.declare_parameter('depth_topic', '/boostercamera/head/depth').value` |
| [fastener_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py) | 32 | `info = self.declare_parameter(` |
| [fastener_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py) | 35 | `weights = self.declare_parameter('model_path', '').value` |
| [fastener_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py) | 36 | `embeddings = self.declare_parameter('prompt_embeddings', '').value` |
| [fastener_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py) | 37 | `self.device = self.declare_parameter('device', 'cpu').value` |
| [fastener_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py) | 38 | `self.image_size = self.declare_parameter('image_size', 768).value` |
| [human_pose_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py) | 47 | `camera = self.declare_parameter('camera_topic', '/camera/color/image_raw').value` |
| [human_pose_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py) | 48 | `model = self.declare_parameter('model_path', '').value` |
| [human_pose_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py) | 49 | `results = self.declare_parameter('results_topic', RESULTS_TOPIC).value` |
| [human_pose_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py) | 50 | `overlay = self.declare_parameter('overlay_topic', OVERLAY_TOPIC).value` |
| [human_pose_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py) | 51 | `num_poses = self.declare_parameter('num_poses', 1).value` |
| [human_pose_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py) | 52 | `self.visibility = self.declare_parameter('min_visible', 0.5).value` |
| [human_pose_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py) | 69 | `self.results = self.create_publisher(String, results, 10)` |
| [image_debug_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py) | 35 | `self.declare_parameter("input_topic", "/camera/color/image_raw")` |
| [image_debug_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py) | 36 | `self.declare_parameter("debug_image_topic", "/perception/debug_image")` |
| [image_debug_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py) | 52 | `self.image_sub = self.create_subscription(` |
| [image_debug_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py) | 59 | `self.debug_pub = self.create_publisher(` |
| [image_debug_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py) | 137 | `self.get_logger().error(f"cv_bridge publish error: {error}")` |
| [image_debug_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py) | 141 | `self.debug_pub.publish(debug_msg)` |
| [image_sequence_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py) | 21 | `fps = self.declare_parameter("publish_rate_hz", 20.0).value` |
| [image_sequence_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py) | 22 | `topic = self.declare_parameter("output_topic", "/camera/color/image_raw").value` |
| [image_sequence_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py) | 23 | `frame_id = self.declare_parameter("frame_id", "camera_color_optical_frame").value` |
| [image_sequence_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py) | 30 | `self.source = self.declare_parameter(` |
| [image_sequence_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py) | 33 | `hold = self.declare_parameter("image_hold_sec", 20.0).value` |

[Full static interface index](../reference/INTERFACES_AND_SYMBOLS.md)

[Course index](../00_START_HERE.md)
