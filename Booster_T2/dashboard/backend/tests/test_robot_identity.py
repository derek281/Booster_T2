"""Stage 05.02 / 05.03: source robot identity on robot-specific payloads.

robot_id names the robot that PRODUCED the data (the feed / catalog), never
the active selection. Global payloads (health, logs, registry) stay global.
"""

import sys

import pytest
from pydantic import ValidationError

from app.config.settings import Settings
from app.models.status import SCHEMA_VERSION, DashboardSnapshot
from app.robots.identity import RobotIdentityError, source_robot_id
from app.robots.booster_t2.status_service import StatusService

WS = "ws://127.0.0.1:8000/ws/telemetry"

# Top-level DashboardSnapshot keys before Stage 05: the change must be additive.
PRE_STAGE05_SNAPSHOT_KEYS = {
    "schema_version", "source", "server_time", "backend", "connections", "robot", "bridge",
    "teleop", "robot_state", "capabilities", "health", "alerts", "limits",
}


# ---- 05.02 live snapshot + WebSocket -------------------------------------------------


def test_snapshot_names_its_source_robot(mock_client, ros_client):
    for client in (mock_client, ros_client):
        snap = client.get("/api/status").json()
        assert snap["robot_id"] == "booster_t2"
        assert snap["schema_version"] == SCHEMA_VERSION == 2


def test_snapshot_change_is_additive(ros_client):
    assert set(ros_client.get("/api/status").json()) == PRE_STAGE05_SNAPSHOT_KEYS | {"robot_id"}


def test_websocket_hello_and_snapshot_carry_robot_identity(mock_client):
    with mock_client.websocket_connect(WS) as ws:
        hello = ws.receive_json()
        assert hello["type"] == "hello"
        assert hello["data"] == {"schema_version": 2, "source": "MOCK", "robot_id": "booster_t2"}
        for _ in range(5):
            msg = ws.receive_json()
            if msg["type"] == "snapshot":
                assert msg["data"]["robot_id"] == "booster_t2"
                break
        else:
            pytest.fail("no snapshot received")


def test_robot_id_survives_serialization(ros_client):
    raw = ros_client.get("/api/status").text
    assert DashboardSnapshot.model_validate_json(raw).robot_id == "booster_t2"


def test_active_robot_cannot_relabel_booster_telemetry(mismatch_client):
    """Active robot is Unitree R1, but the data is still Booster's: say so."""
    assert mismatch_client.get("/api/status").json()["robot_id"] == "booster_t2"
    with mismatch_client.websocket_connect(WS) as ws:
        assert ws.receive_json()["data"]["robot_id"] == "booster_t2"


def test_missing_or_unknown_producer_identity_fails():
    class NoIdentityFeed:
        cache = None

    class UnknownRobotFeed:
        robot_id = "asimov"

    with pytest.raises(RobotIdentityError):
        source_robot_id(NoIdentityFeed())
    with pytest.raises(RobotIdentityError):
        StatusService(Settings(mock_mode=True), NoIdentityFeed())  # type: ignore[arg-type]
    with pytest.raises(RobotIdentityError):
        StatusService(Settings(mock_mode=True), UnknownRobotFeed())  # type: ignore[arg-type]


def test_snapshot_model_requires_robot_id(ros_client):
    data = ros_client.get("/api/status").json()
    del data["robot_id"]
    with pytest.raises(ValidationError):
        DashboardSnapshot.model_validate(data)
    with pytest.raises(ValidationError):
        DashboardSnapshot.model_validate({**data, "robot_id": "asimov"})


# ---- 05.03 REST payloads ---------------------------------------------------------------


def _robot_specific(client):
    """Every robot-specific REST read (no commands), as returned by the API."""
    return {
        "status": client.get("/api/status").json(),
        "teleop_status": client.get("/api/teleop/status").json(),
        "motions_catalog": client.get("/api/motions/catalog").json(),
        "ai_state": client.get("/api/ai/state").json(),
    }


def test_robot_specific_rest_payloads_name_booster(ros_client):
    for name, body in _robot_specific(ros_client).items():
        assert body["robot_id"] == "booster_t2", name
    caps = ros_client.get("/api/capabilities").json()
    assert caps and all(c["robot_id"] == "booster_t2" for c in caps)


def test_command_results_and_motion_records_name_their_robot(ros_client):
    assert ros_client.post("/api/teleop/stop").json()["robot_id"] == "booster_t2"
    action = ros_client.get("/api/motions/catalog").json()["actions"][0]["id"]
    record = ros_client.post(f"/api/motions/{action}/request", json={"mode": "dry_run"}).json()
    assert record["robot_id"] == "booster_t2"
    log = ros_client.get("/api/motions/log").json()
    assert log and all(r["robot_id"] == "booster_t2" for r in log)


def test_config_scopes_identity_to_the_feed_robot_only(ros_client):
    cfg = ros_client.get("/api/config").json()
    assert cfg["feed_robot_id"] == "booster_t2"
    assert "robot_id" not in cfg  # the object is mixed: no whole-object identity
    assert cfg["identity"]["robot_model"] == "Booster T2"


def test_global_payloads_stay_global(ros_client):
    assert "robot_id" not in ros_client.get("/api/health").json()
    logs = ros_client.get("/api/logs").json()
    # Stage 30: the log route stays global; each entry names its own robot explicitly, or none (a global entry).
    assert logs and all(e["robot_id"] in (None, "booster_t2", "unitree_r1") for e in logs)
    assert any(e["robot_id"] is None for e in logs)
    for robot in ros_client.get("/api/robots").json():
        assert "robot_id" not in robot  # a registry entry's identity is its id


def test_rest_identity_is_not_copied_from_the_active_robot(mismatch_client):
    for name, body in _robot_specific(mismatch_client).items():
        assert body["robot_id"] == "booster_t2", name
    assert mismatch_client.get("/api/config").json()["feed_robot_id"] == "booster_t2"
    assert all(c["robot_id"] == "booster_t2" for c in mismatch_client.get("/api/capabilities").json())


def test_existing_fields_are_unchanged_besides_robot_id(ros_client):
    teleop = ros_client.get("/api/teleop/status").json()
    snap_teleop = ros_client.get("/api/status").json()["teleop"]
    assert {k: v for k, v in teleop.items() if k not in ("robot_id", "freshness")} == {
        k: v for k, v in snap_teleop.items() if k != "freshness"
    }
    assert set(ros_client.get("/api/ai/state").json()) == {
        "robot_id", "source", "subtitle_topic", "messages", "last_message_age_s",
        "entries", "control_available", "control_detail",
    }


def test_identity_paths_load_no_robot_runtime_or_sdk(mismatch_client):
    _robot_specific(mismatch_client)
    mismatch_client.get("/api/capabilities")
    mismatch_client.get("/api/config")
    assert "unitree_r1.robot" not in sys.modules
    assert not any(m.split(".")[0] == "unitree_sdk2py" for m in sys.modules)
    assert not any(m.split(".")[0].startswith("booster_robotics_sdk") for m in sys.modules)
