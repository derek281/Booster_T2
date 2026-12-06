"""Regression tests for OCR image visualization."""

import copy

import cv2
import numpy as np
import pytest

from booster_t2_perception.ocr_visualizer import OCRVisualizer


pytestmark = pytest.mark.unit


@pytest.fixture
def visualizer():
    instance = OCRVisualizer()

    # Force a deterministic ASCII rendering path.
    instance.font = None

    return instance


@pytest.fixture
def image():
    return np.zeros(
        (480, 640, 3),
        dtype=np.uint8,
    )


@pytest.fixture
def result():
    return {
        "width": 480,
        "height": 360,
        "inference_seconds": 0.75,
        "text_count": 1,
        "detections": [
            {
                "text": "CAUTION",
                "confidence": 0.98,
                "polygon": [
                    [90, 90],
                    [240, 90],
                    [240, 150],
                    [90, 150],
                ],
            }
        ],
    }


def test_visualizer_initialization():
    instance = OCRVisualizer(font_size=18)
    assert instance.font_size == 18


def test_output_shape(visualizer, image, result):
    annotated = visualizer.annotate(image, result)
    assert annotated.shape == (480, 640, 3)


def test_output_dtype(visualizer, image, result):
    annotated = visualizer.annotate(image, result)
    assert annotated.dtype == np.uint8


def test_original_image_preserved(
    visualizer, image, result
):
    original = image.copy()

    annotated = visualizer.annotate(image, result)

    assert np.array_equal(image, original)
    assert not np.shares_memory(image, annotated)


def test_recognition_result_preserved(
    visualizer, image, result
):
    original = copy.deepcopy(result)

    visualizer.annotate(image, result)

    assert result == original


def test_annotation_changes_image(
    visualizer, image, result
):
    annotated = visualizer.annotate(image, result)

    assert not np.array_equal(image, annotated)


def test_polygon_coordinate_scaling(
    visualizer, image, result
):
    annotated = visualizer.annotate(image, result)

    # OCR polygon: x=90..240, y=90..150
    # Camera polygon: x=120..320, y=120..200

    expected_points = [
        (120, 220),
        (160, 120),
        (160, 320),
        (200, 220),
    ]

    for y, x in expected_points:
        blue, green, red = annotated[y, x]

        assert green >= 180
        assert blue <= 80
        assert red <= 80


def test_polygon_coordinate_clipping(
    visualizer, image, result
):
    result["detections"][0]["polygon"] = [
        [-30, 90],
        [510, 90],
        [510, 150],
        [-30, 150],
    ]

    annotated = visualizer.annotate(image, result)

    assert annotated.shape == image.shape

    # Polygon edges must be clipped to image bounds.
    assert annotated[160, 0, 1] >= 180
    assert annotated[160, 639, 1] >= 180


def test_empty_detections(
    visualizer, image, result
):
    result["detections"] = []
    result["text_count"] = 0

    annotated = visualizer.annotate(image, result)

    # The summary bar remains visible.
    assert not np.array_equal(
        annotated[:29],
        image[:29],
    )

    # No detections below the summary bar.
    assert np.array_equal(
        annotated[29:],
        image[29:],
    )


@pytest.mark.parametrize(
    "polygon",
    [
        [[10, 10], [20, 20]],
        [[10, 10], [20, 20], [float("nan"), 30]],
    ],
)
def test_invalid_polygon_ignored(
    visualizer, image, result, polygon
):
    result["detections"][0]["polygon"] = polygon

    annotated = visualizer.annotate(image, result)

    assert np.array_equal(
        annotated[29:],
        image[29:],
    )


def test_invalid_ocr_dimensions(
    visualizer, image, result
):
    result["width"] = 0

    with pytest.raises(
        ValueError,
        match="Invalid OCR dimensions",
    ):
        visualizer.annotate(image, result)
