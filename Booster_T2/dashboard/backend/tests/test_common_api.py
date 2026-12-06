"""Stage 06 common backend API contract.

Robot lookup, capability checks, canonical robot-scoped routes, the common
error body, the command outcome model, and the Unitree runtime boundary.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.api import CommandResult
from app.models.common import ERROR_STATUS, RETRYABLE_CODES, ApiErrorBody, CommandOutcome, ErrorCode
from app.models.motions import MotionRequestRecord
from app.models.robots import CAPABILITY_KEYS, RobotCapabilitySummary
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.capabilities import capability_support
from app.robots.identity import KNOWN_ROBOT_IDS
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant

API_DIR = Path(__file__).resolve().parents[1] / "app" / "api"
ERROR_KEYS = {"code", "message", "robot_id", "retryable", "details"}

READS = ["status", "capabilities", "telemetry", "teleop/status", "motions/catalog", "motions/log"]
COMMANDS = [
    ("teleop/cmd-vel", {"vx": 0.1}),
    ("teleop/deadman", {"held": True}),
    ("teleop/execute-request", {"requested": True}),
    ("teleop/stop", None),
    ("motions/wave_hand/request", {"mode": "dry_run"}),
]


def _post(client, url, body):
    return client.post(url, json=body) if body is not None else client.post(url)


def _error(response, code: str, status: int | None = None):
    """Assert the common error body and return it."""
    detail = response.json()["detail"]
    assert set(detail) == ERROR_KEYS, detail
    ApiErrorBody.model_validate(detail)
    assert detail["code"] == code, detail
    assert response.status_code == (status or ERROR_STATUS[ErrorCode(code)]), detail
    assert detail["retryable"] is (ErrorCode(code) in RETRYABLE_CODES)
    return detail


def _client(feed, registry_):
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry_)
    return TestClient(app, **LOCAL)


def _no_unitree_runtime(client):
    unitree = client.app.state.services.registry.adapter("unitree_r1")
    assert unitree.runtime_loaded is False
    assert unitree.command_execution_enabled is False
    assert "unitree_r1.robot" not in sys.modules
    assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules)
    assert not any(name.split(".")[0].startswith("booster_robotics_sdk") for name in sys.modules)


# ---- robot lookup -------------------------------------------------------------------------------


def test_lookup_resolves_registered_adapters_without_a_runtime(ros_client):
    scope = ros_client.app.state.services.robots
    assert isinstance(scope.resolve("booster_t2"), BoosterT2Adapter)
    assert isinstance(scope.resolve("unitree_r1"), UnitreeR1Adapter)
    assert scope.resolve("active", allow_active=True).descriptor.id == "booster_t2"
    assert ros_client.get("/api/robots/booster_t2").json()["id"] == "booster_t2"
    assert ros_client.get("/api/robots/unitree_r1").json()["integration_state"] == "available"  # Stage 19
    _no_unitree_runtime(ros_client)


@pytest.mark.parametrize("suffix", ["", *READS])
def test_unknown_robot_read_is_a_common_404(ros_client, suffix):
    detail = _error(ros_client.get(f"/api/robots/not_a_robot/{suffix}".rstrip("/")), "ROBOT_NOT_FOUND")
    assert detail["robot_id"] is None  # never guessed
    assert detail["details"] == {"robot_id": "not_a_robot"}


@pytest.mark.parametrize("suffix,body", COMMANDS)
def test_unknown_robot_command_is_a_common_404_without_side_effects(ros_client, ros_feed, suffix, body):
    _error(_post(ros_client, f"/api/robots/not_a_robot/{suffix}", body), "ROBOT_NOT_FOUND")
    assert ros_feed.published == []


def test_selecting_an_unknown_robot_is_a_common_404(ros_client):
    _error(ros_client.post("/api/robots/active/not_a_robot"), "ROBOT_NOT_FOUND")


# ---- integration pending ----------------------------------------------------------------------


def test_unitree_metadata_routes_work_without_a_runtime(ros_client):
    status = ros_client.get("/api/robots/unitree_r1/status").json()
    assert status["robot_id"] == "unitree_r1"
    # Stage 19: selectable for its motions path; telemetry and teleop are still pending.
    assert status["integration_state"] == "available"
    assert status["selectable"] is True and status["selected"] is False
    assert status["source"] is None
    assert {p["key"]: p["error_code"] for p in status["paths"]} == {
        "telemetry": "ROBOT_INTEGRATION_PENDING",
        "teleop": "ROBOT_INTEGRATION_PENDING",
        "motions": None,
        "navigation": "CAPABILITY_UNSUPPORTED",  # Stage 26: no navigation interface
    }
    caps = ros_client.get("/api/robots/unitree_r1/capabilities").json()
    assert caps["robot_id"] == "unitree_r1" and caps["runtime"] is None
    support = {c["key"]: c["support"] for c in caps["capabilities"]}
    assert support["telemetry"] == support["teleop"] == "integration_pending"
    # Stage 27: the R1 project's arm action service exists; the dashboard has no path to it yet.
    assert support["manipulation"] == "integration_pending"
    _no_unitree_runtime(ros_client)


@pytest.mark.parametrize("suffix", [s for s in READS if s not in ("status", "capabilities")])
def test_unitree_data_reads_are_refused_not_served_from_booster(ros_client, suffix):
    response = ros_client.get(f"/api/robots/unitree_r1/{suffix}")
    if suffix.startswith("motions/"):
        # Stage 19: served by Unitree's own motions path, never Booster's.
        assert response.status_code == 200 and '"mode_prepare"' not in response.text and "T2" not in response.text
        assert suffix == "motions/log" or response.json()["robot_id"] == "unitree_r1"
    else:
        detail = _error(response, "ROBOT_INTEGRATION_PENDING")
        assert detail["robot_id"] == "unitree_r1"
    assert "booster_t2" not in response.text
    _no_unitree_runtime(ros_client)


@pytest.mark.parametrize("suffix,body", COMMANDS)
def test_unitree_commands_never_reach_the_booster_path(ros_client, ros_feed, suffix, body):
    before = ros_client.get("/api/motions/log").json()
    # Teleop is pending; motions reach Unitree's own path, whose guard refuses a robot that is not active.
    code = "ROBOT_COMMAND_TARGET_MISMATCH" if suffix.startswith("motions/") else "ROBOT_INTEGRATION_PENDING"
    detail = _error(_post(ros_client, f"/api/robots/unitree_r1/{suffix}", body), code)
    assert detail["robot_id"] == "unitree_r1"
    assert ros_feed.published == []
    assert ros_client.get("/api/motions/log").json() == before
    _no_unitree_runtime(ros_client)


# ---- capability checks ------------------------------------------------------------------------


def test_capability_keys_match_the_descriptor_model():
    assert tuple(RobotCapabilitySummary.model_fields) == CAPABILITY_KEYS


def test_capability_support_follows_descriptor_and_integration_state():
    registry = RobotRegistry()
    booster = registry.get("booster_t2")
    pending = robot_variant("unitree_r1", integration_state="integration_pending").descriptor
    for key in CAPABILITY_KEYS:
        assert capability_support(booster, key) == ("supported" if getattr(booster.capabilities, key) else "unsupported")
        expected = "integration_pending" if getattr(pending.capabilities, key) else "unsupported"
        assert capability_support(pending, key) == expected
    with pytest.raises(ValueError):
        capability_support(booster, "flying")


def _available_unitree(**capabilities):
    """Unitree R1 as if integrated (test-only), active, with no backend path of its own."""
    variant = robot_variant("unitree_r1", integration_state="available", capabilities=capabilities)
    return FixedActiveRegistry("unitree_r1", adapters=[BoosterT2Adapter(), variant])


def test_unsupported_capability_is_a_common_501_without_side_effects():
    feed = FakeRosFeed()
    with _client(feed, _available_unitree(teleop=False)) as client:
        for suffix, body in COMMANDS[:4]:
            detail = _error(_post(client, f"/api/robots/unitree_r1/{suffix}", body), "CAPABILITY_UNSUPPORTED")
            assert detail["robot_id"] == "unitree_r1" and detail["details"] == {"capability": "teleop"}
        caps = {c["key"]: c["support"] for c in client.get("/api/robots/unitree_r1/capabilities").json()["capabilities"]}
        assert caps["teleop"] == "unsupported" and caps["telemetry"] == "supported"
    assert feed.published == []


def test_integrated_robot_without_a_backend_path_is_never_served_by_another_robot():
    feed = FakeRosFeed()
    with _client(feed, _available_unitree()) as client:
        for suffix in ("telemetry", "teleop/status", "motions/catalog", "motions/log"):
            response = client.get(f"/api/robots/unitree_r1/{suffix}")
            _error(response, "CAPABILITY_UNAVAILABLE")
            assert "booster_t2" not in response.text
        for suffix, body in COMMANDS:
            _error(_post(client, f"/api/robots/unitree_r1/{suffix}", body), "CAPABILITY_UNAVAILABLE")
        status = client.get("/api/robots/unitree_r1/status").json()
        assert status["selected"] is True and status["source"] is None
        assert {p["key"]: p["error_code"] for p in status["paths"]} == {
            "telemetry": "CAPABILITY_UNAVAILABLE", "teleop": "CAPABILITY_UNAVAILABLE", "motions": "CAPABILITY_UNAVAILABLE",
            "navigation": "CAPABILITY_UNSUPPORTED",
        }
        # The active alias reads the selected robot: refused, not Booster data.
        _error(client.get("/api/robots/active/telemetry"), "CAPABILITY_UNAVAILABLE")
    assert feed.published == []


def test_unavailable_robot_is_a_retryable_503():
    variant = robot_variant("unitree_r1", integration_state="unavailable")
    with _client(FakeRosFeed(), FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), variant])) as client:
        detail = _error(client.get("/api/robots/unitree_r1/telemetry"), "ROBOT_UNAVAILABLE")
        assert detail["retryable"] is True
        _error(client.post("/api/robots/active/unitree_r1"), "ROBOT_UNAVAILABLE")


# ---- Booster through the canonical routes -------------------------------------------------------


def test_booster_status_and_capabilities(ros_client):
    status = ros_client.get("/api/robots/booster_t2/status").json()
    assert status["robot_id"] == "booster_t2" and status["selected"] is True
    assert status["source"] == "ROS" and status["execution_mode"] == "DRY_RUN"
    paths = {p["key"]: p for p in status["paths"]}
    assert all(p["available"] and p["error_code"] is None for k, p in paths.items() if k != "navigation")
    assert paths["navigation"]["error_code"] == "CAPABILITY_UNSUPPORTED"  # Stage 26: no navigation interface
    caps = ros_client.get("/api/robots/booster_t2/capabilities").json()
    support = {c["key"]: c["support"] for c in caps["capabilities"]}
    assert support == {
        "telemetry": "supported", "teleop": "supported", "motions": "supported", "sensors": "supported",
        "perception": "unsupported", "navigation": "unsupported", "manipulation": "supported",
        "audio": "unsupported", "ai": "unsupported",
    }
    legacy = [{k: v for k, v in c.items() if k != "robot_id"} for c in ros_client.get("/api/capabilities").json()]
    assert caps["runtime"] == legacy


def test_mock_mode_reports_mock_execution(mock_client):
    assert mock_client.get("/api/robots/booster_t2/status").json()["execution_mode"] == "MOCK"


def _without_time(payload):
    volatile = {"server_time", "uptime_s", "age_ms", "last_update"}
    if isinstance(payload, dict):
        return {k: _without_time(v) for k, v in payload.items() if k not in volatile}
    if isinstance(payload, list):
        return [_without_time(v) for v in payload]
    return payload


def _shape(payload):
    """Keys and types only: for simulated live measurements that move between two reads."""
    if isinstance(payload, dict):
        return {k: _shape(v) for k, v in payload.items()}
    if isinstance(payload, list):
        return [_shape(v) for v in payload]
    return type(payload).__name__ if not isinstance(payload, (int, float)) else "number"


def _comparable(payload):
    """Exact everywhere except the mock's moving IMU and joint values (compared by shape)."""
    payload = _without_time(payload)
    state = payload.get("robot_state") if isinstance(payload, dict) else None
    if isinstance(state, dict):
        state = dict(state)
        for live in ("imu", "joints"):
            if live in state:
                state[live] = _shape(state[live])
        payload = {**payload, "robot_state": state}
    return payload


