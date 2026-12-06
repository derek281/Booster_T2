"""Functional regression tests for the production OCR engine."""

import json

from unittest.mock import Mock

import cv2
import numpy as np
import pytest

from booster_t2_perception import ocr_engine
from booster_t2_perception.ocr_engine import OCREngine


pytestmark = pytest.mark.unit


MODEL_NAMES = (
    "PP-OCRv5_mobile_det",
    "PP-OCRv5_mobile_rec",
)


MODEL_FILES = (
    "inference.json",
    "inference.pdiparams",
    "inference.yml",
)


# ============================================================
# 01. SHARED FIXTURES
# ============================================================


@pytest.fixture
def model_root(tmp_path):
    """Create temporary placeholder model files."""

    root = tmp_path / "models"

    for model_name in MODEL_NAMES:

        directory = root / model_name

        directory.mkdir(parents=True)

        for filename in MODEL_FILES:

            path = directory / filename

            path.write_text(
                "Mock model file",
                encoding="utf-8",
            )

    return root


@pytest.fixture
def mock_backend(monkeypatch):
    """Replace the PaddleOCR constructor."""

    backend = Mock()

    backend.predict.return_value = []

    constructor = Mock(return_value=backend)

    monkeypatch.setattr(
        ocr_engine,
        "PaddleOCR",
        constructor,
    )

    return constructor, backend


@pytest.fixture
def engine(model_root, mock_backend):
    """Initialize the actual engine using a mock backend."""

    return OCREngine(
        model_root=model_root,
        min_confidence=0.70,
    )


@pytest.fixture
def image():
    """Return a valid synthetic BGR image."""

    return np.zeros(
        (360, 480, 3),
        dtype=np.uint8,
    )


def make_result(texts, scores):
    """Create a simulated PaddleOCR recognition result."""

    assert len(texts) == len(scores)

    polygon = np.array(
        [
            [10, 20],
            [110, 20],
            [110, 50],
            [10, 50],
        ],
        dtype=np.int32,
    )

    return {
        "rec_texts": texts,
        "rec_scores": scores,
        "rec_polys": [
            polygon.copy()
            for _ in texts
        ],
    }


# ============================================================
# 02. INITIALIZATION TESTS
# ============================================================


@pytest.mark.parametrize(
    "threshold",
    [0.0, 0.70, 1.0],
)
def test_valid_confidence_threshold(
    model_root,
    mock_backend,
    threshold,
):
    """Accept valid confidence thresholds."""

    engine = OCREngine(
        model_root=model_root,
        min_confidence=threshold,
    )

    assert engine.min_confidence == threshold

    assert engine.initialization_time >= 0.0


@pytest.mark.parametrize(
    "threshold",
    [
        -0.01,
        1.01,
        float("nan"),
        float("inf"),
    ],
)
def test_invalid_confidence_threshold(
    model_root,
    mock_backend,
    threshold,
):
    """Reject invalid confidence thresholds."""

    constructor, _ = mock_backend

    with pytest.raises(
        ValueError,
        match="Invalid confidence threshold",
    ):

        OCREngine(
            model_root=model_root,
            min_confidence=threshold,
        )

    constructor.assert_not_called()


def test_backend_initialization_configuration(
    model_root,
    mock_backend,
):
    """Verify the established production backend settings."""

    constructor, backend = mock_backend

    engine = OCREngine(
        model_root=model_root,
    )

    constructor.assert_called_once_with(
        text_detection_model_name=(
            "PP-OCRv5_mobile_det"
        ),
        text_detection_model_dir=str(
            model_root / "PP-OCRv5_mobile_det"
        ),
        text_recognition_model_name=(
            "PP-OCRv5_mobile_rec"
        ),
        text_recognition_model_dir=str(
            model_root / "PP-OCRv5_mobile_rec"
        ),
        use_doc_orientation_classify=False,
        use_doc_unwarping=False,
        use_textline_orientation=False,
        device="cpu",
        enable_mkldnn=False,
    )

    assert engine.ocr is backend


# ============================================================
# 03. LOCAL MODEL VALIDATION
# ============================================================


