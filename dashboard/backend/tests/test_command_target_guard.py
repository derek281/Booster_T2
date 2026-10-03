"""Stage 05.05: command target isolation (gap G23).

A command path serves one robot. While another robot is active, its commands
are refused with 409 before any side effect: nothing is published, no motion
is validated or recorded, the active robot is unchanged, and no runtime or
SDK is loaded. The mismatch is produced with a test-only active-robot source
(conftest.FixedActiveRegistry); the real registry still refuses Unitree R1.
"""

import sys

import pytest

from app.config.settings import Settings
from app.models.api import CmdVelRequest
from app.robots.registry import RobotRegistry
from app.services.command_guard import MISMATCH_CODE, CommandTargetMismatch
from app.services.log_service import LogService
from app.robots.booster_t2.teleop_service import TeleopService
from tests.conftest import FakeRosFeed, FixedActiveRegistry

TELEOP_COMMANDS = [
    ("/api/teleop/cmd-vel", {"vx": 0.1, "vy": 0.0, "vyaw": 0.0}),
    ("/api/teleop/deadman", {"held": True}),
    ("/api/teleop/execute-request", {"requested": True}),
    ("/api/teleop/stop", None),
]


def _first_action(client) -> str:
    return client.get("/api/motions/catalog").json()["actions"][0]["id"]


# ---- Booster active: unchanged behaviour -------------------------------------------------


def test_booster_teleop_unchanged_when_booster_is_active(live_ros_client, ros_feed):
    assert live_ros_client.app.state.services.registry.active().id == "booster_t2"
    for path, body in TELEOP_COMMANDS:
        response = live_ros_client.post(path, json=body) if body else live_ros_client.post(path)
        assert response.status_code == 200, path
        assert response.json()["forwarded"] is True
    assert [p[0] for p in ros_feed.published] == [
        "cmd_vel", "deadman", "execute", "cmd_vel", "deadman", "execute",
    ]


def test_booster_motion_dry_run_unchanged_when_booster_is_active(ros_client):
    action = _first_action(ros_client)
    response = ros_client.post(f"/api/motions/{action}/request", json={"mode": "dry_run"})
    assert response.status_code == 200
    assert len(ros_client.get("/api/motions/log").json()) == 1


# ---- active robot != command robot ----------------------------------------------------------


@pytest.mark.parametrize("path,body", TELEOP_COMMANDS)
def test_teleop_mismatch_is_rejected_without_side_effects(mismatch_client, mismatch_feed, path, body):
    response = mismatch_client.post(path, json=body) if body else mismatch_client.post(path)
    assert response.status_code == 409
    detail = response.json()["detail"]
    assert detail["code"] == MISMATCH_CODE
    assert detail["robot_id"] == "booster_t2"  # the command's robot (Stage 06 error body)
    assert detail["details"]["active_robot_id"] == "unitree_r1"
    assert detail["details"]["command_robot_id"] == "booster_t2"
    assert mismatch_feed.published == []


def test_motion_mismatch_is_rejected_without_side_effects(mismatch_client):
    action = _first_action(mismatch_client)
    for mode in ("dry_run", "simulate", "physical"):
        response = mismatch_client.post(f"/api/motions/{action}/request", json={"mode": mode})
        assert response.status_code == 409
        assert response.json()["detail"]["code"] == MISMATCH_CODE
    assert mismatch_client.get("/api/motions/log").json() == []


def test_rejection_is_logged_and_reads_still_work(mismatch_client):
    mismatch_client.post("/api/teleop/stop")
    logs = mismatch_client.get("/api/logs", params={"search": "refused"}).json()
    assert any("unitree_r1" in e["message"] and "booster_t2" in e["message"] for e in logs)
    assert mismatch_client.get("/api/motions/catalog").status_code == 200
    assert mismatch_client.get("/api/teleop/status").status_code == 200


def test_rejection_does_not_change_the_active_robot(mismatch_client):
    registry = mismatch_client.app.state.services.registry
    before = registry.active().id
    mismatch_client.post("/api/teleop/cmd-vel", json={"vx": 0.1})
    mismatch_client.post(f"/api/motions/{_first_action(mismatch_client)}/request", json={"mode": "dry_run"})
    assert registry.active().id == before == "unitree_r1"
    # A real registry selects Unitree R1 since Stage 19 (motions path); selection is metadata only.
    real = RobotRegistry()
    assert real.select("booster_t2").id == "booster_t2"
    assert real.select("unitree_r1").id == "unitree_r1"


def test_guard_runs_in_the_service_before_publishing():
    feed = FakeRosFeed()
    service = TeleopService(Settings(mock_mode=False), feed, LogService(50), FixedActiveRegistry("unitree_r1"))
    with pytest.raises(CommandTargetMismatch):
        service.cmd_vel(CmdVelRequest(vx=0.1))
    with pytest.raises(CommandTargetMismatch):
        service.stop()
    assert feed.published == []


def test_deadman_lease_release_is_not_blocked_by_the_guard():
    """The lease is a safety release, not an operator command."""
    feed = FakeRosFeed()
    settings = Settings(mock_mode=False)
    service = TeleopService(settings, feed, LogService(50), FixedActiveRegistry("booster_t2"))
    service.deadman(True)
    service._registry = FixedActiveRegistry("unitree_r1")  # robot changed mid-session
    service._deadman_refreshed = 0.0  # lease long expired
    service.enforce_deadman_lease()
    assert feed.published[-1] == ("deadman", False)


def test_guard_paths_load_no_robot_runtime_or_sdk(mismatch_client):
    for path, body in TELEOP_COMMANDS:
        mismatch_client.post(path, json=body) if body else mismatch_client.post(path)
    unitree = mismatch_client.app.state.services.registry.adapter("unitree_r1")
    assert unitree.runtime_loaded is False
    assert unitree.command_execution_enabled is False
    assert "unitree_r1.robot" not in sys.modules
    assert not any(m.split(".")[0] == "unitree_sdk2py" for m in sys.modules)
