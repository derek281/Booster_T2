import sys
import json
import math
import time
import statistics

import rclpy

from rclpy.node import Node
from std_msgs.msg import String


TARGET_MESSAGES = 20
TIMEOUT_SECONDS = 60.0
MIN_CONFIDENCE = 0.70

REQUIRED_FIELDS = {
    "frame_id",
    "stamp",
    "camera_width",
    "camera_height",
    "ocr_width",
    "ocr_height",
    "polygon_coordinate_space",
    "frame_age_seconds",
    "inference_seconds",
    "processing_seconds",
    "result_latency_seconds",
    "text_count",
    "detections",
}


def valid_number(value):

    return (
        type(value) in (int, float)
        and math.isfinite(value)
    )


def valid_polygon(polygon):

    if not isinstance(polygon, list):
        return False

    if len(polygon) < 3:
        return False

    for point in polygon:

        if not isinstance(point, list):
            return False

        if len(point) != 2:
            return False

        x, y = point

        if not valid_number(x) or not valid_number(y):
            return False

        if not (0 <= x <= 480 and 0 <= y <= 360):
            return False

    return True


class JSONVerifier(Node):

    def __init__(self):

        super().__init__("ocr_json_verifier")

        self.received = 0
        self.passed = 0
        self.failed = 0

        self.confidences = []
        self.inference_times = []
        self.processing_times = []
        self.result_latencies = []

        self.subscription = self.create_subscription(
            String,
            "/ocr/results",
            self.callback,
            10,
        )

    def check(self, condition, description):

        if condition:
            self.passed += 1
        else:
            self.failed += 1
            print(f"[FAIL] {description}")

    def callback(self, message):

        if self.received >= TARGET_MESSAGES:
            return

        self.received += 1

        previous_failed = self.failed

        try:
            data = json.loads(message.data)

        except json.JSONDecodeError as error:

            self.check(False, f"JSON decoding: {error}")
            return

        self.check(
            isinstance(data, dict),
            "JSON object",
        )

        if not isinstance(data, dict):
            return

        fields_valid = REQUIRED_FIELDS.issubset(data)

        self.check(fields_valid, "Required fields")

        if not fields_valid:
            return

        self.check(
            data["frame_id"] == "camera_optical_frame",
            "Frame ID",
        )

        stamp = data["stamp"]

        stamp_valid = (
            isinstance(stamp, dict)
            and type(stamp.get("sec")) is int
            and type(stamp.get("nanosec")) is int
            and stamp["sec"] > 0
            and 0 <= stamp["nanosec"] < 1000000000
        )

        self.check(stamp_valid, "Timestamp")

        self.check(
            data["camera_width"] == 640
            and data["camera_height"] == 480,
            "Camera resolution",
        )

        self.check(
            data["ocr_width"] == 480
            and data["ocr_height"] == 360,
            "OCR resolution",
        )

        self.check(
            data["polygon_coordinate_space"] == "ocr_image",
            "Polygon coordinate space",
        )

        detections = data["detections"]

        detections_valid = (
            isinstance(detections, list)
            and all(
                isinstance(item, dict)
                for item in detections
            )
        )

        count_valid = (
            detections_valid
            and type(data["text_count"]) is int
            and data["text_count"] == len(detections)
        )

        self.check(count_valid, "Detection count")

        if not detections_valid:
            return

        texts = {
            item["text"].strip().upper()
            for item in detections
            if isinstance(item.get("text"), str)
        }

        self.check(
            "小心地滑" in texts,
            "Chinese recognition",
        )

        self.check(
            "CAUTION" in texts,
            "English recognition: CAUTION",
        )

        self.check(
            "WET FLOOR" in texts,
            "English recognition: WET FLOOR",
        )

        confidence_valid = bool(detections) and all(
            valid_number(item.get("confidence"))
            and MIN_CONFIDENCE <= item["confidence"] <= 1.0
            for item in detections
        )

        self.check(confidence_valid, "Confidence range")

        polygons_valid = bool(detections) and all(
            valid_polygon(item.get("polygon"))
            for item in detections
        )

        self.check(polygons_valid, "Polygon coordinates")

        performance_fields = [
            "frame_age_seconds",
            "inference_seconds",
            "processing_seconds",
            "result_latency_seconds",
        ]

        performance_valid = all(
            valid_number(data[field])
            and data[field] >= 0
            for field in performance_fields
        )

        self.check(
            performance_valid,
            "Performance values",
        )

        if confidence_valid:

            self.confidences.extend(
                item["confidence"]
                for item in detections
            )

        if performance_valid:

            self.inference_times.append(
                data["inference_seconds"]
            )

            self.processing_times.append(
                data["processing_seconds"]
            )

            self.result_latencies.append(
                data["result_latency_seconds"]
            )

        status = (
            "PASS"
            if self.failed == previous_failed
            else "FAIL"
        )

        print(
            f"[{status}] "
            f"Message {self.received:02d}/{TARGET_MESSAGES} | "
            f"Texts: {data['text_count']} | "
            f"Recognized: {', '.join(sorted(texts))}"
        )

    def summary(self):

        print("\n==========================================")
        print(" JSON VERIFICATION SUMMARY")
        print("==========================================")

        print("Messages received:", self.received)
        print("Passed checks:", self.passed)
        print("Failed checks:", self.failed)
        print("Total checks:", self.passed + self.failed)

        if self.confidences:

            print(
                "Average confidence:",
                f"{statistics.mean(self.confidences):.4f}",
            )

            print(
                "Minimum confidence:",
                f"{min(self.confidences):.4f}",
            )

        for label, values in [
            ("Inference", self.inference_times),
            ("Processing", self.processing_times),
            ("Result latency", self.result_latencies),
        ]:

            if values:

                print(
                    f"Average {label}: "
                    f"{statistics.mean(values):.3f}s"
                )

                print(
                    f"Maximum {label}: "
                    f"{max(values):.3f}s"
                )

        success = (
            self.received == TARGET_MESSAGES
            and self.failed == 0
            and self.passed == TARGET_MESSAGES * 14
        )

        if success:

            print("[PASS] JSON RECOGNITION VERIFICATION")
            return 0

        print("[FAIL] JSON RECOGNITION VERIFICATION")
        return 1


def main():

    rclpy.init()

    node = None

    try:

        node = JSONVerifier()

        print("Waiting for OCR results...")
        print("Target messages:", TARGET_MESSAGES)

        deadline = time.monotonic() + TIMEOUT_SECONDS

        while (
            rclpy.ok()
            and node.received < TARGET_MESSAGES
            and time.monotonic() < deadline
        ):

            rclpy.spin_once(node, timeout_sec=0.2)

        return node.summary()

    except KeyboardInterrupt:

        print("Verification interrupted.")
        return 130

    finally:

        if node is not None:
            node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":

    sys.exit(main())
