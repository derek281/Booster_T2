"""Combine the cart's wheel travel with simulated IMU orientation."""

from math import asin, cos, isfinite, remainder, sin, tau

from geometry_msgs.msg import TransformStamped
from nav_msgs.msg import Odometry
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from sensor_msgs.msg import Imu
from tf2_ros import TransformBroadcaster

from .gazebo_path_follower import yaw_of


class CorridorOdometry(Node):
    """Integrate wheel travel using the IMU attitude."""

    def __init__(self):
        super().__init__("gazebo_corridor_odometry")
        self.six_dof = self.declare_parameter("six_dof", False).value
        self.imu = None
        self.previous = None
        self.reference_heading = 0.0
        self.position = (0.0, 0.0, 0.0)
        self.odom = self.create_publisher(Odometry, "/booster_corridor/odom", 10)
        self.tf = TransformBroadcaster(self)
        self.create_subscription(Imu, "/booster_corridor/imu", self.on_imu, qos_profile_sensor_data)
        self.create_subscription(
            Odometry, "/booster_corridor/wheel_odom", self.on_wheels, qos_profile_sensor_data,
        )

    def on_imu(self, msg):
        rotation = msg.orientation
        if msg.orientation_covariance[0] != -1.0 and any(
            (rotation.x, rotation.y, rotation.z, rotation.w)
        ):
            heading = yaw_of(rotation)
            if isfinite(heading):
                self.imu = Time.from_msg(msg.header.stamp).nanoseconds, heading, rotation

    def on_wheels(self, msg):
        stamp = Time.from_msg(msg.header.stamp).nanoseconds
        if self.imu is None or abs(stamp - self.imu[0]) > 120_000_000:
            return

        raw_pose = msg.pose.pose
        raw_x, raw_y = raw_pose.position.x, raw_pose.position.y
        raw_yaw = yaw_of(raw_pose.orientation)
        _, sensor_heading, orientation = self.imu
        pitch = 0.0
        if self.six_dof:
            sine = 2 * (orientation.w * orientation.y - orientation.z * orientation.x)
            pitch = asin(max(-1.0, min(1.0, sine)))
        if self.previous is None or stamp < self.previous[0]:
            self.reference_heading = sensor_heading
            self.previous = None
            self.position = (0.0, 0.0, 0.0)
        heading = remainder(sensor_heading - self.reference_heading, tau)
        x, y, z = self.position
        if self.previous is not None:
            _, prev_x, prev_y, prev_raw_yaw, prev_heading, prev_pitch = self.previous
            raw_mid = prev_raw_yaw + remainder(raw_yaw - prev_raw_yaw, tau) / 2
            travel = (raw_x - prev_x) * cos(raw_mid) + (raw_y - prev_y) * sin(raw_mid)
            mid = prev_heading + remainder(heading - prev_heading, tau) / 2
            mid_pitch = (prev_pitch + pitch) / 2
            x += travel * cos(mid_pitch) * cos(mid)
            y += travel * cos(mid_pitch) * sin(mid)
            z -= travel * sin(mid_pitch)
        self.position = x, y, z
        self.previous = stamp, raw_x, raw_y, raw_yaw, heading, pitch

        msg.header.frame_id = "wheel_odom"
        msg.child_frame_id = "base_footprint"
        raw_pose.position.x, raw_pose.position.y, raw_pose.position.z = x, y, z
        rotation = raw_pose.orientation
        if self.six_dof:
            # Remove the initial yaw while keeping the gravity-aligned roll and pitch.
            half_yaw = -self.reference_heading / 2
            c, s = cos(half_yaw), sin(half_yaw)
            rotation.x = c * orientation.x - s * orientation.y
            rotation.y = c * orientation.y + s * orientation.x
            rotation.z = c * orientation.z + s * orientation.w
            rotation.w = c * orientation.w - s * orientation.z
        else:
            rotation.x = rotation.y = 0.0
            rotation.z, rotation.w = sin(heading / 2), cos(heading / 2)

        transform = TransformStamped(header=msg.header, child_frame_id=msg.child_frame_id)
        transform.transform.translation.x = x
        transform.transform.translation.y = y
        transform.transform.translation.z = z
        transform.transform.rotation = rotation
        self.tf.sendTransform(transform)
        self.odom.publish(msg)


def main():
    with rclpy.init():
        node = CorridorOdometry()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
