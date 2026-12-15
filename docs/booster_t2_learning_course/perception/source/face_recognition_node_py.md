# face_recognition_node.py

Turn camera frames into detections, text, identity candidates and landmarks.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Launch selects a camera and runtime. Subscription callbacks hand work to node-specific processing; inspect worker behavior before assuming each incoming frame is processed.

This file is the related runtime or interface evidence. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["ocr_perception.launch"]
  N1["face_recognition_node"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 24–28

```python
def expression_result(logits):
    """Convert MobileFaceNet logits to a sadness-to-happiness score."""
    logits = np.asarray(logits, dtype=np.float64).reshape(-1)
    if logits.size != len(EXPRESSION_LABELS) or not np.all(np.isfinite(logits)):
        raise ValueError('Expected seven finite MobileFaceNet expression logits.')
```

### Lines 41–45

```python
class FaceRecognitionNode(Node):
    """Publish identities, similarity scores, and bounds for detected faces."""

    def configure(self):
        """Load local models and reference photos before subscribing."""
```

### Lines 44–48

```python
    def configure(self):
        """Load local models and reference photos before subscribing."""
        self.camera_topic = self.declare_parameter('camera_topic', '/camera/color/image_raw').value
        output = self.declare_parameter(
            'results_topic', '/humanoid/perception/face_recognition',
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 24 | `def expression_result` |
| 41 | `class FaceRecognitionNode` |
| 44 | `def configure` |
| 98 | `def detect` |
| 105 | `def embed` |
| 111 | `def estimate_expression` |
| 119 | `def load_gallery` |
| 144 | `def enroll` |
| 153 | `def rename_identity` |
| 161 | `def on_image` |
| 232 | `def main` |

## Data, math and interpretation

Track pixel encoding and scale through preprocessing. Depending on the node, output comes from OCR, YOLO, a face embedding gallery, or pose landmarks. Confidence, similarity and expression scales measure different quantities.

Overlap area 20 px² for boxes of area 40 and 50 px² gives IoU 20/(40+50−20)=0.286.

The recorded-camera launch supplies development frames. Physical use depends on actual image encoding, camera calibration when geometry is needed, and provisioned model files.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
