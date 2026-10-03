"""Stage 11: robot-neutral health and status (/api/health, /api/robots/{id}/health).

Booster states come from real translator output (FakeRosFeed + topic cache,
the same path as ROS mode); nothing here fakes the health derivation itself.
"""

from __future__ import annotations

import json

from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.status import Link, LinkState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
from tests.test_robot_state import SETTINGS, conv, low_state, put
from tests.test_translator import REAL_BRIDGE, REAL_TELEOP
from tests.unitree_contract import RecordingLoader

LEGACY_HEALTH_FIELDS = {"status", "version", "mode", "uptime_s", "ros_link"}


def _robot_topics(feed, age_s=0.0):
    put(feed.cache, SETTINGS.robot_topics.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}, age_s)
    put(feed.cache, SETTINGS.robot_topics.robot_states,
        {"current_mode": 1, "current_body_control": 2, "current_actions": []}, age_s)


def _bridge_topics(feed, age_s=0.0):
    """The real bridge and teleop status payloads (test_translator samples)."""
    put(feed.cache, SETTINGS.topics.bridge_status, json.loads(REAL_BRIDGE), age_s)
    put(feed.cache, SETTINGS.topics.teleop_status, json.loads(REAL_TELEOP), age_s)


def health(client, robot_id="booster_t2"):
    return client.get(f"/api/robots/{robot_id}/health").json()


def codes(snapshot):
    return {i["code"] for i in snapshot["issues"]}


# ---- Booster --------------------------------------------------------------------------------------


def test_booster_mock_is_connected_healthy_and_says_simulated(mock_client):
    h = health(mock_client)
    assert (h["status"], h["level"]) == ("CONNECTED", "HEALTHY")
    assert h["runtime"]["data_source"] == "MOCK" and h["runtime"]["execution_mode"] == "MOCK"
    assert h["runtime"]["physical_commands_enabled"] is False
    assert "DATA_SIMULATED" in codes(h)
    assert [hop["label"] for hop in h["runtime"]["hops"]] == ["Mock feed"]
    # Existing Booster subsystem health preserved under extensions.
    assert {s["key"] for s in h["extensions"]["subsystems"]} >= {"robot", "ros", "backend", "network", "sensors"}


def test_booster_ros_connected_and_fresh_is_healthy(ros_client, ros_feed):
    _robot_topics(ros_feed)
    _bridge_topics(ros_feed)
    h = health(ros_client)
    assert (h["status"], h["level"]) == ("CONNECTED", "HEALTHY"), h["issues"]
    assert [(x["label"], x["state"]) for x in h["runtime"]["hops"]] == [("ROS 2", "CONNECTED"), ("Robot", "CONNECTED")]
    assert h["runtime"]["telemetry"]["stale"] is False and h["runtime"]["transport_initialized"] is True


def test_stale_robot_telemetry_is_stale_not_error(ros_client, ros_feed):
    _bridge_topics(ros_feed)
    _robot_topics(ros_feed, age_s=10.0)
    h = health(ros_client)
    assert (h["status"], h["level"]) == ("STALE", "DEGRADED")
    assert h["runtime"]["telemetry"]["received"] and h["runtime"]["telemetry"]["stale"]
    assert h["runtime"]["telemetry"]["age_ms"] >= 10_000  # _ms age from the existing Freshness
    assert "TELEMETRY_STALE" in codes(h)


def test_partial_ros_graph_is_degraded(ros_client, ros_feed):
    _robot_topics(ros_feed)
    _bridge_topics(ros_feed)
    ros_feed.link = Link(state=LinkState.DEGRADED, detail="teleop node not publishing")
    h = health(ros_client)
    assert (h["status"], h["level"]) == ("DEGRADED", "DEGRADED")


def test_offline_is_not_error(ros_client, ros_feed):
    ros_feed.link = Link(state=LinkState.DISCONNECTED, detail="No booster_t2_ros_bridge publishers found")
    h = health(ros_client)
    assert (h["status"], h["level"]) == ("OFFLINE", "UNKNOWN")
    assert not any(i["severity"] in ("ERROR", "CRITICAL") for i in h["issues"])


def test_a_link_error_is_error_and_unhealthy(ros_client, ros_feed):
    ros_feed.link = Link(state=LinkState.ERROR, detail="rclpy unavailable")
    h = health(ros_client)
    assert (h["status"], h["level"]) == ("ERROR", "UNHEALTHY")


def test_a_failed_runtime_is_unhealthy_with_a_structured_issue():
    class BrokenFeed(FakeRosFeed):
        async def start(self):
            raise OSError("boom at 0x7f")

    app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False)
    with TestClient(app, **LOCAL) as client:
        h = health(client)
    assert (h["status"], h["level"]) == ("ERROR", "UNHEALTHY")
    issue = next(i for i in h["issues"] if i["code"] == "RUNTIME_FAILED")
    assert issue["severity"] == "ERROR" and "0x7f" not in issue["message"] and "Traceback" not in issue["message"]
    assert set(issue) == {"code", "severity", "message", "subsystem", "retryable", "timestamp"}


