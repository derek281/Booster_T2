"""Recognize single-person gestures from a sequence of COCO poses."""

from collections import deque
from dataclasses import dataclass, field
import math


@dataclass
class RaisedHand:
    began_ns: int
    samples: deque = field(default_factory=deque)
    emitted: set = field(default_factory=set)

    def observe(self, stamp_ns, position):
        self.samples.append((stamp_ns, position))
        while stamp_ns - self.samples[0][0] > 1_600_000_000:
            self.samples.popleft()

        # A wave needs three substantial runs in alternating directions.
        # Move the extreme with the hand until a reversal exceeds the threshold.
        extreme = self.samples[0][1]
        direction = 0
        reversals = 0
        for _, x in self.samples:
            delta = x - extreme
            if abs(delta) >= 0.25:
                new_direction = 1 if delta > 0 else -1
                if direction and new_direction != direction:
                    reversals += 1
                direction = new_direction
                extreme = x
            elif direction * delta > 0:
                extreme = x

        if reversals >= 2 and "wave" not in self.emitted:
            self.emitted.add("wave")
            return "wave"
        if (
            stamp_ns - self.began_ns >= 500_000_000
            and len(self.samples) >= 3
            and not self.emitted
        ):
            self.emitted.add("hand_raise")
            return "hand_raise"
        return None


class GestureRecognizer:
    """Emit events using camera timestamps and shoulder-normalized motion."""

    def __init__(self, min_keypoint_confidence=0.5):
        if not 0 < min_keypoint_confidence <= 1:
            raise ValueError("min_keypoint_confidence must be in (0, 1]")
        self.min_confidence = min_keypoint_confidence
        self.hands = {}
        self.last_stamp_ns = None
        self.frame_id = None
        self.box = None

    def observe(self, payload):
        """Return new gesture events for one pose result."""
        sec = payload["stamp"]["sec"]
        nanosec = payload["stamp"]["nanosec"]
        if type(sec) is not int or type(nanosec) is not int or not 0 <= nanosec < 1_000_000_000:
            raise ValueError("Invalid camera timestamp")
        stamp_ns = sec * 1_000_000_000 + nanosec
        if stamp_ns <= 0:
            raise ValueError("Camera timestamp must be positive")
        frame_id = payload["frame_id"]
        if not isinstance(frame_id, str):
            raise ValueError("Camera frame ID must be a string")
        if frame_id != self.frame_id:
            self.hands.clear()
            self.box = None
            self.last_stamp_ns = None
            self.frame_id = frame_id
        if self.last_stamp_ns is not None:
            gap = stamp_ns - self.last_stamp_ns
            if gap <= 0:
                return []
            if gap > 750_000_000:
                self.hands.clear()
                self.box = None
        self.last_stamp_ns = stamp_ns

        poses = payload["poses"]
        if len(poses) != 1:
            self.hands.clear()
            self.box = None
            return []

        pose = poses[0]
        keypoints = pose["keypoints"]
        if len(keypoints) != 17:
            self.hands.clear()
            self.box = None
            return []

        box = tuple(pose["bbox_xyxy"])
        if len(box) != 4 or not all(map(math.isfinite, box)) or box[0] >= box[2] or box[1] >= box[3]:
            raise ValueError("Invalid person box")
        if self.box is not None:
            overlap_x = max(0, min(box[2], self.box[2]) - max(box[0], self.box[0]))
            overlap_y = max(0, min(box[3], self.box[3]) - max(box[1], self.box[1]))
            overlap = overlap_x * overlap_y
            union = (
                (box[2] - box[0]) * (box[3] - box[1])
                + (self.box[2] - self.box[0]) * (self.box[3] - self.box[1])
                - overlap
            )
            if overlap < 0.25 * union:
                self.hands.clear()
        self.box = box

        left = self.point(keypoints[5])
        right = self.point(keypoints[6])
        if left is None or right is None:
            self.hands.clear()
            return []
        shoulder_width = math.dist(left, right)
        if shoulder_width < 10:
            self.hands.clear()
            return []

        events = []
        for hand, shoulder, wrist_index in (("left", left, 9), ("right", right, 10)):
            wrist = self.point(keypoints[wrist_index])
            if wrist is None or shoulder[1] - wrist[1] < 0.15 * shoulder_width:
                self.hands.pop(hand, None)
                continue

            state = self.hands.get(hand)
            if state is None:
                state = self.hands[hand] = RaisedHand(stamp_ns)
            gesture = state.observe(stamp_ns, (wrist[0] - shoulder[0]) / shoulder_width)
            if gesture:
                events.append({"gesture": gesture, "hand": hand})
        return events

    def point(self, keypoint):
        confidence = keypoint["confidence"]
        if confidence is None or not self.min_confidence <= confidence <= 1:
            return None
        x, y = keypoint["x"], keypoint["y"]
        if not math.isfinite(x) or not math.isfinite(y):
            return None
        return x, y
