# Simulation and physical robot operation

Simulation supplies measurable state from a controlled scene. Physical data has real clocks, firmware-specific interfaces, calibration error and less predictable delays. Keep provenance attached to a stream.

| Component | Simulation | Physical integration |
|---|---|---|
| RGB-D calibration | Rendered scene and simulated camera parameters | Actual camera outputs, alignment, lens model, timestamp and TF |
| Base pose | Gazebo pose prior or simulated controller pose, depending on launch | Firmware odometry/TF or configured RGB-D odometry |
| Joint motion | MuJoCo joint state and simulated dynamics | Physical joint feedback and firmware safety/locomotion control |
| Clock | Simulator clock and consistent use_sim_time | System / producer clock alignment |
| Navigation | Dashboard simulator socket and virtual planner | Physical preview and separately gated locomotion path; verify firmware and runtime |
| Perception | Recorded media and rendered frames | Sensor rate and model artifacts on the deployed host |
| Retargeting | Playback and trajectory archive | Independent joint/range/dynamics validation before physical use |
| Telemetry | Mock or simulator-derived dashboard records | ROS/SDK relay and identities observed on the exact graph |

```mermaid
flowchart LR
  N0["Gazebo and MuJoCo"]
  N1["Simulated state"]
  N2["Common data semantics"]
  N3["ROS consumers"]
  N0 --> N1 --> N2 --> N3
```

```mermaid
flowchart LR
  N0["Firmware and physical camera"]
  N1["Calibrated measurements"]
  N2["Common data semantics"]
  N3["ROS consumers"]
  N0 --> N1 --> N2 --> N3
```

Inspect [physical_exploration.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py), [stationary_scan.py](../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) and [dashboard_simulation_tasks.py](../../Booster_T2/tools/dashboard_simulation_tasks.py) for the separation.
