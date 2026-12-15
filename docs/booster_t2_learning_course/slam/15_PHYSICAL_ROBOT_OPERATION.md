# RGB-D SLAM · Physical Robot Operation

The physical launch expects firmware camera streams and a matching frame chain. The cart preset can inject a Gazebo-derived pose prior, which changes how mapping error should be interpreted.

```mermaid
flowchart LR
  N0["Firmware or robot sensors"]
  N1["Verified interfaces and frames"]
  N2["RGB-D SLAM"]
  N3["Read-only evidence and explicitly scoped control"]
  N0 --> N1 --> N2 --> N3
```

[17_COMPLETE_PHYSICAL_ROBOT_STARTUP.md](../17_COMPLETE_PHYSICAL_ROBOT_STARTUP.md)

[Course index](../00_START_HERE.md)
