# RGB-D SLAM · Software Architecture

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

```mermaid
flowchart LR
  N0["slam.launch.py"]
  N1["rgbd_mapping.launch.py"]
  N2["sim_cart_pose.py"]
  N3["validate_slam.py"]
  N0 --> N1 --> N2 --> N3
```

This is the reading sequence. Direct calls and process/message boundaries are identified in the next chapter.

[Course index](../00_START_HERE.md)
