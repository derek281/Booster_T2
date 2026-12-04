import sys
import time

import rclpy

from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data

from sensor_msgs.msg import Image
from std_msgs.msg import String


STARTUP_TIMEOUT = 30.0
TEST_DURATION = 20.0


class RuntimeVerifier(Node):

    def __init__(self):

        super().__init__("perception_runtime_verifier")

        self.counts = {
            "camera": 0,
            "results": 0,
            "annotated": 0,
        }

        self.subscriptions_list = [
            self.create_subscription(
                Image,
                "/camera/image_raw",
                lambda msg: self.receive("camera"),
                qos_profile_sensor_data,
            ),
            self.create_subscription(
                String,
                "/ocr/results",
                lambda msg: self.receive("results"),
                10,
            ),
            self.create_subscription(
                Image,
                "/ocr/image",
                lambda msg: self.receive("annotated"),
                qos_profile_sensor_data,
            ),
        ]

        self.passed = 0
        self.failed = 0

    def receive(self, name):

        self.counts[name] += 1

    def check(self, condition, description):

        if condition:
            self.passed += 1
            print(f"[PASS] {description}")
        else:
            self.failed += 1
            print(f"[FAIL] {description}")

    def wait_for_messages(self):

        print("\n===== 01. WAITING FOR MESSAGES =====")

        deadline = time.monotonic() + STARTUP_TIMEOUT

        while time.monotonic() < deadline:

            rclpy.spin_once(self, timeout_sec=0.2)

            if all(count > 0 for count in self.counts.values()):
                print("All three topics are transmitting.")
                return True

        print("Startup timeout reached.")
        print("Received:", self.counts)

        return False

    def verify_graph(self):

        print("\n===== 02. ROS 2 NODE VERIFICATION =====")

        nodes = self.get_node_names()

        for name in ["fake_camera_node", "ocr_node"]:
            self.check(name in nodes, f"Node: /{name}")

        print("\n===== 03. TOPIC VERIFICATION =====")

        topics = dict(self.get_topic_names_and_types())

        expected = {
            "/camera/image_raw": "sensor_msgs/msg/Image",
            "/ocr/results": "std_msgs/msg/String",
            "/ocr/image": "sensor_msgs/msg/Image",
        }

        for topic, message_type in expected.items():

            self.check(
                message_type in topics.get(topic, []),
                f"{topic}: {message_type}",
            )

    def measure(self):

        print("\n===== 04. MESSAGE COLLECTION =====")

        self.counts = dict.fromkeys(self.counts, 0)

        start = time.monotonic()
        deadline = start + TEST_DURATION
        last_report = 0

        while time.monotonic() < deadline:

            rclpy.spin_once(self, timeout_sec=0.1)

            elapsed = time.monotonic() - start

            if int(elapsed) >= last_report + 5:

                last_report = int(elapsed)

                print(
                    f"Elapsed: {elapsed:.1f}s | "
                    f"Camera: {self.counts['camera']} | "
                    f"Results: {self.counts['results']} | "
                    f"Annotated: {self.counts['annotated']}"
                )

        duration = time.monotonic() - start

        rates = {
            name: count / duration
            for name, count in self.counts.items()
        }

        print("\n===== 05. MESSAGE COUNT VERIFICATION =====")

        minimums = {
            "camera": 100,
            "results": 5,
            "annotated": 5,
        }

        for name, minimum in minimums.items():

            count = self.counts[name]

            self.check(
                count >= minimum,
                f"{name}: {count} messages",
            )

        print("\n===== 06. FREQUENCY VERIFICATION =====")

        self.check(
            8.0 <= rates["camera"] <= 12.0,
            f"Camera: {rates['camera']:.3f} Hz",
        )

        self.check(
            rates["results"] >= 0.5,
            f"OCR results: {rates['results']:.3f} Hz",
        )

        self.check(
            rates["annotated"] >= 0.5,
            f"Annotated images: {rates['annotated']:.3f} Hz",
        )

        print(f"Measurement duration: {duration:.3f}s")

    def summary(self):

        print("\n==========================================")
        print(" RUNTIME VERIFICATION SUMMARY")
        print("==========================================")

        print("Passed:", self.passed)
        print("Failed:", self.failed)
        print("Total checks:", self.passed + self.failed)

        if self.failed == 0:
            print("[PASS] RUNTIME COMMUNICATION VERIFICATION")
            return 0

        print("[FAIL] RUNTIME COMMUNICATION VERIFICATION")
        return 1


def main():

    rclpy.init()

    node = None

    try:

        node = RuntimeVerifier()

        if not node.wait_for_messages():
            print("[FAIL] Required messages unavailable")
            return 1

        node.verify_graph()
        node.measure()

        return node.summary()

    except KeyboardInterrupt:

        print("\nVerification interrupted.")
        return 130

    except Exception as error:

        print(f"[FAIL] Runtime error: {error}")
        return 1

    finally:

        if node is not None:
            node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":

    sys.exit(main())
