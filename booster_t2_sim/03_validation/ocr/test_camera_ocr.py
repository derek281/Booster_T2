from pathlib import Path
import sys
import time
import statistics

import cv2
import rclpy

from rclpy.node import Node

from rclpy.qos import (
    QoSProfile,
    ReliabilityPolicy,
    DurabilityPolicy,
    HistoryPolicy,
)

from sensor_msgs.msg import Image
from cv_bridge import CvBridge


ROOT = Path(__file__).resolve().parents[2]

PACKAGE = (
    ROOT
    / "perception_ws"
    / "src"
    / "booster_t2_perception"
)

sys.path.insert(0, str(PACKAGE))

from booster_t2_perception.ocr_engine import OCREngine


class CameraOCRTest(Node):

    def __init__(self):

        super().__init__("camera_ocr_test")

        self.declare_parameter(
            "image_topic",
            "/camera/image_raw"
        )

        self.declare_parameter(
            "ocr_width",
            480
        )

        self.declare_parameter(
            "ocr_height",
            360
        )

        self.declare_parameter(
            "min_confidence",
            0.70
        )

        self.topic = self.get_parameter(
            "image_topic"
        ).value

        self.width = self.get_parameter(
            "ocr_width"
        ).value

        self.height = self.get_parameter(
            "ocr_height"
        ).value

        self.min_confidence = self.get_parameter(
            "min_confidence"
        ).value

        if self.width <= 0 or self.height <= 0:
            raise ValueError("Invalid OCR resolution")

        self.bridge = CvBridge()

        self.processed = 0
        self.failed = 0

        self.durations = []
        self.frame_ages = []
        self.result_latencies = []

        self.first_frame_time = None

        self.get_logger().info(
            "Initializing OCR engine..."
        )

        self.engine = OCREngine(
            min_confidence=self.min_confidence
        )

        qos = QoSProfile(
            history=HistoryPolicy.KEEP_LAST,
            depth=1,
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
        )

        self.subscription = self.create_subscription(
            Image,
            self.topic,
            self.image_callback,
            qos
        )

        self.get_logger().info(
            f"Subscribed to: {self.topic}"
        )

        self.get_logger().info(
            f"OCR resolution: "
            f"{self.width}x{self.height}"
        )

        self.get_logger().info(
            "Waiting for camera frames..."
        )

    def image_callback(self, message):

        try:

            start = time.perf_counter()

            stamp_ns = (
                message.header.stamp.sec * 1000000000
                + message.header.stamp.nanosec
            )

            frame_age = (
                self.get_clock().now().nanoseconds
                - stamp_ns
            ) / 1e9

            if stamp_ns <= 0 or frame_age < 0:
                raise ValueError('Invalid camera timestamp')

            if self.first_frame_time is None:
                self.first_frame_time = start

            image = self.bridge.imgmsg_to_cv2(
                message,
                desired_encoding="bgr8"
            )

            frame = cv2.resize(
                image,
                (self.width, self.height),
                interpolation=cv2.INTER_AREA
            )

            result, _ = self.engine.recognize(
                frame
            )

            elapsed = time.perf_counter() - start

            result_latency = (
                self.get_clock().now().nanoseconds
                - stamp_ns
            ) / 1e9

            self.frame_ages.append(frame_age)
            self.result_latencies.append(result_latency)

            self.processed += 1

            self.durations.append(elapsed)

            if len(self.durations) > 100:
                self.durations.pop(0)

            print()
            print("=" * 50)
            print(f"Input frame age: {frame_age:.3f}s")
            print(f"Result latency: {result_latency:.3f}s")

            print(
                f"OCR FRAME: {self.processed}"
            )

            print(
                f"Camera resolution: "
                f"{message.width}x{message.height}"
            )

            print(
                f"OCR resolution: "
                f"{self.width}x{self.height}"
            )

            print(
                f"Inference: "
                f'{result["inference_seconds"]:.3f}s'
            )

            print(
                f"Total processing: {elapsed:.3f}s"
            )

            print(
                f'Text regions: {result["text_count"]}'
            )

            for item in result["detections"]:

                print(
                    f'  {item["text"]} | '
                    f'{item["confidence"]:.4f}'
                )

            print(
                f"Average processing: "
                f"{statistics.mean(self.durations):.3f}s"
            )

        except Exception as error:

            self.failed += 1

            self.get_logger().error(
                f"OCR processing failed: {error}"
            )

    def print_summary(self):

        print()
        print("===== CONTINUOUS OCR SUMMARY =====")

        print("Processed frames:", self.processed)
        print("Failed frames:", self.failed)

        if self.frame_ages:

            print("Average frame age:",
                  round(statistics.mean(self.frame_ages), 3), 'seconds')

            print("Maximum frame age:",
                  round(max(self.frame_ages), 3), 'seconds')

            print("Average result latency:",
                  round(statistics.mean(self.result_latencies), 3), 'seconds')

        if self.durations:

            mean_time = statistics.mean(
                self.durations
            )

            print(
                "Average recent processing:",
                round(mean_time, 3),
                "seconds"
            )

            print(
                "Estimated processing FPS:",
                round(1.0 / mean_time, 3)
            )

        if self.first_frame_time is not None:

            elapsed = (
                time.perf_counter()
                - self.first_frame_time
            )

            if elapsed > 0:

                print(
                    "Observed throughput:",
                    round(self.processed / elapsed, 3),
                    "FPS"
                )


def main():

    rclpy.init()

    node = None

    try:

        node = CameraOCRTest()

        rclpy.spin(node)

    except KeyboardInterrupt:

        pass

    finally:

        if node is not None:

            node.print_summary()

            node.destroy_node()

        if rclpy.ok():

            rclpy.shutdown()


if __name__ == "__main__":

    main()
