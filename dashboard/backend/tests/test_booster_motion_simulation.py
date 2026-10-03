"""Stage 18: Booster software motion execution through the common motions API.

    POST /api/robots/booster_t2/motions/{id}/request {"mode": "simulate"}
      -> MotionRequests (identity) -> RobotScope -> Booster MotionService
         (guard, validation) -> BoosterActionPort -> simulation backend

Deterministic: the port runs on a fake clock and a scripted simulation
backend; nothing reaches a robot.
"""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.status import Link, LinkState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.actions import load_action_package
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests.conftest import LOCAL, FakeRosFeed, robot_variant
from tests.test_common_api import _error

actions = load_action_package()
WAVE = actions.APPROVED["wave_hand"]


class FakeClock:
    def __init__(self) -> None:
        self.now = 2_000_000.0

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


class Sim:
    """An app whose Booster action port runs a scripted simulation on a fake clock."""

    def __init__(self, scenario="success", unitree_selectable=False, **per_action):
        self.clock = FakeClock()
        self.backend = actions.MockActionBackend(scenario, per_action=per_action or None)
        booster = BoosterT2Adapter(action_port_factory=lambda: actions.create_port(simulation=self.backend, clock=self.clock))
        unitree = robot_variant("unitree_r1", integration_state="available") if unitree_selectable else UnitreeR1Adapter()
        registry = RobotRegistry([booster, unitree])
        # A connected robot (Stage 21: movement needs a live robot link; software modes do not).
        self.feed = FakeRosFeed().robot_live()
        self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=registry)

    def __enter__(self):
        self.client = TestClient(self.app, **LOCAL).__enter__()
        return self

    def __exit__(self, *exc):
        self.client.__exit__(*exc)

    def post(self, action="wave_hand", mode="simulate", robot="booster_t2", **body):
        return self.client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode, **body})

    def status(self, robot="booster_t2"):
        return self.client.get(f"/api/robots/{robot}/motions/status").json()


@pytest.fixture
def sim():
    with Sim() as s:
        yield s


# ---- modes ----------------------------------------------------------------------------------------


def test_dry_run_only_validates_and_never_dispatches(sim):
    record = sim.post(mode="dry_run").json()
    assert record["state"] == "VALIDATED" and record["backend"] == "validation" and record["physical"] is False
    assert sim.backend.starts == [] and sim.feed.published == []


def test_simulate_runs_the_lifecycle_through_the_action_port(sim):
    record = sim.post(request_id="sim-1").json()
    assert record["state"] == "RUNNING" and record["backend"] == "simulation" and record["mode"] == "simulate"
    assert record["started_at"] == record["requested_at"] and record["finished_at"] is None and record["physical"] is False
    assert sim.backend.starts == [("sim-1", "wave_hand")]
    running = sim.status()
    assert running["active"]["request_id"] == "sim-1" and running["active"]["state"] == "RUNNING"

    sim.clock.advance(WAVE.simulated_duration_s + 0.1)
    done = sim.status()
    assert done["active"] is None and done["last"]["state"] == "COMPLETED"
    assert [e["state"] for e in done["last"]["events"]] == ["RUNNING", "COMPLETED"]
    assert done["last"]["finished_at"] > done["last"]["started_at"]
    assert sim.client.get("/api/robots/booster_t2/motions/log").json()[0]["state"] == "COMPLETED"
    assert sim.feed.published == []  # nothing reached ROS


def test_physical_is_refused_and_nothing_is_dispatched(sim):
    detail = _error(sim.post(mode="physical"), "COMMAND_DISABLED")
    assert detail["details"]["reason"] == "physical_execution_disabled"
    assert detail["details"]["hardware_acceptance"] == "NOT_ACCEPTED" and detail["details"]["physical_backend_configured"] is False
    assert {"backend_configured", "policy_enabled", "hardware_accepted"} <= set(detail["details"]["missing"])
    assert sim.backend.starts == [] and sim.client.get("/api/robots/booster_t2/motions/log").json() == []


def test_catalog_offers_simulate_only_where_the_port_allows_it(sim):
    actions_by_id = {a["id"]: a for a in sim.client.get("/api/robots/booster_t2/motions/catalog").json()["actions"]}
    assert actions_by_id["wave_hand"]["modes"] == ["dry_run", "simulate"]
    assert actions_by_id["mode_damping"]["modes"] == ["dry_run"] and "Protected" in actions_by_id["mode_damping"]["mode_detail"]
    assert actions_by_id["gripper_open_left"]["modes"] == ["dry_run"] and "Not an approved" in actions_by_id["gripper_open_left"]["mode_detail"]
    assert actions_by_id["dance"]["modes"] == ["dry_run"] and actions_by_id["dance"]["mode_detail"] is None
    assert all("physical" not in a["modes"] for a in actions_by_id.values())


