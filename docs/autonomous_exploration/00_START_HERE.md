# Booster T2 autonomous exploration · start here

**Readiness: PHYSICAL INTEGRATION REQUIRES ADDITIONAL DEVELOPMENT.** The existing package can produce preview routes from a fresh grid and pose. It has an optional official-SDK bridge path, but this audit did not establish physical navigation, obstacle safety, completion or robot-side stop behavior.

Start with the package analysis and architecture. Use the physical startup guide for passive commissioning only, the case chapters for specific failures, and the test report for reproduced behavior and the development plan. All source changes are proposals inside this documentation.


## Main chapters

- [01 Existing Package Analysis](01_EXISTING_PACKAGE_ANALYSIS.md)
- [02 Autonomous Exploration Fundamentals](02_AUTONOMOUS_EXPLORATION_FUNDAMENTALS.md)
- [03 Complete System Architecture](03_COMPLETE_SYSTEM_ARCHITECTURE.md)
- [04 Source Code Line By Line](04_SOURCE_CODE_LINE_BY_LINE.md)
- [05 File And Function Connections](05_FILE_AND_FUNCTION_CONNECTIONS.md)
- [06 Ros2 Topics Services Actions](06_ROS2_TOPICS_SERVICES_ACTIONS.md)
- [07 Slam Integration Guide](07_SLAM_INTEGRATION_GUIDE.md)
- [08 Occupancy Grid Processing](08_OCCUPANCY_GRID_PROCESSING.md)
- [09 Frontier Detection Algorithm](09_FRONTIER_DETECTION_ALGORITHM.md)
- [10 Frontier Selection Algorithm](10_FRONTIER_SELECTION_ALGORITHM.md)
- [11 Global Path Planning](11_GLOBAL_PATH_PLANNING.md)
- [12 Local Navigation And Obstacle Avoidance](12_LOCAL_NAVIGATION_AND_OBSTACLE_AVOIDANCE.md)
- [13 Nav2 Configuration Guide](13_NAV2_CONFIGURATION_GUIDE.md)
- [14 Costmap Configuration Guide](14_COSTMAP_CONFIGURATION_GUIDE.md)
- [15 Booster Sdk Locomotion Interface](15_BOOSTER_SDK_LOCOMOTION_INTERFACE.md)
- [16 Velocity Command Bridge](16_VELOCITY_COMMAND_BRIDGE.md)
- [17 Tf And Odometry Requirements](17_TF_AND_ODOMETRY_REQUIREMENTS.md)
- [18 Humanoid Navigation Constraints](18_HUMANOID_NAVIGATION_CONSTRAINTS.md)
- [19 Safety And Command Authorization](19_SAFETY_AND_COMMAND_AUTHORIZATION.md)
- [20 Simulation Testing Guide](20_SIMULATION_TESTING_GUIDE.md)
- [21 Physical Robot Integration Guide](21_PHYSICAL_ROBOT_INTEGRATION_GUIDE.md)
- [22 Complete Physical Startup Guide](22_COMPLETE_PHYSICAL_STARTUP_GUIDE.md)
- [23 Autonomous Exploration Operation Manual](23_AUTONOMOUS_EXPLORATION_OPERATION_MANUAL.md)
- [24 Dashboard Integration Guide](24_DASHBOARD_INTEGRATION_GUIDE.md)
- [25 Exploration Completion And Map Saving](25_EXPLORATION_COMPLETION_AND_MAP_SAVING.md)
- [26 Missing Functionality Analysis](26_MISSING_FUNCTIONALITY_ANALYSIS.md)
- [27 Additional Code Implementation Guide](27_ADDITIONAL_CODE_IMPLEMENTATION_GUIDE.md)
- [28 Offline Installation Guide](28_OFFLINE_INSTALLATION_GUIDE.md)
- [29 Troubleshooting Guide](29_TROUBLESHOOTING_GUIDE.md)
- [30 Physical Validation Checklist](30_PHYSICAL_VALIDATION_CHECKLIST.md)
- [31 Complete Command Reference](31_COMPLETE_COMMAND_REFERENCE.md)
- [32 Development And Test Report](32_DEVELOPMENT_AND_TEST_REPORT.md)
- [33 Final Project File Tree](33_FINAL_PROJECT_FILE_TREE.md)

