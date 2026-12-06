import math

import rclpy
import cv2
import numpy as np

from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image
from cv_bridge import CvBridge


class FakeCameraNode(Node):

    def __init__(self, *, qos=qos_profile_sensor_data):
        super().__init__("fake_camera_node")

        self.fps, self.topic, self.frame_id = self.publisher_parameters()
        if not math.isfinite(self.fps) or self.fps <= 0:
            raise ValueError("fps must be greater than zero")

        self.width = 640
        self.height = 480
        self.frame_count = 0

        self.bridge = CvBridge()

        self.publisher = self.create_publisher(
            Image,
            self.topic,
            qos
        )

        self.timer = self.create_timer(
            1.0 / self.fps,
            self.publish_image
        )

        self.get_logger().info(
            f"Fake camera started: {self.topic}"
        )

    def publisher_parameters(self):
        fps = self.declare_parameter("fps", 10.0).value
        topic = self.declare_parameter("image_topic", "/camera/image_raw").value
        return fps, topic, "camera_optical_frame"

    def generate_image(self):

        image = np.full(
            (self.height, self.width, 3),
            230,
            dtype=np.uint8
        )

        cv2.rectangle(
            image, (0, 0), (640, 48),
            (73, 54, 36), -1
        )

        cv2.rectangle(
            image, (30, 80), (610, 290),
            (255, 255, 255), -1
        )

        texts = [
            ("BOOSTER T2 - VIRTUAL CAMERA", 20, 32),
            ("INDUSTRIAL EQUIPMENT", 50, 120),
            ("MODEL: T2-001", 50, 165),
            ("VOLTAGE: 48V", 50, 205),
            ("SERIAL: 20260001", 50, 245),
        ]

        for text, x, y in texts:

            color = (255, 255, 255) if y == 32 else (0, 0, 0)

            cv2.putText(
                image,
                text,
                (x, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2,
                cv2.LINE_AA
            )

        cv2.rectangle(
            image, (50, 320), (150, 405),
            (255, 0, 0), -1
        )

        cv2.circle(
            image, (320, 363), 45,
            (0, 180, 0), -1
        )

        cv2.rectangle(
            image, (490, 320), (590, 405),
            (0, 0, 255), -1
        )

        cv2.rectangle(
            image, (0, 440), (640, 480),
            (73, 54, 36), -1
        )

        status = (
            f"FRAME: {self.frame_count:06d} | "
            f"640x480 | {self.fps:g} FPS"
        )

        cv2.putText(
            image,
            status,
            (20, 466),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            1,
            cv2.LINE_AA
        )

        return image

    def publish_image(self):

        image = self.generate_image()

        message = self.bridge.cv2_to_imgmsg(
            image,
            encoding="bgr8"
        )

        message.header.stamp = (
            self.get_clock().now().to_msg()
        )

        message.header.frame_id = self.frame_id

        self.publisher.publish(message)

        self.frame_count += 1


def main(args=None):

    rclpy.init(args=args)

    node = FakeCameraNode()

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
