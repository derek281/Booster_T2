# ocr_node.py

Turn camera frames into detections, text, identity candidates and landmarks.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Launch selects a camera and runtime. Subscription callbacks hand work to node-specific processing; inspect worker behavior before assuming each incoming frame is processed.

This file is the first implementation step to read. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["ocr_perception.launch"]
  N1["ocr_node"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 24–28

```python
class OCRNode(Node):

    def __init__(self):

        super().__init__("ocr_node")
```

### Lines 26–30

```python
    def __init__(self):

        super().__init__("ocr_node")

        # 01. Declare configurable parameters.
```

### Lines 32–36

```python
        self.declare_parameter(
            "image_topic", "/camera/image_raw"
        )

        self.declare_parameter(
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 24 | `class OCRNode` |
| 26 | `def __init__` |
| 216 | `def image_callback` |
| 234 | `def processing_loop` |
| 323 | `def process_frame` |
| 512 | `def stop` |
| 551 | `def main` |

## Data, math and interpretation

Track pixel encoding and scale through preprocessing. Depending on the node, output comes from OCR, YOLO, a face embedding gallery, or pose landmarks. Confidence, similarity and expression scales measure different quantities.

Overlap area 20 px² for boxes of area 40 and 50 px² gives IoU 20/(40+50−20)=0.286.

The recorded-camera launch supplies development frames. Physical use depends on actual image encoding, camera calibration when geometry is needed, and provisioned model files.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).

## Trace the newest-frame handoff

| Line | Execution and consequence |
|---:|---|
| 216 | The executor calls image_callback with a ROS Image; conversion waits for the worker. |
| 220 | Enter the condition lock before updating the shared slot. |
| 222–223 | A stopped node exits before retaining a frame. |
| 225 | Count an arrived frame even when inference has not started. |
| 227–228 | An occupied slot counts as a replacement. This is a latency policy with a dropped-work tradeoff. |
| 230 | Save the latest message, including its source stamp and image encoding. |
| 232 | Wake the sleeping worker so it can take pending input. |
| 234–259 | Construct OCR in the processing thread. Initialization failure clears running and wakes waiters so they can observe the failure. |

With 30 incoming frames per second and an engine taking 0.2 s per frame, the worker can process roughly five frames per second under sustained load. The replacement counter helps distinguish processing pressure from missing camera traffic.
