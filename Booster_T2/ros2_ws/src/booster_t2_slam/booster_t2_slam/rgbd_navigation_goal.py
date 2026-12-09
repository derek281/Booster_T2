"""Send RViz goals to Nav2 and publish the resulting path for inspection."""

import rclpy
from action_msgs.msg import GoalStatus
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import ComputePathToPose
from nav_msgs.msg import Path
from rclpy.action import ActionClient
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile


class RgbdNavigationGoal(Node):
    def __init__(self):
        super().__init__("rgbd_navigation_goal")
        self.planner = ActionClient(self, ComputePathToPose, "/compute_path_to_pose")
        self.path_pub = self.create_publisher(
            Path, "/rgbd_navigation/path",
            QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
        )
        self.goal_sub = self.create_subscription(PoseStamped, "/goal_pose", self.plan, 10)
        self.pending = None

    def plan(self, pose):
        if self.pending is not None:
            self.get_logger().warning("Wait for the current plan before sending another goal.")
            return

        empty_path = Path()
        empty_path.header = pose.header
        self.path_pub.publish(empty_path)
        if pose.header.frame_id != "map" or not self.planner.server_is_ready():
            self.get_logger().warning("Use a goal in the map frame once the planner is ready.")
            return

        goal = ComputePathToPose.Goal(goal=pose, planner_id="GridBased")
        self.pending = self.planner.send_goal_async(goal)
        self.pending.add_done_callback(self.goal_response)

    def goal_response(self, future):
        self.pending = None
        try:
            handle = future.result()
            if not handle.accepted:
                self.get_logger().warning("Nav2 rejected the planning goal.")
                return
            self.pending = handle.get_result_async()
            self.pending.add_done_callback(self.show_path)
        except Exception as error:
            self.get_logger().error(f"Could not send the planning goal: {error}")

    def show_path(self, future):
        self.pending = None
        try:
            response = future.result()
            if response.status != GoalStatus.STATUS_SUCCEEDED:
                self.get_logger().warning(
                    f"No path ({response.result.error_code}): {response.result.error_msg}"
                )
                return
            self.path_pub.publish(response.result.path)
            self.get_logger().info(f"Path planned with {len(response.result.path.poses)} poses.")
        except Exception as error:
            self.get_logger().error(f"Could not read the planning result: {error}")


def main():
    with rclpy.init():
        node = RgbdNavigationGoal()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
