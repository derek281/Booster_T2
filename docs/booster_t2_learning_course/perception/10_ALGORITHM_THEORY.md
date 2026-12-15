# Perception · Algorithm Theory

Track pixel encoding and scale through preprocessing. Depending on the node, output comes from OCR, YOLO, a face embedding gallery, or pose landmarks. Confidence, similarity and expression scales measure different quantities.

Overlap area 20 px² for boxes of area 40 and 50 px² gives IoU 20/(40+50−20)=0.286.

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

## OCR, detections, faces and human pose

OCR turns image data into text candidates and confidence values. Start with the image encoding and selected crop, then trace the external OCR engine constructor and result filtering. A visually clear text crop can still fail because the crop excludes characters, the engine is unavailable, or its output confidence is low. YOLO consumes an input tensor; box coordinates and scores need conversion back to the camera image before interpretation. For outlined objects, the segmentation mask and the box carry different geometric information.

Face recognition aligns a detection crop before producing its embedding, then compares that embedding with gallery references. A score threshold controls assignment, so an unknown face can coexist with a valid box. In face_recognition_node.py, the score for facial expression is 50 + 50(p_happy − p_sad), with the two probabilities taken from a stable softmax. The logits are first shifted by subtracting their maximum. With p_happy=.75 and p_sad=.10 the display is 82.5. This number describes the classifier output for the image. The input and hardware contracts for human-pose landmarks differ from facial features, and the retarget viewer consumes those results separately from the face gallery.
