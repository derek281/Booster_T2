"""Verify independent and combined perception production nodes."""

import json
import math
import os
import signal
import socket
import statistics
import subprocess
import time

from collections import Counter, defaultdict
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
from std_msgs.msg import String


ROOT = Path(__file__).resolve().parents[3]

RUN_ID = datetime.now().strftime(
    "%Y%m%d_%H%M%S_%f"
)

OUTPUT = (
    Path.home()
    / "booster_t2_validation/yolo/production_results"
    / RUN_ID
)

EXPECTED_TEXT = {
    "小心地滑",
    "CAUTION",
    "WET FLOOR",
}


def normalize(text):

    return " ".join(text.upper().split())


def stamp_key(stamp):

    return (
        stamp.sec,
        stamp.nanosec,
    )


def metric(values):

    if not values:
        return None

    return {
        "average": statistics.mean(values),
        "median": statistics.median(values),
        "p95": float(np.percentile(values, 95)),
        "maximum": max(values),
    }


class ProductionValidator(Node):

    def __init__(self, combined):

        super().__init__(
            "perception_production_validator"
        )

        self.combined = combined

        self.bridge = CvBridge()

        self.counts = Counter()

        self.classes = Counter()

        self.texts = set()

        self.errors = []

        self.timings = defaultdict(list)

        self.stamps = defaultdict(set)

        self.samples = {}

        self.yolo_records = []

        self.ocr_records = []

        self.measuring = False

        self.subscriptions_list = []

        qos = QoSProfile(
            history=HistoryPolicy.KEEP_LAST,
            depth=1,
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
        )

        self.subscriptions_list.append(
            self.create_subscription(
                Image,
                "/camera/image_raw",
                lambda msg: self.image_callback(
                    msg, "camera"
                ),
                qos,
            )
        )

        self.subscriptions_list.append(
            self.create_subscription(
                String,
                "/yolo/results",
                self.yolo_callback,
                10,
            )
        )

        self.subscriptions_list.append(
            self.create_subscription(
                Image,
                "/yolo/image",
                lambda msg: self.image_callback(
                    msg, "yolo_image"
                ),
                qos,
            )
        )

        if combined:

            self.subscriptions_list.append(
                self.create_subscription(
                    String,
                    "/ocr/results",
                    self.ocr_callback,
                    10,
                )
            )

            self.subscriptions_list.append(
                self.create_subscription(
                    Image,
                    "/ocr/image",
                    lambda msg: self.image_callback(
                        msg, "ocr_image"
                    ),
                    qos,
                )
            )

    def fail(self, source, error):

        message = f"{source}: {error!r}"

        self.errors.append(message)

        print(
            "[FAIL]",
            message,
            flush=True,
        )

    def image_callback(self, message, name):

        try:

            assert message.width == 640
            assert message.height == 480
            assert message.encoding == "bgr8"

            key = stamp_key(
                message.header.stamp
            )

            assert message.header.frame_id

            self.counts[name] += 1

            if not self.measuring:
                return

            self.stamps[name].add(key)

            if (
                name not in self.samples
                or self.counts[name] % 20 == 0
            ):

                image = self.bridge.imgmsg_to_cv2(
                    message,
                    desired_encoding="bgr8",
                )

                assert image.shape == (
                    480, 640, 3
                )

                assert image.dtype == np.uint8

                self.samples[name] = image.copy()

        except Exception as error:

            self.fail(name, error)

    def yolo_callback(self, message):

        try:

            data = json.loads(message.data)

            assert data["model"] == "yolov8n.pt"

            assert data["device"] == "cuda:0"

            assert data["width"] == 640
            assert data["height"] == 480

            assert data["bbox_format"] == "xyxy"

            assert (
                data["bbox_coordinate_space"]
                == "input_image"
            )

            assert data["frame_id"]

            detections = data["detections"]

            assert (
                data["detection_count"]
                == len(detections)
            )

            names = []

            for item in detections:

                assert 0 <= item["class_id"] < 80

                assert item["class_name"]

                assert (
                    0.25
                    <= item["confidence"]
                    <= 1.0
                )

                x1, y1, x2, y2 = (
                    item["bbox_xyxy"]
                )

                assert 0 <= x1 < x2 <= 640
                assert 0 <= y1 < y2 <= 480

                names.append(
                    item["class_name"]
                )

            self.counts["yolo_results"] += 1

            if not self.measuring:
                return

            key = (
                data["stamp"]["sec"],
                data["stamp"]["nanosec"],
            )

            self.stamps["yolo_results"].add(key)

            self.classes.update(names)

            for field in (
                "frame_age_seconds",
                "inference_seconds",
                "processing_seconds",
                "result_latency_seconds",
            ):

                value = data[field]

                assert math.isfinite(value)
                assert value >= 0

                self.timings[
                    "yolo_" + field
                ].append(value * 1000)

            self.yolo_records.append(data)

        except Exception as error:

            self.fail("yolo_results", error)

    def ocr_callback(self, message):

        try:

            data = json.loads(message.data)

            assert data["camera_width"] == 640
            assert data["camera_height"] == 480

            assert data["ocr_width"] == 480
            assert data["ocr_height"] == 360

            assert (
                data["polygon_coordinate_space"]
                == "ocr_image"
            )

            detections = data["detections"]

            assert (
                data["text_count"]
                == len(detections)
            )

            recognized = set()

            for item in detections:

                assert (
                    0.70
                    <= item["confidence"]
                    <= 1.0
                )

                polygon = np.asarray(
                    item["polygon"],
                    dtype=float,
                )

                assert polygon.ndim == 2
                assert polygon.shape[1] == 2
                assert len(polygon) >= 3

                assert np.isfinite(polygon).all()

                assert (
                    (polygon[:, 0] >= 0)
                    & (polygon[:, 0] <= 480)
                ).all()

                assert (
                    (polygon[:, 1] >= 0)
                    & (polygon[:, 1] <= 360)
                ).all()

                recognized.add(
                    normalize(item["text"])
                )

            self.counts["ocr_results"] += 1

            if not self.measuring:
                return

            self.texts.update(recognized)

            key = (
                data["stamp"]["sec"],
                data["stamp"]["nanosec"],
            )

            self.stamps["ocr_results"].add(key)

            for field in (
                "frame_age_seconds",
                "inference_seconds",
                "processing_seconds",
                "result_latency_seconds",
            ):

                value = data[field]

                assert math.isfinite(value)
                assert value >= 0

                self.timings[
                    "ocr_" + field
                ].append(value * 1000)

            self.ocr_records.append(data)

        except Exception as error:

            self.fail("ocr_results", error)

    def required_topics(self):

        names = [
            "camera",
            "yolo_results",
            "yolo_image",
        ]

        if self.combined:

            names.extend([
                "ocr_results",
                "ocr_image",
            ])

        return names

    def ready(self):

        return all(
            self.counts[name] > 0
            for name in self.required_topics()
        )

    def begin_measurement(self):

        self.counts.clear()

        self.classes.clear()

        self.texts.clear()

        self.timings.clear()

        self.stamps.clear()

        self.samples.clear()

        self.yolo_records.clear()

        self.ocr_records.clear()

        self.measuring = True

    def report(self, duration, directory):

        checks = {}

        rates = {
            name: self.counts[name] / duration
            for name in self.required_topics()
        }

        checks["no_validation_errors"] = (
            len(self.errors) == 0
        )

        checks["camera_rate"] = (
            rates["camera"] >= 5.0
        )

        checks["yolo_result_rate"] = (
            rates["yolo_results"] >= 2.5
        )

        checks["yolo_image_rate"] = (
            rates["yolo_image"] >= 2.0
        )

        checks["bus_detected"] = (
            self.classes["bus"] > 0
        )

        checks["person_detected"] = (
            self.classes["person"] > 0
        )

        checks["unique_yolo_result_stamps"] = (
            len(self.stamps["yolo_results"])
            == self.counts["yolo_results"]
        )

        yolo_matches = (
            self.stamps["yolo_results"]
            & self.stamps["yolo_image"]
        )

        checks["yolo_timestamp_matches"] = (
            len(yolo_matches) >= 10
        )

        checks["yolo_camera_timestamp_matches"] = (
            len(
                self.stamps["yolo_results"]
                & self.stamps["camera"]
            ) >= 10
        )

        if self.combined:

            checks["ocr_result_rate"] = (
                rates["ocr_results"] >= 0.2
            )

            checks["ocr_image_rate"] = (
                rates["ocr_image"] >= 0.2
            )

            checks["expected_ocr_text"] = (
                EXPECTED_TEXT <= self.texts
            )

            checks["unique_ocr_result_stamps"] = (
                len(self.stamps["ocr_results"])
                == self.counts["ocr_results"]
            )

            checks["ocr_timestamp_matches"] = (
                len(
                    self.stamps["ocr_results"]
                    & self.stamps["ocr_image"]
                ) >= 3
            )

        for name in self.required_topics():

            print(
                f"{name}: "
                f"{self.counts[name]} messages | "
                f"{rates[name]:.2f} Hz"
            )

        for name, passed in checks.items():

            print(
                f"[{'PASS' if passed else 'FAIL'}] "
                f"{name}"
            )

        timing_summary = {
            name: metric(values)
            for name, values in self.timings.items()
        }

        for name, values in timing_summary.items():

            print(
                f"{name}: "
                f"avg={values['average']:.2f} ms | "
                f"p95={values['p95']:.2f} ms | "
                f"max={values['maximum']:.2f} ms"
            )

        for name, image in self.samples.items():

            assert cv2.imwrite(
                str(directory / f"{name}.png"),
                image,
            )

        success = all(checks.values())

        summary = {
            "status": "PASS" if success else "FAIL",
            "combined": self.combined,
            "duration_seconds": duration,
            "counts": dict(self.counts),
            "rates_hz": rates,
            "checks": checks,
            "timings_ms": timing_summary,
            "class_observations": dict(self.classes),
            "recognized_text": sorted(self.texts),
            "errors": self.errors,
        }

        for filename, data in (
            ("summary.json", summary),
            ("yolo_results.json", self.yolo_records),
            ("ocr_results.json", self.ocr_records),
        ):

            (directory / filename).write_text(
                json.dumps(
                    data,
                    indent=2,
                    ensure_ascii=False,
                    allow_nan=False,
                ) + "\n",
                encoding="utf-8",
            )

        print("YOLO classes:", dict(self.classes))

        if self.combined:

            print("OCR text:", sorted(self.texts))

        print("Reports:", directory)

        return summary


