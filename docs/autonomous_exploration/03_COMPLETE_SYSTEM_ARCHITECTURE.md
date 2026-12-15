# Complete System Architecture

Three graphs matter.

## Physical preview
```mermaid
flowchart LR
  S0["Robot RGB, depth, calibration and pose"]
  S1["RTAB-Map"]
  S2["Occupancy grid and TF"]
  S3["physical_frontier"]
  S4["Path, coverage, status and preview Twist"]
  S0 --> S1 --> S2 --> S3 --> S4
```
## Conditional SDK path
```mermaid
flowchart LR
  S0["Optional frontier Twist"]
  S1["C++ teleop validation"]
  S2["Official SDK backend"]
  S3["Firmware"]
  S0 --> S1 --> S2 --> S3
```
## Simulation and separate planner preview
```mermaid
flowchart LR
  S0["Simulated inputs"]
  S1["RTAB-Map"]
  S2["Gazebo walker or ComputePathToPose preview"]
  S3["Virtual route or planner path"]
  S0 --> S1 --> S2 --> S3
```
The physical exploration launch can start SLAM and RViz. The motion bridge, permit UI and Nav2 controller each have separate ownership. The Nav2 preview starts planner_server, lifecycle manager and a local planner action client.

[physical_exploration.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · [rgbd_navigation.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py) · [run_t2_gazebo_walk.py](../../Booster_T2/tools/run_t2_gazebo_walk.py)

[Start here](00_START_HERE.md)
