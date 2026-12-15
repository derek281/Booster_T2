# Separate Nav2 action producer

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 14–24

Create ComputePathToPose client and retained path publisher.

```python
  14  class RgbdNavigationGoal(Node):
  15      def __init__(self):
  16          super().__init__("rgbd_navigation_goal")
  17          self.planner = ActionClient(self, ComputePathToPose, "/compute_path_to_pose")
  18          self.path_pub = self.create_publisher(
  19              Path, "/rgbd_navigation/path",
  20              QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
  21          )
  22          self.goal_sub = self.create_subscription(PoseStamped, "/goal_pose", self.plan, 10)
  23          self.pending = None
  24  
```

## Lines 25–40

Validate input frame/readiness and set a pending goal.

```python
  25      def plan(self, pose):
  26          if self.pending is not None:
  27              self.get_logger().warning("Wait for the current plan before sending another goal.")
  28              return
  29  
  30          empty_path = Path()
  31          empty_path.header = pose.header
  32          self.path_pub.publish(empty_path)
  33          if pose.header.frame_id != "map" or not self.planner.server_is_ready():
  34              self.get_logger().warning("Use a goal in the map frame once the planner is ready.")
  35              return
  36  
  37          goal = ComputePathToPose.Goal(goal=pose, planner_id="GridBased")
  38          self.pending = self.planner.send_goal_async(goal)
  39          self.pending.add_done_callback(self.goal_response)
  40  
```

## Lines 41–66

Process goal acceptance, result status and returned path.

```python
  41      def goal_response(self, future):
  42          self.pending = None
  43          try:
  44              handle = future.result()
  45              if not handle.accepted:
  46                  self.get_logger().warning("Nav2 rejected the planning goal.")
  47                  return
  48              self.pending = handle.get_result_async()
  49              self.pending.add_done_callback(self.show_path)
  50          except Exception as error:
  51              self.get_logger().error(f"Could not send the planning goal: {error}")
  52  
  53      def show_path(self, future):
  54          self.pending = None
  55          try:
  56              response = future.result()
  57              if response.status != GoalStatus.STATUS_SUCCEEDED:
  58                  self.get_logger().warning(
  59                      f"No path ({response.result.error_code}): {response.result.error_msg}"
  60                  )
  61                  return
  62              self.path_pub.publish(response.result.path)
  63              self.get_logger().info(f"Path planned with {len(response.result.path.poses)} poses.")
  64          except Exception as error:
  65              self.get_logger().error(f"Could not read the planning result: {error}")
  66  
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