def test_unsupported_capabilities_do_not_make_a_robot_unhealthy(mock_client):
    h = health(mock_client)
    unsupported = {c["key"] for c in h["capabilities"] if c["support"] == "unsupported"}
    assert {"perception", "navigation", "audio", "ai"} <= unsupported
    assert h["level"] == "HEALTHY"
    assert not any(key in i["message"] for i in h["issues"] for key in unsupported)
    assert [c["key"] for c in h["capabilities"]] == [
        "telemetry", "teleop", "motions", "sensors", "perception", "navigation", "manipulation", "audio", "ai",
    ]


# ---- Unitree -----------------------------------------------------------------------------------------


def test_unitree_offline_with_missing_interface(mock_client):
    """Stage 19: Unitree is available (motions); its runtime is not loaded here, so it is offline."""
    h = health(mock_client, "unitree_r1")
    assert (h["status"], h["level"]) == ("OFFLINE", "UNKNOWN")
    assert h["runtime"]["runtime_state"] == "UNAVAILABLE" and h["runtime"]["connection_state"] == "OFFLINE"
    assert {"CAPABILITY_INTEGRATION_PENDING", "CAPABILITY_TEST_LATER", "INTERFACE_NOT_CONFIGURED"} <= codes(h)
    assert all(i["severity"] == "INFO" for i in h["issues"])  # pending is not a fault
    assert h["runtime"]["telemetry"] is None  # no fake telemetry
    assert h["extensions"]["physical_state_reception"] == "test_later"


def test_unitree_health_never_builds_the_runtime():
    loader = RecordingLoader()
    config = UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True)
    unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader))
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False,
                     registry=RobotRegistry([BoosterT2Adapter(), unitree]))
    with TestClient(app, **LOCAL) as client:
        h = health(client, "unitree_r1")
        client.get("/api/health")
    assert loader.calls == [] and not unitree.runtime_loaded
    assert h["runtime"]["runtime_state"] == "UNLOADED"
    assert "INTERFACE_NOT_CONFIGURED" not in codes(h) and {"CAPABILITY_INTEGRATION_PENDING", "RUNTIME_NOT_LOADED"} <= codes(h)


# ---- global / shell rule -------------------------------------------------------------------------------


def test_global_health_keeps_the_legacy_fields(mock_client):
    body = mock_client.get("/api/health").json()
    assert LEGACY_HEALTH_FIELDS <= set(body)
    assert (body["status"], body["mode"], body["ros_link"]) == ("ok", "MOCK", "MOCK")
    assert "robot_id" not in body  # still a global payload
    assert body["backend"]["level"] == "HEALTHY"


def test_global_level_is_the_active_robot_not_an_aggregate(mock_client):
    body = mock_client.get("/api/health").json()
    assert body["active_robot_id"] == "booster_t2" and body["runtime_owner_robot_id"] == "booster_t2"
    assert body["level"] == "HEALTHY"  # Unitree's UNKNOWN does not drag it down
    assert {r["robot_id"]: r["level"] for r in body["robots"]} == {"booster_t2": "HEALTHY", "unitree_r1": "UNKNOWN"}


def test_shell_status_follows_the_active_robot(mismatch_client):
    body = mismatch_client.get("/api/health").json()
    assert body["active_robot_id"] == "unitree_r1" and body["level"] == "UNKNOWN"
    active = next(r for r in body["robots"] if r["selected"])
    assert active["robot_id"] == "unitree_r1" and active["status"] == "OFFLINE"


def test_selector_states_match_the_robot_scoped_health(mock_client):
    body = mock_client.get("/api/health").json()
    for robot in body["robots"]:
        scoped = health(mock_client, robot["robot_id"])
        assert (robot["status"], robot["level"], robot["selectable"]) == (scoped["status"], scoped["level"], scoped["selectable"])


def test_no_cross_robot_health_leakage(mock_client):
    booster, unitree = health(mock_client), health(mock_client, "unitree_r1")
    assert booster["robot_id"] == booster["runtime"]["robot_id"] == "booster_t2"
    assert unitree["robot_id"] == unitree["runtime"]["robot_id"] == "unitree_r1"
    assert "DATA_SIMULATED" not in codes(unitree) and "subsystems" not in unitree["extensions"]
    assert not codes(booster) & {"INTEGRATION_PENDING", "INTERFACE_NOT_CONFIGURED", "RUNTIME_NOT_LOADED"}
    assert unitree["runtime"]["data_source"] is None and unitree["runtime"]["telemetry"] is None


def test_active_alias_reads_the_selected_robot(mismatch_client):
    assert health(mismatch_client, "active")["robot_id"] == "unitree_r1"
    assert mismatch_client.get("/api/robots/active/runtime").json()["robot_id"] == "unitree_r1"


def test_commands_unavailable_is_reported_for_the_active_robot_only():
    feed = FakeRosFeed()
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False,
                     registry=FixedActiveRegistry("booster_t2"))
    client = TestClient(app, **LOCAL)  # lifespan not run: the runtime is LOADED
    h = health(client)
    assert h["runtime"]["commands_enabled"] is False and "COMMANDS_UNAVAILABLE" in codes(h)
    assert json.dumps(h)  # serializable as sent
