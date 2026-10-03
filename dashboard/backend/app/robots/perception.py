"""Robot-neutral perception normalization (Stage 25).

A robot's perception outputs reach the dashboard through a ``PerceptionSource``
(published by the robot's own application; tests inject deterministic
fixtures). ``perception_snapshot()`` validates the latest frame's metadata and
builds the common ``PerceptionSnapshot``; nothing here knows a robot, a
detector or a transport.

Frame contract (one JSON object per frame; every key except ``camera`` optional):

    camera            str     camera the frame comes from
    sequence          int     frame counter
    stamp_ms          number  capture time, epoch milliseconds
    width, height     int     image size in pixels
    encoding          str     e.g. "rgb8"
    detections        list    {label, confidence 0..1, bbox {x, y, width, height, unit px|normalized},
                               track_id, camera, ...detector-specific keys → extensions}
    depth             object  {camera, width, height, min_range_m, max_range_m}; null = missing
    segmentation      object  {classes: [str], width, height}
    point_cloud       object  {points: int, frame: str}
    tracked_objects   list    {track_id, label, confidence, last_seen}

A frame that breaks this contract is refused whole (ERROR, reason given):
nothing from it is shown. Freshness uses the source's own ``stale_after_ms``
with the Stage 11 rule (age > threshold = stale).
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Iterable, Optional, Protocol

from app.models.perception import (
    SECTION_LABELS,
    SECTION_MODELS,
    BoundingBox,
    CameraFrame,
    DepthInfo,
    Detection,
    DetectionValues,
    PerceptionSection,
    PerceptionSnapshot,
    PointCloudInfo,
    SegmentationInfo,
    TrackedObject,
    TrackedValues,
)
from app.models.robots import CapabilitySupport, RobotId
from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorSource, SensorState
from app.models.status import Freshness
from app.robots.sensors import number, state_from


@dataclass(frozen=True)
class PerceptionFrame:
    raw: Any
    received_mono: float
    received_wall_ms: float


class PerceptionSource(Protocol):
    robot_id: str
    # Where the frames come from (topic / stream name).
    name: str
    origin: SensorOrigin
    stale_after_ms: int
    # Sections this source publishes; the others are NOT_REPORTED.
    provides: frozenset[str]

    def latest(self) -> Optional[PerceptionFrame]: ...


class MalformedFrame(ValueError):
    """The frame breaks the perception frame contract; nothing from it is shown."""


def _int(value: Any, name: str, required: bool = False) -> Optional[int]:
    if value is None and not required:
        return None
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise MalformedFrame(f"{name} must be a non-negative integer, got {value!r}")
    return value


def _float(value: Any, name: str) -> Optional[float]:
    if value is None:
        return None
    n = number(value)
    if n is None:
        raise MalformedFrame(f"{name} must be a finite number, got {value!r}")
    return n


def _str(value: Any, name: str, required: bool = False) -> Optional[str]:
    if value is None and not required:
        return None
    if not isinstance(value, str) or not value.strip():
        raise MalformedFrame(f"{name} must be a non-empty string, got {value!r}")
    return value


def _confidence(value: Any, name: str) -> Optional[float]:
    c = _float(value, name)
    if c is not None and not 0.0 <= c <= 1.0:
        raise MalformedFrame(f"{name} must be within 0..1, got {c}")
    return c


def _object(value: Any, name: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise MalformedFrame(f"{name} must be an object")
    return value


def _list(value: Any, name: str) -> list[Any]:
    if not isinstance(value, list):
        raise MalformedFrame(f"{name} must be a list")
    return value


_DETECTION_KEYS = {"label", "confidence", "bbox", "track_id", "camera"}


def _detection(item: Any, i: int, camera: str, stamp: Optional[float]) -> Detection:
    d = _object(item, f"detections[{i}]")
    bbox = None
    if d.get("bbox") is not None:
        b = _object(d["bbox"], f"detections[{i}].bbox")
        values = {k: _float(b.get(k), f"detections[{i}].bbox.{k}") for k in ("x", "y", "width", "height")}
        if any(v is None for v in values.values()) or values["width"] < 0 or values["height"] < 0:  # type: ignore[operator]
            raise MalformedFrame(f"detections[{i}].bbox needs x, y and a non-negative width and height")
        unit = b.get("unit", "px")
        if unit not in ("px", "normalized"):
            raise MalformedFrame(f"detections[{i}].bbox.unit must be px or normalized")
        bbox = BoundingBox(unit=unit, **values)  # type: ignore[arg-type]
    track = d.get("track_id")
    if track is not None and (isinstance(track, bool) or not isinstance(track, (str, int))):
        raise MalformedFrame(f"detections[{i}].track_id must be a string or integer")
    return Detection(
        label=_str(d.get("label"), f"detections[{i}].label", required=True),  # type: ignore[arg-type]
        confidence=_confidence(d.get("confidence"), f"detections[{i}].confidence"),
        bbox=bbox,
        track_id=str(track) if track is not None else None,
        timestamp=stamp,
        source_camera=_str(d.get("camera"), f"detections[{i}].camera") or camera,
        extensions={k: v for k, v in d.items() if k not in _DETECTION_KEYS},
    )


def parse_frame(raw: Any) -> dict[str, Any]:
    """Section values of one frame (None = the frame carries none); raises MalformedFrame."""
    frame = _object(raw, "frame")
    camera = _str(frame.get("camera"), "camera", required=True)
    assert camera is not None
    stamp = _float(frame.get("stamp_ms"), "stamp_ms")
    out: dict[str, Any] = {
        "camera": CameraFrame(
            camera=camera,
            sequence=_int(frame.get("sequence"), "sequence"),
            width=_int(frame.get("width"), "width"),
            height=_int(frame.get("height"), "height"),
            encoding=_str(frame.get("encoding"), "encoding"),
        )
    }
    if "detections" in frame:
        items = _list(frame["detections"], "detections")
        out["detections"] = DetectionValues(
            detections=[_detection(item, i, camera, stamp) for i, item in enumerate(items)],
            frame_sequence=out["camera"].sequence,
        )
    if frame.get("depth") is not None:
        d = _object(frame["depth"], "depth")
        lo, hi = _float(d.get("min_range_m"), "depth.min_range_m"), _float(d.get("max_range_m"), "depth.max_range_m")
        if lo is not None and hi is not None and lo > hi:
            raise MalformedFrame("depth.min_range_m is above depth.max_range_m")
        out["depth"] = DepthInfo(
            camera=_str(d.get("camera"), "depth.camera"), width=_int(d.get("width"), "depth.width"),
            height=_int(d.get("height"), "depth.height"), min_range_m=lo, max_range_m=hi,
        )
    if frame.get("segmentation") is not None:
        s = _object(frame["segmentation"], "segmentation")
        classes = [_str(c, "segmentation.classes[]", required=True) for c in _list(s.get("classes", []), "segmentation.classes")]
        out["segmentation"] = SegmentationInfo(
            classes=classes, width=_int(s.get("width"), "segmentation.width"), height=_int(s.get("height"), "segmentation.height")  # type: ignore[arg-type]
        )
    if frame.get("point_cloud") is not None:
        pc = _object(frame["point_cloud"], "point_cloud")
        out["point_cloud"] = PointCloudInfo(points=_int(pc.get("points"), "point_cloud.points"), frame=_str(pc.get("frame"), "point_cloud.frame"))
    if "tracked_objects" in frame:
        objects = []
        for i, item in enumerate(_list(frame["tracked_objects"], "tracked_objects")):
            o = _object(item, f"tracked_objects[{i}]")
            track = o.get("track_id")
            if track is None or isinstance(track, bool) or not isinstance(track, (str, int)):
                raise MalformedFrame(f"tracked_objects[{i}].track_id is required")
            objects.append(TrackedObject(
                track_id=str(track), label=_str(o.get("label"), f"tracked_objects[{i}].label", required=True),  # type: ignore[arg-type]
                confidence=_confidence(o.get("confidence"), f"tracked_objects[{i}].confidence"),
                last_seen=_float(o.get("last_seen"), f"tracked_objects[{i}].last_seen"),
            ))
        out["tracked_objects"] = TrackedValues(objects=objects)
    return out


def frame_freshness(frame: Optional[PerceptionFrame], stale_after_ms: int, now_mono: float) -> Freshness:
    """The Stage 11 freshness rule for one perception source."""
    if frame is None:
        return Freshness(received=False, stale=True, stale_after_ms=stale_after_ms)
    age_ms = max(0, int((now_mono - frame.received_mono) * 1000))
    return Freshness(received=True, last_update=frame.received_wall_ms, age_ms=age_ms, stale=age_ms > stale_after_ms,
                     stale_after_ms=stale_after_ms)


def section(key: str, state: SensorState, *, values: Any = None, freshness: Optional[Freshness] = None, source: Optional[str] = None,
            origin: SensorOrigin = SensorOrigin.NONE, reason: str = "", devices: Iterable[str] = ()) -> PerceptionSection:
    if state in AVAILABLE_STATES and values is None:
        state, reason = SensorState.NO_DATA, reason or f"The frame carries no {SECTION_LABELS[key].lower()}"
    if state not in AVAILABLE_STATES:
        values = None
    return SECTION_MODELS[key](
        key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None,
        state=state, freshness=freshness,
        timestamp=freshness.last_update if freshness is not None and freshness.received else None,
        source=source, origin=origin, reason=reason, devices=list(devices), values=values,
    )


def placeholder_perception(robot_id: RobotId, capability: CapabilitySupport, reasons: dict[str, str],
                           devices: Iterable[str] = (), detail: str = "", state: Optional[SensorState] = None) -> PerceptionSnapshot:
    """No perception source: every section says why (unsupported / pending / not reported)."""
    state = state or {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING}.get(
        capability, SensorState.NOT_REPORTED
    )
    cams = list(devices)
    return PerceptionSnapshot(
        robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=SensorOrigin.NONE,
        detail=detail,
        **{key: section(key, state, reason=reasons.get(key, detail), devices=cams if key == "camera" else ()) for key in SECTION_MODELS},
    )


def perception_snapshot(robot_id: RobotId, capability: CapabilitySupport, source: PerceptionSource, now_mono: Optional[float] = None,
                        devices: Iterable[str] = ()) -> PerceptionSnapshot:
    """The common snapshot from a source's latest frame."""
    if source.robot_id != robot_id:
        raise ValueError(f"perception source of {source.robot_id} attached to {robot_id}")
    now_mono = time.monotonic() if now_mono is None else now_mono
    frame = source.latest()
    fresh = frame_freshness(frame, source.stale_after_ms, now_mono)
    origin = source.origin
    state = state_from(fresh)
    parsed: dict[str, Any] = {}
    error: Optional[str] = None
    if frame is not None:
        try:
            parsed = parse_frame(frame.raw)
        except MalformedFrame as exc:
            state, error = SensorState.ERROR, f"Malformed frame metadata: {exc}"
    reason = error or {
        SensorState.NO_DATA: f"Nothing received on {source.name}",
        SensorState.STALE: f"{source.name}: last frame {fresh.age_ms} ms ago (stale after {fresh.stale_after_ms} ms)",
    }.get(state, "")
    cams = list(devices)
    sections = {}
    for key in SECTION_MODELS:
        if key != "camera" and key not in source.provides:
            sections[key] = section(key, SensorState.NOT_REPORTED, reason=f"{source.name} does not publish {SECTION_LABELS[key].lower()}")
            continue
        sections[key] = section(key, state, values=parsed.get(key), freshness=fresh, source=source.name, origin=origin, reason=reason,
                                devices=cams if key == "camera" else ())
    return PerceptionSnapshot(
        robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=origin,
        detail=f"{'Mock perception fixture' if origin == SensorOrigin.MOCK else 'Perception outputs'} from {source.name}",
        sources=[SensorSource(key="perception", name=source.name, state=state, freshness=fresh, error=error)],
        **sections,
    )
