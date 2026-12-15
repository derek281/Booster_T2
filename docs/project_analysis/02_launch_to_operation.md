# Launch to operation

[Complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)

## 2. Launch to operation

### 2.1 Integrated Gazebo

`Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py:13` resolves arguments inside `assemble`. It starts the input monitor and Sim2Real recorder. In SIM, `simulation.launch.py:92` checks ownership of the ROS domain and Gazebo partition, generates a corridor SDF from the sensor rig, and starts the server, bridges, and head transform publisher. The `sim_cart_pose` executable relays the Gazebo model's timestamped pose as `gazebo_cart_odom → base_footprint`; raw wheel odometry remains a separate observation. `slam.launch.py:21` loads the shared mapping wrapper and optionally RViz.

The integrated waypoint scanner is an opt-in SIM feature. It sends simulated head-yaw `Float64` commands, waits for measured yaw and fresh camera samples, and advances the viewpoint list. The default recorder listens to cart head joint feedback. Set `start_simulator:=false` and the walking `joint_topic` to observe an existing walking process instead.

### 2.2 Walking simulation and dashboard

`Booster_T2/tools/run_t2_walk.sh` selects the local runtime and invokes `run_t2_gazebo_walk.py` for Gazebo walking. The Python process runs the MuJoCo walking controller, syncs model poses to Gazebo, and publishes camera transforms using Gazebo timestamps. RTAB-Map independently integrates the RGB-D frames. `--explore` runs the walking frontier planner. `--click-to-walk` performs the survey and accepts a clicked route after it returns.

With `--dashboard`, the runner writes measured state and starts local X11 window capture. The dashboard backend reads the JSON/JPEG files and streams frames over HTTP. Manual commands and automation state travel over a local Unix datagram socket to the simulated controller. The dashboard Teleoperation and Simulation pages use different execution paths.

### 2.3 Physical observation and execution

`physical_robot.launch.py` wraps the shared SLAM entry point. It assumes a separately provided and calibrated sensor graph. Integrated SHADOW and REAL do not start the physical command bridge. The separate physical exploration launch defaults to hardware motion off. For a commissioned setup, the explorer may submit high-level velocity through the existing C++ bridge while an operator permit, data freshness and motion guards allow it. The vendor locomotion controller owns actuation. Saved simulated joint observations remain visualization data.

### 2.4 Event sequence

```mermaid
sequenceDiagram
    participant S as Sensor publishers
    participant R as ROS 2 middleware
    participant M as RTAB-Map subscriber
    participant G as Map outputs
    participant F as Frontier timer
    participant V as RViz
    S->>R: RGB, aligned depth, calibration and TF
    R->>M: Compatible, synchronized samples
    M->>M: Look up camera and odometry transforms
    M->>G: Publish available mapping products
    G->>V: Occupancy or PointCloud2 based on display
    G->>F: Occupancy grid
    F->>F: Check pose, clearance and reachable frontier
    F->>V: Publish path for inspection
```

