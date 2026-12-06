"""Validate continuous YOLO inference from ROS 2 camera images."""

import json
import math
import socket
import statistics
import time

from collections import Counter
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np
import rclpy

from cv_bridge import CvBridge
from rclpy.node import Node
from rclpy.qos import (
    QoSProfile,
    HistoryPolicy,
    ReliabilityPolicy,
    DurabilityPolicy,
)
from sensor_msgs.msg import Image

from booster_t2_perception.yolo_engine import YOLOEngine


ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    ROOT / "02_offline/models/yolo/yolo11n.pt"
)

OUTPUT_ROOT = (
    ROOT / "03_validation/yolo/camera_results"
)

TEST_DURATION = 20.0

MINIMUM_FRAMES = 50


class CameraYOLOValidator(Node):

    def __init__(self, engine):

        super().__init__("camera_yolo_validator")

        self.engine = engine
        self.bridge = CvBridge()

        self.records = []
        self.class_counts = Counter()
        self.failed_frames = 0

        self.last_annotated = None
        self.bus_annotated = None

        qos = QoSProfile(
            history=HistoryPolicy.KEEP_LAST,
            depth=1,
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
        )

        self.subscription = self.create_subscription(
            Image,
            "/camera/image_raw",
            self.image_callback,
            qos,
        )

        print("[PASS] YOLO subscriber created")


    def image_callback(self, message):

        try:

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

            image = self.bridge.imgmsg_to_cv2(
                message,
                desired_encoding="bgr8",
            )

            assert image.shape == (480, 640, 3)
            assert image.dtype == np.uint8

            result, raw_result = (
                self.engine.detect(image)
            )

            result_latency = (
                self.get_clock().now().nanoseconds
                - stamp_ns
            ) / 1_000_000_000

            processing_time = (
                time.perf_counter() - start
            )

            assert result["device"] == "cuda:0"
            assert result["width"] == 640
            assert result["height"] == 480
            assert result["bbox_format"] == "xyxy"

            assert result["detection_count"] == len(
                result["detections"]
            )

            classes = []

            for detection in result["detections"]:

                x1, y1, x2, y2 = (
                    detection["bbox_xyxy"]
                )

                assert 0 <= x1 < x2 <= 640
                assert 0 <= y1 < y2 <= 480

                assert (
                    0.25
                    <= detection["confidence"]
                    <= 1.0
                )

                classes.append(
                    detection["class_name"]
                )

            for value in (
                frame_age,
                result_latency,
                processing_time,
                result["inference_seconds"],
            ):

                assert math.isfinite(value)
                assert value >= 0

            record = {
                "frame_number": len(self.records) + 1,
                "frame_id": message.header.frame_id,
                "stamp_ns": stamp_ns,
                "frame_age_ms": frame_age * 1000,
                "prediction_ms": (
                    result["inference_seconds"] * 1000
                ),
                "processing_ms": processing_time * 1000,
                "result_latency_ms": result_latency * 1000,
                "detection_count": len(classes),
                "detections": result["detections"],
            }

            json.dumps(record, allow_nan=False)

            count = len(self.records) + 1

            if count == 1 or count % 10 == 0:

                self.last_annotated = (
                    self.engine.annotate(raw_result)
                )

                assert self.last_annotated.shape == image.shape

                print(
                    f"Frame {count:03d} | "
                    f"Objects: {len(classes):2d} | "
                    f"Prediction: "
                    f"{record['prediction_ms']:.2f} ms | "
                    f"Age: "
                    f"{record['frame_age_ms']:.2f} ms | "
                    f"Latency: "
                    f"{record['result_latency_ms']:.2f} ms | "
                    f"Classes: {sorted(set(classes))}",
                    flush=True,
                )

            if (
                "bus" in classes
                and self.bus_annotated is None
            ):

                self.bus_annotated = (
                    self.engine.annotate(raw_result)
                )

            self.class_counts.update(classes)

            self.records.append(record)

        except Exception as error:

            self.failed_frames += 1

            self.get_logger().error(
                f"Frame processing failed: {error!r}"
            )


    def save_report(self, duration):

        run_id = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        output_dir = OUTPUT_ROOT / run_id

        output_dir.mkdir(
            parents=True,
            exist_ok=False,
        )

        count = len(self.records)

        if count == 0:

            print("[FAIL] No processed frames")

            return False

        def metric(key):

            values = [
                record[key]
                for record in self.records
            ]

            return {
                "average": statistics.mean(values),
                "median": statistics.median(values),
                "minimum": min(values),
                "maximum": max(values),
                "p95": float(
                    np.percentile(values, 95)
                ),
            }

        unique_stamps = len({
            record["stamp_ns"]
            for record in self.records
        })

        success = (
            count >= MINIMUM_FRAMES
            and self.failed_frames == 0
            and unique_stamps == count
            and "bus" in self.class_counts
            and "person" in self.class_counts
            and self.bus_annotated is not None
        )

        summary = {
            "status": "PASS" if success else "FAIL",
            "network_isolated": True,
            "device": "cuda:0",
            "camera_topic": "/camera/image_raw",
            "camera_width": 640,
            "camera_height": 480,
            "duration_seconds": duration,
            "processed_frames": count,
            "failed_frames": self.failed_frames,
            "unique_frame_stamps": unique_stamps,
            "processing_fps": count / duration,
            "prediction_ms": metric("prediction_ms"),
            "processing_ms": metric("processing_ms"),
            "frame_age_ms": metric("frame_age_ms"),
            "result_latency_ms": metric(
                "result_latency_ms"
            ),
            "class_observations": dict(
                self.class_counts
            ),
        }

        if self.last_annotated is not None:

            assert cv2.imwrite(
                str(output_dir / "last_sample.jpg"),
                self.last_annotated,
            )

        if self.bus_annotated is not None:

            assert cv2.imwrite(
                str(output_dir / "bus_sample.jpg"),
                self.bus_annotated,
            )

        for filename, data in (
            ("summary.json", summary),
            ("frames.json", self.records),
        ):

            (output_dir / filename).write_text(
                json.dumps(
                    data,
                    indent=2,
                    allow_nan=False,
                ) + "\n",
                encoding="utf-8",
            )

        lines = [
            "# Continuous YOLO Validation",
            "",
            f"- Status: {summary['status']}",
            "- Device: CUDA 0",
            "- Network: isolated",
            f"- Duration: {duration:.2f}s",
            f"- Processed frames: {count}",
            f"- Failed frames: {self.failed_frames}",
            (
                f"- Processing FPS: "
                f"{summary['processing_fps']:.2f}"
            ),
            "",
            "| Metric | Average | P95 | Maximum |",
            "|---|---:|---:|---:|",
        ]

        print("\n========================================")
        print(" CONTINUOUS YOLO VALIDATION SUMMARY")
        print("========================================")

        print(f"Duration: {duration:.2f}s")
        print("Processed frames:", count)
        print("Failed frames:", self.failed_frames)
        print("Unique frame stamps:", unique_stamps)

        print(
            f"Processing FPS: "
            f"{summary['processing_fps']:.2f}"
        )

        for key in (
            "prediction_ms",
            "processing_ms",
            "frame_age_ms",
            "result_latency_ms",
        ):

            values = summary[key]

            print(
                f"{key}: "
                f"avg={values['average']:.2f} ms, "
                f"p95={values['p95']:.2f} ms, "
                f"max={values['maximum']:.2f} ms"
            )

            lines.append(
                f"| {key} "
                f"| {values['average']:.2f} ms "
                f"| {values['p95']:.2f} ms "
                f"| {values['maximum']:.2f} ms |"
            )

        lines.extend([
            "",
            "## Class observations",
            "",
        ])

        for name, total in self.class_counts.most_common():

            lines.append(f"- {name}: {total}")

        (output_dir / "SUMMARY.md").write_text(
            "\n".join(lines) + "\n",
            encoding="utf-8",
        )

        print(
            "Class observations:",
            dict(self.class_counts),
        )

        print("Reports:", output_dir)

        print(
            "[PASS] CONTINUOUS YOLO VALIDATION"
            if success
            else "[FAIL] CONTINUOUS YOLO VALIDATION"
        )

        return success


