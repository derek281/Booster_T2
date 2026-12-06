"""Stage 25: robot-neutral perception snapshot, deterministic fixtures, isolation, no perception stack."""

from __future__ import annotations

import ast
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.perception import SECTION_MODELS, PerceptionSnapshot
from app.models.sensors import SensorOrigin, SensorState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.perception import MalformedFrame, parse_frame, perception_snapshot
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
from tests.perception_fixtures import STAMP_MS, FixturePerceptionSource, PerceivingBooster, frame, scenario
from tests.test_sensors import SpyFactory

APP = Path(__file__).resolve().parents[1] / "app"
SECTIONS = tuple(SECTION_MODELS)


def read(source=None, registry=None, robot="booster_t2", active=None) -> PerceptionSnapshot:
    registry = registry or RobotRegistry([PerceivingBooster(perception_source=source) if source else BoosterT2Adapter(), UnitreeR1Adapter()])
    app = create_app(Settings(mock_mode=True), run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as c:
        if active:
            assert c.post(f"/api/robots/active/{active}").status_code == 200
        r = c.get(f"/api/robots/{robot}/perception")
    assert r.status_code == 200, r.text
    assert len(r.content) < 64_000  # small payloads, no high-volume data
    return PerceptionSnapshot.model_validate(r.json())


# ---- production: no perception source exists --------------------------------------------------


def test_booster_has_no_perception_source_and_says_why():
    snap = read()
    assert snap.origin == SensorOrigin.NONE and snap.capability == "unsupported" and snap.sources == []
    for s in snap.sections():
        assert s.state == SensorState.NOT_REPORTED and s.values is None and not s.available and s.reason, s.key
    assert "VisionClient" in snap.detections.reason and "K1 and T1" in snap.detections.reason
    assert "shown on the Teleop page" in snap.camera.reason and "no Booster perception source" in snap.camera.reason
    assert snap.camera.devices == ["Head stereo camera", "Waist stereo camera"]


def test_unitree_claims_no_perception():
    snap = read(robot="unitree_r1")
    assert snap.capability == "unsupported" and snap.origin == SensorOrigin.NONE
    assert {s.state for s in snap.sections()} == {SensorState.UNSUPPORTED}
    assert all(s.values is None and s.devices == [] for s in snap.sections())


def test_unitree_perception_read_builds_nothing():
    factory = SpyFactory()
    snap = read(registry=RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)]), robot="unitree_r1")
    assert snap.camera.state == SensorState.UNSUPPORTED and factory.calls == 0


# ---- deterministic fixtures (mock, labelled) -----------------------------------------------------


def test_no_detections_is_a_live_empty_answer():
    snap = read(scenario("no_detections"))
    assert snap.origin == SensorOrigin.MOCK and snap.detail.startswith("Mock perception fixture")
    assert snap.detections.state == SensorState.LIVE and snap.detections.values.detections == []
    assert snap.camera.values.width == 1280 and snap.camera.values.image_available is False
    assert snap.segmentation.state == SensorState.NOT_REPORTED and "does not publish" in snap.segmentation.reason


def test_one_detection_keeps_detector_fields_as_extensions():
    d = read(scenario("one_detection")).detections.values.detections
    assert len(d) == 1
    one = d[0]
    assert (one.label, one.confidence, one.track_id, one.source_camera, one.timestamp) == ("person", 0.5, "1", "head_stereo_left", STAMP_MS)
    assert one.bbox.width == 32.0 and one.bbox.unit == "px"
    assert one.extensions == {"class_id": 0, "obj_conf": 0.97}  # YOLO-style fields: kept, never required


def test_minimal_detection_needs_only_a_label():
    parsed = parse_frame({"camera": "c", "detections": [{"label": "box"}]})
    det = parsed["detections"].detections[0]
    assert det.label == "box" and det.confidence is None and det.bbox is None and det.track_id is None


def test_many_detections():
    snap = read(scenario("many_detections"))
    labels = [d.label for d in snap.detections.values.detections]
    assert len(labels) == 24 and set(labels) == {"person", "chair", "bottle"}


