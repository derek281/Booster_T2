"""Unit tests for the Booster T2 YOLO engine."""

import json

from types import SimpleNamespace
from unittest.mock import Mock

import cv2
import numpy as np
import pytest
import torch

from booster_t2_perception import yolo_engine


pytestmark = pytest.mark.unit


# =================================================
# TEST FIXTURES
# =================================================

class FakeTensor:
    """Simulate the tensor conversion interface."""

    def __init__(self, values):

        self.values = np.asarray(values)

    def detach(self):

        return self

    def cpu(self):

        return self

    def numpy(self):

        return self.values


def make_result(
    boxes=None,
    scores=None,
    classes=None,
):

    if boxes is None:

        boxes = [[10, 20, 100, 150]]

    if scores is None:

        scores = [0.90]

    if classes is None:

        classes = [0]

    result = Mock()

    result.boxes = SimpleNamespace(
        xyxy=FakeTensor(boxes),
        conf=FakeTensor(scores),
        cls=FakeTensor(classes),
    )

    result.plot.return_value = np.zeros(
        (480, 640, 3),
        dtype=np.uint8,
    )

    return result


@pytest.fixture
def model_path(tmp_path):

    path = tmp_path / "test_model.pt"

    path.write_bytes(b"mock-model")

    return path


@pytest.fixture
def image():

    return np.zeros(
        (480, 640, 3),
        dtype=np.uint8,
    )


@pytest.fixture
def backend(monkeypatch):

    model = Mock()

    model.task = "detect"

    model.names = {
        0: "person",
        5: "bus",
        67: "cell phone",
    }

    parameter = SimpleNamespace(
        device=torch.device("cpu"),
        dtype=torch.float32,
    )

    model.model.parameters.side_effect = (
        lambda: iter([parameter])
    )

    model.predict.return_value = [
        make_result()
    ]

    constructor = Mock(
        return_value=model
    )

    monkeypatch.setattr(
        yolo_engine,
        "YOLO",
        constructor,
    )

    monkeypatch.setattr(
        yolo_engine.torch.cuda,
        "is_available",
        lambda: True,
    )

    monkeypatch.setattr(
        yolo_engine.torch.cuda,
        "init",
        Mock(),
    )

    monkeypatch.setattr(
        yolo_engine.torch.cuda,
        "synchronize",
        Mock(),
    )

    return SimpleNamespace(
        model=model,
        parameter=parameter,
        constructor=constructor,
    )


@pytest.fixture
def engine(model_path, backend):

    return yolo_engine.YOLOEngine(
        model_path=model_path,
        device="cpu",
    )


# =================================================
# UT-01. MODEL FILE VALIDATION
# =================================================

def test_missing_model(tmp_path, backend):

    with pytest.raises(FileNotFoundError):

        yolo_engine.YOLOEngine(
            model_path=tmp_path / "missing.pt",
            device="cpu",
        )


def test_empty_model(tmp_path, backend):

    path = tmp_path / "empty.pt"

    path.touch()

    with pytest.raises(ValueError):

        yolo_engine.YOLOEngine(
            model_path=path,
            device="cpu",
        )


# =================================================
# UT-02. CONSTRUCTOR PARAMETER VALIDATION
# =================================================

@pytest.mark.parametrize(
    "name,value",
    [
        ("image_size", 0),
        ("image_size", -32),
        ("image_size", 641),
        ("min_confidence", -0.1),
        ("min_confidence", 1.1),
        ("iou_threshold", -0.1),
        ("iou_threshold", 1.1),
        ("max_detections", 0),
        ("device", "invalid"),
    ],
)
def test_invalid_constructor_parameter(
    model_path,
    backend,
    name,
    value,
):

    arguments = {
        "model_path": model_path,
        "device": "cpu",
    }

    arguments[name] = value

    with pytest.raises(ValueError):

        yolo_engine.YOLOEngine(
            **arguments
        )


# =================================================
# UT-03. PRECISION CONFIGURATION
# =================================================

@pytest.mark.parametrize(
    "device,requested_half,expected_half",
    [
        ("cpu", False, False),
        ("cpu", True, False),
        ("cuda:0", False, False),
        ("cuda:0", True, True),
    ],
)
def test_precision_configuration(
    model_path,
    backend,
    device,
    requested_half,
    expected_half,
):

    instance = yolo_engine.YOLOEngine(
        model_path=model_path,
        device=device,
        half_precision=requested_half,
    )

    assert instance.half_precision is expected_half

    assert instance.use_cuda == (
        device == "cuda:0"
    )


# =================================================
# UT-04. IMAGE INPUT VALIDATION
# =================================================

@pytest.mark.parametrize(
    "invalid_image,expected_exception",
    [
        (None, TypeError),
        ("image.jpg", TypeError),
        ([], TypeError),
        (
            np.zeros((0, 0, 3), dtype=np.uint8),
            ValueError,
        ),
        (
            np.zeros((480, 640), dtype=np.uint8),
            ValueError,
        ),
        (
            np.zeros((480, 640, 4), dtype=np.uint8),
            ValueError,
        ),
        (
            np.zeros((480, 640, 3), dtype=np.float32),
            ValueError,
        ),
    ],
)
def test_invalid_image(
    engine,
    backend,
    invalid_image,
    expected_exception,
):

    with pytest.raises(expected_exception):

        engine.detect(invalid_image)

    backend.model.predict.assert_not_called()


# =================================================
# UT-05. DETECTION OUTPUT VALIDATION
# =================================================

def test_valid_detection(engine, image):

    result, raw = engine.detect(image)

    assert result["detection_count"] == 1

    assert result["detections"][0]["class_name"] == "person"

    assert result["detections"][0]["class_id"] == 0

    assert raw is not None


