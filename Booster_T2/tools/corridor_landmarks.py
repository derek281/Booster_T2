"""Store camera-detected corridor landmarks in RTAB-Map coordinates."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import time

import cv2
from cv_bridge import CvBridge
from message_filters import Subscriber, TimeSynchronizer
import numpy as np
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from scipy.spatial.transform import Rotation
from sensor_msgs.msg import CameraInfo, Image
from tf2_ros import Buffer, TransformException, TransformListener
from ultralytics import YOLO

from corridor_sports import find_balls
from run_t2_gazebo_preview import PROJECT, SLAM


class CorridorLandmarks:
    def __init__(self, stack, node, database, *, dashboard_output=None, portrait_assets=None):
        cv2.setNumThreads(1)
        self.output = database.with_suffix(".landmarks.json")
        self.dashboard_output = dashboard_output
        self.landmarks = []
        self.bridge = CvBridge()
        self.tf = Buffer(node=node)
        self.listener = TransformListener(self.tf, node)
        self.pool = stack.enter_context(ThreadPoolExecutor(max_workers=1))
        self.pending = None
        self.work = None
        self.last = -4
        self.last_frame_at = None
        self.active = True
        dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11)
        self.tags = cv2.aruco.ArucoDetector(dictionary)
        self.sift = cv2.SIFT_create(nfeatures=1100, contrastThreshold=0.015)
        self.contrast = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        self.matcher = cv2.BFMatcher()
        self.portraits = []
        demo = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets/corridor_demo_portraits"
        if portrait_assets is not None:
            demo = portrait_assets / "corridor_demo_portraits"
        for path in [*(SLAM / "models/corridor_textures").glob("portrait-*.png"), *demo.glob("person-*.png")]:
            image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
            if image is None:
                continue
            scale = min(1.0, 480 / max(image.shape))
            if scale < 1:
                image = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
            keypoints, features = self.sift.detectAndCompute(self.contrast.apply(image), None)
            if features is not None:
                self.portraits.append((path.stem, image.shape, keypoints, features))
        weights = PROJECT / "ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt"
        self.objects = YOLO(str(weights))
        subscribers = [
            Subscriber(node, kind, f"/boostercamera/head/{topic}", qos_profile=qos_profile_sensor_data)
            for kind, topic in ((Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info"))
        ]
        self.sync = TimeSynchronizer(subscribers, 6)
        self.sync.registerCallback(self.receive)
        node.create_timer(0.2, self.update)
        self.save()
        if self.dashboard_output is not None:
            node.create_timer(1.0, self.write_dashboard)

    def receive(self, rgb, depth, info):
        if self.active:
            self.pending = rgb, depth, info

    def update(self):
        if self.work is not None:
            if not self.work.done():
                return
            for item in self.work.result():
                self.remember(item)
            self.work = None
        if not self.active or self.pending is None:
            return
        rgb, depth, info = self.pending
        stamp = Time.from_msg(rgb.header.stamp)
        seconds = stamp.nanoseconds / 1e9
        if 0 <= seconds - self.last < 1.2:
            return
        try:
            pose = self.tf.lookup_transform("map", rgb.header.frame_id, stamp).transform
        except TransformException:
            return
        self.last = seconds
        self.last_frame_at = time.monotonic()
        self.work = self.pool.submit(self.detect, rgb, depth, info, pose, seconds)

    def finish(self):
        self.active = False
        self.pending = None
        if self.work is not None:
            for item in self.work.result():
                self.remember(item)
            self.work = None
        self.save()
        print(f"Survey recognition complete. Saved {len(self.landmarks)} landmarks.", flush=True)

    def detect(self, rgb, depth, info, pose, seconds):
        image = self.bridge.imgmsg_to_cv2(rgb, "bgr8")
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        corners, ids, _ = self.tags.detectMarkers(gray)
        detections = [] if ids is None else [
            (f"AprilTag {int(tag)}", quad.reshape(4, 2).mean(axis=0))
            for tag, quad in zip(ids.ravel(), corners)
        ]
        portrait_regions = []
        keys, descriptors = self.sift.detectAndCompute(self.contrast.apply(gray), None)
        if descriptors is not None:
            for name, (h, w), known, template in self.portraits:
                matches = [pair[0] for pair in self.matcher.knnMatch(template, descriptors, k=2)
                           if len(pair) == 2 and pair[0].distance < 0.72 * pair[1].distance]
                if len(matches) < 10:
                    continue
                src = np.float32([known[m.queryIdx].pt for m in matches])
                dst = np.float32([keys[m.trainIdx].pt for m in matches])
                matrix, inliers = cv2.findHomography(src, dst, cv2.RANSAC, 3)
                if matrix is None or inliers is None or inliers.sum() < max(12, 0.60 * len(matches)):
                    continue
                support = np.ptp(src[inliers.ravel().astype(bool)], axis=0)
                if support[0] < 0.35 * w or support[1] < 0.35 * h:
                    continue
                outline = np.float32([[[0, 0], [w, 0], [w, h], [0, h]]])
                quad = cv2.perspectiveTransform(outline, matrix)[0]
                if (not np.isfinite(quad).all() or not cv2.isContourConvex(quad)
                        or cv2.contourArea(quad) < 1000):
                    continue
                edges = np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=1)
                if edges.min() < 15 or edges.max() > 5 * edges.min():
                    continue
                center = cv2.perspectiveTransform(np.float32([[[w / 2, h / 2]]]), matrix)[0, 0]
                detections.append((name, center))
                portrait_regions.append(quad)
        metric = self.bridge.imgmsg_to_cv2(depth).astype(np.float32)
        if depth.encoding == "16UC1":
            metric *= 0.001
        q, t = pose.rotation, pose.translation
        rotation = Rotation.from_quat([q.x, q.y, q.z, q.w])
        fx, fy, cx, cy = info.k[0], info.k[4], info.k[2], info.k[5]
        if fx <= 0 or fy <= 0:
            return []
        balls = find_balls(gray, image, metric, (fx, fy, cx, cy))
        results = [
            self.entry(label, center, rotation, t, seconds) for label, _, center in balls
        ]
        prediction = self.objects.predict(image, imgsz=480, conf=0.35, verbose=False)[0]
        for box, category in zip(prediction.boxes.xywh.cpu().numpy(),
                                 prediction.boxes.cls.cpu().numpy(), strict=True):
            u, v = box[:2]
            label = prediction.names[int(category)]
            if label == "person" and any(cv2.pointPolygonTest(region, (float(u), float(v)), False) >= 0
                                         for region in portrait_regions):
                continue
            if label == "sports ball" and any((u-x)**2 + (v-y)**2 < r*r for _, (x, y, r), _ in balls):
                continue
            detections.append((label, (u, v)))
        for label, (u, v) in detections:
            if not (3 <= u < metric.shape[1] - 3 and 3 <= v < metric.shape[0] - 3):
                continue
            x, y = round(float(u)), round(float(v))
            area = metric[y - 2:y + 3, x - 2:x + 3]
            valid = area[np.isfinite(area) & (area > 0)]
            if not valid.size:
                continue
            z = float(np.median(valid))
            results.append(self.entry(label, [(u-cx)*z/fx, (v-cy)*z/fy, z], rotation, t, seconds))
        return results

    @staticmethod
    def entry(label, point, rotation, translation, seconds):
        xyz = rotation.apply(point) + [translation.x, translation.y, translation.z]
        return {"label": label, "xyz_m": xyz.round(3).tolist(), "sim_seconds": seconds}

    def remember(self, item):
        ball_labels = {"sports ball", "football", "volleyball", "basketball"}
        for index, other in enumerate(self.landmarks):
            if np.linalg.norm(np.subtract(other["xyz_m"], item["xyz_m"])) >= 0.45:
                continue
            if other["label"] == item["label"]:
                return
            if {other["label"], item["label"]} <= ball_labels:
                if other["label"] == "sports ball":
                    self.landmarks[index] = item
                    break
                if item["label"] == "sports ball":
                    return
        else:
            self.landmarks.append(item)
        self.save()
        print(f"Mapped {item['label']} at {item['xyz_m']}", flush=True)

    def write_dashboard(self):
        if (self.dashboard_output is not None and self.last_frame_at is not None
                and time.monotonic() - self.last_frame_at <= 3.0):
            self.write(self.dashboard_output)

    def write(self, output):
        temporary = output.with_suffix(".tmp")
        temporary.write_text(json.dumps({"frame": "map", "landmarks": self.landmarks}, indent=2) + "\n")
        temporary.replace(output)

    def save(self):
        self.write(self.output)
        self.write_dashboard()
