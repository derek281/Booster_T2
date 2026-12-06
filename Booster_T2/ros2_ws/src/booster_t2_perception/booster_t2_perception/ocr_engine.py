import os

os.environ.setdefault(
    "PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK",
    "True"
)

from pathlib import Path
import time

import cv2
import numpy as np

from paddleocr import PaddleOCR


class OCREngine:

    def __init__(self, model_root=None, min_confidence=0.70):

        self.min_confidence = float(min_confidence)

        if not 0.0 <= self.min_confidence <= 1.0:
            raise ValueError('Invalid confidence threshold')

        if model_root is None:
            source_models = Path(__file__).resolve().parents[1] / "offline_pkg/05_MODELS"
            if source_models.is_dir():
                model_root = source_models
            else:
                from .paths import package_share

                model_root = package_share() / "models"

        self.model_root = Path(model_root)

        self.det_model = (
            self.model_root
            / "PP-OCRv5_mobile_det"
        )

        self.rec_model = (
            self.model_root
            / "PP-OCRv5_mobile_rec"
        )

        for model in (
            self.det_model,
            self.rec_model
        ):

            for filename in (
                "inference.json",
                "inference.pdiparams",
                "inference.yml"
            ):

                path = model / filename

                if not path.is_file():
                    raise FileNotFoundError(path)

        start = time.perf_counter()

        self.ocr = PaddleOCR(
            text_detection_model_name="PP-OCRv5_mobile_det",
            text_detection_model_dir=str(self.det_model),
            text_recognition_model_name="PP-OCRv5_mobile_rec",
            text_recognition_model_dir=str(self.rec_model),
            use_doc_orientation_classify=False,
            use_doc_unwarping=False,
            use_textline_orientation=False,
            device="cpu",
            enable_mkldnn=False,
        )

        self.initialization_time = (
            time.perf_counter() - start
        )

    def recognize(self, image):

        if not isinstance(image, np.ndarray):
            raise TypeError("Expected NumPy image")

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

        start = time.perf_counter()

        raw_results = list(
            self.ocr.predict(image)
        )

        elapsed = time.perf_counter() - start

        detections = []

        for result in raw_results:

            texts = result["rec_texts"]
            scores = result["rec_scores"]
            polygons = result["rec_polys"]

            for text, score, polygon in zip(
                texts,
                scores,
                polygons
            ):

                if not text.strip():
                    continue

                if not float(score) >= self.min_confidence:
                    continue

                detections.append({
                    "text": text,
                    "confidence": float(score),
                    "polygon": np.asarray(
                        polygon
                    ).tolist(),
                })

        return {
            "width": image.shape[1],
            "height": image.shape[0],
            "inference_seconds": elapsed,
            "text_count": len(detections),
            "detections": detections,
        }, raw_results

    def recognize_file(self, image_path):

        image_path = Path(image_path)

        if not image_path.is_file():
            raise FileNotFoundError(image_path)

        image = cv2.imread(str(image_path))

        if image is None:
            raise ValueError(
                f"Cannot decode: {image_path}"
            )

        return self.recognize(image)

    @staticmethod
    def save_results(raw_results, output_dir):

        output_dir = Path(output_dir)

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        for result in raw_results:

            result.save_to_img(str(output_dir))

            result.save_to_json(str(output_dir))
