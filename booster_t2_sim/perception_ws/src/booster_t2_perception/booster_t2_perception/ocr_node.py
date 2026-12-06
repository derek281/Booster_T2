import hashlib
import json
import threading
import time

import cv2
import rclpy

from cv_bridge import CvBridge
from rclpy.node import Node
from rclpy.qos import (
    QoSProfile,
    ReliabilityPolicy,
    DurabilityPolicy,
    HistoryPolicy,
)
from sensor_msgs.msg import Image
from std_msgs.msg import String

from .ocr_engine import OCREngine
from .ocr_visualizer import OCRVisualizer


class OCRNode(Node):

    def __init__(self):

        super().__init__("ocr_node")

        # 01. Declare configurable parameters.

        self.declare_parameter(
            "image_topic", "/camera/image_raw"
        )

        self.declare_parameter(
            "result_topic", "/ocr/results"
        )

        self.declare_parameter("ocr_width", 480)
        self.declare_parameter("ocr_height", 360)
        self.declare_parameter("min_confidence", 0.70)
        self.declare_parameter("max_processing_hz", 2.0)
        self.declare_parameter("skip_duplicates", True)
        self.declare_parameter("publish_annotated_image", True)
        self.declare_parameter("annotated_image_topic", "/ocr/image")
        self.declare_parameter("font_path", "")
        self.declare_parameter("font_size", 18)

        # 02. Read parameter values.

        self.image_topic = self.get_parameter(
            "image_topic"
        ).value

        self.result_topic = self.get_parameter(
            "result_topic"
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

        self.max_hz = self.get_parameter(
            "max_processing_hz"
        ).value

        self.skip_duplicates = self.get_parameter(
            "skip_duplicates"
        ).value

        # 03. Validate configuration.

        if self.width <= 0 or self.height <= 0:
            raise ValueError("Invalid OCR resolution")

        if self.max_hz <= 0:
            raise ValueError("Invalid processing frequency")

        if not 0.0 <= self.min_confidence <= 1.0:
            raise ValueError("Invalid confidence threshold")

        self.processing_interval = 1.0 / self.max_hz

        # 04. Initialize shared frame buffer.

        self.condition = threading.Condition()

        self.latest_frame = None
        self.running = True
        self.last_frame_hash = None

        # 05. Initialize statistics.

        self.received_frames = 0
        self.replaced_frames = 0
        self.processed_frames = 0
        self.skipped_duplicates = 0
        self.failed_frames = 0
        self.invalid_timestamps = 0
        self.total_processing_time = 0.0

        self.bridge = CvBridge()

        self.publish_annotated_image = self.get_parameter(
            "publish_annotated_image"
        ).value

        self.annotated_image_topic = self.get_parameter(
            "annotated_image_topic"
        ).value

        self.visualizer = None

        if self.publish_annotated_image:

            self.visualizer = OCRVisualizer(
                font_path=self.get_parameter(
                    "font_path"
                ).value,
                font_size=self.get_parameter(
                    "font_size"
                ).value,
            )

            if self.visualizer.font_path:

                self.get_logger().info(
                    f"OCR font: {self.visualizer.font_path}"
                )

            else:

                self.get_logger().warning(
                    "No CJK font found; using ASCII labels"
                )

        # 06. Configure camera QoS.

        camera_qos = QoSProfile(
            history=HistoryPolicy.KEEP_LAST,
            depth=1,
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
        )

        # 07. Create camera subscriber.

        self.subscription = self.create_subscription(
            Image,
            self.image_topic,
            self.image_callback,
            camera_qos,
        )

        # 08. Create result publisher.

        self.result_publisher = self.create_publisher(
            String,
            self.result_topic,
            10,
        )

        self.annotated_publisher = None

        if self.publish_annotated_image:

            self.annotated_publisher = self.create_publisher(
                Image,
                self.annotated_image_topic,
                camera_qos,
            )

        # 09. Start independent OCR worker.

        self.worker = threading.Thread(
            target=self.processing_loop,
            name="ocr_worker",
            daemon=False,
        )

        self.worker.start()

        self.get_logger().info(
            "===== PRODUCTION OCR NODE STARTED ====="
        )

        self.get_logger().info(
            f"Input: {self.image_topic}"
        )

        self.get_logger().info(
            f"Output: {self.result_topic}"
        )

        self.get_logger().info(
            f"OCR resolution: {self.width}x{self.height}"
        )

        self.get_logger().info(
            f"Maximum processing frequency: {self.max_hz} Hz"
        )

        self.get_logger().info(
            f"Skip duplicates: {self.skip_duplicates}"
        )

    def image_callback(self, message):

        # Store only the newest received frame.

        with self.condition:

            if not self.running:
                return

            self.received_frames += 1

            if self.latest_frame is not None:
                self.replaced_frames += 1

            self.latest_frame = message

            self.condition.notify()

    def processing_loop(self):

        # Initialize PaddleOCR inside its worker thread.

        try:

            self.get_logger().info(
                "Initializing OCR engine..."
            )

            engine = OCREngine(
                min_confidence=self.min_confidence
            )

            self.get_logger().info(
                "OCR engine ready"
            )

        except Exception as error:

            self.get_logger().error(
                f"OCR initialization failed: {error}"
            )

            with self.condition:
                self.running = False
                self.condition.notify_all()

            return

        next_processing_time = 0.0

        while True:

            # Wait until a frame is available and
            # the processing interval has elapsed.

            with self.condition:

                while self.running:

                    if self.latest_frame is None:

                        self.condition.wait()
                        continue

                    remaining = (
                        next_processing_time
                        - time.monotonic()
                    )

                    if remaining > 0:

                        self.condition.wait(
                            timeout=remaining
                        )

                        continue

                    break

                if not self.running:
                    break

                message = self.latest_frame
                self.latest_frame = None

            next_processing_time = (
                time.monotonic()
                + self.processing_interval
            )

            try:

                self.process_frame(
                    message,
                    engine,
                )

            except Exception as error:

                self.failed_frames += 1

                if rclpy.ok():

                    self.get_logger().error(
                        f"OCR processing failed: {error}"
                    )

    def process_frame(self, message, engine):

        start_time = time.perf_counter()

        # 01. Calculate camera timestamp and frame age.

        stamp_ns = (
            message.header.stamp.sec * 1000000000
            + message.header.stamp.nanosec
        )

        # Validate the source timestamp before inference.
        if (
            stamp_ns <= 0
            or not 0 <= message.header.stamp.nanosec < 1000000000
        ):

            self.invalid_timestamps += 1

            self.get_logger().warning(
                "OCR rejected invalid camera timestamp"
            )

            return

        age = (
            self.get_clock().now().nanoseconds
            - stamp_ns
        ) / 1e9

        # Allow small future-clock differences up to 50 ms.
        if age < -0.050:

            self.invalid_timestamps += 1

            self.get_logger().warning(
                f"OCR rejected future timestamp: {age:.6f}s"
            )

            return

        frame_age = max(0.0, age)

        # 02. Convert ROS image to OpenCV.

        image = self.bridge.imgmsg_to_cv2(
            message,
            desired_encoding="bgr8",
        )

        # 03. Detect identical consecutive images.

        frame_hash = None

        if self.skip_duplicates:

            frame_hash = hashlib.blake2b(
                image.tobytes(),
                digest_size=16,
            ).digest()

            if frame_hash == self.last_frame_hash:

                self.skipped_duplicates += 1
                return

        # 04. Resize image for OCR inference.

        resized = cv2.resize(
            image,
            (self.width, self.height),
            interpolation=cv2.INTER_AREA,
        )

        # 05. Execute the existing OCR engine.

        result, _ = engine.recognize(resized)

        elapsed = time.perf_counter() - start_time

        result_latency = (
            self.get_clock().now().nanoseconds
            - stamp_ns
        ) / 1e9

        if result_latency < 0:

            self.invalid_timestamps += 1

            self.get_logger().warning(
                "OCR rejected negative result latency: "
                f"{result_latency:.6f}s"
            )

            return

        # 06. Generate structured recognition results.

        payload = {
            "frame_id": message.header.frame_id,

            "stamp": {
                "sec": message.header.stamp.sec,
                "nanosec": message.header.stamp.nanosec,
            },

            "camera_width": message.width,
            "camera_height": message.height,

            "ocr_width": self.width,
            "ocr_height": self.height,

            "polygon_coordinate_space": "ocr_image",

            "frame_age_seconds": frame_age,
            "inference_seconds": result["inference_seconds"],
            "processing_seconds": elapsed,
            "result_latency_seconds": result_latency,

            "text_count": result["text_count"],
            "detections": result["detections"],
        }

        # 07. Convert results to JSON.

        output = String()

        output.data = json.dumps(
            payload,
            ensure_ascii=False,
            allow_nan=False,
        )

        # 08. Publish recognition results.

        if not rclpy.ok():
            return

        self.result_publisher.publish(output)

        if self.annotated_publisher is not None:

            try:

                annotated = self.visualizer.annotate(
                    image,
                    result,
                )

                annotated_message = self.bridge.cv2_to_imgmsg(
                    annotated,
                    encoding="bgr8",
                )

                annotated_message.header = message.header

                if rclpy.ok():

                    self.annotated_publisher.publish(
                        annotated_message
                    )

            except Exception as error:

                if rclpy.ok():

                    self.get_logger().error(
                        f"Image annotation failed: {error}"
                    )

        # 09. Update successful processing statistics.

        self.last_frame_hash = frame_hash
        self.processed_frames += 1
        self.total_processing_time += elapsed

        self.get_logger().info(
            f"Processed: {self.processed_frames} | "
            f"Texts: {result['text_count']} | "
            f"Time: {elapsed:.3f}s"
        )

        for item in result["detections"]:

            self.get_logger().info(
                f"  {item['text']} | "
                f"{item['confidence']:.4f}"
            )

    def stop(self):

        # Stop accepting new frames and wake worker.

        with self.condition:

            self.running = False
            self.latest_frame = None
            self.condition.notify_all()

        # Wait for the current inference to finish.

        self.worker.join()

        # Print final statistics.

        print()
        print("===== PRODUCTION OCR SUMMARY =====")
        print("Received frames:", self.received_frames)
        print("Replaced frames:", self.replaced_frames)
        print("Processed frames:", self.processed_frames)
        print("Skipped duplicates:", self.skipped_duplicates)
        print("Failed frames:", self.failed_frames)
        print("Invalid timestamps:", self.invalid_timestamps)

        if self.processed_frames > 0:

            average = (
                self.total_processing_time
                / self.processed_frames
            )

            print(
                "Average processing:",
                round(average, 3),
                "seconds",
            )


def main(args=None):

    rclpy.init(args=args)

    node = None

    try:

        node = OCRNode()

        rclpy.spin(node)

    except KeyboardInterrupt:

        pass

    except rclpy.executors.ExternalShutdownException:

        pass

    finally:

        if node is not None:

            print(
                "[SHUTDOWN] Calling node.stop()",
                flush=True,
            )

            node.stop()

            print(
                "[SHUTDOWN] node.stop() completed",
                flush=True,
            )

            print(
                "[SHUTDOWN] Destroying OCR node",
                flush=True,
            )

            node.destroy_node()

            print(
                "[SHUTDOWN] OCR node destroyed",
                flush=True,
            )

        if rclpy.ok():

            print(
                "[SHUTDOWN] Shutting down ROS context",
                flush=True,
            )

            rclpy.shutdown()

        if not rclpy.ok():

            print(
                "[SHUTDOWN] ROS context inactive",
                flush=True,
            )

        print(
            "[SHUTDOWN] main() completed",
            flush=True,
        )


if __name__ == "__main__":

    main()
