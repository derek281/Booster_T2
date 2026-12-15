# File execution map

Read startup as a partial order. Declarations precede node initialization, but independent nodes can start and process messages concurrently.

| Trigger | Calling file | Handler or boundary | Result |
|---|---|---|---|
| Walking launcher | [run_t2_walk.sh](../../Booster_T2/tools/run_t2_walk.sh) | exec of the chosen interpreter | Walk runner starts, then child processes build the scene and graph. |
| SLAM launch | [slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) | OpaqueFunction and mapping include | RTAB-Map settings reflect the launch profile. |
| Image arrival | [ocr_node.py](../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) | image_callback, processing_loop, process_frame | Worker processes a converted image. |
| Retarget executable | [bvh_retarget_node.py](../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) | main and preview node | Motion becomes viewer state. |
| Browser goal | [SimulationNavigation.tsx](../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) | HTTP to [simulation.py](../../Booster_T2/dashboard/backend/app/api/simulation.py), then simulator receiver | Active planner target after validation. |
| Physical mapper | [physical_exploration.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) | physical_frontier construction and runtime callbacks | Goal preview/control depends on explicit configuration and guards. |
| Native lifecycle | [booster_t2_teleop_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | rclcpp init, node spin and shutdown | ROS endpoints exist during node lifetime. |

Use the generated launch inventory for static declarations and per-file tutorials for definitions. A source-level search alone cannot resolve all runtime substitutions.
