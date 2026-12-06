
import time

import cv2
import rclpy

from cv_bridge import CvBridge
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image


class OpenCVPerceptionNode(Node):

    def __init__(self):

        super().__init__(
            "opencv_perception_node"
        )

        self.bridge = CvBridge()

        self.frame_count = 0

        self.subscription = self.create_subscription(
            Image,
            "/camera/image_raw",
            self.image_callback,
            qos_profile_sensor_data
        )

        self.gray_publisher = self.create_publisher(
            Image,
            "/camera/image_gray",
            qos_profile_sensor_data
        )

        self.edge_publisher = self.create_publisher(
            Image,
            "/camera/image_edges",
            qos_profile_sensor_data
        )

        self.get_logger().info(
            "===== OPENCV PERCEPTION STARTED ====="
        )

        self.get_logger().info(
            "Input: /camera/image_raw"
        )

        self.get_logger().info(
            "Output: /camera/image_gray"
        )

        self.get_logger().info(
            "Output: /camera/image_edges"
        )

    def image_callback(self, msg):

        start_time = time.perf_counter()

        try:

            # 01. Convert ROS image to OpenCV.

            image = self.bridge.imgmsg_to_cv2(
                msg,
                desired_encoding="bgr8"
            )

            # 02. Convert to grayscale.

            gray = cv2.cvtColor(
                image,
                cv2.COLOR_BGR2GRAY
            )

            # 03. Apply Gaussian filtering.

            blurred = cv2.GaussianBlur(
                gray,
                (5, 5),
                0
            )

            # 04. Detect edges.

            edges = cv2.Canny(
                blurred,
                50,
                150
            )

            # 05. Convert grayscale image to ROS.

            gray_msg = self.bridge.cv2_to_imgmsg(
                gray,
                encoding="mono8"
            )

            # 06. Convert edge image to ROS.

            edge_msg = self.bridge.cv2_to_imgmsg(
                edges,
                encoding="mono8"
            )

            # 07. Preserve original camera header.

            gray_msg.header = msg.header
            edge_msg.header = msg.header

            # 08. Publish processed images.

            self.gray_publisher.publish(gray_msg)
            self.edge_publisher.publish(edge_msg)

            # 09. Update successful frame counter.

            self.frame_count += 1

            # 10. Calculate processing time.

            elapsed_ms = (
                time.perf_counter() - start_time
            ) * 1000.0

            self.get_logger().info(
                f"Frames: {self.frame_count} | "
                f"Resolution: {msg.width}x{msg.height} | "
                f"Processing: {elapsed_ms:.3f} ms",
                throttle_duration_sec=1.0
            )

        except Exception as error:

            self.get_logger().error(
                f"Image processing failed: {error}",
                throttle_duration_sec=1.0
            )


def main(args=None):

    rclpy.init(args=args)

    node = OpenCVPerceptionNode()

    try:

        rclpy.spin(node)

    except KeyboardInterrupt:

        pass

    finally:

        node.destroy_node()

        if rclpy.ok():

            rclpy.shutdown()


if __name__ == "__main__":

    main()