def group_exists(process):

    process.poll()

    try:

        os.killpg(process.pid, 0)

        return True

    except ProcessLookupError:

        return False


def stop_launch(process):

    escalated = False

    for sig, seconds in (
        (signal.SIGINT, 30),
        (signal.SIGTERM, 5),
        (signal.SIGKILL, 5),
    ):

        if not group_exists(process):
            break

        if sig != signal.SIGINT:

            escalated = True

        print(
            f"Stopping launch: {sig.name}",
            flush=True,
        )

        try:

            os.killpg(process.pid, sig)

        except ProcessLookupError:

            break

        deadline = time.monotonic() + seconds

        while time.monotonic() < deadline:

            if not group_exists(process):
                break

            time.sleep(0.2)

    process.wait(timeout=5)

    success = (
        not group_exists(process)
        and process.returncode == 0
        and not escalated
    )

    print(
        "Launch exit code:",
        process.returncode,
    )

    print(
        "[PASS] Clean launch shutdown"
        if success
        else "[FAIL] Launch shutdown"
    )

    return success


def run_test(name, combined, duration):

    directory = OUTPUT / name

    directory.mkdir(
        parents=True,
        exist_ok=False,
    )

    if combined:

        launch_file = (
            "combined_perception.launch.py"
        )

        camera_source = (
            Path.home()
            / "booster_t2_validation/yolo/combined_fixtures"
        )

        camera_mode = "sequence"

    else:

        launch_file = (
            "yolo_perception.launch.py"
        )

        camera_source = (
            ROOT
            / "ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo"
            / "yolo_02_bus.jpg"
        )

        camera_mode = "image"

    command = [
        "ros2",
        "launch",
        "booster_t2_perception",
        launch_file,
        f"camera_mode:={camera_mode}",
        f"camera_source:={camera_source}",
        "device:=cuda:0",
        f"model_path:={ROOT / 'ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt'}",
    ]

    log_path = directory / "launch.log"

    process = None

    node = None

    summary = {"status": "FAIL"}

    shutdown_ok = False

    print("\n========================================")
    print("TEST:", name)
    print("========================================")

    with log_path.open("w") as log:

        try:

            process = subprocess.Popen(
                command,
                cwd=ROOT,
                stdout=log,
                stderr=subprocess.STDOUT,
                start_new_session=True,
            )

            node = ProductionValidator(combined)

            print("Waiting for production topics")

            deadline = time.monotonic() + 90.0

            while not node.ready():

                if process.poll() is not None:

                    raise RuntimeError(
                        "Launch exited during startup"
                    )

                if time.monotonic() >= deadline:

                    raise TimeoutError(
                        "Production startup timed out"
                    )

                rclpy.spin_once(
                    node,
                    timeout_sec=0.1,
                )

            print("[PASS] All required topics ready")

            node.begin_measurement()

            start = time.monotonic()

            last_print = start

            while (
                time.monotonic() - start
                < duration
            ):

                if process.poll() is not None:

                    raise RuntimeError(
                        "Launch exited during measurement"
                    )

                rclpy.spin_once(
                    node,
                    timeout_sec=0.1,
                )

                now = time.monotonic()

                if now - last_print >= 5.0:

                    print(
                        f"Elapsed: {now-start:.1f}s | "
                        f"Counts: {dict(node.counts)}",
                        flush=True,
                    )

                    last_print = now

            elapsed = time.monotonic() - start

            node.measuring = False

            summary = node.report(
                elapsed,
                directory,
            )

        except Exception as error:

            print(f"[FAIL] {error!r}")

            summary["error"] = repr(error)

        finally:

            try:

                if node is not None:

                    node.destroy_node()

            finally:

                if process is not None:

                    shutdown_ok = stop_launch(
                        process
                    )

    log_text = log_path.read_text(
        encoding="utf-8",
        errors="replace",
    )

    log_ok = (
        "process has died" not in log_text
        and "YOLO initialization failed" not in log_text
        and "YOLO frame failed" not in log_text
        and "Annotation failed" not in log_text
        and "[PASS] YOLO worker stopped" in log_text
    )

    summary["clean_shutdown"] = shutdown_ok

    summary["launch_log_check"] = log_ok

    if not shutdown_ok or not log_ok:

        summary["status"] = "FAIL"

    (directory / "summary.json").write_text(
        json.dumps(
            summary,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )

    print(
        f"[{summary['status']}] {name}"
    )

    return summary


def main():

    interfaces = {
        name
        for _, name in socket.if_nameindex()
    }

    assert interfaces == {"lo"}, interfaces

    print("[PASS] Strict network isolation")

    OUTPUT.mkdir(
        parents=True,
        exist_ok=False,
    )

    results = {}

    rclpy.init()

    try:

        results["yolo_only"] = run_test(
            "yolo_only",
            combined=False,
            duration=20.0,
        )

        if (
            results["yolo_only"]["status"]
            == "PASS"
        ):

            results["combined"] = run_test(
                "combined",
                combined=True,
                duration=30.0,
            )

    finally:

        if rclpy.ok():

            rclpy.shutdown()

    success = (
        len(results) == 2
        and all(
            item["status"] == "PASS"
            for item in results.values()
        )
    )

    summary = {
        "status": "PASS" if success else "FAIL",
        "network_isolated": True,
        "tests": results,
    }

    (OUTPUT / "summary.json").write_text(
        json.dumps(
            summary,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Production Perception Verification",
        "",
        f"- Status: {summary['status']}",
        "- Network: strictly isolated",
        "",
        "| Test | Status | Camera Hz | YOLO Hz | OCR Hz |",
        "|---|---|---:|---:|---:|",
    ]

    for name, result in results.items():

        rates = result.get("rates_hz", {})

        lines.append(
            f"| {name} "
            f"| {result['status']} "
            f"| {rates.get('camera', 0):.2f} "
            f"| {rates.get('yolo_results', 0):.2f} "
            f"| {rates.get('ocr_results', 0):.2f} |"
        )

    (OUTPUT / "SUMMARY.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    print("\n========================================")
    print(" FINAL PRODUCTION VERIFICATION")
    print("========================================")

    for name, result in results.items():

        print(name, ":", result["status"])

    print("Reports:", OUTPUT)

    print(
        "[PASS] PRODUCTION PERCEPTION VERIFICATION"
        if success
        else "[FAIL] PRODUCTION PERCEPTION VERIFICATION"
    )

    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
