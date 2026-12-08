"""Publish gesture events from pose-estimation results."""

import json

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String

from .gesture_recognition import GestureRecognizer


class GestureRecognitionNode(Node):
    def __init__(self):
        super().__init__("gesture_recognition_node")
        input_topic = self.declare_parameter("pose_topic", "/pose/results").value
        output_topic = self.declare_parameter("gesture_topic", "/perception/gestures").value
        confidence = self.declare_parameter("min_keypoint_confidence", 0.5).value
        if self.resolve_topic_name(input_topic) == self.resolve_topic_name(output_topic):
            raise ValueError("Pose and gesture topics must be distinct")
        self.recognizer = GestureRecognizer(confidence)
        self.publisher = self.create_publisher(String, output_topic, 10)
        self.create_subscription(String, input_topic, self.receive_pose, 10)
        self.get_logger().info(f"Gesture recognition listening on {input_topic}")

    def receive_pose(self, message):
        try:
            payload = json.loads(message.data)
            if payload["coordinate_space"] != "input_image":
                raise ValueError("Expected pose coordinates in input-image pixels")
            for event in self.recognizer.observe(payload):
                event["stamp"] = payload["stamp"]
                event["frame_id"] = payload["frame_id"]
                self.publisher.publish(String(data=json.dumps(event)))
        except (KeyError, TypeError, ValueError, OverflowError) as error:
            self.get_logger().warning(f"Invalid pose result: {error}", throttle_duration_sec=5.0)


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = GestureRecognitionNode()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        rclpy.try_shutdown()