def main():

    interfaces = {
        name
        for _, name in socket.if_nameindex()
    }

    assert interfaces == {"lo"}, interfaces

    print("[PASS] Strict network isolation")

    print("===== INITIALIZE YOLO ENGINE =====")

    engine = YOLOEngine(
        model_path=MODEL_PATH,
        device="cuda:0",
        image_size=640,
        min_confidence=0.25,
        iou_threshold=0.45,
        max_detections=100,
    )

    warmup = np.zeros(
        (480, 640, 3),
        dtype=np.uint8,
    )

    for index in range(3):

        engine.detect(warmup)

        print(f"Warm-up {index + 1}/3")

    rclpy.init()

    node = None

    try:

        node = CameraYOLOValidator(engine)

        print("===== WAIT FOR CAMERA =====")

        deadline = time.monotonic() + 30.0

        while not node.records:

            rclpy.spin_once(
                node,
                timeout_sec=0.2,
            )

            if time.monotonic() >= deadline:

                raise TimeoutError(
                    "No valid camera frame received"
                )

        print("[PASS] Camera connection")

        node.records.clear()
        node.class_counts.clear()
        node.failed_frames = 0
        node.last_annotated = None
        node.bus_annotated = None

        print("===== START 20-SECOND VALIDATION =====")

        start = time.monotonic()

        while time.monotonic() - start < TEST_DURATION:

            rclpy.spin_once(
                node,
                timeout_sec=0.1,
            )

        duration = time.monotonic() - start

        return 0 if node.save_report(duration) else 1

    finally:

        if node is not None:
            node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
