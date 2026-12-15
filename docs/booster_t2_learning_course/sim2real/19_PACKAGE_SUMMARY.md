# Sim-to-Real · Package Summary

Make differences in clocks, frame conventions, units, hardware and observation quality visible before using robot control.

The installed capture and stationary scan tools are evidence-gathering entry points. The native input monitor is its own package.

Observation compatibility means checking both element order and dimensions, then signs, units, stamps and frame IDs. A learned policy can be sensitive to each mismatch.

The capture and stationary audit tools should be studied separately from vendor locomotion backends and any physical execution gate.

Read these in order: [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py) · [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) · [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) · [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py). Begin with the startup profile and follow the corresponding callback in the chosen runtime.

[Course index](../00_START_HERE.md)
