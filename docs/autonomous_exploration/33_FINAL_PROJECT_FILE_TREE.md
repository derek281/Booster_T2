# Final Project File Tree

The repository-wide file inventory is in the [project learning course tree](../booster_t2_learning_course/reference/PROJECT_FILE_TREE.md). This audited subset enumerates exploration/SLAM and bridge sources, launch files, tests and configuration, plus system boundaries reviewed for this task.

| File | Role |
|---|---|
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt) | Build/install and executable registration |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/battery.hpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/battery.hpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_bridge.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_bridge.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_teleop.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_teleop.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/package.xml](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/package.xml) | Manifest and dependencies |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) | Native transport and SDK calls |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | C++ bridge and command authorization |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_formatter.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_formatter.cpp) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_action_payloads.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_action_payloads.cpp) | Offline verification source |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_battery_relay.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_battery_relay.cpp) | Offline verification source |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py) | Offline verification source |
| [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_ros_teleop_core.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_ros_teleop_core.cpp) | Offline verification source |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/__init__.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/__init__.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py) | Operator input UI |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) | Grid geometry and BFS |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | Preview and optional gated bridge forwarding |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) | Separate Nav2 action producer |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_playback_node.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_playback_node.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_sensor_rig.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_sensor_rig.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/tum_dataset.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/tum_dataset.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.rviz](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.rviz) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_navigation.yaml](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_navigation.yaml) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_survey.yaml](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_survey.yaml) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_head.urdf](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_head.urdf) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd.rviz](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd.rviz) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd_bridge.yaml](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd_bridge.yaml) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_t2_walk.rviz](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_t2_walk.rviz) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/config/slam.rviz](../../Booster_T2/ros2_ws/src/booster_t2_slam/config/slam.rviz) | Runtime parameters, visual configuration or robot description |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_odometry.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_odometry.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py) | Executable composition and runtime conditions |
| [Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_bench/model.sdf](../../Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_bench/model.sdf) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_cart/model.sdf](../../Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_cart/model.sdf) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_desk/model.sdf](../../Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_desk/model.sdf) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/package.xml](../../Booster_T2/ros2_ws/src/booster_t2_slam/package.xml) | Manifest and dependencies |
| [Booster_T2/ros2_ws/src/booster_t2_slam/reference/gazebo_rgbd_slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/reference/gazebo_rgbd_slam.launch.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/reference/rgbd_odometry_test.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/reference/rgbd_odometry_test.launch.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/reference/rtabmap_rgbd_mapping.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/reference/rtabmap_rgbd_mapping.launch.py) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/setup.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/setup.py) | Build/install and executable registration |
| [Booster_T2/ros2_ws/src/booster_t2_slam/worlds/booster_rgbd_corridor.sdf](../../Booster_T2/ros2_ws/src/booster_t2_slam/worlds/booster_rgbd_corridor.sdf) | Package implementation or declared supporting interface |
| [Booster_T2/ros2_ws/src/booster_t2_slam/worlds/booster_rgbd_room.sdf](../../Booster_T2/ros2_ws/src/booster_t2_slam/worlds/booster_rgbd_room.sdf) | Package implementation or declared supporting interface |
| [Booster_T2/tools/dashboard_simulation_tasks.py](../../Booster_T2/tools/dashboard_simulation_tasks.py) | Virtual status and goal socket |
| [Booster_T2/tools/t2_frontier_explorer.py](../../Booster_T2/tools/t2_frontier_explorer.py) | Gazebo/MuJoCo running planner |

## Documentation tree

- 00 Start Here
- 01 Existing Package Analysis
- 02 Autonomous Exploration Fundamentals
- 03 Complete System Architecture
- 04 Source Code Line By Line
- 05 File And Function Connections
- 06 Ros2 Topics Services Actions
- 07 Slam Integration Guide
- 08 Occupancy Grid Processing
- 09 Frontier Detection Algorithm
- 10 Frontier Selection Algorithm
- 11 Global Path Planning
- 12 Local Navigation And Obstacle Avoidance
- 13 Nav2 Configuration Guide
- 14 Costmap Configuration Guide
- 15 Booster Sdk Locomotion Interface
- 16 Velocity Command Bridge
- 17 Tf And Odometry Requirements
- 18 Humanoid Navigation Constraints
- 19 Safety And Command Authorization
- 20 Simulation Testing Guide
- 21 Physical Robot Integration Guide
- 22 Complete Physical Startup Guide
- 23 Autonomous Exploration Operation Manual
- 24 Dashboard Integration Guide
- 25 Exploration Completion And Map Saving
- 26 Missing Functionality Analysis
- 27 Additional Code Implementation Guide
- 28 Offline Installation Guide
- 29 Troubleshooting Guide
- 30 Physical Validation Checklist
- 31 Complete Command Reference
- 32 Development And Test Report
- 33 Final Project File Tree

- algorithms/ · 6 documents
- source_files/ · 11 documents
- operating_cases/ · 21 documents
- faults/ · 10 documents



[Start here](00_START_HERE.md)
