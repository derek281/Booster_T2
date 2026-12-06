"""Reusable local YOLO object detection engine."""

import math
import time
from pathlib import Path

import cv2
import numpy as np
import torch

from ultralytics import YOLO


class YOLOEngine:

    def __init__(
        self,
        model_path=None,
        device="cuda:0",
        image_size=640,
        min_confidence=0.25,
        iou_threshold=0.45,
        max_detections=100,
        half_precision=False,
    ):

        if model_path is None:
            model_path = (
                Path.home()
                / "booster_t2_sim"
                / "02_offline/models/yolo/yolo11n.pt"
            )

        self.model_path = Path(
            model_path
        ).expanduser().resolve()

        if not self.model_path.is_file():
            raise FileNotFoundError(self.model_path)

        if self.model_path.stat().st_size == 0:
            raise ValueError("Empty model file")

        self.device = str(device)

        self.image_size = int(image_size)

        self.min_confidence = float(
            min_confidence
        )

        self.iou_threshold = float(
            iou_threshold
        )

        self.max_detections = int(
            max_detections
        )

        if self.image_size <= 0:
            raise ValueError("Invalid image size")

        if self.image_size % 32 != 0:
            raise ValueError(
                "Image size must be divisible by 32"
            )

        if not 0.0 <= self.min_confidence <= 1.0:
            raise ValueError(
                "Invalid confidence threshold"
            )

        if not 0.0 <= self.iou_threshold <= 1.0:
            raise ValueError(
                "Invalid IoU threshold"
            )

        if self.max_detections <= 0:
            raise ValueError(
                "Invalid maximum detections"
            )

        if self.device not in ("cpu", "cuda:0"):
            raise ValueError(
                "Supported devices: cpu, cuda:0"
            )

        self.use_cuda = (
            self.device == "cuda:0"
        )

        self.half_precision = (
            bool(half_precision)
            and self.use_cuda
        )

        if self.use_cuda:

            if not torch.cuda.is_available():
                raise RuntimeError(
                    "CUDA requested but unavailable"
                )

            torch.cuda.init()

        start = time.perf_counter()

        self.model = YOLO(
            str(self.model_path),
            task="detect",
        )

        if self.model.task != "detect":
            raise ValueError(
                "Expected object detection model"
            )

        self.class_names = dict(
            self.model.names
        )

        self.initialization_time = (
            time.perf_counter() - start
        )

    def detect(self, image):

        if not isinstance(image, np.ndarray):
            raise TypeError(
                "Expected NumPy image"
            )

        if image.size == 0:
            raise ValueError("Empty image")

        if (
            image.ndim != 3
            or image.shape[2] != 3
            or image.dtype != np.uint8
        ):
            raise ValueError(
                "Expected uint8 BGR image"
            )

        height, width = image.shape[:2]

        if self.use_cuda:
            torch.cuda.synchronize(0)

        start = time.perf_counter()

        results = self.model.predict(
            source=image,
            imgsz=self.image_size,
            conf=self.min_confidence,
            iou=self.iou_threshold,
            max_det=self.max_detections,
            device=self.device,
            half=self.half_precision,
            verbose=False,
            save=False,
        )

        if self.use_cuda:
            torch.cuda.synchronize(0)

        elapsed = time.perf_counter() - start

        if len(results) != 1:
            raise RuntimeError(
                "Expected exactly one result"
            )

        raw_result = results[0]

        detections = []

        if raw_result.boxes is not None:

            boxes = (
                raw_result.boxes.xyxy
                .detach().cpu().numpy()
            )

            scores = (
                raw_result.boxes.conf
                .detach().cpu().numpy()
            )

            classes = (
                raw_result.boxes.cls
                .detach().cpu().numpy()
            )

            if not (
                len(boxes)
                == len(scores)
                == len(classes)
            ):
                raise RuntimeError(
                    "Inconsistent detection arrays"
                )

            for box, score, class_id in zip(
                boxes,
                scores,
                classes,
            ):

                confidence = float(score)

                class_id = int(class_id)

                if not math.isfinite(confidence):
                    raise ValueError(
                        "Invalid confidence"
                    )

                if not 0.0 <= confidence <= 1.0:
                    raise ValueError(
                        "Confidence outside valid range"
                    )

                if confidence < self.min_confidence:
                    continue

                if class_id not in self.class_names:
                    raise ValueError(
                        "Unknown class ID"
                    )

                if not np.isfinite(box).all():
                    raise ValueError(
                        "Invalid bounding box"
                    )

                x1, y1, x2, y2 = (
                    float(value)
                    for value in box
                )

                x1 = max(0.0, min(x1, width))
                x2 = max(0.0, min(x2, width))

                y1 = max(0.0, min(y1, height))
                y2 = max(0.0, min(y2, height))

                if x2 <= x1 or y2 <= y1:
                    continue

                detections.append({
                    "class_id": class_id,
                    "class_name": self.class_names[
                        class_id
                    ],
                    "confidence": confidence,
                    "bbox_xyxy": [
                        x1, y1, x2, y2
                    ],
                })

        parameter = next(
            self.model.model.parameters()
        )

        actual_device = str(
            parameter.device
        )

        expected_dtype = (
            torch.float16
            if self.half_precision
            else torch.float32
        )

        if parameter.dtype != expected_dtype:

            raise RuntimeError(
                f"Unexpected model precision: "
                f"{parameter.dtype}"
            )

        actual_precision = (
            "fp16"
            if parameter.dtype == torch.float16
            else "fp32"
        )

        expected_device = (
            "cuda" if self.use_cuda else "cpu"
        )

        if parameter.device.type != expected_device:
            raise RuntimeError(
                f"Unexpected model device: "
                f"{actual_device}"
            )

        result = {
            "model": self.model_path.name,
            "device": actual_device,
            "precision": actual_precision,
            "width": width,
            "height": height,
            "inference_size": self.image_size,
            "confidence_threshold": (
                self.min_confidence
            ),
            "iou_threshold": self.iou_threshold,
            "bbox_format": "xyxy",
            "bbox_coordinate_space": "input_image",
            "inference_seconds": elapsed,
            "detection_count": len(detections),
            "detections": detections,
        }

        return result, raw_result

    def detect_file(self, image_path):

        image_path = Path(image_path)

        if not image_path.is_file():
            raise FileNotFoundError(image_path)

        image = cv2.imread(str(image_path))

        if image is None:
            raise ValueError(
                f"Cannot decode: {image_path}"
            )

        return self.detect(image)

    @staticmethod
    def annotate(raw_result):

        return raw_result.plot()
