"""Stage 04 robot selection: the selector's API contract and runtime boundary.

Selecting or listing robots is metadata only. It must never load the Unitree
runtime or a vendor SDK (Stage 01 gap G1 stays open until Stage 09).
"""

import sys

from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from tests.conftest import LOCAL, robot_variant


def _by_id(client):
    return {robot["id"]: robot for robot in client.get("/api/robots").json()}


def test_list_exposes_selectability_from_the_registry_rule(mock_client):
    robots = _by_id(mock_client)

    assert robots["booster_t2"]["selectable"] is True
    assert robots["booster_t2"]["integration_state"] == "active"
    assert robots["unitree_r1"]["selectable"] is True  # Stage 19: selectable for its motions path
    assert robots["unitree_r1"]["integration_state"] == "available"
    for robot in robots.values():
        assert {"name", "manufacturer", "model", "capabilities"} <= robot.keys()


def test_selecting_booster_persists_across_requests(mock_client):
    response = mock_client.post("/api/robots/active/booster_t2")

    assert response.status_code == 200
    assert response.json()["robot"]["id"] == "booster_t2"
    assert mock_client.get("/api/robots/active").json()["robot"]["id"] == "booster_t2"


def test_rejected_selection_keeps_the_previous_active_robot():
    """An integration-pending robot (test-only variant) cannot become active."""
    registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="integration_pending")])
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        before = client.get("/api/robots/active").json()["robot"]["id"]
        response = client.post("/api/robots/active/unitree_r1")
        assert response.status_code == 409
        assert response.json()["detail"]["code"] == "ROBOT_INTEGRATION_PENDING"
        assert "integration_pending" in response.json()["detail"]["message"]
        assert client.get("/api/robots/active").json()["robot"]["id"] == before


def test_selector_api_never_loads_a_robot_runtime_or_sdk(mock_client):
    mock_client.get("/api/robots")
    mock_client.get("/api/robots/active")
    mock_client.post("/api/robots/active/unitree_r1")
    mock_client.post("/api/robots/active/booster_t2")

    # The registry the app actually uses (one per app since Stage 07).
    unitree = mock_client.app.state.services.registry.adapter("unitree_r1")
    assert unitree.runtime_loaded is False
    assert unitree.command_execution_enabled is False
    assert "unitree_r1.robot" not in sys.modules
    assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules)
    assert not any(name.split(".")[0].startswith("booster_robotics_sdk") for name in sys.modules)
