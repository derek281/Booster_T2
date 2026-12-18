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

Data flow::

    ROS 2 topic --(camera_bridge callback)--> CameraStore.arrival()  # fps + rate limit
                                          --> compressed_frame() / raw_frame()
                                          --> CameraStore.put()      # latest frame kept
    HTTP API    --> CameraStore.snapshot()  # list + state of every stream
                --> CameraStore.frame()     # bytes of the latest frame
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

# ---- tuning constants -------------------------------------------------------------------------

# A stream without a new frame for this long is STALE.
STALE_MS = 2000
# Raw images are kept at most this often (the browser polls them); every message still counts for fps.
MAX_RAW_HZ = 15.0

# Raw encodings the browser can draw (frontend/src/utils/rawImage.ts).
# Keep this set in sync with the frontend decoder: anything else is reported as an ERROR.
RAW_ENCODINGS = {"rgb8", "bgr8", "rgba8", "bgra8", "mono8", "8uc1", "16uc1", "mono16", "32fc1"}


# ---- topic discovery --------------------------------------------------------------------------

# The two ROS 2 message types treated as camera images.
IMAGE_TYPE = "sensor_msgs/msg/Image"
COMPRESSED_TYPE = "sensor_msgs/msg/CompressedImage"
# Path segments that name the image inside a camera, not the camera itself.
# They are stripped from the end of a topic path to find the camera name,
# e.g. /camera/head/color/image_raw/compressed -> "head".
_IMAGE_SEGMENTS = {"compressed", "image_raw", "image_rect_raw", "image_rect", "image", "color", "rgb", "depth",
                   "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"}
# Teleop slot order: head first, then waist, then anything else.
POSITION_ORDER = {"head": 0, "waist": 1, "other": 2}


@dataclass(frozen=True)
class CameraSpec:
    """One camera stream (one topic) as discovered on the ROS 2 graph.

    A physical camera can have two specs: its colour stream and its depth stream.
    """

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

    seq: int  # increases by one per stored frame, so the browser can skip frames it already drew
    media: CameraFrameMedia  # COMPRESSED (JPEG / PNG bytes) or RAW (pixel bytes)
    content_type: str  # HTTP Content-Type of ``data``
    data: bytes
    width: int
    height: int
    encoding: str  # ROS encoding of a raw image (e.g. "rgb8"), or the compressed format
    stamp_ns: Optional[int] = None
    step: int = 0  # raw images only: bytes per row (may include padding)
    big_endian: bool = False  # raw images only: byte order of 16 / 32-bit pixels


class _Stream:
    """Mutable per-stream state inside ``CameraStore`` (always accessed under its lock)."""

    def __init__(self, spec: CameraSpec) -> None:
        self.spec = spec
        self.frame: Optional[CameraFrame] = None  # latest frame kept, None until the first one
        self.last_frame: Optional[float] = None  # monotonic
        self.last_keep = 0.0  # monotonic time of the last frame kept by the MAX_RAW_HZ rate limit
        self.arrivals: deque[float] = deque()  # message times over the last second (fps)
        self.error: Optional[str] = None  # last conversion error, cleared by the next good frame
        self.publishers: Optional[int] = None  # publisher count on the topic, None = not checked yet


