"""Recognize and measure bolt, nut, and washer instances from RGB-D images."""

import json
import math
from pathlib import Path

import cv2
from cv_bridge import CvBridge, CvBridgeError
from message_filters import ApproximateTimeSynchronizer, Subscriber
import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import CameraInfo, Image
from std_msgs.msg import String

from .fastener_geometry import separate


PROMPTS = ('bolt', 'hex nut', 'flat washer')
KINDS = ('bolt', 'nut', 'washer')
LABELS = dict(zip(PROMPTS, KINDS)) | {kind: kind for kind in KINDS}


class FastenerPerceptionNode(Node):
    """Publish an instance image and metric measurements for a fastener pile."""

    def configure(self):
        """Load a local segmentation model and connect the ROS topics."""
        color = self.declare_parameter('image_topic', '/boostercamera/head/rgb').value
        depth = self.declare_parameter('depth_topic', '/boostercamera/head/depth').value
        info = self.declare_parameter(
            'camera_info_topic', '/boostercamera/head/rgb/camera_info',
        ).value
        weights = self.declare_parameter('model_path', '').value
        embeddings = self.declare_parameter('prompt_embeddings', '').value
        self.device = self.declare_parameter('device', 'cpu').value
        self.image_size = self.declare_parameter('image_size', 768).value
        self.confidence = self.declare_parameter('confidence', 0.20).value
        self.margin = self.declare_parameter('clearance_px', 4).value
        self.depth_tolerance = self.declare_parameter('depth_tolerance_m', 0.010).value
        if (
            not 0.0 < self.confidence <= 1.0 or self.image_size < 32
            or self.margin < 0 or not math.isfinite(self.depth_tolerance)
            or self.depth_tolerance <= 0.0
        ):
            raise ValueError('Invalid confidence, image size, clearance, or depth tolerance.')
        self.model = self.load_model(weights, embeddings)
        self.bridge = CvBridge()
        self.calibration = None
        self.results = self.create_publisher(String, '/perception/fasteners/results', 10)
        self.labels = self.create_publisher(Image, '/perception/fasteners/instances', 10)
        qos = QoSProfile(depth=5, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.create_subscription(CameraInfo, info, self.on_camera_info, qos)
        self.color_sub = Subscriber(self, Image, color, qos_profile=qos)
        self.depth_sub = Subscriber(self, Image, depth, qos_profile=qos)
        self.sync = ApproximateTimeSynchronizer([self.color_sub, self.depth_sub], 5, 0.03)
        self.sync.registerCallback(self.on_images)
        self.get_logger().info(f'Fastener perception ready. Color: {color}. Depth: {depth}.')

    def load_model(self, weights, embeddings):
        """Load a trained segmenter or YOLOE with prepared fastener prompts."""
        from ultralytics import YOLO, YOLOE

        model_path = Path(weights).expanduser()
        if not model_path.is_file():
            raise ValueError(f'Set model_path to a local segmentation checkpoint: {model_path}')
        if embeddings:
            import torch

            model = YOLOE(str(model_path))
            prompts = np.load(Path(embeddings).expanduser(), allow_pickle=False)
            if (
                not isinstance(prompts, np.ndarray) or prompts.shape != (1, len(PROMPTS), 512)
                or prompts.dtype != np.float32 or not np.isfinite(prompts).all()
            ):
                raise ValueError('Prompt embeddings need a finite tensor for all three classes.')
            model.set_classes(list(PROMPTS), torch.from_numpy(prompts))
        else:
            model = YOLO(str(model_path))
        if model.task != 'segment':
            raise ValueError('The fastener model must produce instance masks.')
        classes = {LABELS.get(name.strip().lower()) for name in model.names.values()}
        if not set(KINDS) <= classes:
            raise ValueError('The model must recognize bolt, nut, and washer.')
        return model

    def on_camera_info(self, message):
        """Keep the active color camera calibration."""
        self.calibration = message

    def infer(self, image):
        """Return masks in color image coordinates."""
        result = self.model.predict(
            image, device=self.device, imgsz=self.image_size, conf=self.confidence,
            retina_masks=True, verbose=False,
        )[0]
        if result.masks is None or result.boxes is None:
            return []
        masks = result.masks.data.cpu().numpy()
        if masks.shape[1:] != image.shape[:2]:
            raise ValueError('Segmentation masks do not match the input image.')
        detections = []
        for class_id, confidence, mask in zip(
            result.boxes.cls.cpu().tolist(), result.boxes.conf.cpu().tolist(), masks,
        ):
            label = LABELS.get(result.names[int(class_id)].strip().lower())
            binary = mask > 0.5
            if label is not None and np.count_nonzero(binary) >= 12:
                detections.append((label, confidence, binary))
        return detections

    def on_images(self, color, depth):
        """Publish measurements and masks with the color optical frame header."""
        info = self.calibration
        dimensions = (color.width, color.height)
        frame = color.header.frame_id
        if (
            info is None or not frame or info.header.frame_id != frame
            or depth.header.frame_id != frame
            or (depth.width, depth.height) != dimensions
            or (info.width, info.height) != dimensions
        ):
            self.get_logger().warning(
                'Waiting for aligned RGB-D and matching color CameraInfo.',
                throttle_duration_sec=5.0,
            )
            return

        fx, fy, cx, cy = (info.p[index] for index in (0, 5, 2, 6))
        if not all(math.isfinite(x) for x in (fx, fy, cx, cy)) or min(fx, fy) <= 0:
            self.get_logger().warning(
                'CameraInfo needs a valid rectified projection matrix.',
                throttle_duration_sec=5.0,
            )
            return
        try:
            image = self.bridge.imgmsg_to_cv2(color, desired_encoding='bgr8')
            if depth.encoding not in ('16UC1', '32FC1'):
                raise ValueError('Depth encoding must be 16UC1 (mm) or 32FC1 (m).')
            meters = self.bridge.imgmsg_to_cv2(depth, desired_encoding='passthrough')
            if depth.encoding == '16UC1':
                meters = meters.astype(np.float32) * 0.001
            parts, labels, candidate = separate(
                self.infer(image), meters, (fx, fy, cx, cy), self.margin, self.depth_tolerance,
            )
            stamp = color.header.stamp
            payload = {
                'schema': 1,
                'header': {
                    'frame_id': frame, 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec},
                },
                'parts': parts,
                'candidate_id': candidate,
            }
            label_image = self.bridge.cv2_to_imgmsg(labels, encoding='16UC1')
            label_image.header = color.header
            self.results.publish(String(data=json.dumps(payload, allow_nan=False)))
            self.labels.publish(label_image)
        except (CvBridgeError, cv2.error, ValueError, RuntimeError) as error:
            self.get_logger().error(
                f'Fastener perception failed: {error}', throttle_duration_sec=5.0,
            )


def main(args=None):
    """Run fastener perception."""
    with rclpy.init(args=args):
        node = FastenerPerceptionNode('fastener_perception_node')
        try:
            try:
                node.configure()
            except (ImportError, OSError, ValueError, RuntimeError) as error:
                node.get_logger().error(f'Could not start fastener perception: {error}')
                return 1
            rclpy.spin(node)
        except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
