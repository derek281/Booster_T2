"""Mark Gazebo no-return depth pixels as zero while preserving depth in meters."""

import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image


def clear_invalid_depth(image):
    dtype = ">f4" if image.is_bigendian else "<f4"
    data = bytearray(image.data)
    pixels = np.ndarray(
        (image.height, image.width),
        dtype=dtype,
        buffer=data,
        strides=(image.step, 4),
    )
    invalid = ~np.isfinite(pixels) | (pixels < 0) | (pixels > np.float32(65.535))
    pixels[invalid] = 0
    image.data = data


class SimDepthFilter(Node):
    def __init__(self):
        super().__init__("sim_depth_filter")
        self.publisher = self.create_publisher(Image, "depth_out", 5)
        self.subscription = self.create_subscription(
            Image, "depth_in", self.on_depth, qos_profile_sensor_data
        )

    def on_depth(self, image):
        if image.encoding == "32FC1":
            clear_invalid_depth(image)
        self.publisher.publish(image)


def main():
    with rclpy.init():
        node = SimDepthFilter()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