@pytest.mark.parametrize(
    "canonical,legacy",
    [
        ("telemetry", "/api/status"),
        ("teleop/status", "/api/teleop/status"),
        ("motions/catalog", "/api/motions/catalog"),
        ("motions/log", "/api/motions/log"),
    ],
)
@pytest.mark.parametrize("robot", ["booster_t2", "active"])
def test_canonical_reads_match_the_legacy_aliases(mock_client, canonical, legacy, robot):
    mock_client.post("/api/motions/wave_hand/request")
    response = mock_client.get(f"/api/robots/{robot}/{canonical}")
    assert response.status_code == 200
    assert _comparable(response.json()) == _comparable(mock_client.get(legacy).json())


def test_robot_scoped_reads_name_their_robot(mock_client):
    for suffix in READS:
        payload = mock_client.get(f"/api/robots/booster_t2/{suffix}").json()
        for item in payload if isinstance(payload, list) else [payload]:
            assert item["robot_id"] == "booster_t2", suffix


def test_explicit_booster_command_reaches_only_the_booster_path(live_ros_client, ros_feed):
    result = live_ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.2, "request_id": "op-7"}).json()
    assert result == {
        "robot_id": "booster_t2", "command": "cmd_vel", "accepted": True, "execution_mode": "DRY_RUN",
        "request_id": "op-7", "message": "cmd_vel forwarded to teleop core", "forwarded": True, "source": "ROS",
    }
    assert ros_feed.published == [("cmd_vel", 0.2, 0.0, 0.0)]
    stop = live_ros_client.post("/api/robots/booster_t2/teleop/stop", json={"request_id": "op-8"}).json()
    assert stop["command"] == "stop" and stop["request_id"] == "op-8"
    record = live_ros_client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"request_id": "op-9"}).json()
    assert record["robot_id"] == "booster_t2" and record["command"] == "motion_request"
    assert record["request_id"] == "op-9" and record["execution_mode"] == "DRY_RUN"
    assert record["accepted"] is (record["state"] == "VALIDATED")