## Algorithms

- [Breadth First Search And Astar](algorithms/breadth_first_search_and_astar.md)
- [Completion And Map Persistence](algorithms/completion_and_map_persistence.md)
- [Distance Transform And Frontiers](algorithms/distance_transform_and_frontiers.md)
- [Frontier Scoring And Backoff](algorithms/frontier_scoring_and_backoff.md)
- [Lookahead And Depth Gate](algorithms/lookahead_and_depth_gate.md)
- [Occupancy Coordinates](algorithms/occupancy_coordinates.md)

## Source Files

- [Autonomy Permit](source_files/autonomy_permit.md)
- [Booster Sdk Locomotion Backend](source_files/booster_sdk_locomotion_backend.md)
- [Booster T2 Teleop Node](source_files/booster_t2_teleop_node.md)
- [Dashboard Simulation Tasks](source_files/dashboard_simulation_tasks.md)
- [Frontier Route](source_files/frontier_route.md)
- [Physical Exploration Launch](source_files/physical_exploration_launch.md)
- [Physical Frontier](source_files/physical_frontier.md)
- [Rgbd Navigation Config](source_files/rgbd_navigation_config.md)
- [Rgbd Navigation Goal](source_files/rgbd_navigation_goal.md)
- [Slam Launch](source_files/slam_launch.md)
- [Walking Frontier Explorer](source_files/walking_frontier_explorer.md)

## Operating Cases

- [01 Robot Connected Without Project Nodes](operating_cases/01_robot_connected_without_project_nodes.md)
- [02 Camera And External Odometry Present](operating_cases/02_camera_and_external_odometry_present.md)
- [03 Camera Present Without Usable Odometry](operating_cases/03_camera_present_without_usable_odometry.md)
- [04 Slam Runs Without Map Samples](operating_cases/04_slam_runs_without_map_samples.md)
- [05 Map Available But Localization Missing](operating_cases/05_map_available_but_localization_missing.md)
- [06 Map And Tf Available Nav2 Inactive](operating_cases/06_map_and_tf_available_nav2_inactive.md)
- [07 Nav2 Active No Frontier](operating_cases/07_nav2_active_no_frontier.md)
- [08 Frontiers Exist But Unreachable](operating_cases/08_frontiers_exist_but_unreachable.md)
- [09 Goal Accepted No Path Returned](operating_cases/09_goal_accepted_no_path_returned.md)
- [10 Path Exists No Velocity](operating_cases/10_path_exists_no_velocity.md)
- [11 Velocity Present But Physical Forwarding Absent](operating_cases/11_velocity_present_but_physical_forwarding_absent.md)
- [12 Unexpected Obstacle](operating_cases/12_unexpected_obstacle.md)
- [13 Camera Loss](operating_cases/13_camera_loss.md)
- [14 Localization Loss](operating_cases/14_localization_loss.md)
- [15 Sdk Communication Loss](operating_cases/15_sdk_communication_loss.md)
- [16 Exploration Process Crashes](operating_cases/16_exploration_process_crashes.md)
- [17 Reconnect After Failure](operating_cases/17_reconnect_after_failure.md)
- [18 Operator Cancels](operating_cases/18_operator_cancels.md)
- [19 Exploration Reaches End](operating_cases/19_exploration_reaches_end.md)
- [20 Existing Map Reused](operating_cases/20_existing_map_reused.md)
- [21 Dashboard Slam Perception And Exploration Concurrently](operating_cases/21_dashboard_slam_perception_and_exploration_concurrently.md)

## Faults

- [Camera Stale](faults/camera_stale.md)
- [Command Unforwarded](faults/command_unforwarded.md)
- [Explorer Crash](faults/explorer_crash.md)
- [Goal Unreachable](faults/goal_unreachable.md)
- [Map Silent](faults/map_silent.md)
- [Obstacle In Path](faults/obstacle_in_path.md)
- [Planner Did Not Return Path](faults/planner_did_not_return_path.md)
- [Pose Unavailable](faults/pose_unavailable.md)
- [Reconnect](faults/reconnect.md)
- [Sdk Link Loss](faults/sdk_link_loss.md)
