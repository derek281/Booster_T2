"""Report the simulated corridor's tag36h11 landmarks seen by the RGB camera."""

import json

import cv2
from cv_bridge import CvBridge, CvBridgeError
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image
from std_msgs.msg import String


class CorridorAprilTags(Node):
    """Detect AprilTag IDs and publish their pixel corners with the image stamp."""

    def __init__(self):
        super().__init__("corridor_apriltags")
        dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11)
        if hasattr(cv2.aruco, "ArucoDetector"):
            parameters = cv2.aruco.DetectorParameters()
            parameters.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_APRILTAG
            self.detect = cv2.aruco.ArucoDetector(dictionary, parameters).detectMarkers
        else:
            parameters = cv2.aruco.DetectorParameters_create()
            parameters.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_APRILTAG
            self.detect = lambda image: cv2.aruco.detectMarkers(
                image, dictionary, parameters=parameters,
            )
        self.bridge = CvBridge()
        self.tags = self.create_publisher(String, "/booster_corridor/apriltags", 10)
        self.create_subscription(
            Image, "/boostercamera/head/rgb", self.on_image, qos_profile_sensor_data,
        )

    def on_image(self, message):
        """Detect tag36h11 IDs without using the Gazebo model coordinates."""
        try:
            gray = self.bridge.imgmsg_to_cv2(message, desired_encoding="mono8")
            corners, ids, _ = self.detect(gray)
        except (CvBridgeError, cv2.error) as error:
            self.get_logger().warning(f"AprilTag detection failed: {error}",
                                      throttle_duration_sec=5.0)
            return
        stamp = message.header.stamp
        self.tags.publish(String(data=json.dumps({
            "frame_id": message.header.frame_id,
            "stamp": {"sec": stamp.sec, "nanosec": stamp.nanosec},
            "family": "tag36h11",
            "tags": [
                {"id": int(tag), "corners_px": quad.reshape(4, 2).tolist()}
                for tag, quad in zip(ids.ravel() if ids is not None else (), corners)
            ],
        })))


def main():
    """Run the optional AprilTag observer."""
    with rclpy.init():
        node = CorridorAprilTags()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