def test_missing_model_directory(
    tmp_path,
    mock_backend,
):
    """Reject a missing local model directory."""

    constructor, _ = mock_backend

    with pytest.raises(FileNotFoundError):

        OCREngine(
            model_root=tmp_path / "missing",
        )

    constructor.assert_not_called()


@pytest.mark.parametrize(
    "model_name",
    MODEL_NAMES,
)
@pytest.mark.parametrize(
    "filename",
    MODEL_FILES,
)
def test_missing_model_file(
    model_root,
    mock_backend,
    model_name,
    filename,
):
    """Reject any missing required model file."""

    constructor, _ = mock_backend

    missing = model_root / model_name / filename

    missing.unlink()

    with pytest.raises(FileNotFoundError) as error:

        OCREngine(
            model_root=model_root,
        )

    assert str(missing) in str(error.value)

    constructor.assert_not_called()


# ============================================================
# 04. IMAGE INPUT VALIDATION
# ============================================================


@pytest.mark.parametrize(
    "invalid_image, exception, message",
    [
        (
            None,
            TypeError,
            "Expected NumPy image",
        ),
        (
            np.empty(
                (0, 0, 3),
                dtype=np.uint8,
            ),
            ValueError,
            "Empty image",
        ),
        (
            np.zeros(
                (360, 480),
                dtype=np.uint8,
            ),
            ValueError,
            "Expected uint8 BGR image",
        ),
        (
            np.zeros(
                (360, 480, 1),
                dtype=np.uint8,
            ),
            ValueError,
            "Expected uint8 BGR image",
        ),
        (
            np.zeros(
                (360, 480, 4),
                dtype=np.uint8,
            ),
            ValueError,
            "Expected uint8 BGR image",
        ),
        (
            np.zeros(
                (360, 480, 3),
                dtype=np.float32,
            ),
            ValueError,
            "Expected uint8 BGR image",
        ),
    ],
    ids=[
        "none",
        "empty",
        "grayscale",
        "one-channel",
        "four-channels",
        "float32",
    ],
)
def test_invalid_image(
    engine,
    mock_backend,
    invalid_image,
    exception,
    message,
):
    """Reject invalid images before inference."""

    _, backend = mock_backend

    with pytest.raises(
        exception,
        match=message,
    ):

        engine.recognize(invalid_image)

    backend.predict.assert_not_called()


# ============================================================
# 05. CONFIDENCE FILTERING
# ============================================================


@pytest.mark.parametrize(
    "score, expected_count",
    [
        (0.69, 0),
        (0.70, 1),
        (0.95, 1),
        (float("nan"), 0),
    ],
    ids=[
        "below-threshold",
        "exact-threshold",
        "above-threshold",
        "nan-confidence",
    ],
)
def test_confidence_filtering(
    engine,
    mock_backend,
    image,
    score,
    expected_count,
):
    """Verify production confidence filtering."""

    _, backend = mock_backend

    backend.predict.return_value = [
        make_result(
            ["CAUTION"],
            [score],
        )
    ]

    result, _ = engine.recognize(image)

    assert result["text_count"] == expected_count

    assert len(
        result["detections"]
    ) == expected_count


# ============================================================
# 06. EMPTY TEXT FILTERING
# ============================================================


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   \t\n",
    ],
    ids=[
        "empty-text",
        "whitespace-only",
    ],
)
def test_empty_text_filtering(
    engine,
    mock_backend,
    image,
    text,
):
    """Reject empty and whitespace-only recognition."""

    _, backend = mock_backend

    backend.predict.return_value = [
        make_result(
            [text],
            [0.99],
        )
    ]

    result, _ = engine.recognize(image)

    assert result["text_count"] == 0

    assert result["detections"] == []


# ============================================================
# 07. STRUCTURED RECOGNITION OUTPUT
# ============================================================