def test_stale_frame_keeps_values_marked_stale():
    snap = read(scenario("stale_frame"))
    for key in ("camera", "detections", "depth"):
        s = getattr(snap, key)
        assert s.state == SensorState.STALE and s.freshness.stale and s.available, key
    assert "stale after 1000 ms" in snap.camera.reason


def test_missing_depth_is_no_data_not_zero():
    snap = read(scenario("missing_depth"))
    assert snap.depth.state == SensorState.NO_DATA and snap.depth.values is None and "no depth" in snap.depth.reason
    assert snap.detections.state == SensorState.LIVE


@pytest.mark.parametrize(
    "raw",
    [
        frame(detections=[{"label": "person", "confidence": 1.7}]),
        frame(detections=[{"label": "", "confidence": 0.5}]),
        frame(detections=[{"label": "a", "bbox": {"x": 0, "y": 0, "width": 4}}]),
        frame(detections=[{"label": "a", "bbox": {"x": 0, "y": 0, "width": -1, "height": 2}}]),
        frame(detections=[{"label": "a", "confidence": float("nan")}]),
        frame(detections={"label": "a"}),
        frame(width=-5),
        frame(depth={"min_range_m": 5.0, "max_range_m": 1.0}),
        {"sequence": 1},  # no camera
        ["not", "an", "object"],
    ],
)
def test_malformed_frame_is_refused_whole(raw):
    with pytest.raises(MalformedFrame):
        parse_frame(raw)
    snap = read(FixturePerceptionSource(raw=raw))
    for key in ("camera", "detections", "depth", "tracked_objects"):
        s = getattr(snap, key)
        assert s.state == SensorState.ERROR and s.values is None and s.reason.startswith("Malformed frame metadata"), key
    assert snap.sources[0].error


def test_nothing_received_is_no_data():
    snap = read(FixturePerceptionSource(raw=None))
    assert snap.camera.state == SensorState.NO_DATA and "Nothing received" in snap.camera.reason


def test_integration_pending_is_the_absence_of_a_source():
    snap = read()  # no source attached
    assert all(s.values is None for s in snap.sections())


# ---- isolation -------------------------------------------------------------------------------


def test_a_source_of_another_robot_is_refused():
    with pytest.raises(ValueError):
        perception_snapshot("booster_t2", "test_later", FixturePerceptionSource(raw=frame(), robot_id="unitree_r1"))


def test_active_unitree_never_shows_the_booster_frame():
    snap = read(scenario("one_detection"), robot="active", active="unitree_r1")
    assert snap.robot_id == "unitree_r1" and snap.detections.values is None and snap.camera.values is None
    assert "head_stereo_left" not in json.dumps(snap.model_dump(mode="json"))


def test_a_snapshot_naming_another_robot_is_refused():
    class Leaky(UnitreeR1Adapter):
        def perception_snapshot(self):
            return BoosterT2Adapter().perception_snapshot()

    app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False,
                     registry=FixedActiveRegistry("booster_t2", [BoosterT2Adapter(), Leaky()]))
    with TestClient(app, **LOCAL) as c:
        r = c.get("/api/robots/unitree_r1/perception")
    assert r.status_code == 503 and r.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"


# ---- architecture: display only, no perception stack ---------------------------------------------------


def imported(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} | {
        a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names
    }


@pytest.mark.parametrize("module", ["models/perception.py", "robots/perception.py", "services/perception_service.py"])
def test_common_perception_code_is_robot_neutral(module):
    assert not {n for n in imported(APP / module) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree", "booster"))}


def test_the_backend_runs_no_perception_stack():
    stacks = ("cv2", "torch", "ultralytics", "onnxruntime", "tensorflow", "yolo", "mediapipe", "open3d", "numpy")
    for path in APP.rglob("*.py"):
        bad = {n for n in imported(path) if n.split(".")[0].lower().startswith(stacks)}
        assert not bad, (path, bad)


def test_detection_model_requires_no_detector_specific_field():
    from app.models.perception import Detection

    required = {name for name, f in Detection.model_fields.items() if f.is_required()}
    assert required == {"label"}
