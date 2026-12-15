# Sim-to-Real · Package Overview

Make differences in clocks, frame conventions, units, hardware and observation quality visible before using robot control.

The installed capture and stationary scan tools are evidence-gathering entry points. The native input monitor is its own package.

```mermaid
flowchart LR
  N0["Input and provenance"]
  N1["capture"]
  N2["stationary_scan"]
  N3["Output or state"]
  N0 --> N1 --> N2 --> N3
```

[setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py) · [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) · [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) · [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py)

[Course index](../00_START_HERE.md)