def test_recognition_output_structure(
    engine,
    mock_backend,
    image,
):
    """Verify filtered output and JSON compatibility."""

    _, backend = mock_backend

    raw = make_result(
        [
            "CAUTION",
            "WET FLOOR",
            "小心地滑",
            "REJECT",
        ],
        [
            np.float32(0.98),
            np.float32(0.95),
            np.float32(0.97),
            np.float32(0.45),
        ],
    )

    backend.predict.return_value = [raw]

    result, raw_results = engine.recognize(image)

    assert set(result) == {
        "width",
        "height",
        "inference_seconds",
        "text_count",
        "detections",
    }

    assert result["width"] == 480

    assert result["height"] == 360

    assert result["inference_seconds"] >= 0.0

    assert result["text_count"] == 3

    assert len(result["detections"]) == 3

    assert len(raw_results) == 1

    assert raw_results[0] is raw

    assert [
        item["text"]
        for item in result["detections"]
    ] == [
        "CAUTION",
        "WET FLOOR",
        "小心地滑",
    ]

    for item in result["detections"]:

        assert set(item) == {
            "text",
            "confidence",
            "polygon",
        }

        assert type(item["confidence"]) is float

        assert isinstance(
            item["polygon"],
            list,
        )

        assert item["polygon"] == [
            [10, 20],
            [110, 20],
            [110, 50],
            [10, 50],
        ]

    serialized = json.dumps(
        result,
        ensure_ascii=False,
        allow_nan=False,
    )

    decoded = json.loads(serialized)

    assert decoded == result

    assert "小心地滑" in serialized

    backend.predict.assert_called_once_with(image)


def test_multiple_recognition_results(
    engine,
    mock_backend,
    image,
):
    """Combine detections from multiple backend results."""

    _, backend = mock_backend

    backend.predict.return_value = [
        make_result(
            ["CAUTION"],
            [0.98],
        ),
        make_result(
            ["WET FLOOR"],
            [0.95],
        ),
    ]

    result, raw_results = engine.recognize(image)

    assert result["text_count"] == 2

    assert len(raw_results) == 2

    assert [
        item["text"]
        for item in result["detections"]
    ] == [
        "CAUTION",
        "WET FLOOR",
    ]


def test_empty_recognition_results(
    engine,
    mock_backend,
    image,
):
    """Handle an image containing no recognized text."""

    _, backend = mock_backend

    backend.predict.return_value = []

    result, raw_results = engine.recognize(image)

    assert result["text_count"] == 0

    assert result["detections"] == []

    assert raw_results == []

    assert result["width"] == 480

    assert result["height"] == 360


# ============================================================
# 08. IMAGE FILE RECOGNITION
# ============================================================


def test_missing_image_file(
    engine,
    mock_backend,
    tmp_path,
):
    """Reject a nonexistent image file."""

    _, backend = mock_backend

    with pytest.raises(FileNotFoundError):

        engine.recognize_file(
            tmp_path / "missing.png",
        )

    backend.predict.assert_not_called()


def test_invalid_image_file(
    engine,
    mock_backend,
    tmp_path,
):
    """Reject an existing but undecodable image."""

    _, backend = mock_backend

    path = tmp_path / "invalid.png"

    path.write_text(
        "This is not an image",
        encoding="utf-8",
    )

    with pytest.raises(
        ValueError,
        match="Cannot decode",
    ):

        engine.recognize_file(path)

    backend.predict.assert_not_called()


def test_valid_image_file(
    engine,
    mock_backend,
    image,
    tmp_path,
):
    """Recognize a valid temporary image file."""

    _, backend = mock_backend

    path = tmp_path / "valid.png"

    assert cv2.imwrite(
        str(path),
        image,
    )

    backend.predict.return_value = [
        make_result(
            ["CAUTION"],
            [0.98],
        )
    ]

    result, _ = engine.recognize_file(path)

    assert result["width"] == 480

    assert result["height"] == 360

    assert result["text_count"] == 1

    assert result["detections"][0]["text"] == (
        "CAUTION"
    )

    backend.predict.assert_called_once()

    received = backend.predict.call_args.args[0]

    assert np.array_equal(
        received,
        image,
    )


# ============================================================
# 09. RESULT SAVING
# ============================================================


def test_save_results(tmp_path):
    """Verify output directory creation and save delegation."""

    first = Mock()

    second = Mock()

    output = tmp_path / "nested" / "results"

    OCREngine.save_results(
        [first, second],
        output,
    )

    assert output.is_dir()

    for result in (first, second):

        result.save_to_img.assert_called_once_with(
            str(output)
        )

        result.save_to_json.assert_called_once_with(
            str(output)
        )
