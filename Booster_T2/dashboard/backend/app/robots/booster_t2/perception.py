"""Booster T2 perception in the common model (Stage 25).

There is no Booster perception feed today. The cameras' images (head and
waist, colour and depth, discovered on the ROS 2 graph) are shown on the
Teleop page as images only; no perception output is derived from them, and the SDK
``VisionClient`` (object / face detection) supports K1 and T1, not T2. Every
section is therefore NOT_REPORTED with that reason; nothing is simulated in
production. A perception source (a future Booster-side publisher, or a test
fixture) can be injected into the adapter; its frames go through the common
normalizer unchanged.
"""

from __future__ import annotations

from typing import Optional

from app.models.perception import PerceptionSnapshot
from app.models.robots import CapabilitySupport
from app.models.sensors import SensorState
from app.robots.perception import PerceptionSource, perception_snapshot, placeholder_perception

BOOSTER_T2_ID = "booster_t2"
CAMERAS = ("Head stereo camera", "Waist stereo camera")

NO_STREAM = (
    "Camera images (head / waist, colour / depth) are shown on the Teleop page; "
    "this page shows perception results, and no Booster perception source produces them"
)
NO_PIPELINE = (
    "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) "
    "supports K1 and T1 only, not T2; a project pipeline is not built yet"
)
NO_DEPTH = "Depth images are shown on the Teleop page; no point cloud or depth perception result is published to the dashboard"

REASONS = {
    "camera": NO_STREAM,
    "depth": NO_DEPTH,
    "detections": NO_PIPELINE,
    "segmentation": NO_PIPELINE,
    "point_cloud": NO_DEPTH,
    "tracked_objects": NO_PIPELINE,
}


def booster_perception_snapshot(source: Optional[PerceptionSource], capability: CapabilitySupport) -> PerceptionSnapshot:
    if source is None:
        # The T2 has cameras, but nothing brings their data to the dashboard: NOT_REPORTED, with the reason.
        return placeholder_perception(
            BOOSTER_T2_ID, capability, REASONS, CAMERAS, state=SensorState.NOT_REPORTED,
            detail="No Booster perception source is integrated: nothing on the Perception page is live or simulated",
        )
    return perception_snapshot(BOOSTER_T2_ID, capability, source, devices=CAMERAS)
