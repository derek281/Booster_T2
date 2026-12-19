# Booster T2 Robotics Project

See the [WSL Docker quickstart](docker/README.md) for Ubuntu 24.04 and ROS 2 Kilted.

The Booster T2 robot stack integrates the Booster Robotics SDK, ROS 2 Humble,
and an operator dashboard. The shared ROS 2 workspace includes the robot
bridges, message interfaces, and a perception package for live and offline use.

## Repository structure

```text
Booster_T2/
└── Booster_T2/
    ├── dashboard/
    ├── python/
    ├── ros2_ws/
    │   └── src/
    │       └── booster_t2_perception/
    ├── sdk/
    └── src/
```

The [robot stack runbook](./Booster_T2/README.md) covers workspace builds and
dashboard startup. The [perception package](./Booster_T2/ros2_ws/src/booster_t2_perception/)
includes virtual cameras, OCR, YOLO detection and segmentation, face detection,
and fusion nodes.
