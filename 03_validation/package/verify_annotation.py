import sys
import json
import time

from pathlib import Path
from collections import OrderedDict

import cv2
import numpy as np
import rclpy

from cv_bridge import CvBridge
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data

from sensor_msgs.msg import Image
from std_msgs.msg import String


TARGET = 20
TIMEOUT = 90.0
CACHE_LIMIT = 150

OUTPUT_DIR = (
    Path(__file__).resolve().parent
    / "reports"
    / "annotation"
)


def stamp_key(stamp):

    return stamp.sec, stamp.nanosec


class AnnotationVerifier(Node):

    def __init__(self):

        super().__init__("ocr_annotation_verifier")

        self.bridge = CvBridge()

        self.camera_cache = OrderedDict()
        self.json_cache = OrderedDict()
        self.image_cache = OrderedDict()

        self.completed = set()

        self.passed = 0
        self.failed = 0

        self.camera_received = 0
        self.json_received = 0
        self.image_received = 0

        self.subscriptions_list = [
            self.create_subscription(
                Image,
                "/camera/image_raw",
                self.camera_callback,
                qos_profile_sensor_data,
            ),
            self.create_subscription(
                String,
                "/ocr/results",
                self.json_callback,
                10,
            ),
            self.create_subscription(
                Image,
                "/ocr/image",
                self.image_callback,
                qos_profile_sensor_data,
            ),
        ]

        OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

    def store(self, cache, key, value):

        cache[key] = value

        cache.move_to_end(key)

        while len(cache) > CACHE_LIMIT:

            cache.popitem(last=False)

    def camera_callback(self, message):

        self.camera_received += 1

        key = stamp_key(message.header.stamp)

        self.store(
            self.camera_cache,
            key,
            message,
        )

        self.try_match(key)

    def json_callback(self, message):

        self.json_received += 1

        try:

            data = json.loads(message.data)

            key = (
                data["stamp"]["sec"],
                data["stamp"]["nanosec"],
            )

            self.store(
                self.json_cache,
                key,
                data,
            )

            self.try_match(key)

        except Exception as error:

            self.failed += 1

            print(f"[FAIL] JSON message: {error}")

    def image_callback(self, message):

        self.image_received += 1

        key = stamp_key(message.header.stamp)

        self.store(
            self.image_cache,
            key,
            message,
        )

        self.try_match(key)

    def check(self, condition, description):

        if condition:

            self.passed += 1

        else:

            self.failed += 1

            print(f"[FAIL] {description}")

    def try_match(self, key):

        if len(self.completed) >= TARGET:
            return

        if key in self.completed:
            return

        if key not in self.camera_cache:
            return

        if key not in self.json_cache:
            return

        if key not in self.image_cache:
            return

        camera = self.camera_cache.pop(key)
        data = self.json_cache.pop(key)
        annotated = self.image_cache.pop(key)

        self.completed.add(key)

        try:

            self.verify_pair(
                camera,
                data,
                annotated,
            )

        except Exception as error:

            self.failed += 1

            print(f"[FAIL] Frame verification: {error}")

    def verify_pair(self, camera, data, annotated):

        previous_failed = self.failed

        json_stamp = (
            data["stamp"]["sec"],
            data["stamp"]["nanosec"],
        )

        self.check(
            json_stamp == stamp_key(annotated.header.stamp),
            "JSON and annotation timestamp",
        )

        self.check(
            stamp_key(camera.header.stamp)
            == stamp_key(annotated.header.stamp),
            "Camera and annotation timestamp",
        )

        self.check(
            camera.header.frame_id
            == annotated.header.frame_id
            == data["frame_id"]
            == "camera_optical_frame",
            "Frame ID consistency",
        )

        self.check(
            annotated.width == 640,
            "Image width",
        )

        self.check(
            annotated.height == 480,
            "Image height",
        )

        self.check(
            annotated.encoding == "bgr8",
            "Image encoding",
        )

        original = self.bridge.imgmsg_to_cv2(
            camera,
            desired_encoding="bgr8",
        )

        image = self.bridge.imgmsg_to_cv2(
            annotated,
            desired_encoding="bgr8",
        )

        self.check(
            image.shape == (480, 640, 3),
            "OpenCV image shape",
        )

        self.check(
            image.dtype == np.uint8,
            "Image data type",
        )

        self.check(
            not np.array_equal(original, image),
            "Annotation modifies original image",
        )

        lower = np.array(
            [0, 180, 0],
            dtype=np.uint8,
        )

        upper = np.array(
            [80, 255, 80],
            dtype=np.uint8,
        )

        green_mask = cv2.inRange(
            image,
            lower,
            upper,
        )

        green_pixels = cv2.countNonZero(
            green_mask
        )

        self.check(
            green_pixels > 0,
            "Green annotation pixels",
        )

        index = len(self.completed)

        status = (
            "PASS"
            if self.failed == previous_failed
            else "FAIL"
        )

        print(
            f"[{status}] "
            f"Frame {index:02d}/{TARGET} | "
            f"Stamp: {json_stamp[0]}.{json_stamp[1]:09d} | "
            f"Green pixels: {green_pixels}"
        )

        if index == 1:

            original_saved = cv2.imwrite(
                str(OUTPUT_DIR / "original.png"),
                original,
            )

            annotated_saved = cv2.imwrite(
                str(OUTPUT_DIR / "annotated.png"),
                image,
            )

            if not original_saved or not annotated_saved:

                raise RuntimeError(
                    "Cannot save verification images"
                )

            print("Verification images saved.")

    def summary(self):

        print("\n==========================================")
        print(" ANNOTATION VERIFICATION SUMMARY")
        print("==========================================")

        print("Camera messages:", self.camera_received)
        print("JSON messages:", self.json_received)
        print("Annotated messages:", self.image_received)

        print("Matched frames:", len(self.completed))
        print("Passed checks:", self.passed)
        print("Failed checks:", self.failed)
        print("Total checks:", self.passed + self.failed)

        print("Image directory:", OUTPUT_DIR)

        success = (
            len(self.completed) == TARGET
            and self.passed == TARGET * 10
            and self.failed == 0
        )

        if success:

            print("[PASS] ANNOTATION VERIFICATION")
            return 0

        print("[FAIL] ANNOTATION VERIFICATION")
        return 1


def main():

    rclpy.init()

    node = None

    try:

        node = AnnotationVerifier()

        print("Waiting for synchronized frames...")
        print("Target matched frames:", TARGET)

        deadline = time.monotonic() + TIMEOUT

        while (
            rclpy.ok()
            and len(node.completed) < TARGET
            and time.monotonic() < deadline
        ):

            rclpy.spin_once(
                node,
                timeout_sec=0.1,
            )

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
