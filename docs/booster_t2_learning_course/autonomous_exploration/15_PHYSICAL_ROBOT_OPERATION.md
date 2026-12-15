# Autonomous exploration · Physical Robot Operation

The physical exploration launch exposes an explicit hardware_motion argument defaulting to false. Read the preview graph and permit handling independently of the Gazebo goal socket.

```mermaid
flowchart LR
  N0["Firmware or robot sensors"]
  N1["Verified interfaces and frames"]
  N2["Autonomous exploration"]
  N3["Read-only evidence and explicitly scoped control"]
  N0 --> N1 --> N2 --> N3
```

[17_COMPLETE_PHYSICAL_ROBOT_STARTUP.md](../17_COMPLETE_PHYSICAL_ROBOT_STARTUP.md)

[Course index](../00_START_HERE.md)
