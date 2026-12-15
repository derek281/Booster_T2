# Simulation versus physical interfaces

| Signal | Existing simulation | Physical deployment |
| --- | --- | --- |
| Joint position and velocity | MuJoCo qpos/qvel and Gazebo JointState | Verified feedback and name/axis mapping; source ROS type depends on firmware bridge |
| Base pose | MuJoCo free-joint and Gazebo ground truth | Calibrated odometry and TF with uncertainty; no Gazebo truth |
| IMU | Simulator or policy observation | Measured IMU axes, gravity convention and timestamps |
| Robot model | T2 31-DOF MJCF and URDF variants including distinct grippers | Match delivered model, hands, limits and sensor mounting |
| Camera | Gazebo synthetic RGB-D and calibration | Original head RGB/depth and actual CameraInfo |
| Time | /clock and physics time | One measured wall-clock or explicitly converted device-clock policy |
| Command | Simulator target or normalized Twist | SDK high-level walking contract plus qualified authorization |

A free joint commonly stores world translation followed by a MuJoCo scalar-first quaternion; scalar ROS message fields are named x/y/z/w. The current walking tool assigns the values to the named fields. Actuator order is checked against the simulator policy, which is independent of the physical firmware's motor indices.
