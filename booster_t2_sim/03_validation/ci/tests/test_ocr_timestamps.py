"""Deterministic timestamp regression tests for OCRNode."""

import json
import math

from types import SimpleNamespace
from unittest.mock import Mock

import numpy as np
import pytest

from booster_t2_perception import ocr_node
from booster_t2_perception.ocr_node import OCRNode


pytestmark = pytest.mark.unit

NS = 1_000_000_000

BASE = 100 * NS


class ControlledClock:

    def __init__(self, *readings):

        self.readings = iter(readings)

    def now(self):

        return SimpleNamespace(
            nanoseconds=next(self.readings)
        )


class NodeHarness:

    def __init__(self, *readings):

        self.clock = ControlledClock(*readings)

        self.logger = Mock()

        self.width = 480
        self.height = 360

        self.running = True

        self.skip_duplicates = False
        self.last_frame_hash = None

        self.processed_frames = 0
        self.skipped_duplicates = 0
        self.failed_frames = 0
        self.invalid_timestamps = 0

        self.total_processing_time = 0.0

        self.bridge = Mock()

        self.bridge.imgmsg_to_cv2.return_value = (
            np.zeros(
                (480, 640, 3),
                dtype=np.uint8,
            )
        )

        self.result_publisher = Mock()

        self.annotated_publisher = None
        self.visualizer = None

    def get_clock(self):

        return self.clock

    def get_logger(self):

        return self.logger


def make_message(sec=100, nanosec=0):

    return SimpleNamespace(
        header=SimpleNamespace(
            frame_id="camera_optical_frame",
            stamp=SimpleNamespace(
                sec=sec,
                nanosec=nanosec,
            ),
        ),
        width=640,
        height=480,
    )


def make_engine():

    engine = Mock()

    engine.recognize.return_value = (
        {
            "width": 480,
            "height": 360,
            "inference_seconds": 0.25,
            "text_count": 1,
            "detections": [
                {
                    "text": "CAUTION",
                    "confidence": 0.98,
                    "polygon": [
                        [10, 10],
                        [100, 10],
                        [100, 50],
                        [10, 50],
                    ],
                }
            ],
        },
        [],
    )

    return engine


@pytest.fixture(autouse=True)
def active_ros_context(monkeypatch):

    monkeypatch.setattr(
        ocr_node.rclpy,
        "ok",
        lambda: True,
    )


def process(node, message, engine):

    OCRNode.process_frame(
        node,
        message,
        engine,
    )


def get_payload(node):

    node.result_publisher.publish.assert_called_once()

    message = (
        node.result_publisher.publish
        .call_args.args[0]
    )

    return json.loads(message.data)


def assert_valid_payload(payload):

    for key in (
        "frame_age_seconds",
        "inference_seconds",
        "processing_seconds",
        "result_latency_seconds",
    ):

        value = payload[key]

        assert isinstance(value, (int, float))

        assert math.isfinite(value)

        assert value >= 0

    assert payload["text_count"] == 1

    assert payload["detections"][0]["text"] == "CAUTION"

    assert payload["frame_id"] == "camera_optical_frame"

    assert payload["ocr_width"] == 480
    assert payload["ocr_height"] == 360

    assert payload["camera_width"] == 640
    assert payload["camera_height"] == 480

    assert payload["stamp"] == {
        "sec": 100,
        "nanosec": 0,
    }


def assert_rejected(node, engine, before_inference):

    node.result_publisher.publish.assert_not_called()

    assert node.invalid_timestamps == 1
    assert node.processed_frames == 0
    assert node.failed_frames == 0

    node.logger.warning.assert_called_once()

    if before_inference:

        node.bridge.imgmsg_to_cv2.assert_not_called()

        engine.recognize.assert_not_called()

    else:

        engine.recognize.assert_called_once()


@pytest.mark.parametrize(
    "age_ms",
    [0, 10, 100, 500, 2000],
)
def test_valid_input_timestamp(age_ms):

    age_ns = age_ms * 1_000_000

    node = NodeHarness(
        BASE + age_ns,
        BASE + age_ns + 500_000_000,
    )

    engine = make_engine()

    process(node, make_message(), engine)

    payload = get_payload(node)

    assert_valid_payload(payload)

    assert payload["frame_age_seconds"] == (
        pytest.approx(age_ms / 1000)
    )

    assert node.processed_frames == 1
    assert node.invalid_timestamps == 0

    engine.recognize.assert_called_once()


@pytest.mark.parametrize(
    "future_ms",
    [1, 20, 50],
)
def test_small_future_timestamp(future_ms):

    node = NodeHarness(
        BASE - future_ms * 1_000_000,
        BASE + 500_000_000,
    )

    engine = make_engine()

    process(node, make_message(), engine)

    payload = get_payload(node)

    assert_valid_payload(payload)

    assert payload["frame_age_seconds"] == 0.0

    assert payload["result_latency_seconds"] == (
        pytest.approx(0.5)
    )

    assert node.invalid_timestamps == 0
    assert node.processed_frames == 1


@pytest.mark.parametrize(
    "future_ms",
    [51, 500],
)
def test_excessive_future_timestamp(future_ms):

    node = NodeHarness(
        BASE - future_ms * 1_000_000
    )

    engine = make_engine()

    process(node, make_message(), engine)

    assert_rejected(
        node,
        engine,
        before_inference=True,
    )


@pytest.mark.parametrize(
    "sec,nanosec",
    [
        (0, 0),
        (-1, 0),
        (100, -1),
        (100, 1_000_000_000),
    ],
)
def test_invalid_timestamp_fields(sec, nanosec):

    node = NodeHarness()

    engine = make_engine()

    process(
        node,
        make_message(sec, nanosec),
        engine,
    )

    assert_rejected(
        node,
        engine,
        before_inference=True,
    )


def test_negative_result_latency():

    node = NodeHarness(
        BASE - 20_000_000,
        BASE - 1_000_000,
    )

    engine = make_engine()

    process(node, make_message(), engine)

    assert_rejected(
        node,
        engine,
        before_inference=False,
    )


@pytest.mark.parametrize(
    "latency_ms",
    [0, 500, 2000, 15000],
)
def test_valid_result_latency(latency_ms):

    node = NodeHarness(
        BASE,
        BASE + latency_ms * 1_000_000,
    )

    engine = make_engine()

    process(node, make_message(), engine)

    payload = get_payload(node)

    assert_valid_payload(payload)

    assert payload["result_latency_seconds"] == (
        pytest.approx(latency_ms / 1000)
    )

    assert node.processed_frames == 1
    assert node.invalid_timestamps == 0


def test_recovery_after_invalid_timestamp():

    node = NodeHarness(
        BASE - 100_000_000,
        BASE + 10_000_000,
        BASE + 500_000_000,
    )

    engine = make_engine()

    message = make_message()

    process(node, message, engine)

    assert_rejected(
        node,
        engine,
        before_inference=True,
    )

    process(node, message, engine)

    payload = get_payload(node)

    assert_valid_payload(payload)

    assert node.invalid_timestamps == 1
    assert node.processed_frames == 1
    assert node.failed_frames == 0

    engine.recognize.assert_called_once()
