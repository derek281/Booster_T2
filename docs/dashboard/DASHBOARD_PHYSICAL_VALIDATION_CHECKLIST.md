# Physical validation checklist

| Gate | Evidence still required |
|---|---|
| Network | Correct interface, robot addressing and separate ROS/SDK DDS settings |
| Observation | Current, identified joint/IMU/state, measured camera images, correct timestamps |
| Partial startup | Unavailable camera, SLAM, exploration and SDK correctly distinguish waiting from stale/error |
| Mapping | Calibrated optical TF and synchronized RGB-D, valid odometry and saved database |
| Perception | Actual model files, input rates, OCR and detections correlated to camera input |
| Exploration | Passive frontier preview and scope of avoidance; no assumed complete mission |
| Control | Official compatible firmware/SDK, command ownership, authorized mode, watchdog and hard stop evidence |
| Recovery | Link loss, stale or missing input, cancellation, restart and separately approved supervised movement |

The hardware was unavailable. This checklist remains open and the robot should be commissioned one layer at a time.

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
