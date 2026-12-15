# yolo_node.py

Turn camera frames into detections, text, identity candidates and landmarks.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Launch selects a camera and runtime. Subscription callbacks hand work to node-specific processing; inspect worker behavior before assuming each incoming frame is processed.

This file is the next implementation boundary to compare. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["ocr_perception.launch"]
  N1["yolo_node"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 30–34

```python
class YOLONode(Node):
    """Run YOLO inference using a latest-frame worker."""

    def __init__(self):

```

### Lines 33–37

```python
    def __init__(self):

        super().__init__("yolo_node")

        default_model = str(yolo_model())
```

### Lines 61–65

```python
            self.declare_parameter(name, value)

        self.image_topic = self.parameter(
            "image_topic"
        )
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 30 | `class YOLONode` |
| 33 | `def __init__` |
| 224 | `def parameter` |
| 228 | `def validate_parameters` |
| 330 | `def image_callback` |
| 348 | `def worker_main` |
| 473 | `def process_frame` |
| 667 | `def statistics` |
| 698 | `def log_statistics` |
| 732 | `def stop` |
| 765 | `def main` |

## Data, math and interpretation

Track pixel encoding and scale through preprocessing. Depending on the node, output comes from OCR, YOLO, a face embedding gallery, or pose landmarks. Confidence, similarity and expression scales measure different quantities.

Overlap area 20 px² for boxes of area 40 and 50 px² gives IoU 20/(40+50−20)=0.286.

The recorded-camera launch supplies development frames. Physical use depends on actual image encoding, camera calibration when geometry is needed, and provisioned model files.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
