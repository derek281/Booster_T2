# Motion retargeting · Software Architecture

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

```mermaid
flowchart LR
  N0["bvh_retarget.launch.py"]
  N1["bvh.py"]
  N2["bvh_retarget_node.py"]
  N3["batch.py"]
  N0 --> N1 --> N2 --> N3
```

This is the reading sequence. Direct calls and process/message boundaries are identified in the next chapter.

[Course index](../00_START_HERE.md)
