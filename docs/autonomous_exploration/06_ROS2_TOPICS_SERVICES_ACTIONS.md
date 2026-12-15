# Ros2 Topics Services Actions

| Endpoint | Type and purpose |
|---|---|
| /rtabmap/map | OccupancyGrid, RTAB-Map to map_received, transient-local subscription |
| /boostercamera/head/depth | Configurable Image, depth_received, sensor-data QoS |
| /tf, /tf_static | TFMessage, Buffer resolves map-to-base |
| /booster_t2/autonomy/permit | Bool, short heartbeat input |
| /booster_t2/autonomy/start and /booster_t2/autonomy/cancel | Trigger, state control |
| /booster_t2/autonomy/observed_area_m2 | Float64, retained map coverage |
| /booster_t2/autonomy/path | Path, retained map-frame route |
| /booster_t2/autonomy/status | String, retained changed status |
| /booster_t2/autonomy/preview_cmd_vel | Twist, preview only |
| /booster_t2/teleop/cmd_vel | Twist, optional frontier output and C++ bridge input |
| /booster_t2/teleop/deadman and /booster_t2/teleop/execute_enable | Bool, bridge authorization inputs |
| /booster_t2/teleop/status | String, bridge decision status |
| /goal_pose | PoseStamped, input to separate planner-only adapter |
| /rgbd_navigation/path | Path, retained result from the separate planner-only adapter |
| /compute_path_to_pose | nav2_msgs/action/ComputePathToPose, external planner action |

Map coordinates use meters. Twist linear components use m/s and angular components rad/s. Inspect the linked planner for its output path name. The physical frontier node uses no Nav2 action client.

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [rgbd_navigation_goal.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) · [booster_t2_teleop_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp)

[Start here](00_START_HERE.md)