def test_validation_and_policy_refusals_never_reach_the_backend(sim):
    rejected = sim.post("dance").json()  # not supported on T2: validation rejects it, as for a dry run
    assert rejected["state"] == "REJECTED" and rejected["backend"] == "validation"
    assert _error(sim.post("mode_damping"), "COMMAND_DISABLED")["details"]["reason"] == "protected"
    assert _error(sim.post("gripper_open_left"), "COMMAND_DISABLED")["details"]["reason"] == "not_approved"
    assert sim.backend.starts == []


# ---- outcomes -------------------------------------------------------------------------------------------


@pytest.mark.parametrize("scenario,after,state,accepted", [
    ("fail", WAVE.simulated_duration_s + 0.1, "FAILED", True),
    ("hang", WAVE.timeout_s + 0.1, "TIMED_OUT", True),
    ("reject", 0.0, "REJECTED", False),
    ("no_response", 0.0, "UNCONFIRMED", True),
    ("contact_lost", WAVE.simulated_duration_s, "UNCONFIRMED", True),
])
def test_failures_end_truthfully_and_never_as_completed(scenario, after, state, accepted):
    with Sim(scenario) as s:
        s.post(request_id="r")
        s.clock.advance(after)
        last = s.status()["last"]
        assert last["state"] == state and last["accepted"] is accepted and last["finished_at"] is not None
        assert "COMPLETED" not in [e["state"] for e in last["events"]]


def test_an_unavailable_simulation_is_a_retryable_503_with_nothing_recorded():
    with Sim("unavailable") as s:
        assert _error(s.post(), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "action_interface_unavailable"
        assert s.client.get("/api/robots/booster_t2/motions/log").json() == []
        catalog = s.client.get("/api/robots/booster_t2/motions/catalog").json()
        assert catalog["execution"]["simulation"] is False
        assert {a["id"]: a["modes"] for a in catalog["actions"]}["wave_hand"] == ["dry_run"]


# ---- concurrency and identity -----------------------------------------------------------------------------


def test_one_motion_at_a_time_is_a_conflict(sim):
    sim.post("dance_charleston", request_id="a")
    detail = _error(sim.post(request_id="b"), "MOTION_CONFLICT")
    assert detail["details"] == {"reason": "busy", "active_request_id": "a"}
    assert sim.post(mode="dry_run").json()["state"] == "VALIDATED"  # validation is not blocked
    assert len(sim.backend.starts) == 1


def test_a_repeated_request_id_returns_the_same_request(sim):
    first = sim.post(request_id="dup").json()
    again = sim.post(request_id="dup").json()
    assert again["seq"] == first["seq"] and sim.backend.starts == [("dup", "wave_hand")]
    sim.clock.advance(WAVE.simulated_duration_s + 0.1)
    assert sim.post(request_id="dup").json()["state"] == "COMPLETED"  # retried after completion: no new run
    assert len(sim.client.get("/api/robots/booster_t2/motions/log").json()) == 1
    detail = _error(sim.post("handshake", request_id="dup"), "REQUEST_ID_CONFLICT")
    assert detail["details"]["action_id"] == "wave_hand"
    _error(sim.post(mode="dry_run", request_id="dup"), "REQUEST_ID_CONFLICT")
    assert sim.backend.starts == [("dup", "wave_hand")]


# ---- guards and robots ------------------------------------------------------------------------------------


def test_simulation_runs_while_connecting_but_teleop_movement_does_not(sim):
    """Stage 21: simulation is software-only; a robot link that is still connecting refuses movement only."""
    sim.feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
    assert sim.post(request_id="s1").json()["state"] == "RUNNING"
    detail = _error(sim.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}), "RUNTIME_UNAVAILABLE")
    assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"}
    assert sim.backend.starts == [("s1", "wave_hand")] and sim.feed.published == []


def test_a_robot_switch_moves_no_motion_and_sends_nothing():
    with Sim(unitree_selectable=True) as s:
        s.post("dance_charleston", request_id="a-1")
        assert s.client.post("/api/robots/active/unitree_r1").status_code == 200
        # Booster still owns its running action; the new robot never shows it.
        assert s.status()["active"]["request_id"] == "a-1"
        _error(s.client.get("/api/robots/unitree_r1/motions/status"), "CAPABILITY_UNAVAILABLE")
        # Booster requests after the switch are refused, never redirected.
        _error(s.post(request_id="a-2"), "ROBOT_COMMAND_TARGET_MISMATCH")
        _error(s.post(robot="unitree_r1"), "CAPABILITY_UNAVAILABLE")
        # No implicit stop or cancel: the action finishes on its own robot.
        s.clock.advance(actions.APPROVED["dance_charleston"].simulated_duration_s + 0.1)
        assert s.status()["last"]["state"] == "COMPLETED"
        assert s.backend.starts == [("a-1", "dance_charleston")] and s.feed.published == []


def test_unitree_is_not_affected(sim):
    for mode in ("dry_run", "simulate", "physical"):
        _error(sim.post("stance", robot="unitree_r1", mode=mode), "ROBOT_COMMAND_TARGET_MISMATCH")  # not active
    assert sim.backend.starts == [] and sim.client.get("/api/robots/unitree_r1/motions/log").json() == []
