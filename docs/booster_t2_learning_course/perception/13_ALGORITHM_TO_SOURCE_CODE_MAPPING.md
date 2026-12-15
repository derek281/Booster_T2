# Perception · Algorithm To Source Code Mapping

Identify the implementation boundary for the computation. The named algorithms are taught in the shared reference, while the source below shows local routing or processing.

[ocr_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py) · [ocr_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) · [yolo_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py) · [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py)

[yolo_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py) · lines 348–357 in the inspected worktree.

```python
    def worker_main(self):
        """Initialize the model and process camera frames."""

        try:

            self.get_logger().info(
                "Initializing YOLO engine"
            )

            engine = YOLOEngine(
```

[21_ALGORITHM_AND_EQUATION_REFERENCE.md](../21_ALGORITHM_AND_EQUATION_REFERENCE.md)

[Course index](../00_START_HERE.md)
