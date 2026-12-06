"""Real OCR regression using local models."""

import json
import math
from pathlib import Path

import cv2
import numpy as np
import pytest

from booster_t2_perception.ocr_engine import OCREngine
from booster_t2_perception.ocr_visualizer import OCRVisualizer


pytestmark = pytest.mark.inference


EXPECTED_TEXTS = {
    "小心地滑",
    "CAUTION",
    "WET FLOOR",
}


@pytest.fixture(scope="module")
def real_engine():
    model_root = (
        Path.home()
        / ".paddlex"
        / "official_models"
    )

    return OCREngine(
        model_root=model_root,
        min_confidence=0.70,
    )


@pytest.fixture(scope="module")
def bilingual_image(project_root):
    path = (
        project_root
        / "perception_ws"
        / "fixtures"
        / "images"
        / "ocr"
        / "ocr_02_bilingual.jpg"
    )

    assert path.is_file(), f"Missing image: {path}"

    image = cv2.imread(str(path))

    assert image is not None

    return cv2.resize(
        image,
        (480, 360),
        interpolation=cv2.INTER_AREA,
    )


@pytest.fixture(scope="module")
def recognition(real_engine, bilingual_image):
    result, raw_results = real_engine.recognize(
        bilingual_image
    )

    return result, raw_results


def test_local_model_files(real_engine):
    for directory in (
        real_engine.det_model,
        real_engine.rec_model,
    ):
        for filename in (
            "inference.json",
            "inference.pdiparams",
            "inference.yml",
        ):
            path = directory / filename

            assert path.is_file()
            assert path.stat().st_size > 0


def test_real_engine_initialization(real_engine):
    elapsed = real_engine.initialization_time

    assert math.isfinite(elapsed)
    assert elapsed >= 0


def test_recognition_dimensions(recognition):
    result, _ = recognition

    assert result["width"] == 480
    assert result["height"] == 360


def test_bilingual_recognition(recognition):
    result, _ = recognition

    recognized = {
        " ".join(item["text"].split())
        for item in result["detections"]
    }

    missing = EXPECTED_TEXTS - recognized

    assert not missing, f"Missing text: {missing}"


def test_recognition_confidence(recognition):
    result, _ = recognition

    assert result["text_count"] >= 3

    for detection in result["detections"]:
        confidence = detection["confidence"]

        assert math.isfinite(confidence)
        assert 0.70 <= confidence <= 1.0


def test_recognition_polygons(recognition):
    result, _ = recognition

    for detection in result["detections"]:
        polygon = np.asarray(
            detection["polygon"]
        )

        assert polygon.ndim == 2
        assert polygon.shape[1] == 2
        assert len(polygon) >= 3
        assert np.isfinite(polygon).all()

        assert (polygon[:, 0] >= 0).all()
        assert (polygon[:, 1] >= 0).all()

        assert (
            polygon[:, 0] <= result["width"]
        ).all()

        assert (
            polygon[:, 1] <= result["height"]
        ).all()


def test_recognition_json_serialization(recognition):
    result, raw_results = recognition

    assert raw_results

    assert result["text_count"] == len(
        result["detections"]
    )

    assert math.isfinite(
        result["inference_seconds"]
    )

    assert result["inference_seconds"] >= 0

    encoded = json.dumps(
        result,
        ensure_ascii=False,
        allow_nan=False,
    )

    assert json.loads(encoded) == result


def test_real_recognition_annotation(
    bilingual_image, recognition, tmp_path
):
    result, _ = recognition

    visualizer = OCRVisualizer()

    original = bilingual_image.copy()

    annotated = visualizer.annotate(
        bilingual_image,
        result,
    )

    assert annotated.shape == original.shape
    assert annotated.dtype == np.uint8

    assert np.array_equal(
        original,
        bilingual_image,
    )

    assert not np.array_equal(
        original,
        annotated,
    )

    output = tmp_path / "ocr_annotated.png"

    assert cv2.imwrite(str(output), annotated)
    assert output.stat().st_size > 0
