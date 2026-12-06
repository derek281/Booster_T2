"""Stage 16: robot-neutral motion model, common motion service, execution boundary.

The common motion model names no robot; Booster facts travel in
``extensions``. Every motion read and request goes through
``MotionRequests`` -> RobotScope -> the robot's MotionPath. Booster has no
action execution authority the dashboard can reach (Stage 16 audit), so a dry
run is validated and recorded (VALIDATED / REJECTED) and an execute request is
refused after the command guard; physical execution stays disabled.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionStatusResponse
from app.models.status import Link, LinkState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.motion_catalog import BY_ID
from app.robots.booster_t2.motion_service import MotionService
from app.robots.registry import RobotRegistry
from tests.conftest import LOCAL, FakeRosFeed
from tests.test_common_api import _client, _error, _no_unitree_runtime
from tests.test_runtime_manager import _robot_topics_live, unitree
from tests.unitree_contract import RecordingLoader

APP = Path(__file__).resolve().parents[1] / "app"
ACTION = "wave_hand"
EXECUTE = {"mode": "physical"}


def url(robot_id: str, suffix: str) -> str:
    return f"/api/robots/{robot_id}/motions/{suffix}"


def request(client, robot_id: str, action: str = ACTION, body: dict | None = None):
    return client.post(url(robot_id, f"{action}/request"), json=body or {"mode": "dry_run"})


# ---- robot-neutral model -----------------------------------------------------------------------


def test_common_motion_descriptor_requires_no_robot_specific_field():
    required = {name for name, f in MotionActionModel.model_fields.items() if f.is_required()}
    assert required == {"id", "label", "category", "group", "description", "availability", "availability_detail"}
    for model in (MotionActionModel, MotionCatalogResponse, MotionStatusResponse):
        assert not {"support", "sdk_call", "section"} & set(model.model_fields), model
    # Another robot's action needs nothing Booster-specific.
    MotionActionModel(id="wave", label="Wave", category="gesture", group="Greeting", description="",
                      availability="DRY_RUN", availability_detail="validated only")


def test_booster_metadata_stays_available_as_extensions(ros_client):
    actions = {a["id"]: a for a in ros_client.get(url("booster_t2", "catalog")).json()["actions"]}
    wave, source = actions[ACTION], BY_ID[ACTION]
    assert wave["extensions"] == {"t2_support": source.support.value, "sdk_call": source.sdk_call, "section": source.section}
    assert not {"support", "sdk_call", "section"} & set(wave)


def test_common_motion_code_names_no_robot_or_sdk():
    banned = re.compile(r"booster|unitree|t2|sdk|ros|r1robot|b1loco", re.IGNORECASE)
    for module in ("services/motion_requests.py", "models/motions.py"):
        tree = ast.parse((APP / module).read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                assert not (node.module or "").startswith("app.robots"), (module, node.module)
            if isinstance(node, ast.ClassDef | ast.FunctionDef | ast.AnnAssign):
                name = node.name if not isinstance(node, ast.AnnAssign) else ast.unparse(node.target)
                assert not banned.search(name), (module, name)


# ---- dry run (unchanged) and execute (refused) -------------------------------------------------


def test_booster_dry_run_is_unchanged_and_terminal(ros_client, ros_feed):
    record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-16"}).json()
    assert record["state"] == "VALIDATED" and record["accepted"] is True and record["mode"] == "dry_run"
    assert record["message"] == "Validated only. Nothing was sent to the robot."
    assert [c["name"] for c in record["checks"]][0] == "T2 support" and record["checks"][-1]["name"] == "Execution path"
    assert record["finished_at"] == record["requested_at"]  # validation is synchronous
    assert ros_feed.published == []


def test_validation_failure_is_a_normalized_rejected_record(ros_client):
    rejected = request(ros_client, "booster_t2", "dance").json()  # catalog: not supported on T2
    assert rejected["state"] == "REJECTED" and rejected["accepted"] is False and rejected["finished_at"]
    assert rejected["message"].startswith("Rejected:")
    grasp = request(ros_client, "booster_t2", "hand_grasp_left", {"mode": "dry_run", "closure": 3}).json()
    assert grasp["state"] == "REJECTED" and grasp["closure"] is None


def test_physical_is_dispatched_to_the_robot_path_and_refused_there(live_ros_client, ros_feed, monkeypatch):
    modes = []
    original = MotionService.request
    monkeypatch.setattr(MotionService, "request", lambda self, a, mode, **k: modes.append(mode.value) or original(self, a, mode, **k))
    detail = _error(request(live_ros_client, "booster_t2", body=EXECUTE), "COMMAND_DISABLED")
    assert modes == ["physical"]  # the common service dispatched; the Booster path decided
    assert detail["details"]["reason"] == "physical_execution_disabled"
    assert detail["details"]["hardware_acceptance"] == "NOT_ACCEPTED" and detail["details"]["physical_backend_configured"] is False
    assert {"backend_configured", "policy_enabled", "hardware_accepted"} <= set(detail["details"]["missing"])
    assert live_ros_client.get(url("booster_t2", "log")).json() == []  # nothing recorded
    assert ros_feed.published == []  # nothing sent


def test_physical_execution_stays_disabled_everywhere(ros_client):
    facts = {"dry_run": True, "software_execution": True, "simulation": True, "real_adapter": True,
             "physical_execution": False, "cancel": False}
    execution = ros_client.get(url("booster_t2", "catalog")).json()["execution"]
    assert {k: execution[k] for k in facts} == facts
    assert ros_client.get(url("booster_t2", "status")).json()["execution"] == execution
    assert ros_client.get("/api/config").json()["execution"]["physical_execution_enabled"] is False
    assert ros_client.get("/api/robots/booster_t2/runtime").json()["physical_commands_enabled"] is False


def test_unknown_action_is_404_in_both_modes(live_ros_client):
    for body in ({"mode": "dry_run"}, EXECUTE):
        assert _error(request(live_ros_client, "booster_t2", "backflip", body), "NOT_FOUND")["details"] == {"action_id": "backflip"}


# ---- explicit robot and guards ------------------------------------------------------------------


def test_active_is_never_an_execute_or_dry_run_target(ros_client):
    for body in ({"mode": "dry_run"}, EXECUTE):
        _error(request(ros_client, "active", body=body), "EXPLICIT_ROBOT_REQUIRED")
    assert ros_client.get(url("active", "status")).json()["robot_id"] == "booster_t2"  # reads may


def test_the_stage10_guard_runs_before_the_execution_refusal(ros_client, ros_feed):
    _robot_topics_live(ros_feed)
    ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
    detail = _error(request(ros_client, "booster_t2", body=EXECUTE), "RUNTIME_UNAVAILABLE")
    assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"}


def test_failed_runtime_refuses_execute():
    class BrokenFeed(FakeRosFeed):
        async def start(self):
            raise OSError("socket exploded")

    app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False)
    with TestClient(app, **LOCAL) as client:
        assert _error(request(client, "booster_t2", body=EXECUTE), "RUNTIME_UNAVAILABLE")["details"]["runtime_state"] == "FAILED"


# ---- status and request ids ------------------------------------------------------------------------


def test_status_is_normalized_and_linked_by_request_id(ros_client, ros_feed):
    empty = ros_client.get(url("booster_t2", "status")).json()
    assert empty["robot_id"] == "booster_t2" and empty["active"] is None and empty["last"] is None
    assert empty["robot_reported"] == {"actions": [], "received": False, "stale": True, "detail": empty["robot_reported"]["detail"]}
    _robot_topics_live(ros_feed)  # /robot_states received: the robot's own report
    record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-42"}).json()
    status = ros_client.get(url("booster_t2", "status")).json()
    assert status["last"] == record and status["last"]["request_id"] == "op-42"
    assert status["active"] is None  # a dry run is terminal when recorded: no active motion
    assert ros_client.get(url("booster_t2", "log")).json()[0]["request_id"] == "op-42"
    assert status["robot_reported"]["received"] is True and status["robot_reported"]["actions"] == []


def test_request_ids_are_always_set_and_robot_scoped(ros_client):
    ids = [request(ros_client, "booster_t2").json()["request_id"] for _ in range(2)]
    ids.append(ros_client.post(f"/api/motions/{ACTION}/request").json()["request_id"])  # legacy alias too
    assert all(i.startswith("booster_t2-") for i in ids) and len(set(ids)) == 3
    assert [r["request_id"] for r in ros_client.get(url("booster_t2", "log")).json()] == ids[::-1]


def test_cancel_is_not_offered_because_nothing_can_be_cancelled(ros_client):
    assert ros_client.get(url("booster_t2", "status")).json()["execution"]["cancel"] is False
    # Navigation cancel (Stage 26) is the robot's own; AI task cancel (Stage 28) stops orchestration, no motion.
    assert not [p for p in ros_client.get("/openapi.json").json()["paths"] if "cancel" in p and "/navigation/" not in p and "/ai/tasks/" not in p]


# ---- Unitree and isolation -----------------------------------------------------------------------


def test_unitree_motions_answer_without_a_runtime():
    """Stage 19: Unitree has its own motions path; reads build nothing, requests meet its own guard."""
    loader = RecordingLoader()
    adapter = unitree(loader)
    with _client(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), adapter])) as client:
        status = client.get(url("unitree_r1", "status")).json()
        assert status["robot_id"] == "unitree_r1" and status["active"] is None and status["robot_reported"] is None
        assert [p["name"] for p in status["prerequisites"]] == ["Commands enabled", "Initialized", "Armed", "Accepted posture"]
        assert [p["ok"] for p in status["prerequisites"]] == [False, False, False, None]  # never faked as met
        for response in (request(client, "unitree_r1", body=EXECUTE), request(client, "unitree_r1", "wave_hand_continuous")):
            _error(response, "ROBOT_COMMAND_TARGET_MISMATCH")  # Booster is the active robot
        _no_unitree_runtime(client)
        assert client.get(url("booster_t2", "log")).json() == []
    assert loader.calls == [] and adapter.runtime_loaded is False


def test_motion_state_and_requests_stay_with_their_robot(two_robots):
    client, feed = two_robots
    record = request(client, "booster_t2", body={"mode": "dry_run", "request_id": "a-1"}).json()
    assert client.post("/api/robots/active/unitree_r1").status_code == 200
    # Booster requests after the switch are refused, never redirected.
    _error(request(client, "booster_t2", body=EXECUTE), "ROBOT_COMMAND_TARGET_MISMATCH")
    # Unitree has no motion path of its own: its status and requests are refused, never Booster's.
    for response in (client.get(url("unitree_r1", "status")), request(client, "unitree_r1", body=EXECUTE)):
        _error(response, "CAPABILITY_UNAVAILABLE")
        assert "a-1" not in response.text
    # Booster's last request still belongs to Booster: nothing moved, nothing cancelled.
    assert client.get(url("booster_t2", "status")).json()["last"] == record
    assert feed.published == []


@pytest.mark.parametrize("mode", ["dry_run", "simulate", "physical"])
def test_unknown_robot_is_a_common_404(ros_client, mode):
    _error(request(ros_client, "robot_x", body={"mode": mode}), "ROBOT_NOT_FOUND")
    _error(ros_client.get(url("robot_x", "status")), "ROBOT_NOT_FOUND")
