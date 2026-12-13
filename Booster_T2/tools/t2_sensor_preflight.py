#!/usr/bin/env python3
"""Receive RGB-D samples and calibration from the selected ROS 2 domain."""

import argparse
import math
import os
import time

import rclpy
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import CameraInfo, Image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domain", type=int, default=os.getenv("ROS_DOMAIN_ID"))
    parser.add_argument("--timeout", type=float, default=15)
    parser.add_argument("--rgb-topic", default="/boostercamera/head/rgb")
    parser.add_argument("--depth-topic", default="/boostercamera/head/depth")
    parser.add_argument("--camera-info-topic", default="/boostercamera/head/rgb/camera_info")
    args = parser.parse_args()
    if args.domain is None or not 0 <= args.domain <= 232:
        parser.error("set --domain or ROS_DOMAIN_ID to the robot's configured ROS domain")
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")
    if os.getenv("ROS_LOCALHOST_ONLY") == "1" or os.getenv(
        "ROS_AUTOMATIC_DISCOVERY_RANGE", ""
    ).upper() in {"LOCALHOST", "OFF"}:
        print("Discovery is restricted. Check the robot network profile and ROS discovery settings.")

    topics = (
        ("RGB", args.rgb_topic, Image),
        ("Depth", args.depth_topic, Image),
        ("CameraInfo", args.camera_info_topic, CameraInfo),
    )
    samples = {}

    def callback_for(label):
        def receive(msg):
            valid = bool(msg.header.frame_id and msg.width > 0 and msg.height > 0)
            if isinstance(msg, CameraInfo):
                valid = valid and all(math.isfinite(value) for value in msg.k)
                valid = valid and msg.k[0] > 0 and msg.k[4] > 0
            else:
                valid = valid and bool(msg.encoding) and msg.step > 0
                valid = valid and len(msg.data) == msg.height * msg.step
            if valid or label not in samples:
                samples[label] = (valid, msg.header.frame_id, msg.width, msg.height)

        return receive

    rclpy.init(args=[], domain_id=args.domain)
    try:
        node = rclpy.create_node("t2_sensor_preflight", enable_rosout=False)
        try:
            for label, topic, msg_type in topics:
                node.create_subscription(msg_type, topic, callback_for(label), qos_profile_sensor_data)
            deadline = time.monotonic() + args.timeout
            while not (len(samples) == len(topics) and all(s[0] for s in samples.values())):
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    break
                rclpy.spin_once(node, timeout_sec=min(0.25, remaining))

            passed = True
            for label, topic, _ in topics:
                if label not in samples:
                    print(f"FAIL {label} {topic} — no sample received")
                    passed = False
                    continue
                valid, frame, width, height = samples[label]
                print(f"{'PASS' if valid else 'FAIL'} {label} {topic} — {width}x{height}, frame={frame!r}")
                passed = passed and valid
            return 0 if passed else 1
        finally:
            node.destroy_node()
    except KeyboardInterrupt:
        return 130
    finally:
        rclpy.try_shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
