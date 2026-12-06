"""Deterministic timestamp tests for the production YOLO node."""

import json
import threading

from types import SimpleNamespace
from unittest.mock import Mock

import numpy as np
import pytest

from booster_t2_perception import yolo_node


pytestmark = pytest.mark.unit

NS_PER_MS = 1_000_000

BASE_NS = 10_000_000_000


# =================================================
# CONTROLLED ROS CLOCK
# =================================================

class ControlledClock:

    def __init__(self):

        self.values = []

        self.last_value = BASE_NS

    def configure(self, values):

        self.values = list(values)

    def now(self):

        if self.values:

            self.last_value = self.values.pop(0)

        return SimpleNamespace(
            nanoseconds=self.last_value
        )


# =================================================
# SIMULATED PRODUCTION NODE
# =================================================

class NodeHarness:
    """Run the actual production process_frame method."""

    process_frame = yolo_node.YOLONode.process_frame

    statistics = yolo_node.YOLONode.statistics

    def __init__(self):

        self.clock = ControlledClock()

        self.condition = threading.Condition()

        self.running = True

        self.max_frame_age_ms = 150.0

        self.max_result_age_ms = 200.0

        self.future_stamp_tolerance_ms = 50.0

        self.skip_duplicates = False

        self.last_frame_hash = None

        self.received_frames = 0
        self.replaced_frames = 0
        self.processed_frames = 0
        self.skipped_frames = 0
        self.failed_frames = 0
        self.discarded_frames = 0
        self.annotation_failures = 0

        self.stale_frames = 0
        self.stale_results = 0
        self.invalid_timestamps = 0

        self.total_processing_seconds = 0.0

        self.bridge = Mock()

        self.bridge.imgmsg_to_cv2.return_value = (
            np.zeros(
                (480, 640, 3),
                dtype=np.uint8,
            )
        )

        self.bridge.cv2_to_imgmsg.return_value = (
            SimpleNamespace(header=None)
        )

        self.result_publisher = Mock()

        self.annotated_publisher = Mock()

        self.logger = Mock()

    def get_clock(self):

        return self.clock

    def get_logger(self):

        return self.logger


# =================================================
# TEST FIXTURES
# =================================================

@pytest.fixture
def node(monkeypatch):

    monkeypatch.setattr(
        yolo_node.rclpy,
        "ok",
        lambda: True,
    )

    return NodeHarness()


@pytest.fixture
def engine():

    instance = Mock()

    instance.detect.return_value = (
        {
            "model": "yolo11n.pt",
            "device": "cuda:0",
            "precision": "fp16",
            "width": 640,
            "height": 480,
            "inference_size": 640,
            "confidence_threshold": 0.25,
            "iou_threshold": 0.45,
            "bbox_format": "xyxy",
            "bbox_coordinate_space": "input_image",
            "inference_seconds": 0.020,
            "detection_count": 0,
            "detections": [],
        },
        Mock(),
    )

    instance.annotate.return_value = np.zeros(
        (480, 640, 3),
        dtype=np.uint8,
    )

    return instance


# =================================================
# FRAME GENERATION AND INJECTION
# =================================================

def make_message(stamp_ns=BASE_NS):

    sec, nanosec = divmod(
        stamp_ns,
        1_000_000_000,
    )

    return SimpleNamespace(
        header=SimpleNamespace(
            frame_id="camera_optical_frame",
            stamp=SimpleNamespace(
                sec=sec,
                nanosec=nanosec,
            ),
        ),
    )


def inject_frame(
    node,
    engine,
    input_age_ms,
    result_age_ms,
    publication_age_ms=None,
    message=None,
):

    if publication_age_ms is None:

        publication_age_ms = result_age_ms

    if message is None:

        message = make_message()

    node.clock.configure([
        BASE_NS + int(input_age_ms * NS_PER_MS),
        BASE_NS + int(result_age_ms * NS_PER_MS),
        BASE_NS + int(publication_age_ms * NS_PER_MS),
    ])

    node.received_frames += 1

    node.process_frame(
        engine,
        message,
    )


