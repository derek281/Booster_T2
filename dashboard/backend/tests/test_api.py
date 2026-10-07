from app.robots.booster_t2.mock_feed import MOCK_BACKEND_NAME


def test_health(mock_client):
    body = mock_client.get("/api/health").json()
    assert body["status"] == "ok"
    assert body["mode"] == "MOCK"
    assert body["ros_link"] == "MOCK"


def test_mock_status_is_clearly_mock(mock_client):
    snap = mock_client.get("/api/status").json()
    assert snap["source"] == "MOCK"
    assert snap["connections"]["backend_ros"]["state"] == "MOCK"
    assert snap["connections"]["ros_robot"]["state"] == "MOCK"
    assert snap["robot"]["sdk"] == "MOCK"
    assert snap["bridge"]["backend_name"] == MOCK_BACKEND_NAME
    assert snap["robot"]["execution"] in {"DRY_RUN", "EXEC_REQUESTED"}
    assert any(a["message"].startswith("Mock mode") for a in snap["alerts"])
    assert len(snap["capabilities"]) == 11
    assert len(snap["health"]) == 8


def test_teleop_flow_in_mock(mock_client):
    assert mock_client.post("/api/teleop/deadman", json={"held": True}).status_code == 200
    r = mock_client.post("/api/teleop/cmd-vel", json={"vx": 0.08, "vy": 0.06, "vyaw": 0.15})
    assert r.status_code == 200 and r.json()["forwarded"] is True
    status = mock_client.get("/api/teleop/status").json()
    assert status["state"] == "DRY_RUN"
    assert status["command"] == {"vx": 0.08, "vy": 0.06, "vyaw": 0.15}
    assert status["dry_run_only"] is True
    assert mock_client.post("/api/teleop/stop").status_code == 200
    status = mock_client.get("/api/teleop/status").json()
    assert status["stop_required"] is True
    assert status["deadman"] is False


def test_cmd_vel_rejects_out_of_limit(mock_client):
    assert mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.0, "vy": -0.5, "vyaw": 1.0}).status_code == 200
    r = mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.01})
    assert r.status_code == 422
    assert r.json()["detail"]["code"] == "COMMAND_REJECTED"
    assert "vx" in r.json()["detail"]["message"]
    r = mock_client.post("/api/teleop/cmd-vel", json={"vyaw": -1.01})
    assert r.status_code == 422


def test_cmd_vel_rejects_non_finite(mock_client):
    r = mock_client.post(
        "/api/teleop/cmd-vel", content='{"vx": NaN}', headers={"Content-Type": "application/json"}
    )
    assert r.status_code == 422


def test_logs_and_config(mock_client):
    logs = mock_client.get("/api/logs").json()
    assert any("MOCK mode" in e["message"] for e in logs)
    mock_client.post("/api/teleop/cmd-vel", json={"vx": 2.01})
    warns = mock_client.get("/api/logs", params={"min_severity": "WARN", "subsystem": "teleop"}).json()
    assert any("rejected" in e["message"] for e in warns)
    cfg = mock_client.get("/api/config").json()
    assert cfg["mode"] == "MOCK"
    assert cfg["limits"] == {"vx_max": 2.0, "vy_max": 0.5, "vyaw_max": 1.0}
    assert cfg["teleop_defaults"] == {"vx": 0.08, "vy": 0.06, "vyaw": 0.15}
    assert cfg["identity"]["robot_model"] == "Booster T2"
    assert cfg["identity"]["workstation"]


def test_websocket_sends_hello_and_snapshot(mock_client):
    with mock_client.websocket_connect("ws://127.0.0.1:8000/ws/telemetry") as ws:
        hello = ws.receive_json()
        assert hello["type"] == "hello" and hello["data"]["source"] == "MOCK"
        types = set()
        for _ in range(3):
            types.add(ws.receive_json()["type"])
            if "snapshot" in types:
                break
        assert "snapshot" in types


# -- ROS mode (fake feed) ---------------------------------------------------


def test_ros_mode_without_data_does_not_invent_state(ros_client):
    snap = ros_client.get("/api/status").json()
    assert snap["source"] == "ROS"
    assert snap["robot"]["robot_mode"] is None
    assert snap["robot"]["sdk"] == "UNKNOWN"
    assert snap["robot"]["execution"] == "UNAVAILABLE"
    assert snap["robot"]["application_state"] == "UNKNOWN"
    assert snap["teleop"]["state"] == "UNAVAILABLE"
    assert snap["bridge"]["freshness"]["received"] is False
    assert any("No bridge status" in a["message"] for a in snap["alerts"])


def test_ros_mode_forwards_commands(live_ros_client, ros_feed):
    live_ros_client.post("/api/teleop/deadman", json={"held": True})
    live_ros_client.post("/api/teleop/cmd-vel", json={"vx": 0.08})
    live_ros_client.post("/api/teleop/stop")
    assert ros_feed.published[:2] == [("deadman", True), ("cmd_vel", 0.08, 0.0, 0.0)]
    assert ros_feed.published[2:] == [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)]


def test_ros_mode_unavailable_returns_503(ros_client, ros_feed):
    ros_feed.fail = True
    assert ros_client.post("/api/teleop/stop").status_code == 503


def test_deadman_lease_releases(live_ros_client, ros_feed):
    services = live_ros_client.app.state.services
    live_ros_client.post("/api/teleop/deadman", json={"held": True})
    services.teleop._deadman_refreshed -= 5.0
    services.teleop.enforce_deadman_lease()
    assert ros_feed.published[-1] == ("deadman", False)



def test_event_monitor_logs_recovery_as_info(ros_client):
    from app.models.status import Severity
    from app.services.log_service import LogService
    from app.services.telemetry_hub import EventMonitor

    logs = LogService(100)
    monitor = EventMonitor(logs)
    monitor._previous["backend_ros"] = "DISCONNECTED"
    monitor._previous["topic:bridge status"] = "FRESH"
    monitor.observe(ros_client.app.state.services.status.snapshot())
    entries = {(e.severity, e.message) for e in logs.query()}
    assert (Severity.INFO, "Backend<->ROS link: DISCONNECTED -> CONNECTED") in entries
    assert (Severity.WARN, "Topic bridge status: FRESH -> NO_DATA") in entries


def test_config_reports_network_topics_and_execution_facts(mock_client):
    cfg = mock_client.get("/api/config").json()
    assert cfg["network"]["host"] == "127.0.0.1" and cfg["network"]["local_only"] is True
    assert cfg["robot_topics"]["ai_subtitle"] == "/ai_subtitle"
    assert cfg["execution"]["physical_execution_enabled"] is False
    assert cfg["execution"]["motion_execution_path"] is True  # simulation through the Booster action interface
    assert cfg["stale_thresholds_ms"]["robot_state"] == 1000


def test_config_has_no_write_endpoint(mock_client):
    for method in ("post", "put", "patch", "delete"):
        assert getattr(mock_client, method)("/api/config").status_code == 405
