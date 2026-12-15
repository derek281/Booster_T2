# Perception · Package Summary

Turn camera frames into detections, text, identity candidates and landmarks.

Launch selects a camera and runtime. Subscription callbacks hand work to node-specific processing; inspect worker behavior before assuming each incoming frame is processed.

Track pixel encoding and scale through preprocessing. Depending on the node, output comes from OCR, YOLO, a face embedding gallery, or pose landmarks. Confidence, similarity and expression scales measure different quantities.

The recorded-camera launch supplies development frames. Physical use depends on actual image encoding, camera calibration when geometry is needed, and provisioned model files.

Read these in order: [ocr_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py) · [ocr_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) · [yolo_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py) · [face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py). Begin with the startup profile and follow the corresponding callback in the chosen runtime.

[Course index](../00_START_HERE.md)