def test_legacy_command_aliases_keep_their_behaviour(ros_client, ros_feed):
    result = ros_client.post("/api/teleop/stop").json()
    assert result["robot_id"] == "booster_t2" and result["forwarded"] is True and result["request_id"] is None
    assert ros_feed.published == [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)]


@pytest.mark.parametrize("suffix,body", COMMANDS)
def test_commands_must_name_their_robot(ros_client, ros_feed, suffix, body):
    _error(_post(ros_client, f"/api/robots/active/{suffix}", body), "EXPLICIT_ROBOT_REQUIRED")
    assert ros_feed.published == []


def test_active_alias_never_relabels_another_robots_data(mismatch_client):
    """Active robot Unitree R1, feed Booster T2: the alias reads Unitree, which has no data."""
    response = mismatch_client.get("/api/robots/active/telemetry")
    _error(response, "ROBOT_INTEGRATION_PENDING")
    assert "booster_t2" not in response.text
    # Booster's own data stays readable by its explicit id, labelled Booster.
    assert mismatch_client.get("/api/robots/booster_t2/telemetry").json()["robot_id"] == "booster_t2"


# ---- common error body ------------------------------------------------------------------------


@pytest.mark.parametrize(
    "method,url,body,code",
    [
        ("GET", "/api/robots/nope", None, "ROBOT_NOT_FOUND"),
        ("GET", "/api/robots/unitree_r1/telemetry", None, "ROBOT_INTEGRATION_PENDING"),
        ("POST", "/api/robots/unitree_r1/teleop/stop", None, "ROBOT_INTEGRATION_PENDING"),
        ("POST", "/api/robots/active/teleop/stop", None, "EXPLICIT_ROBOT_REQUIRED"),
        ("POST", "/api/teleop/cmd-vel", {"vx": 9.0}, "COMMAND_REJECTED"),
        ("POST", "/api/teleop/cmd-vel", {"vx": "fast"}, "INVALID_REQUEST"),
        ("POST", "/api/teleop/stop", {"request_id": "has space"}, "INVALID_REQUEST"),
        ("POST", "/api/motions/wave_hand/request", {"mode": "physical"}, "COMMAND_DISABLED"),
        ("POST", "/api/motions/no_such_action/request", None, "NOT_FOUND"),
        ("GET", "/api/no/such/route", None, "NOT_FOUND"),
        ("DELETE", "/api/status", None, "METHOD_NOT_ALLOWED"),
    ],
)
def test_every_error_has_the_common_body(live_ros_client, method, url, body, code):
    _error(live_ros_client.request(method, url, json=body), code)


