"""Recognize enrolled faces in a ROS camera stream using OpenCV."""

import json
from pathlib import Path

import cv2
from cv_bridge import CvBridge, CvBridgeError
import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import HistoryPolicy, QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import Image
from std_msgs.msg import String


IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png'}
DETECTION_MODEL = 'face_detection_yunet_2023mar.onnx'
RECOGNITION_MODEL = 'face_recognition_sface_2021dec.onnx'
EXPRESSION_LABELS = ('angry', 'disgust', 'fearful', 'happy', 'neutral', 'sad', 'surprised')


def expression_result(logits):
    """Convert MobileFaceNet logits to a sadness-to-happiness score."""
    logits = np.asarray(logits, dtype=np.float64).reshape(-1)
    if logits.size != len(EXPRESSION_LABELS) or not np.all(np.isfinite(logits)):
        raise ValueError('Expected seven finite MobileFaceNet expression logits.')
    weights = np.exp(logits - np.max(logits))
    probabilities = weights / weights.sum()
    happy = float(probabilities[3])
    sad = float(probabilities[5])
    return {
        'label': EXPRESSION_LABELS[int(np.argmax(probabilities))],
        'score': round(50.0 + 50.0 * (happy - sad), 1),
        'happy_probability': round(happy, 4),
        'sad_probability': round(sad, 4),
    }


