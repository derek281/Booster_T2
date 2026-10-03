"""Motion catalog integrity, drift against the C++ catalog, dry-run API."""

import json
import subprocess
from pathlib import Path

import pytest

from app.robots.booster_t2.motion_catalog import CATEGORIES, CPP_STATE_TO_SUPPORT, MOTION_CATALOG

CPP_CATALOG_TOOL = Path(__file__).resolve().parents[3] / "build" / "booster_extended_action_catalog"


def test_catalog_integrity():
    ids = [a.id for a in MOTION_CATALOG]
    assert len(ids) == len(set(ids)), "duplicate action ids"
    keys = {k for k, _ in CATEGORIES}
    assert {a.category for a in MOTION_CATALOG} <= keys
    for key in keys:
        assert any(a.category == key for a in MOTION_CATALOG), f"empty category {key}"
    for a in MOTION_CATALOG:
        assert a.sdk_call and a.section and a.description


@pytest.mark.skipif(not CPP_CATALOG_TOOL.exists(), reason="C++ catalog tool not built")
def test_support_states_match_cpp_catalog():
    """The dashboard must not claim more (or less) T2 support than Section 24."""
    out = subprocess.run([str(CPP_CATALOG_TOOL), "--json"], capture_output=True, text=True, timeout=30, check=True)
    cpp = {row["action"]: row["state"] for row in json.loads(out.stdout)}
    checked = 0
    for action in MOTION_CATALOG:
        if action.catalog_key is None:
            continue
        assert action.catalog_key in cpp, f"{action.id}: {action.catalog_key} missing from C++ catalog"
        assert CPP_STATE_TO_SUPPORT[cpp[action.catalog_key]] == action.support, action.id
        checked += 1
    assert checked >= 20


def test_catalog_endpoint(mock_client):
    body = mock_client.get("/api/motions/catalog").json()
    assert body["execution"] == {"dry_run": True, "software_execution": True, "simulation": True, "real_adapter": True,
                                 "physical_execution": False, "cancel": False, "detail": body["execution"]["detail"]}
    assert [c["key"] for c in body["categories"]][0] == "posture"
    by_id = {a["id"]: a for a in body["actions"]}
    assert by_id["wave_hand"]["availability"] == "DRY_RUN"
    assert by_id["dance"]["availability"] == "UNAVAILABLE"
    assert by_id["shoot"]["availability"] == "TEST_LATER"
    assert by_id["traj_load"]["availability"] == "NOT_CONFIGURED"
    assert by_id["mode_damping"]["hazard"]


def test_dry_run_supported_action(mock_client):
    r = mock_client.post("/api/motions/wave_hand/request", json={"mode": "dry_run"})
    assert r.status_code == 200
    rec = r.json()
    assert rec["state"] == "VALIDATED"
    assert "Nothing was sent" in rec["message"]
    names = [c["name"] for c in rec["checks"]]
    assert names[0] == "T2 support" and "Execution path" in names
    assert rec["source"] == "MOCK"


def test_dry_run_unsupported_action_is_rejected(mock_client):
    rec = mock_client.post("/api/motions/lion_dance/request").json()
    assert rec["state"] == "REJECTED"
    assert rec["checks"][0]["ok"] is False


def test_hazard_and_requirement_reported(mock_client):
    damping = mock_client.post("/api/motions/mode_damping/request").json()
    assert any(c["name"] == "Hazard" for c in damping["checks"])
    gripper = mock_client.post("/api/motions/gripper_open_left/request").json()
    assert any(c["name"] == "Requirement" and "not verified" in c["detail"] for c in gripper["checks"])


def test_physical_mode_is_refused(mock_client):
    r = mock_client.post("/api/motions/wave_hand/request", json={"mode": "physical"})
    assert r.status_code == 409
    assert r.json()["detail"]["code"] == "COMMAND_DISABLED"
    assert r.json()["detail"]["message"].startswith("Physical execution disabled:")


def test_unknown_action_404(mock_client):
    assert mock_client.post("/api/motions/backflip/request").status_code == 404


def test_log_newest_first(mock_client):
    mock_client.post("/api/motions/wave_hand/request")
    mock_client.post("/api/motions/handshake/request")
    log = mock_client.get("/api/motions/log").json()
    assert [r["action_id"] for r in log[:2]] == ["handshake", "wave_hand"]
    events = mock_client.get("/api/logs", params={"subsystem": "motions"}).json()
    assert any(e["message"].startswith("booster_t2 dry_run Handshake (booster_t2-") and e["message"].endswith(": VALIDATED") for e in events)


def test_ros_mode_without_robot_reports_link(ros_client):
    rec = ros_client.post("/api/motions/wave_hand/request").json()
    link = next(c for c in rec["checks"] if c["name"] == "Robot link")
    assert link["ok"] is False and "DISCONNECTED" in link["detail"]
    mode = next(c for c in rec["checks"] if c["name"] == "Robot mode")
    assert mode["detail"].startswith("Unknown")


def test_custom_grasp_needs_a_valid_closure(mock_client):
    ok = mock_client.post("/api/motions/hand_grasp_left/request", json={"mode": "dry_run", "closure": 0.4}).json()
    assert ok["state"] == "VALIDATED" and ok["closure"] == 0.4
    assert ok["label"] == "Custom Grasp Left Hand (0.40)"
    assert next(c for c in ok["checks"] if c["name"] == "Closure")["ok"] is True
    for bad in ({"mode": "dry_run"}, {"mode": "dry_run", "closure": 1.5}, {"mode": "dry_run", "closure": -0.1}):
        rec = mock_client.post("/api/motions/hand_grasp_right/request", json=bad).json()
        assert rec["state"] == "REJECTED" and rec["closure"] is None, bad


def test_closure_is_ignored_for_actions_without_parameters(mock_client):
    rec = mock_client.post("/api/motions/hand_open_left/request", json={"mode": "dry_run", "closure": 0.7}).json()
    assert rec["state"] == "VALIDATED" and rec["closure"] is None
    catalog = mock_client.get("/api/motions/catalog").json()
    params = {a["id"]: a["param"] for a in catalog["actions"] if a["param"]}
    assert params == {"hand_grasp_left": "closure", "hand_grasp_right": "closure"}