def assert_no_publication(node):

    node.result_publisher.publish.assert_not_called()

    node.annotated_publisher.publish.assert_not_called()


def assert_published(node):

    node.result_publisher.publish.assert_called_once()

    node.annotated_publisher.publish.assert_called_once()

    output = (
        node.result_publisher.publish.call_args.args[0]
    )

    payload = json.loads(output.data)

    assert payload["precision"] == "fp16"

    assert payload["frame_id"] == (
        "camera_optical_frame"
    )

    assert 0 <= payload["frame_age_seconds"] <= 0.150

    assert 0 <= payload["result_latency_seconds"] <= 0.200

    annotated = (
        node.annotated_publisher.publish.call_args.args[0]
    )

    assert annotated.header.frame_id == (
        "camera_optical_frame"
    )

    assert annotated.header.stamp.sec == (
        payload["stamp"]["sec"]
    )

    assert annotated.header.stamp.nanosec == (
        payload["stamp"]["nanosec"]
    )

    return payload


def assert_accounting(node):

    stats = node.statistics()

    accounted = sum(
        stats[key]
        for key in (
            "replaced",
            "processed",
            "skipped",
            "failed",
            "discarded",
            "stale_frames",
            "stale_results",
            "invalid_timestamps",
        )
    )

    assert accounted == stats["received"]

    assert stats["failed"] == 0

    assert stats["annotation_failures"] == 0


# =================================================
# TESTS 01-04. VALID INPUT FRAME AGES
# =================================================

@pytest.mark.parametrize(
    "input_age,result_age",
    [
        (0, 20),
        (30, 50),
        (100, 120),
        (150, 170),
    ],
)
def test_valid_frame(
    node,
    engine,
    input_age,
    result_age,
):

    inject_frame(
        node,
        engine,
        input_age,
        result_age,
    )

    engine.detect.assert_called_once()

    payload = assert_published(node)

    assert payload["frame_age_seconds"] == (
        pytest.approx(input_age / 1000)
    )

    assert payload["result_latency_seconds"] == (
        pytest.approx(result_age / 1000)
    )

    assert node.processed_frames == 1

    assert_accounting(node)


# =================================================
# TESTS 05-07. STALE INPUT FRAMES
# =================================================

@pytest.mark.parametrize(
    "input_age",
    [151, 180, 2000],
)
def test_stale_input(
    node,
    engine,
    input_age,
):

    inject_frame(
        node,
        engine,
        input_age,
        input_age + 20,
    )

    node.bridge.imgmsg_to_cv2.assert_not_called()

    engine.detect.assert_not_called()

    assert_no_publication(node)

    assert node.stale_frames == 1

    assert node.stale_results == 0

    assert node.processed_frames == 0

    assert_accounting(node)


# =================================================
# TESTS 08-10. MALFORMED TIMESTAMPS
# =================================================

@pytest.mark.parametrize(
    "sec,nanosec",
    [
        (0, 0),
        (-1, 0),
        (10, 1_000_000_000),
    ],
)
def test_invalid_timestamp(
    node,
    engine,
    sec,
    nanosec,
):

    message = make_message()

    message.header.stamp.sec = sec

    message.header.stamp.nanosec = nanosec

    inject_frame(
        node,
        engine,
        30,
        50,
        message=message,
    )

    engine.detect.assert_not_called()

    node.bridge.imgmsg_to_cv2.assert_not_called()

    assert_no_publication(node)

    assert node.invalid_timestamps == 1

    assert node.stale_frames == 0

    assert_accounting(node)


# =================================================
# TESTS 11-12. EXCESSIVE FUTURE TIMESTAMPS
# =================================================

