# Autonomous exploration · Ros2 Nodes And Topics

These are line-numbered endpoint or parameter registration candidates. Follow multiline calls and profiles in source. A declaration can be inactive at runtime.

| Source | Line | Declaration |
|---|---:|---|
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 30 | `self.drive = self.declare_parameter("hardware_motion", False).value` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 31 | `self.base = self.declare_parameter("base_frame", "base_footprint").value` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 32 | `depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 33 | `self.clearance = self.declare_parameter("clearance_m", .45).value` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 52 | `self.create_subscription(OccupancyGrid, "/rtabmap/map", self.map_received, retained)` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 53 | `self.create_subscription(Image, depth, self.depth_received, qos_profile_sensor_data)` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 54 | `self.create_subscription(Bool, f"{PREFIX}/permit", self.permit_received, 1)` |
| [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py) | 188 | `self.path_pub = node.create_publisher(` |
| [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py) | 191 | `node.create_subscription(PoseStamped, "/booster_t2/explore/goal", self.goal, 1)` |
| [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py) | 192 | `node.create_subscription(PointStamped, "/booster_t2/explore/clicked_point", self.clicked_point, 1)` |
| [t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py) | 233 | `self.path_pub.publish(path)` |

[Full static interface index](../reference/INTERFACES_AND_SYMBOLS.md)

[Course index](../00_START_HERE.md)
