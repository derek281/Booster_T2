"""Use Gazebo's stamped rigid-body pose to place the cart's RGB-D frames."""

from math import isfinite

from geometry_msgs.msg import TransformStamped
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from tf2_msgs.msg import TFMessage
from tf2_ros import TransformBroadcaster


class SimCartPose(Node):
    def __init__(self):
        super().__init__("slam_cart_pose")
        self.broadcaster = TransformBroadcaster(self)
        self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.receive_pose,
                                 qos_profile_sensor_data)

    def receive_pose(self, message):
        for pose in message.transforms:
            translation, rotation = pose.transform.translation, pose.transform.rotation
            if not all(isfinite(v) for v in (
                translation.x, translation.y, translation.z, rotation.x, rotation.y, rotation.z, rotation.w,
            )):
                continue
            if not any((rotation.x, rotation.y, rotation.z, rotation.w)):
                continue
            # The rig's PosePublisher publishes only its model frame. Preserve
            # the Gazebo timestamp and full attitude during starts and turns.
            transform = TransformStamped(header=pose.header, child_frame_id="base_footprint",
                                         transform=pose.transform)
            transform.header.frame_id = "gazebo_cart_odom"
            self.broadcaster.sendTransform(transform)
            break


def main():
    with rclpy.init():
        node = SimCartPose()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
