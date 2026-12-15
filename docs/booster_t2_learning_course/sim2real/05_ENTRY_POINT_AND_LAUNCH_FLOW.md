# Sim-to-Real · Entry Point And Launch Flow

The installed capture and stationary scan tools are evidence-gathering entry points. The native input monitor is its own package.

[setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py) · lines 15–16 in the inspected worktree.

```python
    entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']},
)
```

Read arguments and dependency checks before the first constructor. Distinguish launch actions from executable entry points and imported helpers.

[Course index](../00_START_HERE.md)