def test_output_dimensions(engine, image):

    result, _ = engine.detect(image)

    assert result["width"] == 640

    assert result["height"] == 480

    assert result["inference_size"] == 640


def test_output_metadata(engine, image):

    result, _ = engine.detect(image)

    assert result["model"] == "test_model.pt"

    assert result["device"] == "cpu"

    assert result["precision"] == "fp32"

    assert result["bbox_format"] == "xyxy"

    assert result["bbox_coordinate_space"] == "input_image"

    assert result["inference_seconds"] >= 0


def test_json_serialization(engine, image):

    result, _ = engine.detect(image)

    encoded = json.dumps(
        result,
        allow_nan=False,
    )

    assert json.loads(encoded) == result


def test_input_image_unchanged(engine, image):

    original = image.copy()

    engine.detect(image)

    assert np.array_equal(
        image,
        original,
    )


# =================================================
# UT-06. CONFIDENCE FILTERING
# =================================================

@pytest.mark.parametrize(
    "confidence,expected_count",
    [
        (0.10, 0),
        (0.249, 0),
        (0.25, 1),
        (0.95, 1),
    ],
)
def test_confidence_filtering(
    engine,
    backend,
    image,
    confidence,
    expected_count,
):

    backend.model.predict.return_value = [
        make_result(
            scores=[confidence],
        )
    ]

    result, _ = engine.detect(image)

    assert result["detection_count"] == expected_count


# =================================================
# UT-07. BOUNDING BOX VALIDATION
# =================================================

@pytest.mark.parametrize(
    "box,expected_box",
    [
        (
            [-10, -20, 100, 150],
            [0.0, 0.0, 100.0, 150.0],
        ),
        (
            [10, 20, 800, 600],
            [10.0, 20.0, 640.0, 480.0],
        ),
        (
            [100, 100, 50, 150],
            None,
        ),
        (
            [10, 20, 10, 150],
            None,
        ),
    ],
)
def test_bounding_box_validation(
    engine,
    backend,
    image,
    box,
    expected_box,
):

    backend.model.predict.return_value = [
        make_result(
            boxes=[box],
        )
    ]

    result, _ = engine.detect(image)

    if expected_box is None:

        assert result["detection_count"] == 0

    else:

        assert result["detection_count"] == 1

        assert (
            result["detections"][0]["bbox_xyxy"]
            == expected_box
        )


# =================================================
# UT-08. INVALID DETECTION HANDLING
# =================================================

@pytest.mark.parametrize(
    "confidence",
    [
        float("nan"),
        float("inf"),
        -0.1,
        1.1,
    ],
)
def test_invalid_confidence(
    engine,
    backend,
    image,
    confidence,
):

    backend.model.predict.return_value = [
        make_result(
            scores=[confidence],
        )
    ]

    with pytest.raises(ValueError):

        engine.detect(image)


def test_unknown_class(
    engine,
    backend,
    image,
):

    backend.model.predict.return_value = [
        make_result(
            classes=[999],
        )
    ]

    with pytest.raises(ValueError):

        engine.detect(image)


def test_nonfinite_box(
    engine,
    backend,
    image,
):

    backend.model.predict.return_value = [
        make_result(
            boxes=[
                [float("nan"), 20, 100, 150]
            ],
        )
    ]

    with pytest.raises(ValueError):

        engine.detect(image)


# =================================================
# UT-09. DEVICE AND PRECISION VERIFICATION
# =================================================

def test_unexpected_device(
    engine,
    backend,
    image,
):

    backend.parameter.device = torch.device(
        "cuda:0"
    )

    with pytest.raises(
        RuntimeError,
        match="Unexpected model device",
    ):

        engine.detect(image)


def test_unexpected_precision(
    engine,
    backend,
    image,
):

    backend.parameter.dtype = torch.float16

    with pytest.raises(
        RuntimeError,
        match="Unexpected model precision",
    ):

        engine.detect(image)


def test_fp16_prediction(
    model_path,
    backend,
    image,
):

    backend.parameter.device = torch.device(
        "cuda:0"
    )

    backend.parameter.dtype = torch.float16

    instance = yolo_engine.YOLOEngine(
        model_path=model_path,
        device="cuda:0",
        half_precision=True,
    )

    result, _ = instance.detect(image)

    assert result["precision"] == "fp16"

    assert result["device"] == "cuda:0"

    arguments = (
        backend.model.predict.call_args.kwargs
    )

    assert arguments["half"] is True

    assert arguments["device"] == "cuda:0"

    assert arguments["imgsz"] == 640


# =================================================
# UT-10. FILE INPUT AND ANNOTATION
# =================================================

def test_missing_image_file(
    engine,
    tmp_path,
):

    with pytest.raises(FileNotFoundError):

        engine.detect_file(
            tmp_path / "missing.jpg"
        )


def test_invalid_image_file(
    engine,
    tmp_path,
):

    path = tmp_path / "invalid.jpg"

    path.write_bytes(b"not-an-image")

    with pytest.raises(ValueError):

        engine.detect_file(path)


def test_valid_image_file(
    engine,
    image,
    tmp_path,
):

    path = tmp_path / "valid.png"

    assert cv2.imwrite(
        str(path),
        image,
    )

    result, _ = engine.detect_file(path)

    assert result["width"] == 640

    assert result["height"] == 480


def test_annotation(
    engine,
    image,
):

    _, raw = engine.detect(image)

    annotated = engine.annotate(raw)

    assert annotated.shape == image.shape

    assert annotated.dtype == np.uint8

    raw.plot.assert_called_once()
