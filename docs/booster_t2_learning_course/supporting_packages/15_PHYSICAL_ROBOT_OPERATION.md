# Interfaces, bringup and SDK bridge · Physical Robot Operation

Read the telemetry and request validation paths first. Physical execution is governed by the bridge configuration and separate robot-side conditions.

```mermaid
flowchart LR
  N0["Firmware or robot sensors"]
  N1["Verified interfaces and frames"]
  N2["Interfaces, bringup and SDK bridge"]
  N3["Read-only evidence and explicitly scoped control"]
  N0 --> N1 --> N2 --> N3
```

[17_COMPLETE_PHYSICAL_ROBOT_STARTUP.md](../17_COMPLETE_PHYSICAL_ROBOT_STARTUP.md)

[Course index](../00_START_HERE.md)
