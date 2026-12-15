# Perception · Software Architecture

Launch selects a camera and runtime. Subscription callbacks hand work to node-specific processing; inspect worker behavior before assuming each incoming frame is processed.

```mermaid
flowchart LR
  N0["ocr_perception.launch.py"]
  N1["ocr_node.py"]
  N2["yolo_node.py"]
  N3["face_recognition_node.py"]
  N0 --> N1 --> N2 --> N3
```

This is the reading sequence. Direct calls and process/message boundaries are identified in the next chapter.

[Course index](../00_START_HERE.md)
