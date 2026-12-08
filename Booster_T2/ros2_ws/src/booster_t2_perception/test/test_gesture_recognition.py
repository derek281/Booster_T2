"""Exercise temporal gesture recognition with deterministic pose sequences."""

from booster_t2_perception.gesture_recognition import GestureRecognizer


def frame(tick, x, y=100, confidence=0.95, people=1, shift=0):
    keypoints = [{"x": 0, "y": 0, "confidence": 0.0} for _ in range(17)]
    for index, px, py, score in (
        (5, 200, 150, 0.95),
        (6, 100, 150, 0.95),
        (9, x, y, confidence),
        (10, 100, 200, 0.95),
    ):
        keypoints[index] = {"x": px + shift, "y": py, "confidence": score}
    sec, nanosec = divmod(1_000_000_000 + tick * 200_000_000, 1_000_000_000)
    return {
        "frame_id": "camera",
        "stamp": {"sec": sec, "nanosec": nanosec},
        "coordinate_space": "input_image",
        "poses": [{
            "bbox_xyxy": [50 + shift, 50, 300 + shift, 300],
            "keypoints": keypoints,
        }] * people,
    }


def test_held_hand_emits_once_and_rearms_when_lowered():
    recognizer = GestureRecognizer()
    results = [recognizer.observe(frame(tick, 200)) for tick in range(6)]
    assert results == [[], [], [], [{"gesture": "hand_raise", "hand": "left"}], [], []]
    assert recognizer.observe(frame(6, 200, y=200)) == []
    for tick in range(7, 10):
        assert recognizer.observe(frame(tick, 200)) == []
    assert recognizer.observe(frame(10, 200)) == [{"gesture": "hand_raise", "hand": "left"}]


def test_wave_needs_two_reversals():
    recognizer = GestureRecognizer()
    positions = [180, 240, 180, 240, 180, 240]
    results = [recognizer.observe(frame(tick, x)) for tick, x in enumerate(positions)]
    assert results == [[], [], [], [{"gesture": "wave", "hand": "left"}], [], []]


def test_motion_of_entire_person_is_not_a_wave():
    recognizer = GestureRecognizer()
    shifts = [0, 60, 0, 60]
    results = [
        recognizer.observe(frame(tick, 200, shift=shift))
        for tick, shift in enumerate(shifts)
    ]
    assert results == [[], [], [], [{"gesture": "hand_raise", "hand": "left"}]]


def test_history_clears_after_ambiguous_pose_gap_or_person_change():
    for interrupted in (
        frame(3, 240, people=2),
        frame(3, 240, confidence=0.1),
        frame(3, 240, shift=400),
        frame(7, 240),
    ):
        recognizer = GestureRecognizer()
        for tick, x in enumerate([180, 240, 180]):
            assert recognizer.observe(frame(tick, x)) == []
        assert recognizer.observe(interrupted) == []


def test_duplicate_and_out_of_order_stamps_do_not_add_motion():
    recognizer = GestureRecognizer()
    for tick, x in [(0, 180), (1, 240), (1, 180), (0, 240), (2, 240)]:
        assert recognizer.observe(frame(tick, x)) == []
