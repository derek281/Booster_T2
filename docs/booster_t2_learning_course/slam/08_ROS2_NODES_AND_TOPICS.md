# RGB-D SLAM · Ros2 Nodes And Topics

These are line-numbered endpoint or parameter registration candidates. Follow multiline calls and profiles in source. A declaration can be inactive at runtime.

| Source | Line | Declaration |
|---|---:|---|
| [autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py) | 14 | `publishers = [node.create_publisher(Bool, topic, 1) for topic in topics]` |
| [autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py) | 21 | `def publish(value):` |
| [autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py) | 23 | `publisher.publish(Bool(data=value))` |
| [autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py) | 28 | `publish(False)` |
| [autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py) | 33 | `publish(True)` |
| [autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py) | 40 | `publish(True)` |
| [benchmark_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py) | 145 | `node.create_subscription(Clock, "/clock", clock_update, qos_profile_sensor_data)` |
| [benchmark_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py) | 146 | `node.create_subscription(TFMessage, "/booster_rgbd/ground_truth", truth_update, qos_profile_sensor_data)` |
| [benchmark_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py) | 147 | `node.create_subscription(JointState, "/joint_states", joint_update, qos_profile_sensor_data)` |
| [benchmark_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py) | 148 | `node.create_subscription(Info, "/rtabmap/info", lambda msg: updates.append(` |
| [cart_keyboard.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py) | 71 | `self.publish()` |
| [cart_keyboard.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py) | 74 | `def publish(self):` |
| [cart_keyboard.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py) | 77 | `self.publisher.publish(message)` |
| [cart_keyboard.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py) | 81 | `self.publish()` |
| [cart_keyboard.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py) | 101 | `controls = CartKeyboard(window, node.create_publisher(Twist, VELOCITY_TOPIC, 10))` |
| [corridor_apriltags.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py) | 16 | `"""Detect AprilTag IDs and publish their pixel corners with the image stamp."""` |
| [corridor_apriltags.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py) | 32 | `self.tags = self.create_publisher(String, "/booster_corridor/apriltags", 10)` |
| [corridor_apriltags.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py) | 33 | `self.create_subscription(` |
| [corridor_apriltags.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py) | 47 | `self.tags.publish(String(data=json.dumps({` |
| [gazebo_camera_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py) | 60 | `self.six_dof = self.declare_parameter("six_dof", False).value` |
| [gazebo_camera_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py) | 61 | `self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose")` |
| [gazebo_camera_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py) | 62 | `self.finished = self.create_publisher(` |
| [gazebo_camera_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py) | 66 | `self.finished.publish(Bool(data=False))` |
| [gazebo_camera_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py) | 69 | `self.timer = self.create_timer(0.05, self.step)` |
| [gazebo_camera_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py) | 95 | `self.finished.publish(Bool(data=True))` |
| [gazebo_corridor_mission.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py) | 32 | `self.auto_navigate = self.declare_parameter("auto_navigate", True).value` |
| [gazebo_corridor_mission.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py) | 33 | `coordinates = self.declare_parameter(` |
| [gazebo_corridor_mission.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py) | 36 | `stations = self.declare_parameter("inspection_indices", Parameter.Type.INTEGER_ARRAY).value` |
| [gazebo_corridor_mission.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py) | 37 | `names = self.declare_parameter("inspection_names", Parameter.Type.STRING_ARRAY).value` |
| [gazebo_corridor_mission.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py) | 38 | `self.goal_index = self.declare_parameter("navigation_goal_index", -1).value` |
| [gazebo_corridor_mission.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py) | 55 | `self.finished = self.create_publisher(` |
| [gazebo_corridor_mission.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py) | 59 | `self.finished.publish(Bool(data=False))` |
| [gazebo_corridor_odometry.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py) | 23 | `self.six_dof = self.declare_parameter("six_dof", False).value` |
| [gazebo_corridor_odometry.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py) | 28 | `self.odom = self.create_publisher(Odometry, "/booster_corridor/odom", 10)` |
| [gazebo_corridor_odometry.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py) | 30 | `self.create_subscription(Imu, "/booster_corridor/imu", self.on_imu, qos_profile_sensor_data)` |
| [gazebo_corridor_odometry.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py) | 31 | `self.create_subscription(` |
| [gazebo_corridor_odometry.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py) | 97 | `self.odom.publish(msg)` |
| [gazebo_path_follower.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py) | 56 | `self.route_ready = not self.declare_parameter("wait_for_mapping_route", True).value` |
| [gazebo_path_follower.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py) | 57 | `self.wheel_control = self.declare_parameter("wheel_control", False).value` |
| [gazebo_path_follower.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py) | 73 | `self.velocity = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10)` |
| [gazebo_path_follower.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py) | 74 | `self.replan = self.create_publisher(PoseStamped, "/goal_pose", 10)` |
| [gazebo_path_follower.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py) | 76 | `self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose")` |
| [gazebo_path_follower.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py) | 77 | `self.create_subscription(` |
| [gazebo_path_follower.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py) | 80 | `self.create_subscription(Path, "/rgbd_navigation/path", self.receive_path, 10)` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 30 | `self.drive = self.declare_parameter("hardware_motion", False).value` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 31 | `self.base = self.declare_parameter("base_frame", "base_footprint").value` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 32 | `depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 33 | `self.clearance = self.declare_parameter("clearance_m", .45).value` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 52 | `self.create_subscription(OccupancyGrid, "/rtabmap/map", self.map_received, retained)` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 53 | `self.create_subscription(Image, depth, self.depth_received, qos_profile_sensor_data)` |
| [physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) | 54 | `self.create_subscription(Bool, f"{PREFIX}/permit", self.permit_received, 1)` |
| [rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) | 1 | `"""Send RViz goals to Nav2 and publish the resulting path for inspection."""` |
| [rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) | 8 | `from rclpy.action import ActionClient` |
| [rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) | 17 | `self.planner = ActionClient(self, ComputePathToPose, "/compute_path_to_pose")` |
| [rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) | 18 | `self.path_pub = self.create_publisher(` |

[Full static interface index](../reference/INTERFACES_AND_SYMBOLS.md)

[Course index](../00_START_HERE.md)
