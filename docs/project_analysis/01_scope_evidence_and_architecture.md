# Scope, evidence and architecture

[Complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)

## 1. Scope, evidence and architecture

- **Source-verified** means the current file or installed artifact contains the declaration, implementation, or configuration described.
- **Inferred** relationships arise from names, conditional launch actions, framework contracts, and static call sites. Runtime substitutions, overloading, injected objects and native binary internals can still change the result.
- **Hardware-unverified** includes the actual camera publishers, clock synchronization, DDS endpoint availability, firmware compatibility, joint calibration, and physical motion outcomes.
- Git-tracked and unignored untracked current source are parsed from the working tree. Generated overlays, package caches, third-party SDKs and model binaries are classified separately in the inventory and tree. Symlinks are recorded without recursing through the target. Git object internals and agent/credential directories are listed as boundaries without reading their contents.
- ROS node names, package names, executable names and topic names are different identifiers. A process can create one or more nodes. A configuration string or remapping alone neither instantiates a publisher nor proves that data flowed.

```mermaid
flowchart LR
    Shell["Bash / ROS 2 launch"] --> Bringup["booster_t2_bringup"]
    Bringup --> SIM["Gazebo cart and articulated head"]
    Bringup --> Passive["Physical observation modes"]
    SIM --> RGBD["RGB-D, CameraInfo, time and TF"]
    Passive --> RGBD
    RGBD --> Monitor["native adapter readiness"]
    RGBD --> SLAM["RTAB-Map"]
    RGBD --> Perception["Independent YOLO / OCR"]
    SLAM --> RViz["RViz point cloud and occupancy grid"]
    SLAM --> Frontier["Frontier route and preview Twist"]
    SIM --> Capture["Sim2Real joint capture"]
    Capture --> Preview["JSON and preview JointState"]
    Frontier -. "Separate authorized deployment" .-> Bridge["C++ SDK bridge"]
    Bridge --> Controller["Booster vendor locomotion"]
    Walk["MuJoCo T2 walking + Gazebo pose sync"] --> RGBD
    Walk --> Dashboard["Local dashboard telemetry and window capture"]
```

