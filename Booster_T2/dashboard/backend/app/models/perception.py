"""Robot-neutral perception snapshot (Stage 25).

``GET /api/robots/{robot_id}/perception``: the outputs a robot's own
perception system produces, as the dashboard shows them. The dashboard has no
perception stack: it displays what a robot or application publishes, and says
so when nothing is published.

Sections (each a ``DataGroup`` with the Stage 23 state rules: values only for
LIVE / STALE data, never made up):

    camera            the primary camera frame's metadata (no image transport here; Stage 40)
    depth             depth stream metadata
    detections        2D detections: label, confidence, bounding box, optional track id
    segmentation      segmentation metadata (classes)
    point_cloud       point-cloud metadata
    tracked_objects   objects tracked across frames

Detector-specific fields (e.g. a YOLO class index) are kept per detection
under ``extensions`` and are never required.
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import BaseModel, Field

from app.models.robots import CapabilitySupport, RobotId
from app.models.sensors import DataGroup, SensorOrigin, SensorSource

PerceptionKey = Literal["camera", "depth", "detections", "segmentation", "point_cloud", "tracked_objects"]


class BoundingBox(BaseModel):
    x: float
    y: float
    width: float
    height: float
    # "px" in the camera's image, or "normalized" (0..1).
    unit: Literal["px", "normalized"] = "px"


class Detection(BaseModel):
    label: str
    confidence: Optional[float] = Field(None, ge=0.0, le=1.0)
    bbox: Optional[BoundingBox] = None
    track_id: Optional[str] = None
    timestamp: Optional[float] = Field(None, description="Epoch milliseconds")
    source_camera: Optional[str] = None
    # Detector-specific detail (never required by the dashboard).
    extensions: dict[str, Any] = Field(default_factory=dict)


class CameraFrame(BaseModel):
    camera: str
    sequence: Optional[int] = None
    width: Optional[int] = None
    height: Optional[int] = None
    encoding: Optional[str] = None
    # No image bytes reach the dashboard (image transport is Stage 40).
    image_available: bool = False


class DepthInfo(BaseModel):
    camera: Optional[str] = None
    width: Optional[int] = None
    height: Optional[int] = None
    min_range_m: Optional[float] = None
    max_range_m: Optional[float] = None


class DetectionValues(BaseModel):
    detections: list[Detection] = Field(default_factory=list)
    frame_sequence: Optional[int] = None


class SegmentationInfo(BaseModel):
    classes: list[str] = Field(default_factory=list)
    width: Optional[int] = None
    height: Optional[int] = None


class PointCloudInfo(BaseModel):
    points: Optional[int] = None
    frame: Optional[str] = None


class TrackedObject(BaseModel):
    track_id: str
    label: str
    confidence: Optional[float] = Field(None, ge=0.0, le=1.0)
    last_seen: Optional[float] = Field(None, description="Epoch milliseconds")


class TrackedValues(BaseModel):
    objects: list[TrackedObject] = Field(default_factory=list)


class PerceptionSection(DataGroup):
    key: PerceptionKey


class CameraSection(PerceptionSection):
    values: Optional[CameraFrame] = None


class DepthSection(PerceptionSection):
    values: Optional[DepthInfo] = None


class DetectionSection(PerceptionSection):
    values: Optional[DetectionValues] = None


class SegmentationSection(PerceptionSection):
    values: Optional[SegmentationInfo] = None


class PointCloudSection(PerceptionSection):
    values: Optional[PointCloudInfo] = None


class TrackedSection(PerceptionSection):
    values: Optional[TrackedValues] = None


SECTION_LABELS: dict[str, str] = {
    "camera": "Camera",
    "depth": "Depth",
    "detections": "Detections",
    "segmentation": "Segmentation",
    "point_cloud": "Point cloud",
    "tracked_objects": "Tracked objects",
}

SECTION_MODELS: dict[str, type[PerceptionSection]] = {
    "camera": CameraSection,
    "depth": DepthSection,
    "detections": DetectionSection,
    "segmentation": SegmentationSection,
    "point_cloud": PointCloudSection,
    "tracked_objects": TrackedSection,
}


class PerceptionSnapshot(BaseModel):
    # Robot whose perception outputs these are (source identity, never the active selection).
    robot_id: RobotId
    server_time: float = Field(description="Epoch milliseconds")
    capability: CapabilitySupport
    origin: SensorOrigin
    detail: str = ""
    camera: CameraSection
    depth: DepthSection
    detections: DetectionSection
    segmentation: SegmentationSection
    point_cloud: PointCloudSection
    tracked_objects: TrackedSection
    sources: list[SensorSource] = Field(default_factory=list)
    extensions: dict[str, Any] = Field(default_factory=dict)

    def sections(self) -> list[PerceptionSection]:
        return [getattr(self, key) for key in SECTION_MODELS]
