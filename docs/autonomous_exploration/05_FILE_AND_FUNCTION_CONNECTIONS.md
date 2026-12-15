# File And Function Connections

| Event | Calling file/function | Next stage |
|---|---|---|
| Launch | physical_exploration.launch.py, generate_launch_description | main initializes ROS, constructs PhysicalFrontier and spins |
| Map arrival | physical_frontier.map_received | FrontierGrid; publish observed area |
| Depth arrival | depth_received | Validate stamp, encoding, center samples and clearance |
| Timer, 0.1 s | tick | TF → BFS as needed → segment/lookahead checks → send |
| Service | start_exploration or cancel_exploration | Change enabled state; cancel clears route/permit and sends zero |
| Bridge velocity | HandleCmdVel | RosTeleopCore → Wrapper → optional SDK |
| Bridge timer | HandleWatchdog | Evaluate stale command and stop decision |
| Planner-only goal | RgbdNavigationGoal.plan | ComputePathToPose goal and result futures |
| Shutdown | main finally | Zero request if ROS still running, destroy node |

Independent callbacks can interleave. Discovery and timer scheduling are runtime evidence.

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [booster_t2_teleop_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · [rgbd_navigation_goal.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py)

[Start here](00_START_HERE.md)
