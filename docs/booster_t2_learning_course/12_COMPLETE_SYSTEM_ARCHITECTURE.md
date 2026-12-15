# Complete system architecture

Each arrow below crosses an interface with its own type, lifetime, timing and authority.

### Development and simulated sensors
```mermaid
flowchart LR
  N0["Developer PC / WSL"]
  N1["Gazebo world and bridge"]
  N2["ROS images / calibration / clock"]
  N3["RTAB-Map"]
  N4["RViz and dashboard"]
  N0 --> N1 --> N2 --> N3 --> N4
```

### Walking simulation
```mermaid
flowchart LR
  N0["Dashboard target or RViz"]
  N1["Map-frame planner"]
  N2["MuJoCo model and controller"]
  N3["Gazebo display and camera pose"]
  N0 --> N1 --> N2 --> N3
```

### Physical observation chain
```mermaid
flowchart LR
  N0["Booster T2 firmware and camera"]
  N1["Ethernet ROS / native DDS"]
  N2["Onboard or offboard consumer"]
  N3["Map, detection or capture"]
  N4["Dashboard"]
  N0 --> N1 --> N2 --> N3 --> N4
```

### Physical command boundary
```mermaid
flowchart LR
  N0["Selected input"]
  N1["ROS validation and permit boundary"]
  N2["SDK-facing bridge"]
  N3["Firmware controller"]
  N0 --> N1 --> N2 --> N3
```

Read the actual orchestration in [full_system.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py), the simulator in [run_t2_gazebo_walk.py](../../Booster_T2/tools/run_t2_gazebo_walk.py), and the SDK boundary in [booster_sdk_locomotion_backend.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp). Keep hardware motion and simulator commands on their own authority paths.
