# Sim-to-Real · File Connections

Follow the installed entry point, then verify who constructs the receiver and who publishes matching data. Files listed together may run in separate processes.

[setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py) · [capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) · [stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) · [setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py)

[setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py) · lines 15–16 in the inspected worktree.

```python
    entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']},
)
```

[Course index](../00_START_HERE.md)