class CameraStore:
    """Latest frame per stream; written by the ROS executor thread, read by the API."""

    def __init__(self, specs: Optional[list[CameraSpec]] = None) -> None:
        # One lock guards every stream: the ROS thread writes while the API threads read.
        self._lock = threading.Lock()
        # Streams without a topic are ignored; more are added later by discovery (``add``).
        self._streams = {s.key: _Stream(s) for s in (specs or []) if s.topic}
        # Set when the camera bridge itself could not start (e.g. ROS 2 unavailable).
        self._setup_error: Optional[str] = None

    @property
    def specs(self) -> list[CameraSpec]:
        """All known streams, in insertion order."""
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
        """Marks every stream as ERROR with this reason (the bridge could not be set up)."""
        with self._lock:
            self._setup_error = error

    def set_publishers(self, key: str, count: int) -> None:
        """Records how many publishers the stream's topic has (0 explains a WAITING stream)."""
        with self._lock:
            if key in self._streams:
                self._streams[key].publishers = count

    def arrival(self, key: str, now: Optional[float] = None) -> bool:
        """Counts one message; True when a raw frame should be kept (rate limit)."""
        now = time.monotonic() if now is None else now
        with self._lock:
            st = self._streams[key]
            # Sliding one-second window of arrival times: its length is the fps.
            st.arrivals.append(now)
            while st.arrivals and now - st.arrivals[0] > 1.0:
                st.arrivals.popleft()
            # Rate limit: drop the frame if one was kept less than 1 / MAX_RAW_HZ seconds ago,
            # so converting / copying images does not outpace the browser's polling.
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
            st.error = None  # a good frame clears an earlier conversion error

    def fail(self, key: str, error: str) -> None:
        """Records a conversion error; it shows as ERROR only while no frame has been stored."""
        with self._lock:
            self._streams[key].error = error

    def frame(self, key: str) -> Optional[CameraFrame]:
        """The latest frame of a stream; None for an unknown stream or before the first frame."""
        with self._lock:
            st = self._streams.get(key)
            return None if st is None else st.frame

    def snapshot(self, robot_id: str, url_prefix: str, now: Optional[float] = None) -> CameraList:
        """The camera list for the API: state, fps and frame URLs of every stream.

        ``url_prefix`` is the API path the stream keys are appended to
        (``<url_prefix>/<key>/frame`` and ``<url_prefix>/<key>/stream.mjpg``).
        """
        now = time.monotonic() if now is None else now
        # Build the views under the lock, then sort and summarise outside it.
        with self._lock:
            setup_error = self._setup_error
            cameras = [self._stream_view(st, url_prefix, now, setup_error) for st in self._streams.values()]
        if setup_error and not cameras:
            # The bridge never started and nothing was configured: cameras are unavailable.
            return CameraList(robot_id=robot_id, available=False, detail=setup_error)
        if not cameras:
            # ROS 2 works but no image topic was discovered (yet).
            return CameraList(robot_id=robot_id, available=True,
                              detail="No camera image topic (sensor_msgs Image / CompressedImage) found on the ROS 2 graph yet")
        # Teleop slot order: by position (head, waist, other), then camera id, colour before depth.
        cameras.sort(key=lambda c: (POSITION_ORDER.get(c.position, 2), c.camera, c.kind != "color"))
        live = sum(c.state == CameraStreamState.LIVE for c in cameras)
        return CameraList(robot_id=robot_id, available=True, detail=f"{live} of {len(cameras)} camera streams live", cameras=cameras)

    @staticmethod
    def _stream_view(st: _Stream, url_prefix: str, now: float, setup_error: Optional[str]) -> CameraStream:
        """One stream as the API model; the caller holds the store lock."""
        spec, frame = st.spec, st.frame
        age_ms = None if st.last_frame is None else int((now - st.last_frame) * 1000)
        recent = sum(1 for t in st.arrivals if now - t <= 1.0)  # messages in the last second = fps
        # Stream state, first match wins:
        #   ERROR   - bridge setup failed, or conversion failed before any frame was stored
        #   WAITING - no frame yet (with the reason: no publisher, or none received yet)
        #   STALE   - the last frame is older than STALE_MS (it is still shown)
        #   LIVE    - frames are arriving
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
            # fps: None before the first frame, 0 when not LIVE, else the messages of the last second.
            fps=(float(recent) if state == CameraStreamState.LIVE else 0.0) if frame is not None else None,
            age_ms=age_ms, media=media,
            width=frame.width if frame else None, height=frame.height if frame else None,
            encoding=frame.encoding if frame else None,
            frame_url=f"{base}/frame",
            # MJPEG streaming only makes sense for compressed frames; raw frames are polled via frame_url.
            stream_url=f"{base}/stream.mjpg" if media == CameraFrameMedia.COMPRESSED else None,
        )


