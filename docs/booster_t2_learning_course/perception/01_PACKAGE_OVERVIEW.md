# Perception · Package Overview

Turn camera frames into detections, text, identity candidates and landmarks.

Launch selects a camera and runtime. Subscription callbacks hand work to node-specific processing; inspect worker behavior before assuming each incoming frame is processed.

```mermaid
flowchart LR
  N0["Input and provenance"]
  N1["ocr_node"]
  N2["yolo_node"]
  N3["Output or state"]
  N0 --> N1 --> N2 --> N3
```

[ocr_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py) · [ocr_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) · [yolo_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py) · [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py)

[Course index](../00_START_HERE.md)
