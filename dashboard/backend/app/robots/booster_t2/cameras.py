"""Booster T2 camera frames for the Teleop camera panels (display only).

The cameras are discovered on the ROS 2 graph (``discover_cameras``): every
sensor_msgs Image / CompressedImage topic, grouped into cameras by its path
(``/camera/head/color/...`` and ``/camera/head/aligned_depth_to_color/...``
are the head camera's colour and depth). The robot's own catalog
(CameraClient::GetCameras) advertises the same topics to SDK programs.
``CameraStore`` keeps the latest frame of each stream; the ROS callbacks
(``ros/camera_bridge.py``) write it and the API reads it. The backend runs no
image processing (tests/test_perception.py): compressed frames (JPEG / PNG)
are relayed unchanged, and raw images (colour, mono, depth) are relayed as
their pixel bytes for the browser to draw. Nothing is generated: without
frames from the robot a stream stays WAITING.
"""

from __future__ import annotations

import re
import struct
import threading
import time
from collections import deque
from dataclasses import dataclass
from typing import Any, Optional

from app.models.cameras import CameraFrameMedia, CameraList, CameraStream, CameraStreamState

# A stream without a new frame for this long is STALE.
STALE_MS = 2000
# Raw images are kept at most this often (the browser polls them); every message still counts for fps.
MAX_RAW_HZ = 15.0

# Raw encodings the browser can draw (frontend/src/utils/rawImage.ts).
RAW_ENCODINGS = {"rgb8", "bgr8", "rgba8", "bgra8", "mono8", "8uc1", "16uc1", "mono16", "32fc1"}


IMAGE_TYPE = "sensor_msgs/msg/Image"
COMPRESSED_TYPE = "sensor_msgs/msg/CompressedImage"
# Path segments that name the image inside a camera, not the camera itself.
_IMAGE_SEGMENTS = {"compressed", "image_raw", "image_rect_raw", "image_rect", "image", "color", "rgb", "depth",
                   "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"}
# Teleop slot order: head first, then waist, then anything else.
POSITION_ORDER = {"head": 0, "waist": 1, "other": 2}


@dataclass(frozen=True)
class CameraSpec:
    key: str  # URL-safe stream id, e.g. "head_color"
    label: str  # e.g. "Head camera (color)"
    kind: str  # "color" | "depth"
    topic: str
    camera: str = ""  # camera id from the topic path, e.g. "head"
    camera_label: str = ""  # e.g. "Head camera"
    position: str = "other"  # "head" | "waist" | "other"
    compressed: bool = False  # sensor_msgs/CompressedImage


@dataclass(frozen=True)
class CameraFrame:
    """One frame as relayed to the browser."""

    seq: int
    media: CameraFrameMedia
    content_type: str
    data: bytes
    width: int
    height: int
    encoding: str
    step: int = 0
    big_endian: bool = False


class _Stream:
    def __init__(self, spec: CameraSpec) -> None:
        self.spec = spec
        self.frame: Optional[CameraFrame] = None
        self.last_frame: Optional[float] = None  # monotonic
        self.last_keep = 0.0
        self.arrivals: deque[float] = deque()
        self.error: Optional[str] = None
        self.publishers: Optional[int] = None