def test_non_finite_input_is_an_invalid_request_not_a_500(ros_client):
    response = ros_client.post("/api/teleop/cmd-vel", content='{"vx": NaN}', headers={"Content-Type": "application/json"})
    detail = _error(response, "INVALID_REQUEST")
    assert detail["details"]["errors"][0]["loc"] == ["body", "vx"]


def test_runtime_failure_is_retryable(ros_client, ros_feed):
    ros_feed.fail = True
    detail = _error(ros_client.post("/api/robots/booster_t2/teleop/stop"), "RUNTIME_UNAVAILABLE")
    assert detail["robot_id"] == "booster_t2" and detail["retryable"] is True


def test_target_mismatch_uses_the_common_body(mismatch_client, mismatch_feed):
    detail = _error(mismatch_client.post("/api/robots/booster_t2/teleop/stop"), "ROBOT_COMMAND_TARGET_MISMATCH")
    assert detail["robot_id"] == "booster_t2"
    assert detail["details"] == {"active_robot_id": "unitree_r1", "command_robot_id": "booster_t2", "command": "stop"}
    assert mismatch_feed.published == []


def test_local_only_rejection_uses_the_common_body():
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
    with TestClient(app, base_url="http://192.168.1.20:8000", client=("192.168.1.30", 50000)) as client:
        _error(client.get("/api/robots"), "LOCAL_ONLY")


