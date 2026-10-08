"""Latest mapping data from the ROS 2 graph, for ``MappingRuntime`` (no ROS imports here).

Written by the robot feed's ROS thread (``ros/mapping_bridge.py``, ``RosManager``),
read by the API: the T2 mapping node's status JSON, RTAB-Map's occupancy grid,
and the graph's image / camera-info / IMU topics with their publisher counts
(which topics mapping can use).
"""

from __future__ import annotations

import json
import re
import threading
import time
from dataclasses import dataclass
from typing import Any, Callable, Optional

# ROS 2 message types mapping reads.
IMAGE = "sensor_msgs/msg/Image"
COMPRESSED = "sensor_msgs/msg/CompressedImage"
CAMERA_INFO = "sensor_msgs/msg/CameraInfo"
IMU = "sensor_msgs/msg/Imu"
LOW_STATE = "booster_interface/msg/LowState"
GRAPH_TYPES = frozenset({IMAGE, COMPRESSED, CAMERA_INFO, IMU, LOW_STATE})
# Cells counted as occupied (occupancy probability 50-100 %).
_OCCUPIED = bytes(1 if 50 <= v <= 100 else 0 for v in range(256))


@dataclass(frozen=True)
class GraphTopic:
    name: str
    types: tuple[str, ...]
    publishers: int


@dataclass(frozen=True)
class Grid:
    """An occupancy grid: one byte per cell, row 0 at the origin (0 free, 100 occupied, 255 unknown)."""

    seq: int
    width: int
    height: int
    resolution: float
    origin_x: float
    origin_y: float
    data: bytes
    received: float  # monotonic
    free: int
    occupied: int

    @property
    def meta(self) -> dict[str, Any]:
        return {"width": self.width, "height": self.height, "resolution": self.resolution,
                "origin_x": self.origin_x, "origin_y": self.origin_y}


def make_grid(seq: int, width: int, height: int, resolution: float, origin_x: float, origin_y: float, data: bytes,
              received: Optional[float] = None) -> Grid:
    if width <= 0 or height <= 0 or len(data) != width * height or not resolution > 0:
        raise ValueError(f"occupancy grid {width}x{height} with {len(data)} cells")
    occupied = data.translate(_OCCUPIED).count(1)
    return Grid(seq=seq, width=width, height=height, resolution=resolution, origin_x=origin_x, origin_y=origin_y, data=data,
                received=time.monotonic() if received is None else received, free=data.count(0), occupied=occupied)


@dataclass(frozen=True)
class TopicCamera:
    """Which camera an image topic belongs to: ``kind`` "color" | "depth", ``camera`` id, ``position`` "head" | "waist" | "other"."""

    kind: str
    camera: str
    position: str


# Path segments that name the image inside a camera, not the camera itself.
_IMAGE_SEGMENTS = {"compressed", "compresseddepth", "image_raw", "image_rect_raw", "image_rect", "image", "color", "rgb", "depth",
                   "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"}


def generic_camera(topic: str, type_name: str) -> Optional[TopicCamera]:
    """Camera of an image topic from its path alone: /camera/head/aligned_depth_to_color/image_raw -> head, depth."""
    segments = [seg for seg in topic.strip("/").split("/") if seg]
    if not segments:
        return None
    kind = "depth" if any("depth" in seg.lower() for seg in segments) else "color"
    path = list(segments)
    while len(path) > 1 and path[-1].lower() in _IMAGE_SEGMENTS:
        path.pop()
    joined = "/".join(path).lower()
    position = "head" if "head" in joined else "waist" if "waist" in joined else "other"
    return TopicCamera(kind=kind, camera=re.sub(r"[^a-z0-9_]", "_", path[-1].lower()), position=position)


# (topic, ROS type) -> an object with kind / camera / position, or None for a non-camera topic.
Classifier = Callable[[str, str], Any]


class MappingStore:
    def __init__(self, classify: Optional[Classifier] = None) -> None:
        # The robot feed's own camera topic rules (which topic is the head camera); generic otherwise.
        self.classify: Classifier = classify or generic_camera
        self._lock = threading.Lock()
        self._status: Optional[dict[str, Any]] = None
        self._status_at: Optional[float] = None
        self._grid: Optional[Grid] = None
        self._seq = 0
        self._graph: list[GraphTopic] = []
        self._graph_at: Optional[float] = None
        self.error: Optional[str] = None  # the bridge could not start (e.g. nav_msgs not importable)

    # ---- written by the ROS thread -------------------------------------------------------------

    def put_status(self, text: str) -> None:
        try:
            status = json.loads(text)
        except ValueError:
            return
        if isinstance(status, dict):
            with self._lock:
                self._status, self._status_at = status, time.monotonic()

    def put_grid(self, width: int, height: int, resolution: float, origin_x: float, origin_y: float, data: bytes) -> None:
        with self._lock:
            seq = self._seq + 1
        grid = make_grid(seq, width, height, resolution, origin_x, origin_y, data)
        with self._lock:
            self._seq, self._grid = seq, grid

    def set_graph(self, topics: list[GraphTopic]) -> None:
        with self._lock:
            self._graph, self._graph_at = list(topics), time.monotonic()

    def set_setup_error(self, error: str) -> None:
        self.error = error

    # ---- read by the runtime --------------------------------------------------------------------

    def status(self) -> tuple[Optional[dict[str, Any]], Optional[float]]:
        """The latest status and its age in seconds."""
        with self._lock:
            if self._status is None or self._status_at is None:
                return None, None
            return self._status, time.monotonic() - self._status_at

    def grid(self) -> Optional[Grid]:
        with self._lock:
            return self._grid

    def graph(self) -> tuple[list[GraphTopic], Optional[float]]:
        with self._lock:
            return list(self._graph), self._graph_at

    def clear_run(self, keep_grid: bool) -> None:
        """A new run starts: the previous run's status (and, for a new map, its grid) no longer apply."""
        with self._lock:
            self._status = self._status_at = None
            if not keep_grid:
                self._grid = None
