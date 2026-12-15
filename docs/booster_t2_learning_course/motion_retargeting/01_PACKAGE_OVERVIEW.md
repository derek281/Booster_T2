# Motion retargeting · Package Overview

Convert motion recorded on a human skeleton to a trajectory for a Booster model.

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

```mermaid
flowchart LR
  N0["Input and provenance"]
  N1["bvh"]
  N2["bvh_retarget_node"]
  N3["Output or state"]
  N0 --> N1 --> N2 --> N3
```

[bvh_retarget.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py) · [bvh.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py) · [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) · [batch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py)

[Course index](../00_START_HERE.md)
