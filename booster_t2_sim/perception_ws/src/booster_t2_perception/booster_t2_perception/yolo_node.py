"""Production ROS 2 YOLO object detection node."""

import hashlib
import json
import math
import threading
import time

from pathlib import Path

import numpy as np
import rclpy

from cv_bridge import CvBridge
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import (
    QoSProfile,
    HistoryPolicy,
    ReliabilityPolicy,
    DurabilityPolicy,
)
from sensor_msgs.msg import Image
from std_msgs.msg import String

from booster_t2_perception.yolo_engine import YOLOEngine


class YOLONode(Node):
    """Run YOLO inference using a latest-frame worker."""

    def __init__(self):

        super().__init__("yolo_node")

        default_model = str(
            Path.home()
            / "booster_t2_sim"
            / "02_offline/models/yolo/yolo11n.pt"
        )

        defaults = {
            "image_topic": "/camera/image_raw",
            "result_topic": "/yolo/results",
            "annotated_image_topic": "/yolo/image",
            "model_path": default_model,
            "device": "cuda:0",
            "image_size": 640,
            "half_precision": True,
            "max_frame_age_ms": 150.0,
            "max_result_age_ms": 200.0,
            "future_stamp_tolerance_ms": 50.0,
            "min_confidence": 0.25,
            "iou_threshold": 0.45,
            "max_detections": 100,
            "max_processing_hz": 10.0,
            "publish_annotated_image": True,
            "skip_duplicates": False,
            "log_interval_seconds": 5.0,
        }

        for name, value in defaults.items():

            self.declare_parameter(name, value)

        self.image_topic = self.parameter(
            "image_topic"
        )

        self.result_topic = self.parameter(
            "result_topic"
        )

        self.annotated_image_topic = self.parameter(
            "annotated_image_topic"
        )

        self.model_path = self.parameter(
            "model_path"
        )

        self.device = self.parameter(
            "device"
        )

        self.image_size = self.parameter(
            "image_size"
        )

        self.min_confidence = self.parameter(
            "min_confidence"
        )

        self.iou_threshold = self.parameter(
            "iou_threshold"
        )

        self.max_detections = self.parameter(
            "max_detections"
        )

        self.max_processing_hz = self.parameter(
            "max_processing_hz"
        )

        self.publish_annotated_image = self.parameter(
            "publish_annotated_image"
        )

        self.skip_duplicates = self.parameter(
            "skip_duplicates"
        )

        self.log_interval_seconds = self.parameter(
            "log_interval_seconds"
        )

        self.half_precision = self.parameter(
            "half_precision"
        )

        self.max_frame_age_ms = self.parameter(
            "max_frame_age_ms"
        )

        self.max_result_age_ms = self.parameter(
            "max_result_age_ms"
        )

        self.future_stamp_tolerance_ms = self.parameter(
            "future_stamp_tolerance_ms"
        )

        self.validate_parameters()

        self.processing_period = (
            1.0 / self.max_processing_hz
        )

        self.bridge = CvBridge()

        self.condition = threading.Condition()

        self.latest_frame = None

        self.running = True

        self.worker_error = None

        self.last_frame_hash = None

        self.received_frames = 0
        self.replaced_frames = 0
        self.processed_frames = 0
        self.skipped_frames = 0
        self.failed_frames = 0
        self.annotation_failures = 0
        self.discarded_frames = 0

        self.stale_frames = 0
        self.stale_results = 0
        self.invalid_timestamps = 0

        self.total_processing_seconds = 0.0

        self.last_log_time = time.monotonic()

        sensor_qos = QoSProfile(
            history=HistoryPolicy.KEEP_LAST,
            depth=1,
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
        )

        self.result_publisher = self.create_publisher(
            String,
            self.result_topic,
            10,
        )

        self.annotated_publisher = None

        if self.publish_annotated_image:

            self.annotated_publisher = (
                self.create_publisher(
                    Image,
                    self.annotated_image_topic,
                    sensor_qos,
                )
            )

        self.image_subscription = (
            self.create_subscription(
                Image,
                self.image_topic,
                self.image_callback,
                sensor_qos,
            )
        )

        self.worker = threading.Thread(
            target=self.worker_main,
            name="yolo_inference_worker",
            daemon=False,
        )

        self.get_logger().info(
            f"Camera topic: {self.image_topic}"
        )

        self.get_logger().info(
            f"Result topic: {self.result_topic}"
        )

        self.get_logger().info(
            f"Requested device: {self.device}"
        )

        self.get_logger().info(
            f"Maximum processing rate: "
            f"{self.max_processing_hz:.2f} Hz"
        )

        self.worker.start()

    def parameter(self, name):

        return self.get_parameter(name).value

    def validate_parameters(self):

        for value in (
            self.max_frame_age_ms,
            self.max_result_age_ms,
            self.future_stamp_tolerance_ms,
        ):

            if not math.isfinite(value) or value <= 0:

                raise ValueError(
                    "Invalid timestamp limit"
                )

        if self.max_result_age_ms < self.max_frame_age_ms:

            raise ValueError(
                "Result age limit is too small"
            )

        topics = (
            self.image_topic,
            self.result_topic,
            self.annotated_image_topic,
        )

        if not all(
            isinstance(topic, str)
            and topic.startswith("/")
            for topic in topics
        ):

            raise ValueError(
                "Expected absolute ROS topic names"
            )

        if len(set(topics)) != len(topics):

            raise ValueError(
                "ROS topic names must be distinct"
            )

        if self.device not in ("cpu", "cuda:0"):

            raise ValueError(
                "Supported devices: cpu, cuda:0"
            )

        if (
            self.image_size <= 0
            or self.image_size % 32 != 0
        ):

            raise ValueError(
                "Image size must be positive "
                "and divisible by 32"
            )

        if not 0.0 <= self.min_confidence <= 1.0:

            raise ValueError(
                "Invalid confidence threshold"
            )

        if not 0.0 <= self.iou_threshold <= 1.0:

            raise ValueError(
                "Invalid IoU threshold"
            )

        if self.max_detections <= 0:

            raise ValueError(
                "Invalid maximum detections"
            )

        if (
            not math.isfinite(self.max_processing_hz)
            or self.max_processing_hz <= 0.0
        ):

            raise ValueError(
                "Invalid maximum processing rate"
            )

        if (
            not math.isfinite(self.log_interval_seconds)
            or self.log_interval_seconds <= 0.0
        ):

            raise ValueError(
                "Invalid logging interval"
            )

        if not Path(
            self.model_path
        ).expanduser().is_file():

            raise FileNotFoundError(
                self.model_path
            )

    def image_callback(self, message):
        """Store only the newest waiting camera frame."""

        with self.condition:

            if not self.running:
                return

            self.received_frames += 1

            if self.latest_frame is not None:

                self.replaced_frames += 1

            self.latest_frame = message

            self.condition.notify()

    def worker_main(self):
        """Initialize the model and process camera frames."""

        try:

            self.get_logger().info(
                "Initializing YOLO engine"
            )

            engine = YOLOEngine(
                model_path=self.model_path,
                device=self.device,
                image_size=self.image_size,
                min_confidence=self.min_confidence,
                iou_threshold=self.iou_threshold,
                max_detections=self.max_detections,
                half_precision=self.half_precision,
            )

            warmup_image = np.zeros(
                (480, 640, 3),
                dtype=np.uint8,
            )

            for _ in range(3):

                with self.condition:

                    if not self.running:
                        return

                engine.detect(warmup_image)

            self.get_logger().info(
                "YOLO engine ready"
            )

            self.get_logger().info(
                "Inference precision: "
                + (
                    "FP16"
                    if engine.half_precision
                    else "FP32"
                )
            )

        except Exception as error:

            self.get_logger().error(
                f"YOLO initialization failed: {error!r}"
            )

            with self.condition:

                self.worker_error = error

                self.running = False

                self.condition.notify_all()

            return

        next_start = time.monotonic()

        while True:

            with self.condition:

                while self.running:

                    if self.latest_frame is None:

                        self.condition.wait()

                        continue

                    remaining = (
                        next_start - time.monotonic()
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

            now = time.monotonic()

            next_start = max(
                next_start + self.processing_period,
                now + self.processing_period * 0.5,
            )

            try:

                self.process_frame(
                    engine,
                    message,
                )

            except Exception as error:

                with self.condition:

                    self.failed_frames += 1

                if rclpy.ok():

                    self.get_logger().error(
                        f"YOLO frame failed: {error!r}"
                    )

            self.log_statistics()

    def process_frame(self, engine, message):
        """Convert, detect and publish a single frame."""

        start = time.perf_counter()

        stamp_ns = (
            message.header.stamp.sec
            * 1_000_000_000
            + message.header.stamp.nanosec
        )

        frame_age = (
            self.get_clock().now().nanoseconds
            - stamp_ns
        ) / 1_000_000_000

        if (
            stamp_ns <= 0
            or not (
                0 <= message.header.stamp.nanosec
                < 1_000_000_000
            )
            or frame_age * 1000
            < -self.future_stamp_tolerance_ms
        ):

            with self.condition:

                self.invalid_timestamps += 1

            return

        if frame_age * 1000 > self.max_frame_age_ms:

            with self.condition:

                self.stale_frames += 1

            return

        frame_age = max(0.0, frame_age)

        image = self.bridge.imgmsg_to_cv2(
            message,
            desired_encoding="bgr8",
        )

        frame_hash = None

        if self.skip_duplicates:

            hasher = hashlib.blake2b(
                digest_size=16
            )

            hasher.update(
                str(image.shape).encode("ascii")
            )

            hasher.update(
                image.tobytes()
            )

            frame_hash = hasher.digest()

            if frame_hash == self.last_frame_hash:

                with self.condition:

                    self.skipped_frames += 1

                return

        result, raw_result = engine.detect(image)

        processing_seconds = (
            time.perf_counter() - start
        )

        result_latency = (
            self.get_clock().now().nanoseconds
            - stamp_ns
        ) / 1_000_000_000

        if result_latency < 0:

            with self.condition:

                self.invalid_timestamps += 1

            return

        if result_latency * 1000 > self.max_result_age_ms:

            with self.condition:

                self.stale_results += 1

            return

        payload = {
            "frame_id": message.header.frame_id,
            "stamp": {
                "sec": message.header.stamp.sec,
                "nanosec": message.header.stamp.nanosec,
            },
            **result,
            "frame_age_seconds": frame_age,
            "processing_seconds": processing_seconds,
            "result_latency_seconds": result_latency,
        }

        output = String()

        output.data = json.dumps(
            payload,
            ensure_ascii=False,
            allow_nan=False,
        )

        with self.condition:

            if not self.running or not rclpy.ok():

                self.discarded_frames += 1

                return

            publication_age_ms = (
                self.get_clock().now().nanoseconds
                - stamp_ns
            ) / 1_000_000

            if publication_age_ms < 0:

                self.invalid_timestamps += 1

                return

            if publication_age_ms > self.max_result_age_ms:

                self.stale_results += 1

                return

            self.result_publisher.publish(output)

            self.last_frame_hash = frame_hash

            self.processed_frames += 1

            self.total_processing_seconds += (
                processing_seconds
            )

        if self.annotated_publisher is not None:

            try:

                annotated = engine.annotate(
                    raw_result
                )

                annotated_message = (
                    self.bridge.cv2_to_imgmsg(
                        annotated,
                        encoding="bgr8",
                    )
                )

                annotated_message.header = (
                    message.header
                )

                with self.condition:

                    if self.running and rclpy.ok():

                        self.annotated_publisher.publish(
                            annotated_message
                        )

            except Exception as error:

                with self.condition:

                    self.annotation_failures += 1

                if rclpy.ok():

                    self.get_logger().error(
                        f"Annotation failed: {error!r}"
                    )

    def statistics(self):

        with self.condition:

            processed = self.processed_frames

            average = (
                self.total_processing_seconds
                / processed
                if processed
                else 0.0
            )

            return {
                "received": self.received_frames,
                "replaced": self.replaced_frames,
                "processed": processed,
                "skipped": self.skipped_frames,
                "failed": self.failed_frames,
                "discarded": self.discarded_frames,
                "stale_frames": self.stale_frames,
                "stale_results": self.stale_results,
                "invalid_timestamps": self.invalid_timestamps,
                "annotation_failures": (
                    self.annotation_failures
                ),
                "average_processing_ms": (
                    average * 1000
                ),
            }

    def log_statistics(self, force=False):

        now = time.monotonic()

        if (
            not force
            and now - self.last_log_time
            < self.log_interval_seconds
        ):

            return

        self.last_log_time = now

        stats = self.statistics()

        if rclpy.ok():

            self.get_logger().info(
                f"Received={stats['received']} | "
                f"Processed={stats['processed']} | "
                f"Replaced={stats['replaced']} | "
                f"Skipped={stats['skipped']} | "
                f"Failed={stats['failed']} | "
                f"Discarded={stats['discarded']} | "
                f"Annotation failures="
                f"{stats['annotation_failures']} | "
                f"Stale frames={stats['stale_frames']} | "
                f"Stale results={stats['stale_results']} | "
                f"Invalid stamps={stats['invalid_timestamps']} | "
                f"Average processing="
                f"{stats['average_processing_ms']:.2f} ms"
            )

    def stop(self):
        """Stop accepting frames and join the worker."""

        with self.condition:

            self.running = False

            if self.latest_frame is not None:

                self.discarded_frames += 1

                self.latest_frame = None

            self.condition.notify_all()

        if self.worker.is_alive():

            self.worker.join()

        stats = self.statistics()

        print(
            "YOLO shutdown statistics: "
            + json.dumps(stats, allow_nan=False),
            flush=True,
        )

        print(
            "[PASS] YOLO worker stopped",
            flush=True,
        )


def main(args=None):

    rclpy.init(args=args)

    node = None

    exit_code = 0

    try:

        node = YOLONode()

        while rclpy.ok():

            with node.condition:

                worker_error = node.worker_error

            if worker_error is not None:

                exit_code = 1

                break

            rclpy.spin_once(
                node,
                timeout_sec=0.2,
            )

    except (
        KeyboardInterrupt,
        ExternalShutdownException,
    ):

        pass

    except Exception as error:

        print(
            f"[FAIL] YOLO node: {error!r}",
            flush=True,
        )

        exit_code = 1

    finally:

        if node is not None:

            node.stop()

            if node.worker_error is not None:

                exit_code = 1

            node.destroy_node()

        if rclpy.ok():

            rclpy.shutdown()

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
