"""Offline RGB-D playback for Booster T2 Visual SLAM."""

import math
import time
from pathlib import Path

import rclpy

from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.executors import ExternalShutdownException

from sensor_msgs.msg import Image
from sensor_msgs.msg import CameraInfo

from cv_bridge import CvBridge

from booster_t2_slam.tum_dataset import load_dataset
from booster_t2_slam.tum_dataset import load_pair


class RGBDPlaybackNode(Node):

    def __init__(self):
        super().__init__("rgbd_playback_node")

        default_dataset = str(
            Path.home()
            / "booster_t2_sim"
            / "02_offline"
            / "datasets"
            / "rgbd_dataset_freiburg1_desk"
        )

        self.declare_parameter(
            "dataset_root", default_dataset
        )

        self.declare_parameter(
            "playback_rate", 1.0
        )

        self.declare_parameter(
            "max_difference", 0.020
        )

        self.declare_parameter(
            "start_delay", 5.0
        )

        self.declare_parameter(
            "loop", False
        )

        self.declare_parameter(
            "frame_id", "camera_optical_frame"
        )

        self.declare_parameter(
            "rgb_topic",
            "/boostercamera/head/rgb",
        )

        self.declare_parameter(
            "depth_topic",
            "/boostercamera/head/depth",
        )

        self.declare_parameter(
            "camera_info_topic",
            "/boostercamera/head/rgb/camera_info",
        )

        self.declare_parameter("fx", 525.0)
        self.declare_parameter("fy", 525.0)
        self.declare_parameter("cx", 319.5)
        self.declare_parameter("cy", 239.5)

        self.dataset_root = self.param(
            "dataset_root"
        )

        self.playback_rate = self.param(
            "playback_rate"
        )

        self.max_difference = self.param(
            "max_difference"
        )

        self.start_delay = self.param(
            "start_delay"
        )

        self.loop = self.param("loop")

        self.frame_id = self.param("frame_id")

        if (
            not math.isfinite(self.playback_rate)
            or self.playback_rate <= 0
        ):
            raise ValueError(
                "playback_rate must be finite and positive"
            )

        if (
            not math.isfinite(self.start_delay)
            or self.start_delay < 0
        ):
            raise ValueError(
                "start_delay must be finite and nonnegative"
            )

        self.bridge = CvBridge()

        self.rgb_publisher = self.create_publisher(
            Image,
            self.param("rgb_topic"),
            qos_profile_sensor_data,
        )

        self.depth_publisher = self.create_publisher(
            Image,
            self.param("depth_topic"),
            qos_profile_sensor_data,
        )

        self.info_publisher = self.create_publisher(
            CameraInfo,
            self.param("camera_info_topic"),
            qos_profile_sensor_data,
        )

        _, _, self.pairs = load_dataset(
            self.dataset_root,
            self.max_difference,
        )

        self.camera_info = self.create_camera_info()

        self.index = 0
        self.published_count = 0
        self.finished = False

        self.recording_start = (
            self.pairs[0].rgb.timestamp
        )

        self.playback_start = (
            time.monotonic() + self.start_delay
        )

        self.timer = self.create_timer(
            0.005,
            self.playback_callback,
        )

        self.get_logger().info(
            f"Dataset: {self.dataset_root}"
        )

        self.get_logger().info(
            f"Associated pairs: {len(self.pairs)}"
        )

        self.get_logger().info(
            f"Playback rate: {self.playback_rate}x"
        )

        self.get_logger().info(
            f"Starting in {self.start_delay:.1f} seconds"
        )

    def param(self, name):
        return self.get_parameter(name).value

    def create_camera_info(self):

        fx = self.param("fx")
        fy = self.param("fy")
        cx = self.param("cx")
        cy = self.param("cy")

        if not all(
            math.isfinite(v)
            for v in (fx, fy, cx, cy)
        ):
            raise ValueError(
                "Camera intrinsics must be finite"
            )

        if fx <= 0 or fy <= 0:
            raise ValueError(
                "Focal lengths must be positive"
            )

        info = CameraInfo()

        info.header.frame_id = self.frame_id

        info.width = 640
        info.height = 480

        info.distortion_model = "plumb_bob"

        info.d = [
            0.0, 0.0, 0.0, 0.0, 0.0
        ]

        info.k = [
            fx, 0.0, cx,
            0.0, fy, cy,
            0.0, 0.0, 1.0,
        ]

        info.r = [
            1.0, 0.0, 0.0,
            0.0, 1.0, 0.0,
            0.0, 0.0, 1.0,
        ]

        info.p = [
            fx, 0.0, cx, 0.0,
            0.0, fy, cy, 0.0,
            0.0, 0.0, 1.0, 0.0,
        ]

        return info

    def playback_callback(self):

        if self.finished:
            return

        pair = self.pairs[self.index]

        recording_elapsed = (
            pair.rgb.timestamp
            - self.recording_start
        )

        scheduled_time = (
            self.playback_start
            + recording_elapsed / self.playback_rate
        )

        if time.monotonic() < scheduled_time:
            return

        rgb, depth = load_pair(pair)

        stamp = self.get_clock().now().to_msg()

        rgb_msg = self.bridge.cv2_to_imgmsg(
            rgb,
            encoding="bgr8",
        )

        depth_msg = self.bridge.cv2_to_imgmsg(
            depth,
            encoding="16UC1",
        )

        rgb_msg.header.stamp = stamp
        rgb_msg.header.frame_id = self.frame_id

        depth_msg.header.stamp = stamp
        depth_msg.header.frame_id = self.frame_id

        self.camera_info.header.stamp = stamp

        self.info_publisher.publish(
            self.camera_info
        )

        self.rgb_publisher.publish(rgb_msg)

        self.depth_publisher.publish(depth_msg)

        self.index += 1
        self.published_count += 1

        if self.published_count % 100 == 0:

            self.get_logger().info(
                f"Published pairs: "
                f"{self.published_count}"
            )

        if self.index >= len(self.pairs):

            self.get_logger().info(
                f"Dataset playback completed: "
                f"{self.published_count} pairs published"
            )

            if self.loop:

                self.index = 0

                self.playback_start = (
                    time.monotonic() + 0.1
                )

                self.get_logger().warning(
                    "Restarting dataset playback"
                )

            else:

                self.finished = True

                self.timer.cancel()

                self.get_logger().info(
                    "Playback finished. "
                    "Press Ctrl+C to exit."
                )


def main(args=None):

    rclpy.init(args=args)

    node = None

    try:

        node = RGBDPlaybackNode()

        rclpy.spin(node)

    except (
        KeyboardInterrupt,
        ExternalShutdownException,
    ):
        pass

    finally:

        if node is not None:
            node.destroy_node()

        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
