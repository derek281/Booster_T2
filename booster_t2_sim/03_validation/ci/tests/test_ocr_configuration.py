"""Regression tests for production OCR configuration."""

import math

import pytest
import yaml


pytestmark = pytest.mark.unit


CAMERA_REQUIRED = {
    "mode",
    "source",
    "width",
    "height",
    "fps",
    "sequence_interval",
}


OCR_REQUIRED = {
    "image_topic",
    "result_topic",
    "annotated_image_topic",
    "ocr_width",
    "ocr_height",
    "min_confidence",
    "max_processing_hz",
    "skip_duplicates",
    "publish_annotated_image",
    "font_path",
    "font_size",
}


def load_yaml(path):
    """Load a YAML configuration file."""

    with path.open(encoding="utf-8") as stream:
        return yaml.safe_load(stream)


@pytest.fixture(scope="module")
def camera_config(package_root):
    """Load camera configuration."""

    return load_yaml(
        package_root / "config" / "camera.yaml"
    )


@pytest.fixture(scope="module")
def ocr_config(package_root):
    """Load OCR configuration."""

    return load_yaml(
        package_root / "config" / "ocr.yaml"
    )


@pytest.fixture(scope="module")
def camera_params(camera_config):
    """Return camera ROS parameters."""

    return camera_config[
        "fake_camera_node"
    ]["ros__parameters"]


@pytest.fixture(scope="module")
def ocr_params(ocr_config):
    """Return OCR ROS parameters."""

    return ocr_config[
        "ocr_node"
    ]["ros__parameters"]


def test_camera_yaml_structure(camera_config):
    """Verify camera YAML structure."""

    assert isinstance(camera_config, dict)

    assert "fake_camera_node" in camera_config

    assert isinstance(
        camera_config["fake_camera_node"],
        dict,
    )

    assert isinstance(
        camera_config["fake_camera_node"][
            "ros__parameters"
        ],
        dict,
    )


def test_ocr_yaml_structure(ocr_config):
    """Verify OCR YAML structure."""

    assert isinstance(ocr_config, dict)

    assert "ocr_node" in ocr_config

    assert isinstance(
        ocr_config["ocr_node"],
        dict,
    )

    assert isinstance(
        ocr_config["ocr_node"][
            "ros__parameters"
        ],
        dict,
    )


def test_camera_required_parameters(camera_params):
    """Verify required camera parameters."""

    assert CAMERA_REQUIRED.issubset(camera_params)


def test_ocr_required_parameters(ocr_params):
    """Verify required OCR parameters."""

    assert OCR_REQUIRED.issubset(ocr_params)


@pytest.mark.parametrize(
    "parameter, expected",
    [
        ("mode", "image"),
        ("source", ""),
        ("width", 640),
        ("height", 480),
        ("fps", 10.0),
        ("sequence_interval", 3.0),
    ],
)
def test_camera_baseline(
    camera_params,
    parameter,
    expected,
):
    """Verify established camera baseline values."""

    actual = camera_params[parameter]

    assert type(actual) is type(expected)

    if isinstance(expected, float):
        assert actual == pytest.approx(expected)
    else:
        assert actual == expected


@pytest.mark.parametrize(
    "parameter, expected",
    [
        ("image_topic", "/camera/image_raw"),
        ("result_topic", "/ocr/results"),
        ("annotated_image_topic", "/ocr/image"),
        ("ocr_width", 480),
        ("ocr_height", 360),
        ("min_confidence", 0.70),
        ("max_processing_hz", 2.0),
        ("skip_duplicates", False),
        ("publish_annotated_image", True),
        ("font_path", ""),
        ("font_size", 18),
    ],
)
def test_ocr_baseline(
    ocr_params,
    parameter,
    expected,
):
    """Verify established OCR baseline values."""

    actual = ocr_params[parameter]

    assert type(actual) is type(expected)

    if isinstance(expected, float):
        assert actual == pytest.approx(expected)
    else:
        assert actual == expected


def test_camera_dimensions_valid(camera_params):
    """Require positive integer image dimensions."""

    for key in ("width", "height"):

        value = camera_params[key]

        assert type(value) is int

        assert value > 0


def test_camera_timing_valid(camera_params):
    """Require positive finite timing parameters."""

    for key in ("fps", "sequence_interval"):

        value = camera_params[key]

        assert type(value) in (int, float)

        assert math.isfinite(value)

        assert value > 0


def test_ocr_dimensions_valid(ocr_params):
    """Require positive integer OCR dimensions."""

    for key in ("ocr_width", "ocr_height"):

        value = ocr_params[key]

        assert type(value) is int

        assert value > 0


def test_ocr_processing_parameters_valid(ocr_params):
    """Verify confidence, processing rate and font size."""

    confidence = ocr_params["min_confidence"]

    frequency = ocr_params["max_processing_hz"]

    font_size = ocr_params["font_size"]

    assert type(confidence) in (int, float)

    assert math.isfinite(confidence)

    assert 0.0 <= confidence <= 1.0

    assert type(frequency) in (int, float)

    assert math.isfinite(frequency)

    assert frequency > 0

    assert type(font_size) is int

    assert font_size > 0


def test_ocr_resolution_within_camera(
    camera_params,
    ocr_params,
):
    """Verify OCR resolution does not exceed camera size."""

    assert (
        ocr_params["ocr_width"]
        <= camera_params["width"]
    )

    assert (
        ocr_params["ocr_height"]
        <= camera_params["height"]
    )


def test_matching_aspect_ratio(
    camera_params,
    ocr_params,
):
    """Prevent aspect ratio distortion in baseline resizing."""

    camera_width = camera_params["width"]

    camera_height = camera_params["height"]

    ocr_width = ocr_params["ocr_width"]

    ocr_height = ocr_params["ocr_height"]

    assert (
        camera_width * ocr_height
        == camera_height * ocr_width
    )


def test_ocr_topics_distinct(ocr_params):
    """Require distinct absolute OCR topic names."""

    topics = [
        ocr_params["image_topic"],
        ocr_params["result_topic"],
        ocr_params["annotated_image_topic"],
    ]

    for topic in topics:

        assert isinstance(topic, str)

        assert topic.startswith("/")

        assert len(topic) > 1

    assert len(set(topics)) == len(topics)
