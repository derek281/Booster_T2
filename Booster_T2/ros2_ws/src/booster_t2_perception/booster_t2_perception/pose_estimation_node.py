"""Publish 2D person keypoints from a ROS camera image."""

import json
import math
from pathlib import Path

import rclpy
from cv_bridge import CvBridge
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import Image
from std_msgs.msg import String

from .paths import package_share


class PoseEstimationNode(Node):
    """Process the latest camera frame using a local Ultralytics pose model."""

    def __init__(self):
        super().__init__("pose_estimation_node")

        default_model = package_share() / "models/yolov8n-pose.pt"
        model_path = Path(self.declare_parameter("model_path", str(default_model)).value)
        model_path = model_path.expanduser().resolve(strict=True)
        if not model_path.is_file() or model_path.suffix != ".pt":
            raise ValueError(f"Expected a local .pt pose checkpoint: {model_path}")

        self.device = self.declare_parameter("device", "cpu").value
        self.image_size = self.declare_parameter("image_size", 640).value
        self.min_confidence = self.declare_parameter("min_confidence", 0.25).value
        rate = self.declare_parameter("max_processing_hz", 5.0).value
        if not math.isfinite(rate) or rate <= 0:
            raise ValueError("max_processing_hz must be positive and finite")
        if self.image_size <= 0 or self.image_size % 32:
            raise ValueError("image_size must be positive and divisible by 32")
        if not 0 <= self.min_confidence <= 1:
            raise ValueError("min_confidence must be between zero and one")

        image_topic = self.declare_parameter("image_topic", "/camera/image_raw").value
        result_topic = self.declare_parameter("result_topic", "/pose/results").value
        annotation_topic = self.declare_parameter("annotated_image_topic", "/pose/image").value
        annotate = self.declare_parameter("publish_annotated_image", True).value
        if len({image_topic, result_topic, annotation_topic}) != 3:
            raise ValueError("Pose topics must be distinct")

        from ultralytics import YOLO

        self.model = YOLO(str(model_path))
        if self.model.task != "pose":
            raise ValueError(f"Expected a pose model: {model_path}")

        self.bridge = CvBridge()
        self.latest_frame = None
        camera_qos = QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.result_publisher = self.create_publisher(String, result_topic, 10)
        self.annotated_publisher = (
            self.create_publisher(Image, annotation_topic, camera_qos) if annotate else None
        )
        self.create_subscription(Image, image_topic, self.receive_frame, camera_qos)
        self.create_timer(1 / rate, self.process_latest_frame)
        self.get_logger().info(f"Pose estimation ready on {image_topic} ({self.device})")

    def receive_frame(self, message):
        self.latest_frame = message

    def process_latest_frame(self):
        # With the single-threaded executor, DDS keeps at most one newer frame
        # queued while inference is running.
        message = self.latest_frame
        self.latest_frame = None
        if message is None:
            return

        try:
            image = self.bridge.imgmsg_to_cv2(message, desired_encoding="bgr8")
            result = self.model.predict(
                image,
                imgsz=self.image_size,
                conf=self.min_confidence,
                device=self.device,
                verbose=False,
                save=False,
            )[0]
            payload = {
                "frame_id": message.header.frame_id,
                "stamp": {
                    "sec": message.header.stamp.sec,
                    "nanosec": message.header.stamp.nanosec,
                },
                "width": message.width,
                "height": message.height,
                "coordinate_space": "input_image",
                "poses": poses_from_result(result),
            }
            self.result_publisher.publish(String(data=json.dumps(payload, allow_nan=False)))
            if self.annotated_publisher is not None:
                annotated = self.bridge.cv2_to_imgmsg(result.plot(), encoding="bgr8")
                annotated.header = message.header
                self.annotated_publisher.publish(annotated)
        except Exception as error:
            self.get_logger().error(f"Pose frame failed: {error}", throttle_duration_sec=5.0)


def poses_from_result(result):
    if result.boxes is None or len(result.boxes) == 0:
        return []

    coordinates = result.boxes.xyxy.tolist()
    confidence = result.boxes.conf.tolist()
    keypoints = result.keypoints
    if keypoints is None:
        raise ValueError("Pose result contains boxes without keypoints")

    scores = keypoints.conf
    poses = []
    for index, (box, score, points) in enumerate(
        zip(coordinates, confidence, keypoints.xy.tolist(), strict=True)
    ):
        point_scores = scores[index].tolist() if scores is not None else [None] * len(points)
        poses.append({
            "bbox_xyxy": box,
            "confidence": score,
            "keypoints": [
                {"x": x, "y": y, "confidence": point_score}
                for (x, y), point_score in zip(points, point_scores, strict=True)
            ],
        })
    return poses


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = PoseEstimationNode()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