# ---- models and OpenAPI -----------------------------------------------------------------------


def test_command_results_share_the_outcome_model():
    assert issubclass(CommandResult, CommandOutcome)
    assert issubclass(MotionRequestRecord, CommandOutcome)
    for field in ("robot_id", "command", "accepted", "execution_mode"):
        assert CommandOutcome.model_fields[field].is_required()


def test_openapi_marks_legacy_aliases_and_documents_errors(mock_client):
    paths = mock_client.app.openapi()["paths"]
    legacy = [p for p in paths if p in ("/api/status", "/api/capabilities") or p.startswith(("/api/teleop", "/api/motions"))]
    assert len(legacy) == 10
    for path, ops in paths.items():
        if not path.startswith("/api"):
            continue
        for op in ops.values():
            assert op.get("deprecated", False) is (path in legacy), path
            for status in ("404", "409", "422", "503"):
                ref = op["responses"][status]["content"]["application/json"]["schema"]["$ref"]
                assert ref.endswith("/ApiErrorResponse"), (path, status)


# ---- architecture: route modules resolve robots only through the common lookup ----------------


def test_route_modules_do_not_import_adapters_or_hard_code_robot_ids():
    offenders = []
    for path in sorted(API_DIR.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and (node.module or "").startswith("app.robots"):
                offenders.append(f"{path.name}:{node.lineno} imports {node.module}")
            if isinstance(node, ast.Constant) and node.value in KNOWN_ROBOT_IDS:
                offenders.append(f"{path.name}:{node.lineno} hard-codes {node.value!r}")
    assert offenders == []