class CameraStore:
    """Latest frame per stream; written by the ROS executor thread, read by the API."""

    def __init__(self, specs: Optional[list[CameraSpec]] = None) -> None:
        self._lock = threading.Lock()
        self._streams = {s.key: _Stream(s) for s in (specs or []) if s.topic}
        self._setup_error: Optional[str] = None

    @property
    def specs(self) -> list[CameraSpec]:
        with self._lock:
            return [s.spec for s in self._streams.values()]

    def add(self, spec: CameraSpec) -> bool:
        """Adds a discovered stream; False when its key or topic is already known."""
        with self._lock:
            if spec.key in self._streams or any(st.spec.topic == spec.topic for st in self._streams.values()):
                return False
            self._streams[spec.key] = _Stream(spec)
            return True

    def set_setup_error(self, error: str) -> None:
        with self._lock:
            self._setup_error = error

    def set_publishers(self, key: str, count: int) -> None:
        with self._lock:
            if key in self._streams:
                self._streams[key].publishers = count

    def arrival(self, key: str, now: Optional[float] = None) -> bool:
        """Counts one message; True when a raw frame should be kept (rate limit)."""
        now = time.monotonic() if now is None else now
        with self._lock:
            st = self._streams[key]
            st.arrivals.append(now)
            while st.arrivals and now - st.arrivals[0] > 1.0:
                st.arrivals.popleft()
            if now - st.last_keep < 1.0 / MAX_RAW_HZ:
                return False
            st.last_keep = now
            return True

    def put(self, key: str, frame: dict[str, Any], now: Optional[float] = None) -> None:
        """Stores a converted message (``compressed_frame`` / ``raw_frame`` output)."""
        now = time.monotonic() if now is None else now
        with self._lock:
            st = self._streams[key]
            seq = st.frame.seq + 1 if st.frame is not None else 1
            st.frame = CameraFrame(seq=seq, **frame)
            st.last_frame = now
            st.error = None

    def fail(self, key: str, error: str) -> None:
        with self._lock:
            self._streams[key].error = error

    def frame(self, key: str) -> Optional[CameraFrame]:
        with self._lock:
            st = self._streams.get(key)
            return None if st is None else st.frame

    def snapshot(self, robot_id: str, url_prefix: str, now: Optional[float] = None) -> CameraList:
        now = time.monotonic() if now is None else now
        with self._lock:
            setup_error = self._setup_error
            cameras = [self._stream_view(st, url_prefix, now, setup_error) for st in self._streams.values()]
        if setup_error and not cameras:
            return CameraList(robot_id=robot_id, available=False, detail=setup_error)
        if not cameras:
            return CameraList(robot_id=robot_id, available=True,
                              detail="No camera image topic (sensor_msgs Image / CompressedImage) found on the ROS 2 graph yet")
        cameras.sort(key=lambda c: (POSITION_ORDER.get(c.position, 2), c.camera, c.kind != "color"))
        live = sum(c.state == CameraStreamState.LIVE for c in cameras)
        return CameraList(robot_id=robot_id, available=True, detail=f"{live} of {len(cameras)} camera streams live", cameras=cameras)

    @staticmethod
    def _stream_view(st: _Stream, url_prefix: str, now: float, setup_error: Optional[str]) -> CameraStream:
        spec, frame = st.spec, st.frame
        age_ms = None if st.last_frame is None else int((now - st.last_frame) * 1000)
        recent = sum(1 for t in st.arrivals if now - t <= 1.0)
        if setup_error:
            state, detail = CameraStreamState.ERROR, setup_error
        elif st.error and frame is None:
            state, detail = CameraStreamState.ERROR, st.error
        elif frame is None:
            state = CameraStreamState.WAITING
            if st.publishers == 0:
                detail = f"No publisher on {spec.topic}: the robot is not sending this camera"
            else:
                detail = f"Waiting for the first frame on {spec.topic}"
        elif age_ms is not None and age_ms > STALE_MS:
            state, detail = CameraStreamState.STALE, f"No new frame for {age_ms / 1000:.1f} s: showing the last one"
        else:
            state, detail = CameraStreamState.LIVE, f"{spec.topic} · {frame.width}x{frame.height} {frame.encoding}"
        base = f"{url_prefix}/{spec.key}"
        media = frame.media if frame is not None else None
        return CameraStream(
            key=spec.key, label=spec.label, kind=spec.kind, topic=spec.topic, camera=spec.camera,
            camera_label=spec.camera_label, position=spec.position, state=state, detail=detail,
            fps=(float(recent) if state == CameraStreamState.LIVE else 0.0) if frame is not None else None,
            age_ms=age_ms, media=media,
            width=frame.width if frame else None, height=frame.height if frame else None,
            encoding=frame.encoding if frame else None,
            frame_url=f"{base}/frame",
            stream_url=f"{base}/stream.mjpg" if media == CameraFrameMedia.COMPRESSED else None,
        )


