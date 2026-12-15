# How Python and C++ connect

There are several different mechanisms. A launch declaration starts a process. Topic or service traffic passes serialized data even when both ends happen to be on one host.

| Python side | Native program or library | Mechanism | Data and condition |
|---|---|---|---|
| [rgbd_mapping.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) | Installed RTAB-Map launch and executables | Include and process creation | Arguments, topic remaps and parameters; final executable comes from the installed ROS package. |
| [physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | C++ RTAB-Map | ROS topics and TF | Occupancy grid and stamped pose when middleware endpoints match. |
| [simulation.py](../../Booster_T2/dashboard/backend/app/api/simulation.py) | Virtual walk controller | Unix datagram, with native libraries behind the simulated policy | JSON goal and status tracked by request ID; simulated walk only. |
| [bvh_retarget_node.py](../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | MuJoCo native engine | Installed Python bindings | Numeric model and joint arrays when preview or retargeting runs. |
| [ocr_node.py](../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) | OpenCV processing | Installed extension bindings | Image arrays and conversion results. |
| [run_t2_gazebo_walk.py](../../Booster_T2/tools/run_t2_gazebo_walk.py) | Gazebo, RViz and ROS launch processes | Process creation plus ROS transport | Argument vectors, config paths and later sensor samples. |
| [full_system.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py) | Native bridge nodes from CMake | Shared launch configuration | Examine actual conditions and executable declarations. |

When launch creates a node action, its installed prefix resolves the executable. The OS loads it, its compiled main initializes ROS, and launch-generated ROS arguments alter its parameters and name resolution. The remote C++ source of RTAB-Map is an external implementation boundary.
