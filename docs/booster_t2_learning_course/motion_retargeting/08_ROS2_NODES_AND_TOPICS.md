# Motion retargeting · Ros2 Nodes And Topics

These are line-numbered endpoint or parameter registration candidates. Follow multiline calls and profiles in source. A declaration can be inactive at runtime.

| Source | Line | Declaration |
|---|---:|---|
| [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | 29 | `bvh = self.declare_parameter('bvh_path', '').value` |
| [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | 30 | `dataset = self.declare_parameter('dataset_dir', '').value` |
| [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | 31 | `library = self.declare_parameter('library_path', '').value` |
| [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | 32 | `model = self.declare_parameter('model_path', '').value` |
| [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | 33 | `self.mode = self.declare_parameter('mode', 'upper').value` |
| [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | 34 | `speed = self.declare_parameter('speed', 1.0).value` |
| [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | 35 | `self.loop = self.declare_parameter('loop', False).value` |
| [live_pose_viewer.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py) | 31 | `model = self.declare_parameter('model_path', '').value` |
| [live_pose_viewer.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py) | 32 | `overlay = self.declare_parameter(` |
| [live_pose_viewer.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py) | 35 | `results = self.declare_parameter('results_topic', '/humanoid/perception/human_pose').value` |
| [live_pose_viewer.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py) | 41 | `self.create_subscription(Image, overlay, self.on_image, image_qos)` |
| [live_pose_viewer.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py) | 42 | `self.create_subscription(String, results, self.on_result, 10)` |

[Full static interface index](../reference/INTERFACES_AND_SYMBOLS.md)

[Course index](../00_START_HERE.md)
