# RGB-D SLAM · Package Overview

Estimate where the camera moved and assemble observations into a reusable map.

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

```mermaid
flowchart LR
  N0["Input and provenance"]
  N1["rgbd_mapping.launch"]
  N2["sim_cart_pose"]
  N3["Output or state"]
  N0 --> N1 --> N2 --> N3
```

[slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · [rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · [sim_cart_pose.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py) · [validate_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py)

[Course index](../00_START_HERE.md)
