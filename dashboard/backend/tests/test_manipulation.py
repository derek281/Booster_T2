"""Stage 27: robot-neutral manipulation state, catalog from the adapter, requests through the Stage 21/22 guards."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config.settings import Settings
from app.main import create_app
from app.models.manipulation import ManipulationAction, ManipulationCommand, ManipulationRequest, ManipulationSnapshot
from app.models.motions import MotionMode
from app.models.sensors import SensorOrigin, SensorState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.motion_catalog import MOTION_CATALOG
from app.robots.booster_t2.ros import robot_msg_convert as conv
from app.robots.manipulation import no_manipulation_snapshot
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests.conftest import LOCAL, FakeRosFeed
from tests.manipulation_fakes import FakeManipulatorPath, ManipulatingBooster
from tests.perception_fixtures import PerceivingBooster, scenario
from tests.test_robot_state import T, full_cache, low_state, put
from tests.test_sensors import SpyFactory

APP = Path(__file__).resolve().parents[1] / "app"
MANIP_IDS = {a.id for a in MOTION_CATALOG if a.category in ("gripper", "dexterous_hand", "arms")}
HAND = {"action_id": "hand_open_left", "mode": "dry_run"}


def t2_cache(age_s=0.0):
    cache = full_cache(age_s=age_s)
    put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * len(conv.T2_JOINT_NAMES))), age_s)
    return cache


def client(booster=None, unitree=None, live=True, cache=None):
    feed = FakeRosFeed().robot_live() if live else FakeRosFeed()
    if cache is not None:
        feed.cache = cache
    registry = RobotRegistry([booster or BoosterT2Adapter(), unitree or UnitreeR1Adapter()])
    return TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry), **LOCAL), feed


def manip(c, robot="booster_t2") -> ManipulationSnapshot:
    r = c.get(f"/api/robots/{robot}/manipulation")
    assert r.status_code == 200, r.text
    return ManipulationSnapshot.model_validate(r.json())


def request(c, robot="booster_t2", **body):
    return c.post(f"/api/robots/{robot}/manipulation/request", json={**HAND, **body})


def code(response):
    return response.status_code, response.json()["detail"]["code"]


def motion_log(c, robot="booster_t2"):
    return c.get(f"/api/robots/{robot}/motions/log").json()


# ---- Booster: SDK end-effector actions, dry run; arm joints; no hand state -----------------------------


def test_booster_catalog_is_its_sdk_end_effector_actions_only():
    c, _ = client(cache=t2_cache())
    with c:
        snap = manip(c)
    assert (snap.capability, snap.supported, snap.available) == ("available", True, True)
    assert {a.id for a in snap.actions} == MANIP_IDS  # from the adapter's catalog: nothing added, nothing else
    by_id = {a.id: a for a in snap.actions}
    assert (by_id["hand_open_left"].kind, by_id["hand_open_left"].effector, by_id["hand_open_left"].side) == ("open", "dexterous_hand", "left")
    assert (by_id["gripper_close_right"].kind, by_id["gripper_close_right"].effector) == ("close", "gripper")
    assert by_id["hand_grasp_right"].param == "closure"
    # Requestable: supported SDK calls, dry run only (not approved in the Booster action port: no simulation).
    assert all(by_id[a].modes == [MotionMode.DRY_RUN] for a in MANIP_IDS if a.startswith(("hand_open", "hand_close", "hand_grasp", "gripper")))
    # Not on T2 / excluded by policy: listed with the reason, no control.
    for unsupported in ("hand_ee_move", "dual_hand_ee_move", "hand_ee_stop", "upper_body_custom"):
        assert by_id[unsupported].modes == [] and by_id[unsupported].kind in ("cartesian", "stop", "custom")
    assert snap.commands == ManipulationCommand(supported=True, modes=[MotionMode.DRY_RUN], detail=snap.commands.detail)
    assert all(MotionMode.PHYSICAL not in a.modes for a in snap.actions)
    assert "no_simulation" in {i.code for i in snap.issues}


def test_booster_arm_state_is_its_arm_joints_and_hand_state_is_not_reported():
    c, _ = client(cache=t2_cache())
    with c:
        snap = manip(c)
    assert [(a.key, a.side, a.state) for a in snap.arms] == [("arm:left", "left", SensorState.LIVE), ("arm:right", "right", SensorState.LIVE)]
    left = snap.arms[0].values.joints
    assert len(left) == 7 and all(j.group == "Left Arm" and j.name.startswith("left_") for j in left)
    assert snap.arms[0].source == T.low_state
    for hand in snap.hands:
        assert hand.state == SensorState.NOT_REPORTED and hand.values is None and "booster_hand_data" in hand.reason
    assert snap.activity.state == SensorState.NOT_REPORTED and snap.activity.values is None


def test_no_fake_joint_values():
    c, _ = client(live=False)  # no robot data
    with c:
        snap = manip(c)
    assert all(a.state == SensorState.NO_DATA and a.values is None and not a.available for a in snap.arms)
    cache = full_cache()  # 3 motors: not the T2 layout, arm joints cannot be told apart
    c, _ = client(cache=cache)
    with c:
        snap = manip(c)
    assert snap.arms == [] and "layout not recognised" in snap.arms_reason


def test_stale_arm_state_is_stale_and_keeps_its_values():
    c, _ = client(cache=t2_cache(age_s=5.0))
    with c:
        snap = manip(c)
    assert all(a.state == SensorState.STALE and a.available and a.freshness.stale for a in snap.arms)


def test_booster_without_its_motion_path_is_unavailable_without_controls():
    snap = BoosterT2Adapter().manipulation_snapshot()  # not attached in this backend
    assert (snap.capability, snap.supported, snap.available) == ("unavailable", True, False)
    assert snap.actions == [] and not snap.commands.supported and snap.execution is None


# ---- Unitree: integration pending, nothing built ---------------------------------------------------------


def test_unitree_is_integration_pending_and_builds_nothing():
    factory = SpyFactory()
    c, feed = client(unitree=UnitreeR1Adapter(runtime_factory=factory))
    with c:
        snap = manip(c, "unitree_r1")
        assert code(request(c, "unitree_r1", action_id="shake_hand")) == (501, "CAPABILITY_UNSUPPORTED")
        assert code(request(c, "unitree_r1", action_id="wave_hand_continuous", mode="simulate")) == (501, "CAPABILITY_UNSUPPORTED")
        assert motion_log(c, "unitree_r1") == []
    assert (snap.capability, snap.supported, snap.available) == ("integration_pending", False, False)
    assert snap.actions == [] and "GetActionList" in snap.actions_reason
    assert snap.arms == [] and snap.hands == [] and not snap.commands.supported
    assert snap.activity.state == SensorState.INTEGRATION_PENDING and "rt/arm/action/state" in snap.activity.reason
    assert snap.extensions["unitree_r1"]["hardware_tested"] is False
    assert factory.calls == 0 and feed.published == []


def test_the_two_robots_report_different_arm_capabilities():
    c, _ = client(cache=t2_cache())
    with c:
        booster, unitree = manip(c), manip(c, "unitree_r1")
    assert len(booster.arms) == 2 and booster.commands.supported
    assert unitree.arms == [] and not unitree.commands.supported
    assert booster.robot_id == "booster_t2" and unitree.robot_id == "unitree_r1"


# ---- requests: dry run, simulate, physical, identity ---------------------------------------------------------


def test_dry_run_is_validated_by_the_booster_motion_path_and_bound_to_it():
    c, feed = client()
    with c:
        record = request(c, request_id="m-1").json()
        assert (record["robot_id"], record["state"], record["backend"], record["physical"]) == ("booster_t2", "VALIDATED", "validation", False)
        assert record["request_id"] == "m-1" and record["action_id"] == "hand_open_left"
        assert manip(c).last_request.request_id == "m-1"
        assert manip(c, "unitree_r1").last_request is None  # never shown for another robot
        grasp = request(c, action_id="hand_grasp_left", closure=1.7).json()
        assert grasp["state"] == "REJECTED"  # the Booster path validates the closure
    assert feed.published == []


def test_booster_simulate_is_not_offered():
    c, _ = client()
    with c:
        r = request(c, mode="simulate")
        assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "mode_not_offered"
        assert motion_log(c) == []


def test_physical_is_refused_by_the_stage22_policy():
    c, feed = client()
    with c:
        r = request(c, mode="physical")
        details = r.json()["detail"]["details"]
        assert code(r) == (409, "COMMAND_DISABLED") and details["reason"] == "physical_execution_disabled"
        # The policy's own refusal (not only the Booster action port's physical switch).
        assert details["hardware_acceptance"] == "NOT_ACCEPTED" and "policy_enabled" in details["missing"]
        assert motion_log(c) == []
    assert feed.published == []


def test_physical_on_an_offline_robot_is_refused_by_the_stage21_guard_first():
    c, _ = client(live=False)
    with c:
        r = request(c, mode="physical")
        assert code(r) == (503, "RUNTIME_UNAVAILABLE") and r.json()["detail"]["details"]["reason"] == "robot_offline"


def test_active_is_refused_as_a_command_target():
    c, _ = client()
    with c:
        assert c.get("/api/robots/active/manipulation").json()["robot_id"] == "booster_t2"  # reads may use it
        assert code(c.post("/api/robots/active/manipulation/request", json=HAND)) == (400, "EXPLICIT_ROBOT_REQUIRED")


@pytest.mark.parametrize("action_id", ["mode_damping", "wave_hand", "ControlDexterousHand", "LowCmd", "upper_body_custom_x"])
def test_only_catalog_actions_reach_the_robot_path(action_id):
    c, feed = client()
    with c:
        r = request(c, action_id=action_id)
        assert code(r) == (404, "NOT_FOUND") and r.json()["detail"]["details"]["reason"] == "not_in_manipulation_catalog"
        assert motion_log(c) == []
    assert feed.published == []


def test_unsupported_catalog_actions_are_not_requestable():
    c, _ = client()
    with c:
        for action_id in ("hand_ee_move", "upper_body_custom"):
            r = request(c, action_id=action_id)
            assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["offered"] == []
        assert motion_log(c) == []


@pytest.mark.parametrize("body", [
    {"action_id": "hand_open_left"},  # mode is explicit
    {"action_id": "hand_open_left", "mode": "dry_run", "robot_id": "unitree_r1"},  # the robot is the URL
    {"action_id": "hand_open_left", "mode": "dry_run", "joints": [0.1, 0.2]},  # no joint command field
    {"action_id": "hand_open_left", "mode": "dry_run", "pose": {"frame": "base", "x": 0.3, "y": 0}},  # no Cartesian target
    {"action_id": "hand_open_left; rm -rf /", "mode": "dry_run"},
    {"action_id": "hand_open_left", "mode": "execute"},
])
def test_request_body_is_strict(body):
    with pytest.raises(ValidationError):
        ManipulationRequest.model_validate(body)
    c, _ = client()
    with c:
        assert c.post("/api/robots/booster_t2/manipulation/request", json=body).status_code == 422


def test_a_request_for_a_robot_that_is_not_active_is_refused_by_the_guard():
    c, feed = client()
    with c:
        assert c.post("/api/robots/active/unitree_r1").status_code == 200
        assert code(request(c)) == (409, "ROBOT_COMMAND_TARGET_MISMATCH")
        assert motion_log(c) == []
    assert feed.published == []


def test_a_robot_switch_sends_no_manipulation_request():
    c, feed = client()
    with c:
        request(c, request_id="before")
        before = motion_log(c)
        assert c.post("/api/robots/active/unitree_r1").status_code == 200
        assert c.post("/api/robots/active/booster_t2").status_code == 200
        assert motion_log(c) == before and motion_log(c, "unitree_r1") == []
        assert manip(c).last_request.request_id == "before"  # still the Booster's own
    assert feed.published == []


# ---- simulate through a software path double (no robot has one) ------------------------------------------------


def test_simulate_through_a_path_that_offers_it():
    path = FakeManipulatorPath()
    c, _ = client(booster=ManipulatingBooster(path))
    with c:
        snap = manip(c)
        assert {a.id for a in snap.actions} == {"hand_open_left", "hand_close_left", "hand_grasp_left"}  # not mode_damping
        assert snap.commands.modes == [MotionMode.DRY_RUN, MotionMode.SIMULATE] and "no_simulation" not in {i.code for i in snap.issues}
        record = request(c, mode="simulate", request_id="sim-1").json()
        assert (record["state"], record["backend"], record["physical"]) == ("ACCEPTED", "simulation", False)
        assert path.dispatched == [("hand_open_left", MotionMode.SIMULATE)]
        # Same request id again: the same request, nothing dispatched twice (Stage 18 identity).
        assert request(c, mode="simulate", request_id="sim-1").json()["seq"] == record["seq"]
        assert code(request(c, mode="physical")) == (409, "COMMAND_DISABLED")
        assert code(request(c, action_id="mode_damping")) == (404, "NOT_FOUND")
    assert path.dispatched == [("hand_open_left", MotionMode.SIMULATE)]


def test_a_result_naming_another_robot_is_refused():
    path = FakeManipulatorPath()
    path.report_robot = "unitree_r1"
    c, _ = client(booster=ManipulatingBooster(path))
    with c:
        r = request(c, mode="simulate")
        assert code(r) == (503, "CAPABILITY_UNAVAILABLE") and r.json()["detail"]["details"]["served"] == "unitree_r1"


# ---- perception dependency --------------------------------------------------------------------------------------


def test_no_perception_source_means_no_targets():
    c, _ = client()
    with c:
        booster, unitree = manip(c), manip(c, "unitree_r1")
    assert booster.targets.state == SensorState.NOT_REPORTED and booster.targets.values is None
    assert not booster.perception.available and "No object source" in booster.targets.reason
    assert unitree.targets.state == SensorState.UNSUPPORTED and unitree.targets.values is None


def test_targets_come_from_common_perception_detections():
    c, _ = client(booster=PerceivingBooster(perception_source=scenario("one_detection")))
    with c:
        snap = manip(c)
    assert snap.perception.available and snap.targets.state == SensorState.LIVE and snap.targets.origin == SensorOrigin.MOCK
    [target] = snap.targets.values.targets
    assert (target.id, target.label, target.confidence, target.source) == ("1", "person", 0.5, "fixture:/perception/frame")
    assert target.pose is None and target.bbox is not None  # a 2D detection carries no pose: none invented
    assert "class_id" not in target.model_dump_json()  # detector internals stay in perception


def test_stale_perception_gives_stale_targets():
    c, _ = client(booster=PerceivingBooster(perception_source=scenario("stale_frame")))
    with c:
        snap = manip(c)
    assert snap.targets.state == SensorState.STALE and snap.targets.freshness.stale


# ---- model honesty ---------------------------------------------------------------------------------------------


def _base(**changes):
    return {**no_manipulation_snapshot("booster_t2", "unsupported", "none", None).model_dump(), **changes}


def test_unsupported_robot_cannot_offer_controls():
    action = ManipulationAction(id="x", label="X", kind="open", effector="hand", availability="DRY_RUN",
                                availability_detail="", modes=[MotionMode.DRY_RUN])
    with pytest.raises(ValidationError):
        ManipulationSnapshot.model_validate(_base(actions=[action.model_dump()]))
    with pytest.raises(ValidationError):
        ManipulationSnapshot.model_validate(_base(commands={"supported": True, "modes": ["dry_run"], "detail": ""}))
    with pytest.raises(ValidationError):
        ManipulationSnapshot.model_validate(_base(supported=True))


def test_common_action_model_has_no_robot_specific_fields():
    fields = set(ManipulationAction.model_fields)
    assert not fields & {"sdk_call", "t2_support", "section", "fsm_id", "api_id", "task_id", "joint", "joints", "motor"}
    c, _ = client()
    with c:
        action = next(a for a in manip(c).actions if a.id == "hand_open_left")
    assert action.extensions["sdk_call"].startswith("ControlDexterousHand")  # Booster facts stay in extensions


# ---- architecture --------------------------------------------------------------------------------------------------

COMMON = ("models/manipulation.py", "robots/manipulation.py", "services/manipulation_service.py")
ROBOT_SIDE = ("robots/booster_t2/manipulation.py", "robots/unitree_r1/manipulation.py")
VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "unitree_r1.", "booster_t2_actions", "cyclonedds")


def _imports(rel):
    tree = ast.parse((APP / rel).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            yield from (a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            yield node.module


def test_manipulation_code_imports_no_vendor_sdk_or_perception_implementation():
    for rel in COMMON + ROBOT_SIDE:
        for name in _imports(rel):
            assert not name.startswith(VENDOR), f"{rel} imports {name}"
            assert name not in ("app.robots.perception", "app.robots.booster_t2.perception"), f"{rel} imports {name}"
    for rel in COMMON:
        assert not [n for n in _imports(rel) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1"))], rel


def test_no_low_level_arm_command_path():
    """No joint / motor / Cartesian / trajectory command, IK or controller in manipulation code."""
    banned = ("LowCmd", "lowcmd", "set_joint", "joint_command", "motor_cmd", "arm_sdk", "inverse_kinematics", "solve_ik",
              "trajectory_planner", "servo", "ExecuteAction", "StopCustomAction", "MoveHandEndEffector(")
    for rel in COMMON + ROBOT_SIDE:
        code_only = "\n".join(line for line in (APP / rel).read_text(encoding="utf-8").splitlines() if not line.strip().startswith("#"))
        tree = ast.parse(code_only)
        names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
        calls = {getattr(n.func, "attr", getattr(n.func, "id", "")) for n in ast.walk(tree) if isinstance(n, ast.Call)}
        assert not [b for b in banned if b in names | calls], rel
