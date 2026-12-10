"""Run the MediaPipe 33-point Pose Landmarker on a ROS 2 color stream."""

import json
import math
from pathlib import Path
import time

import cv2
from cv_bridge import CvBridge, CvBridgeError
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import Image
from std_msgs.msg import String


LANDMARKS = (
    'nose', 'left_eye_inner', 'left_eye', 'left_eye_outer',
    'right_eye_inner', 'right_eye', 'right_eye_outer', 'left_ear', 'right_ear',
    'mouth_left', 'mouth_right', 'left_shoulder', 'right_shoulder', 'left_elbow',
    'right_elbow', 'left_wrist', 'right_wrist', 'left_pinky', 'right_pinky',
    'left_index', 'right_index', 'left_thumb', 'right_thumb', 'left_hip',
    'right_hip', 'left_knee', 'right_knee', 'left_ankle', 'right_ankle',
    'left_heel', 'right_heel', 'left_foot_index', 'right_foot_index',
)
RESULTS_TOPIC = '/humanoid/perception/human_pose'
OVERLAY_TOPIC = RESULTS_TOPIC + '/overlay'


def serialize_landmark(point):
    """Return strict JSON fields for one normalized or hip-relative landmark."""
    values = {key: getattr(point, key) for key in ('x', 'y', 'z', 'visibility', 'presence')}
    return {
        key: float(value) if value is not None and math.isfinite(value) else None
        for key, value in values.items()
    }


class HumanPoseNode(Node):
    """Publish 33 named camera and model-relative landmarks plus annotated images."""

    def configure(self):
        """Initialize MediaPipe before subscribing to camera frames."""
        import mediapipe as mp

        camera = self.declare_parameter('camera_topic', '/camera/color/image_raw').value
        model = self.declare_parameter('model_path', '').value
        results = self.declare_parameter('results_topic', RESULTS_TOPIC).value
        overlay = self.declare_parameter('overlay_topic', OVERLAY_TOPIC).value
        num_poses = self.declare_parameter('num_poses', 1).value
        self.visibility = self.declare_parameter('min_visible', 0.5).value
        if not model or not Path(model).expanduser().is_file():
            raise ValueError(f'Set model_path to a Pose Landmarker .task file. Got {model!r}.')
        if num_poses < 1 or not 0.0 <= self.visibility <= 1.0:
            raise ValueError('num_poses must be positive and min_visible must be in [0, 1].')
        self.mp = mp
        vision = mp.tasks.vision
        self.estimator = vision.PoseLandmarker.create_from_options(
            vision.PoseLandmarkerOptions(
                base_options=mp.tasks.BaseOptions(model_asset_path=str(Path(model).expanduser())),
                running_mode=vision.RunningMode.VIDEO,
                num_poses=num_poses,
            ),
        )
        self.connections = vision.PoseLandmarksConnections.POSE_LANDMARKS
        self.last_stamp_ms = -1
        self.bridge = CvBridge()
        self.results = self.create_publisher(String, results, 10)
        image_qos = QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.overlay = self.create_publisher(Image, overlay, image_qos)
        self.create_subscription(Image, camera, self.on_image, image_qos)
        self.get_logger().info(
            f'Pose Landmarker on {camera}. Results: {results}. View: {overlay}.',
        )

    def on_image(self, message):
        """Run MediaPipe and preserve the source image header in both outputs."""
        try:
            bgr = self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8')
            rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            image = self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=rgb)
            # The tracking API needs increasing timestamps, including after a simulator reset.
            stamp_ms = max(self.last_stamp_ms + 1, time.monotonic_ns() // 1_000_000)
            self.last_stamp_ms = stamp_ms
            result = self.estimator.detect_for_video(image, stamp_ms)
            poses = [
                {
                    'image_landmarks': [serialize_landmark(point) for point in image_points],
                    'world_landmarks': [serialize_landmark(point) for point in world_points],
                }
                for image_points, world_points in zip(
                    result.pose_landmarks, result.pose_world_landmarks, strict=True,
                )
                if len(image_points) == len(world_points) == len(LANDMARKS)
            ]
            output = self.bridge.cv2_to_imgmsg(self.draw(bgr, poses), encoding='bgr8')
        except (CvBridgeError, cv2.error, RuntimeError, ValueError) as error:
            self.get_logger().error(f'Pose inference failed: {error}', throttle_duration_sec=5.0)
            return

        height, width = bgr.shape[:2]
        header, stamp = message.header, message.header.stamp
        payload = {
            'schema': 1,
            'header': {
                'frame_id': header.frame_id,
                'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec},
            },
            'image': {'width': width, 'height': height},
            'landmark_names': LANDMARKS,
            'poses': poses,
        }
        output.header = header
        try:
            self.results.publish(String(data=json.dumps(payload, separators=(',', ':'))))
            self.overlay.publish(output)
        except RuntimeError:
            if self.context.ok():
                raise

    def draw(self, bgr, poses):
        """Draw visible landmarks, emphasizing heels and forefeet."""
        annotated = bgr.copy()
        height, width = annotated.shape[:2]
        for pose in poses:
            pixels = {}
            for index, point in enumerate(pose['image_landmarks']):
                x, y, visibility = point['x'], point['y'], point['visibility']
                if (
                    visibility is not None and visibility >= self.visibility
                    and x is not None and y is not None and 0 <= x < 1 and 0 <= y < 1
                ):
                    pixels[index] = (int(x * width), int(y * height))
            for edge in self.connections:
                if edge.start in pixels and edge.end in pixels:
                    cv2.line(
                        annotated, pixels[edge.start], pixels[edge.end], (90, 229, 129),
                        2, cv2.LINE_AA,
                    )
            for index, pixel in pixels.items():
                color = (40, 210, 255) if index in (29, 30, 31, 32) else (245, 245, 245)
                cv2.circle(annotated, pixel, 3, color, -1, cv2.LINE_AA)
        return annotated


def main(args=None):
    """Run the ROS node and release the MediaPipe estimator at shutdown."""
    with rclpy.init(args=args):
        node = HumanPoseNode('human_pose_node')
        node.estimator = None
        try:
            node.configure()
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        except (ImportError, OSError, RuntimeError, ValueError) as error:
            node.get_logger().error(f'Could not run 33-point pose estimation: {error}')
            return 1
        finally:
            if node.estimator is not None:
                node.estimator.close()
            node.destroy_node()
