"""The dashboard's own perception runtime (Perception page).

Unlike ``PerceptionSnapshot`` (what a robot's own perception system
publishes), these are results the dashboard computes itself, in its
perception worker process, from the active robot's camera frames. Each
function runs only while it is switched on:

    GET /api/robots/{robot_id}/perception/runtime                       status + latest results
    PUT /api/robots/{robot_id}/perception/runtime  {functions: {...}}   switch functions on / off
    GET /api/robots/{robot_id}/perception/runtime/frames/{color|depth}?seq=N   the processed frame (JPEG)

Boxes and keypoints are pixels of the processed frame (``ProcessedFrame``).
"""

from __future__ import annotations

from enum import Enum
from typing import Literal, Optional

from pydantic import BaseModel, Field

PerceptionFunctionKey = Literal["detections", "faces", "poses", "obstacles"]
FUNCTION_KEYS: tuple[PerceptionFunctionKey, ...] = ("detections", "faces", "poses", "obstacles")
FUNCTION_LABELS: dict[str, str] = {
    "detections": "YOLO Detection",
    "faces": "Face Recognition",
    "poses": "Pose Estimation",
    "obstacles": "Obstacle Detection",
}


class FunctionState(str, Enum):
    OFF = "OFF"  # switched off: not loaded, not run
    STARTING = "STARTING"  # switched on, model loading
    WAITING = "WAITING"  # loaded, but no frame to run on (reason in detail)
    RUNNING = "RUNNING"
    ERROR = "ERROR"  # model / library missing, or the last run failed


class PerceptionFunctionStatus(BaseModel):
    key: PerceptionFunctionKey
    label: str
    enabled: bool
    state: FunctionState
    detail: str = ""
    model: Optional[str] = None
    last_ms: Optional[float] = None
    avg_ms: Optional[float] = None


class Box(BaseModel):
    x: float
    y: float
    width: float
    height: float


class DetectedObject(BaseModel):
    label: str
    confidence: float
    box: Box


class FaceExpression(BaseModel):
    label: str
    score: float = Field(ge=0, le=100)


class RecognizedFace(BaseModel):
    expression: Optional[FaceExpression] = None
    # None = no known person matched ("Unknown").
    name: Optional[str] = None
    # The known person (Face Recognition tab), None when unknown.
    person_id: Optional[int] = None
    # True on the frame where this face was saved as a new person ("Person N").
    new: bool = False
    # Cosine similarity to the best gallery face (None without a gallery).
    similarity: Optional[float] = None
    confidence: float
    box: Box
    thumbnail: Optional[str] = Field(default=None, description="data: URL of a small JPEG crop")


class Keypoint(BaseModel):
    x: float
    y: float
    confidence: float


class TrackedPose(BaseModel):
    track_id: int
    confidence: float
    box: Box
    # COCO-17 order (nose, eyes, ears, shoulders, elbows, wrists, hips, knees, ankles).
    keypoints: list[Keypoint] = []


class Obstacle(BaseModel):
    id: int
    type: str
    distance_m: float
    zone: Literal["warning", "caution", "safe"]
    box: Box


class ObstacleSummary(BaseModel):
    obstacles: list[Obstacle] = []
    warning: int = 0
    caution: int = 0
    safe: int = 0
    closest_m: Optional[float] = None


class StreamUse(BaseModel):
    """The camera stream a function reads."""

    key: str
    label: str
    topic: str
    kind: str


class ProcessedFrame(BaseModel):
    stream: str
    width: int
    height: int
    url: str


class PerceptionResults(BaseModel):
    seq: int
    processed_at: float = Field(description="Epoch milliseconds")
    color: Optional[ProcessedFrame] = None
    depth: Optional[ProcessedFrame] = None
    # None = that function did not run on this frame (off, or no frame for it).
    detections: Optional[list[DetectedObject]] = None
    faces: Optional[list[RecognizedFace]] = None
    poses: Optional[list[TrackedPose]] = None
    obstacles: Optional[ObstacleSummary] = None
    timings_ms: dict[str, float] = {}
    total_ms: float = 0.0


class WorkerStatus(BaseModel):
    running: bool
    pid: Optional[int] = None
    # Share of one CPU core over the last sample (100 = one full core).
    cpu_percent: Optional[float] = None
    rss_mb: Optional[float] = None
    threads: int
    detail: str = ""


class DepthZones(BaseModel):
    warning_m: float
    caution_m: float
    min_m: float
    max_m: float


class PerceptionRuntimeStatus(BaseModel):
    robot_id: str
    server_time: float = Field(description="Epoch milliseconds")
    # Only the active robot's cameras are processed.
    active: bool
    detail: str = ""
    functions: list[PerceptionFunctionStatus]
    worker: WorkerStatus
    face_source: Literal["camera", "demo"] = "camera"
    color_source: Optional[StreamUse] = None
    depth_source: Optional[StreamUse] = None
    results: Optional[PerceptionResults] = None
    # Processed frames per second over the last few seconds.
    fps: Optional[float] = None
    faces_dir: str
    gallery_people: Optional[int] = None
    zones: DepthZones


class PerceptionFunctionsRequest(BaseModel):
    """Functions to switch on (true) or off (false); keys left out keep their state."""

    functions: dict[PerceptionFunctionKey, bool]
    face_source: Optional[Literal["camera", "demo"]] = None