def classify_topic(topic: str, type_name: str) -> Optional[CameraSpec]:
    """The camera stream an image topic belongs to, from its path; None for a non-image topic.

    ``/camera/waist/aligned_depth_to_color/image_raw`` -> camera "waist", depth;
    ``/camera/head/color/image_raw/compressed`` -> camera "head", colour.
    """
    if type_name not in (IMAGE_TYPE, COMPRESSED_TYPE):
        return None
    segments = [seg for seg in topic.strip("/").split("/") if seg]
    if not segments:
        return None
    kind = "depth" if any("depth" in seg.lower() for seg in segments) else "color"
    path = list(segments)
    while len(path) > 1 and path[-1].lower() in _IMAGE_SEGMENTS:
        path.pop()
    camera = re.sub(r"[^a-z0-9_]", "_", path[-1].lower()) or "camera"
    joined = "/".join(path).lower()
    position = "head" if "head" in joined else "waist" if any(w in joined for w in ("waist", "abdom", "belly", "torso")) else "other"
    words = camera.replace("_", " ").strip()
    camera_label = words.capitalize() if "camera" in words else f"{words.capitalize()} camera"
    return CameraSpec(key=f"{camera}_{kind}", label=f"{camera_label} ({kind})", kind=kind, topic=topic, camera=camera,
                      camera_label=camera_label, position=position, compressed=type_name == COMPRESSED_TYPE)


def discover_cameras(topics_and_types: list[tuple[str, list[str]]], only: Optional[set[str]] = None) -> list[CameraSpec]:
    """One colour and one depth stream per camera from the ROS 2 graph (``get_topic_names_and_types``).

    A compressed topic is preferred over the raw image of the same camera and kind. ``only``
    restricts discovery to those topic names (DASHBOARD_CAMERA_TOPICS).
    """
    best: dict[str, CameraSpec] = {}
    for topic, types in sorted(topics_and_types):
        if only is not None and topic not in only:
            continue
        for type_name in types:
            spec = classify_topic(topic, type_name)
            if spec is None:
                continue
            current = best.get(spec.key)
            if current is None or (spec.compressed and not current.compressed):
                best[spec.key] = spec
    return list(best.values())


# ---- message relay (no image processing) ------------------------------------------------------


def _jpeg_size(data: bytes) -> tuple[int, int]:
    """(width, height) from the JPEG start-of-frame segment."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise ValueError("malformed JPEG")
        marker = data[i + 1]
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        (length,) = struct.unpack(">H", data[i + 2:i + 4])
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + length
    raise ValueError("JPEG without a frame header")


def compressed_frame(msg: Any) -> dict[str, Any]:
    """sensor_msgs/CompressedImage (JPEG or PNG), relayed unchanged."""
    data = bytes(msg.data)
    if data[:2] == b"\xff\xd8":
        width, height = _jpeg_size(data)
        return dict(media=CameraFrameMedia.COMPRESSED, content_type="image/jpeg", data=data, width=width, height=height,
                    encoding=msg.format or "jpeg")
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        return dict(media=CameraFrameMedia.COMPRESSED, content_type="image/png", data=data, width=width, height=height,
                    encoding=msg.format or "png")
    raise ValueError(f"unsupported compressed format '{msg.format}' (JPEG or PNG expected)")


def raw_frame(msg: Any) -> dict[str, Any]:
    """sensor_msgs/Image, relayed as its pixel bytes for the browser to draw."""
    encoding = msg.encoding.lower()
    if encoding not in RAW_ENCODINGS:
        raise ValueError(f"unsupported image encoding {msg.encoding}")
    data = bytes(msg.data)
    if msg.step * msg.height > len(data) or msg.width <= 0 or msg.height <= 0:
        raise ValueError(f"image data too short for {msg.width}x{msg.height} step {msg.step}")
    return dict(media=CameraFrameMedia.RAW, content_type="application/octet-stream", data=data, width=msg.width,
                height=msg.height, encoding=encoding, step=msg.step, big_endian=bool(msg.is_bigendian))