class FaceRecognitionNode(Node):
    """Publish identities, similarity scores, and bounds for detected faces."""

    def configure(self):
        """Load local models and reference photos before subscribing."""
        camera = self.declare_parameter('camera_topic', '/camera/color/image_raw').value
        output = self.declare_parameter(
            'results_topic', '/humanoid/perception/face_recognition',
        ).value
        models_dir = self.declare_parameter('models_dir', '').value
        gallery_dir = self.declare_parameter('gallery_dir', '').value
        expression_model = self.declare_parameter('expression_model', '').value
        detection_threshold = self.declare_parameter('detection_threshold', 0.70).value
        self.match_threshold = self.declare_parameter('match_threshold', 0.55).value
        if not 0.0 < detection_threshold <= 1.0 or not 0.0 < self.match_threshold <= 1.0:
            raise ValueError('Detection and match thresholds must be in (0, 1].')
        if not models_dir or not gallery_dir:
            raise ValueError('Set models_dir and gallery_dir to local directories.')

        models = Path(models_dir).expanduser()
        for model in (DETECTION_MODEL, RECOGNITION_MODEL):
            if not (models / model).is_file():
                raise ValueError(f'Missing face model: {models / model}')
        self.detector = cv2.FaceDetectorYN.create(
            str(models / DETECTION_MODEL), '', (320, 320), detection_threshold,
        )
        self.recognizer = cv2.FaceRecognizerSF.create(str(models / RECOGNITION_MODEL), '')
        self.expression = None
        if expression_model:
            model_path = Path(expression_model).expanduser()
            if not model_path.is_file():
                raise ValueError(f'Missing expression model: {model_path}')
            self.expression = cv2.dnn.readNetFromONNX(str(model_path))
        self.names, self.embeddings = self.load_gallery(Path(gallery_dir).expanduser())
        self.bridge = CvBridge()
        self.publisher = self.create_publisher(String, output, 10)
        self.create_subscription(
            Image, camera, self.on_image,
            QoSProfile(
                history=HistoryPolicy.KEEP_LAST, depth=1,
                reliability=ReliabilityPolicy.BEST_EFFORT,
            ),
        )
        self.get_logger().info(
            f'Recognizing {len(set(self.names))} enrolled identities on {camera} '
            f'with {len(self.names)} reference photos. Results: {output}.',
        )

    def detect(self, image):
        """Return YuNet face rows for an image."""
        height, width = image.shape[:2]
        self.detector.setInputSize((width, height))
        _, faces = self.detector.detect(image)
        return faces if faces is not None else ()

    def embed(self, aligned):
        """Return a unit-length SFace embedding from an aligned face."""
        embedding = self.recognizer.feature(aligned).reshape(-1)
        length = np.linalg.norm(embedding)
        return embedding / length if np.isfinite(length) and length > 0 else None

    def estimate_expression(self, aligned):
        """Score one aligned crop with OpenCV Zoo's MobileFaceNet model."""
        blob = cv2.dnn.blobFromImage(
            aligned, 1.0 / 127.5, (112, 112), (127.5, 127.5, 127.5), swapRB=True,
        )
        self.expression.setInput(blob, 'data')
        return expression_result(self.expression.forward('label'))

    def load_gallery(self, gallery):
        """Read gallery/<identity> photos with exactly one detectable face."""
        if not gallery.is_dir():
            raise ValueError(f'Gallery directory does not exist: {gallery}')
        names, embeddings = [], []
        for person in sorted(gallery.iterdir()):
            if person.name.startswith('.') or not person.is_dir():
                continue
            for photo in sorted(person.iterdir()):
                if not photo.is_file() or photo.suffix.lower() not in IMAGE_EXTENSIONS:
                    continue
                image = cv2.imread(str(photo))
                faces = self.detect(image) if image is not None else ()
                embedding = None
                if len(faces) == 1 and np.all(np.isfinite(faces[0])):
                    embedding = self.embed(self.recognizer.alignCrop(image, faces[0]))
                if embedding is None:
                    self.get_logger().warning(
                        f'Skipping reference without one usable face: {photo}',
                    )
                    continue
                names.append(person.name)
                embeddings.append(embedding)
        if not embeddings:
            raise ValueError(f'No usable gallery photos found in {gallery}')
        return names, np.stack(embeddings)

    def on_image(self, message):
        """Recognize faces in a frame and publish them with its source header."""
        try:
            image = self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8')
            height, width = image.shape[:2]
            faces = []
            for face in self.detect(image):
                if not np.all(np.isfinite(face)):
                    continue
                x, y, box_width, box_height = map(float, face[:4])
                x1, x2 = np.clip([x, x + box_width], 0, width).tolist()
                y1, y2 = np.clip([y, y + box_height], 0, height).tolist()
                if x2 <= x1 or y2 <= y1:
                    continue
                aligned = self.recognizer.alignCrop(image, face)
                embedding = self.embed(aligned)
                similarity, name = None, None
                if embedding is not None:
                    scores = self.embeddings @ embedding
                    best = int(np.argmax(scores))
                    similarity = float(np.clip(scores[best], -1.0, 1.0))
                    if similarity >= self.match_threshold:
                        name = self.names[best]
                detection = {
                    'name': name,
                    'similarity': similarity,
                    'score': float(face[14]),
                    'bbox': {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2},
                }
                if self.expression is not None:
                    try:
                        detection['expression'] = self.estimate_expression(aligned)
                    except (cv2.error, ValueError) as error:
                        detection['expression'] = None
                        self.get_logger().error(
                            f'Expression estimation failed: {error}', throttle_duration_sec=5.0,
                        )
                faces.append(detection)
        except (CvBridgeError, cv2.error) as error:
            self.get_logger().error(f'Face recognition failed: {error}', throttle_duration_sec=5.0)
            return

        stamp = message.header.stamp
        payload = {
            'schema': 1,
            'header': {
                'frame_id': message.header.frame_id,
                'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec},
            },
            'image': {'width': width, 'height': height},
            'face_count': len(faces),
            'faces': faces,
        }
        self.publisher.publish(String(data=json.dumps(payload, separators=(',', ':'))))


def main(args=None):
    """Run the face recognition node."""
    with rclpy.init(args=args):
        node = FaceRecognitionNode('face_recognition_node')
        try:
            try:
                node.configure()
            except (ValueError, OSError, cv2.error) as error:
                node.get_logger().error(f'Could not start face recognition: {error}')
                return 1
            rclpy.spin(node)
        except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
