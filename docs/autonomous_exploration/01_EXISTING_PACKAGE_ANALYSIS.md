# Existing Package Analysis

The package is **booster_t2_slam**. The physical frontier executable is **physical_frontier**. The Gazebo walker and Nav2 planner have separate execution paths.

**Readiness: PHYSICAL INTEGRATION REQUIRES ADDITIONAL DEVELOPMENT.**

| Capability | Implementation | Software evidence | Physical gap |
|---|---|---|---|
| RGB, depth, CameraInfo | SLAM launch inputs and depth callback | Depth callback mock passed | Verify firmware names, encoding and camera geometry |
| Odometry and TF | TF, topic and RGB-D modes | Separate sim pose sources | Verify TF owners, frames and stamps |
| SLAM, map and localization | External RTAB-Map | Existing Gazebo integration | Measure physical tracking and throughput |
| Occupancy parsing | Fresh axis-aligned map path | Mock validated valid and rotated inputs; malformed length raised | Harden parsing before trial |
| Frontier detection | Distance transform and unknown boundary | Pure grid tests passed | Measure footprint and reachable geometry |
| Clustering and ranking | Nearest reachable qualifying BFS cell | Same strategy in mock; separate sim logic | Physical clustering/ranking absent |
| Goal and global route | Four-connected BFS; separate Nav2 ComputePathToPose | Mock BFS passed | Validate a physical preview on measured map |
| Local navigation | Short lookahead, grid segments, depth stop gate | Mock preview exercised | No full physical obstacle or terrain avoidance |
| Costmap | External Nav2 preview static/inflation | Config inspected | No active physical local costmap in frontier path |
| Velocity | Twist preview and optional C++ bridge input | Mock preview passed | Verify rates, semantics and exclusive ownership |
| SDK, permit and watchdog | Conditional bridge plus explicit gates | Existing C++ dry-run core passed | SDK handshake, errors, stop latency and motion unverified |
| Cancellation and failures | Trigger clears route and local input checks suppress output | Mock cancel, stale TF, obstacle passed | End-to-end faults and safe restart pending |
| Completion | No reachable frontier status with periodic retries | Known-map no-frontier check passed | No terminal complete/incomplete result |
| Map persistence | RTAB-Map database and separate dashboard mapping saves | Source evidence | No mission-owned save/reuse contract |
| Dashboard | Virtual navigation active in separate subsystem | Existing sim API and controller | Physical exploration UI is not established |

[Missing Functionality Analysis](26_MISSING_FUNCTIONALITY_ANALYSIS.md) · [Physical Validation Checklist](30_PHYSICAL_VALIDATION_CHECKLIST.md) · [Development And Test Report](32_DEVELOPMENT_AND_TEST_REPORT.md)

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [frontier_route.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · [physical_exploration.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · [rgbd_navigation_goal.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py)

[Start here](00_START_HERE.md)
