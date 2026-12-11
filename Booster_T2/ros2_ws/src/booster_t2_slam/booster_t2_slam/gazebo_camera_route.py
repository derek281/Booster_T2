"""Drive a simulated camera around a closed path using Gazebo's pose service."""

import math

import rclpy
from rclpy.node import Node
from ros_gz_interfaces.msg import Entity
from ros_gz_interfaces.srv import SetEntityPose
from rclpy.qos import DurabilityPolicy, QoSProfile
from std_msgs.msg import Bool


CAMERA_HEIGHT = 1.362322
ROUTE_RADIUS = 1.25
CAMERA_PITCH = 0.6084217732
ROUTE_PERIOD = 48.0
START_DELAY = 8.0


def camera_pose(elapsed, *, six_dof=False):
    """Return the camera position and orientation for one circuit."""
    angle = math.tau * min(max(elapsed, 0.0), ROUTE_PERIOD) / ROUTE_PERIOD
    x = ROUTE_RADIUS * math.sin(angle)
    y = ROUTE_RADIUS * (1 - math.cos(angle))

    height, roll, pitch = CAMERA_HEIGHT, 0.0, CAMERA_PITCH
    if six_dof:
        height += 0.12 * math.sin(2 * angle)
        roll = math.radians(7) * math.sin(angle)
        pitch += math.radians(8) * math.sin(2 * angle)
    return (x, y, height), camera_orientation(angle, roll=roll, pitch=pitch)


def camera_orientation(yaw, *, roll=0.0, pitch=CAMERA_PITCH):
    # Gazebo cameras face +X. Positive pitch rotates that direction downward.
    sin_roll, cos_roll = math.sin(roll / 2), math.cos(roll / 2)
    sin_pitch, cos_pitch = math.sin(pitch / 2), math.cos(pitch / 2)
    sin_yaw, cos_yaw = math.sin(yaw / 2), math.cos(yaw / 2)
    return (
        cos_yaw * cos_pitch * sin_roll - sin_yaw * sin_pitch * cos_roll,
        cos_yaw * sin_pitch * cos_roll + sin_yaw * cos_pitch * sin_roll,
        sin_yaw * cos_pitch * cos_roll - cos_yaw * sin_pitch * sin_roll,
        cos_yaw * cos_pitch * cos_roll + sin_yaw * sin_pitch * sin_roll,
    )


def camera_pose_request(position, orientation):
    request = SetEntityPose.Request()
    request.entity.name = "booster_rgbd_rig"
    request.entity.type = Entity.MODEL
    request.pose.position.x, request.pose.position.y, request.pose.position.z = position
    pose = request.pose.orientation
    pose.x, pose.y, pose.z, pose.w = orientation
    return request


class GazeboCameraRoute(Node):
    def __init__(self):
        super().__init__("gazebo_camera_route")
        self.six_dof = self.declare_parameter("six_dof", False).value
        self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose")
        self.finished = self.create_publisher(
            Bool, "/booster_rgbd/mapping_complete",
            QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
        )
        self.finished.publish(Bool(data=False))
        self.started_at = None
        self.pending = None
        self.timer = self.create_timer(0.05, self.step)

    def step(self):
        if self.pending is not None or not self.client.service_is_ready():
            return

        now = self.get_clock().now()
        if self.started_at is None:
            self.started_at = now

        elapsed = (now - self.started_at).nanoseconds / 1e9 - START_DELAY
        if elapsed < 0:
            return

        position, orientation = camera_pose(elapsed, six_dof=self.six_dof)
        request = camera_pose_request(position, orientation)
        self.pending = self.client.call_async(request)
        self.pending.add_done_callback(self.pose_set)
        if elapsed >= ROUTE_PERIOD:
            self.timer.cancel()

    def pose_set(self, future):
        self.pending = None
        try:
            if future.result().success:
                if self.timer.is_canceled():
                    self.finished.publish(Bool(data=True))
                    self.get_logger().info("Camera circuit complete.")
                return
            self.get_logger().error("Gazebo rejected the camera pose.")
        except Exception as error:
            self.get_logger().error(f"Gazebo pose service failed: {error}")
        self.timer.cancel()


def main():
    with rclpy.init():
        node = GazeboCameraRoute()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
