"""Expose the robot's timestamped six-axis body odometry to TF."""

import math

from geometry_msgs.msg import TransformStamped
from nav_msgs.msg import Odometry
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from tf2_ros import TransformBroadcaster


class NativeBodyOdometry(Node):
    def __init__(self):
        super().__init__("native_body_odometry")
        self.parent = self.declare_parameter("odom_frame", "odom").value
        self.child = self.declare_parameter("body_frame", "").value
        topic = self.declare_parameter("odom_topic", "/odom").value
        if not self.child or self.child == self.parent:
            raise ValueError("Set body_frame to the body child frame of native odometry.")
        self.last_stamp = 0
        self.broadcaster = TransformBroadcaster(self)
        self.create_subscription(Odometry, topic, self.receive, qos_profile_sensor_data)

    def receive(self, message):
        if message.header.frame_id != self.parent or message.child_frame_id != self.child:
            self.get_logger().warning(
                f"Expected odometry {self.parent} -> {self.child}, received "
                f"{message.header.frame_id} -> {message.child_frame_id}",
                throttle_duration_sec=5.,
            )
            return
        stamp = Time.from_msg(message.header.stamp, clock_type=self.get_clock().clock_type)
        age = (self.get_clock().now() - stamp).nanoseconds
        if stamp.nanoseconds <= self.last_stamp or not -100_000_000 <= age <= 500_000_000:
            return
        position, orientation = message.pose.pose.position, message.pose.pose.orientation
        xyz = (position.x, position.y, position.z)
        quat = (orientation.x, orientation.y, orientation.z, orientation.w)
        length = math.hypot(*quat)
        if not all(map(math.isfinite, xyz)) or not .9 <= length <= 1.1:
            return
        transform = TransformStamped(header=message.header, child_frame_id=self.child)
        t, q = transform.transform.translation, transform.transform.rotation
        t.x, t.y, t.z = xyz
        q.x, q.y, q.z, q.w = (value / length for value in quat)
        self.broadcaster.sendTransform(transform)
        self.last_stamp = stamp.nanoseconds


def main():
    with rclpy.init():
        node = NativeBodyOdometry()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