def classify_topic(topic: str, type_name: str) -> Optional[CameraSpec]:
    """The camera stream an image topic belongs to, from its path; None for a non-image topic.

    ``/camera/waist/aligned_depth_to_color/image_raw`` -> camera "waist", depth;
    ``/camera/head/color/image_raw/compressed`` -> camera "head", colour.
    """
    if type_name not in (IMAGE_TYPE, COMPRESSED_TYPE):
        return None

    # TEMPORARY BOOSTER T2 HEAD CAMERA TOPIC MAPPING
    # Assumption for dashboard testing:
    #   /camera/color/image_raw = Booster T2 head color camera
    #
    # Remove or update this block after confirming the real Booster T2
    # camera topic names on the physical robot.
    if topic == "/camera/color/image_raw" and type_name == IMAGE_TYPE:
        return CameraSpec(
            key="head_color",
            label="Head camera (color)",
            kind="color",
            topic=topic,
            camera="head",
            camera_label="Head camera",
            position="head",
            compressed=False,
        )


    # TEMPORARY BOOSTER T2 WAIST CAMERA TOPIC MAPPING
    # Temporary topic for dashboard testing.
    # Replace this topic after the real Booster T2 waist camera topic is confirmed.
    if topic == "/camera/waist/color/image_raw" and type_name == IMAGE_TYPE:
        return CameraSpec(
            key="waist_color",
            label="Waist camera (color)",
            kind="color",
            topic=topic,
            camera="waist",
            camera_label="Waist camera",
            position="waist",
            compressed=False,
        )

    # Generic rule: derive everything from the topic path.
    segments = [seg for seg in topic.strip("/").split("/") if seg]
    if not segments:
        return None
    # Any segment mentioning "depth" makes it the depth stream; otherwise it is colour.
    kind = "depth" if any("depth" in seg.lower() for seg in segments) else "color"
    # Strip trailing image segments (image_raw, compressed, color, ...); what is left ends with the camera name.
    path = list(segments)
    while len(path) > 1 and path[-1].lower() in _IMAGE_SEGMENTS:
        path.pop()
    # URL-safe camera id from the last remaining segment.
    camera = re.sub(r"[^a-z0-9_]", "_", path[-1].lower()) or "camera"
    # Mounting position from keywords anywhere in the camera path.
    joined = "/".join(path).lower()
    position = "head" if "head" in joined else "waist" if any(w in joined for w in ("waist", "abdom", "belly", "torso")) else "other"
    # Human-readable label: "head" -> "Head camera", "front_camera" -> "Front camera".
    words = camera.replace("_", " ").strip()
    camera_label = words.capitalize() if "camera" in words else f"{words.capitalize()} camera"
    return CameraSpec(key=f"{camera}_{kind}", label=f"{camera_label} ({kind})", kind=kind, topic=topic, camera=camera,
                      camera_label=camera_label, position=position, compressed=type_name == COMPRESSED_TYPE)


def discover_cameras(topics_and_types: list[tuple[str, list[str]]], only: Optional[set[str]] = None) -> list[CameraSpec]:
    """One colour and one depth stream per camera from the ROS 2 graph (``get_topic_names_and_types``).

    A compressed topic is preferred over the raw image of the same camera and kind. ``only``
    restricts discovery to those topic names (DASHBOARD_CAMERA_TOPICS).
    """
    best: dict[str, CameraSpec] = {}  # stream key -> chosen spec
    # Sorted so the choice is deterministic when several topics map to the same key.
    for topic, types in sorted(topics_and_types):
        if only is not None and topic not in only:
            continue
        for type_name in types:
            spec = classify_topic(topic, type_name)
            if spec is None:
                continue
            # Keep the first topic for a key, unless a compressed one replaces a raw one (less bandwidth).
            current = best.get(spec.key)
            if current is None or (spec.compressed and not current.compressed):
                best[spec.key] = spec
    return list(best.values())


# ---- message relay (no image processing) ------------------------------------------------------


def _jpeg_size(data: bytes) -> tuple[int, int]:
    """(width, height) from the JPEG start-of-frame segment."""
    # Walk the JPEG marker segments (each: 0xFF, marker byte, 2-byte big-endian length),
    # starting after the SOI marker (FF D8) at offset 0.
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise ValueError("malformed JPEG")
        marker = data[i + 1]
        # SOI, TEM and RST0-7 are stand-alone markers without a length field.
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        (length,) = struct.unpack(">H", data[i + 2:i + 4])
        # SOF0-SOF15 hold the image size; C4 (DHT), C8 (JPG) and CC (DAC) share the range but are not SOF.
        # SOF layout after the length: precision (1 byte), height (2), width (2).
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        # Skip this segment (the length includes its own two bytes, not the marker).
        i += 2 + length
    raise ValueError("JPEG without a frame header")


def compressed_frame(msg: Any) -> dict[str, Any]:
    """sensor_msgs/CompressedImage (JPEG or PNG), relayed unchanged."""
    data = bytes(msg.data)
    # The format is detected from the magic bytes; ``msg.format`` is only used as the encoding label.
    if data[:2] == b"\xff\xd8":  # JPEG SOI marker
        width, height = _jpeg_size(data)
        return dict(media=CameraFrameMedia.COMPRESSED, content_type="image/jpeg", data=data, width=width, height=height,
                    encoding=msg.format or "jpeg")
    # PNG signature followed by the IHDR chunk, which holds width and height (big-endian uint32).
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
    # Reject truncated or empty images before the browser tries to decode them.
    if msg.step * msg.height > len(data) or msg.width <= 0 or msg.height <= 0:
        raise ValueError(f"image data too short for {msg.width}x{msg.height} step {msg.step}")
    # step and endianness travel with the bytes so the browser can decode rows and 16 / 32-bit pixels.
    stamp = getattr(getattr(msg, "header", None), "stamp", None)
    return dict(media=CameraFrameMedia.RAW, stamp_ns=None if stamp is None else stamp.sec * 10**9 + stamp.nanosec, content_type="application/octet-stream", data=data, width=msg.width,
                height=msg.height, encoding=encoding, step=msg.step, big_endian=bool(msg.is_bigendian))