@pytest.mark.parametrize(
    "future_ms",
    [500, 51],
)
def test_excessive_future_timestamp(
    node,
    engine,
    future_ms,
):

    inject_frame(
        node,
        engine,
        -future_ms,
        -future_ms + 20,
    )

    engine.detect.assert_not_called()

    assert_no_publication(node)

    assert node.invalid_timestamps == 1

    assert_accounting(node)


# =================================================
# TEST 13. TOLERATED FUTURE TIMESTAMP
# =================================================

def test_tolerated_future_timestamp(
    node,
    engine,
):

    inject_frame(
        node,
        engine,
        -20,
        10,
    )

    engine.detect.assert_called_once()

    payload = assert_published(node)

    assert payload["frame_age_seconds"] == 0.0

    assert payload["result_latency_seconds"] == (
        pytest.approx(0.010)
    )

    assert node.invalid_timestamps == 0

    assert_accounting(node)


# =================================================
# TEST 14. EXACT RESULT AGE BOUNDARY
# =================================================

def test_result_age_boundary(
    node,
    engine,
):

    inject_frame(
        node,
        engine,
        100,
        200,
    )

    engine.detect.assert_called_once()

    payload = assert_published(node)

    assert payload["result_latency_seconds"] == (
        pytest.approx(0.200)
    )

    assert node.stale_results == 0

    assert_accounting(node)


# =================================================
# TESTS 15-16. EXPIRED INFERENCE RESULTS
# =================================================

@pytest.mark.parametrize(
    "result_age",
    [201, 250],
)
def test_expired_result(
    node,
    engine,
    result_age,
):

    inject_frame(
        node,
        engine,
        100,
        result_age,
    )

    engine.detect.assert_called_once()

    engine.annotate.assert_not_called()

    assert_no_publication(node)

    assert node.stale_frames == 0

    assert node.stale_results == 1

    assert node.processed_frames == 0

    assert_accounting(node)


# =================================================
# TEST 17. NEGATIVE RESULT AGE
# =================================================

def test_negative_result_age(
    node,
    engine,
):

    inject_frame(
        node,
        engine,
        -20,
        -5,
    )

    engine.detect.assert_called_once()

    assert_no_publication(node)

    assert node.invalid_timestamps == 1

    assert_accounting(node)


# =================================================
# TEST 18. EXPIRATION BEFORE PUBLICATION
# =================================================

def test_expiration_before_publication(
    node,
    engine,
):

    inject_frame(
        node,
        engine,
        100,
        190,
        publication_age_ms=201,
    )

    engine.detect.assert_called_once()

    engine.annotate.assert_not_called()

    assert_no_publication(node)

    assert node.stale_results == 1

    assert node.processed_frames == 0

    assert_accounting(node)


# =================================================
# TEST 19. RECOVERY AFTER INVALID FRAMES
# =================================================

def test_recovery_after_rejection(
    node,
    engine,
):

    inject_frame(
        node,
        engine,
        2000,
        2020,
    )

    inject_frame(
        node,
        engine,
        -500,
        -480,
    )

    inject_frame(
        node,
        engine,
        100,
        250,
    )

    assert_no_publication(node)

    inject_frame(
        node,
        engine,
        30,
        50,
    )

    assert_published(node)

    assert engine.detect.call_count == 2

    assert node.received_frames == 4

    assert node.processed_frames == 1

    assert node.stale_frames == 1

    assert node.stale_results == 1

    assert node.invalid_timestamps == 1

    assert_accounting(node)


# =================================================
# TEST 20. SHUTDOWN DURING INFERENCE
# =================================================

def test_shutdown_during_inference(
    node,
    engine,
):

    original_result = engine.detect.return_value

    def stop_during_detection(image):

        node.running = False

        return original_result

    engine.detect.side_effect = (
        stop_during_detection
    )

    inject_frame(
        node,
        engine,
        30,
        50,
    )

    engine.detect.assert_called_once()

    engine.annotate.assert_not_called()

    assert_no_publication(node)

    assert node.discarded_frames == 1

    assert node.processed_frames == 0

    assert_accounting(node)
