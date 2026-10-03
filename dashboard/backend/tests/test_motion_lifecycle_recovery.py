"""Stage 20: motion lifecycle, identity, failure and recovery (no hardware).

Deterministic: the Booster action port runs on a fake clock with scripted
simulation scenarios (tests/test_booster_motion_simulation.Sim); the Stage 10
guard is driven through its real code.
"""

from __future__ import annotations

import dataclasses
import itertools
import threading
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from app.models.common import ErrorCode
from app.models.motions import (
    INITIAL_STATES,
    MOTION_TRANSITIONS,
    TERMINAL_STATES,
    InvalidMotionTransition,
    MotionMode,
    MotionRequestBody,
    MotionRequestRecord,
    MotionState,
    check_motion_transition,
)
from app.models.runtime import ConnectionState, RuntimeState
from app.robots.booster_t2.actions import load_action_package
from app.robots.booster_t2.motion_service import MotionService
from app.services.motion_requests import MotionRequests
from tests.test_booster_motion_simulation import WAVE, Sim
from tests.test_common_api import _error

S = MotionState
pkg = load_action_package()
ALLOWED = {
    (S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT),
    (S.ACCEPTED, S.UNCONFIRMED),
    (S.RUNNING, S.COMPLETED), (S.RUNNING, S.FAILED), (S.RUNNING, S.TIMED_OUT), (S.RUNNING, S.UNCONFIRMED),
}


# ---- state machine ---------------------------------------------------------------------------------


@pytest.mark.parametrize("old,new", list(itertools.product(S, S)))
def test_every_transition_is_allowed_or_refused(old, new):
    if (old, new) in ALLOWED:
        check_motion_transition(old, new)
    else:
        with pytest.raises(InvalidMotionTransition):
            check_motion_transition(old, new)


def test_terminal_and_initial_states():
    assert set(S) - TERMINAL_STATES == {S.ACCEPTED, S.RUNNING}
    assert all(MOTION_TRANSITIONS[s] == frozenset() for s in TERMINAL_STATES)
    assert INITIAL_STATES == set(S) - {S.TIMED_OUT}  # a timeout needs a start


def test_the_booster_port_uses_the_same_state_machine():
    port_table = {S(k.value): {S(v.value) for v in vs} for k, vs in pkg.TRANSITIONS.items()}
    assert port_table == {k: set(v) for k, v in MOTION_TRANSITIONS.items() if k in port_table}
    assert set(port_table) == set(S) - {S.VALIDATED}  # VALIDATED is the dashboard's dry-run outcome


def _record(**changes):
    now = 1.0
    base = dict(robot_id="booster_t2", command="motion_request", accepted=True, execution_mode="MOCK", request_id="r",
                message="", seq=1, requested_at=now, action_id="wave_hand", label="Wave Hand", category="builtin",
                mode="simulate", checks=[], source="MOCK", backend="simulation", state="COMPLETED", finished_at=now,
                events=[{"state": "RUNNING", "at": now, "reason": ""}, {"state": "COMPLETED", "at": now, "reason": ""}])
    return MotionRequestRecord(**{**base, **changes})


@pytest.mark.parametrize("changes", [
    {"events": [{"state": "TIMED_OUT", "at": 1, "reason": ""}], "state": "TIMED_OUT"},       # cannot start timed out
    {"events": [{"state": "COMPLETED", "at": 1, "reason": ""}, {"state": "RUNNING", "at": 2, "reason": ""}],
     "state": "RUNNING", "finished_at": None},                                                 # no way back
    {"state": "FAILED"},                                                                       # last event differs
    {"finished_at": None},                                                                     # terminal without an end
    {"state": "RUNNING", "events": [{"state": "RUNNING", "at": 1, "reason": ""}]},             # active with an end
    {"physical": True},                                                                        # simulation is never physical
])
def test_an_inconsistent_record_can_never_be_built(changes):
    with pytest.raises(ValidationError):
        _record(**changes)
    _record()  # the consistent one is fine


# ---- request identity -------------------------------------------------------------------------------


def test_duplicates_while_running_after_completion_and_after_failure_never_run_again():
    with Sim() as s:
        first = s.post(request_id="d").json()
        assert s.post(request_id="d").json()["seq"] == first["seq"]                  # while running
        s.clock.advance(WAVE.simulated_duration_s + 0.1)
        assert s.post(request_id="d").json()["state"] == "COMPLETED"                  # after completion
        assert s.backend.starts == [("d", "wave_hand")]
    with Sim("fail") as s:
        s.post(request_id="f")
        s.clock.advance(WAVE.simulated_duration_s + 0.1)
        assert s.post(request_id="f").json()["state"] == "FAILED"                     # after failure: no retry run
        assert s.backend.starts == [("f", "wave_hand")]


def test_same_id_with_a_different_request_is_a_conflict():
    with Sim() as s:
        s.post(request_id="c")
        for body in ({"action": "handshake"}, {"mode": "dry_run"}):
            detail = _error(s.post(request_id="c", **body), "REQUEST_ID_CONFLICT")
            assert detail["details"] == {"request_id": "c", "action_id": "wave_hand", "mode": "simulate"}
        assert len(s.backend.starts) == 1


def test_concurrent_duplicates_dispatch_once():
    with Sim() as s:
        results = []
        threads = [threading.Thread(target=lambda: results.append(s.post(request_id="race").json())) for _ in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        assert len({r["seq"] for r in results}) == 1 and s.backend.starts == [("race", "wave_hand")]


def test_a_client_retry_after_a_lost_response_returns_the_original_request():
    with Sim() as s:
        s.post(request_id="lost")  # the response never reached the client
        s.clock.advance(1.0)
        retry = s.post(request_id="lost").json()
        assert retry["request_id"] == "lost" and retry["state"] == "RUNNING" and len(s.backend.starts) == 1


class _FakePath:
    def __init__(self, robot_id):
        self.robot_id, self.calls, self.records = robot_id, [], {}

    def request(self, action_id, mode, closure=None, request_id=None):
        self.calls.append(request_id)
        rec = _record(robot_id=self.robot_id, request_id=request_id, action_id=action_id, mode=mode)
        self.records[request_id] = rec
        return rec

    def get(self, request_id):
        return self.records.get(request_id)


def test_request_ids_are_scoped_per_robot():
    paths = {"booster_t2": _FakePath("booster_t2"), "unitree_r1": _FakePath("unitree_r1")}
    service = MotionRequests(SimpleNamespace(motions=lambda robot_id, allow_active=False: paths[robot_id]))
    body = MotionRequestBody(mode=MotionMode.SIMULATE, request_id="shared")
    a = service.request("booster_t2", "wave_hand", body)
    b = service.request("unitree_r1", "stance", body)  # same id, other robot: its own request
    assert (a.robot_id, b.robot_id) == ("booster_t2", "unitree_r1")
    assert paths["booster_t2"].calls == ["shared"] and paths["unitree_r1"].calls == ["shared"]


# ---- restart and robot switch -----------------------------------------------------------------------------


def test_a_restart_forgets_requests_and_never_pretends_otherwise():
    with Sim() as before:
        before.post(request_id="persist-1")
    with Sim() as after:  # a new backend process
        status = after.status()
        assert status["active"] is None and status["last"] is None
        assert after.client.get("/api/robots/booster_t2/motions/log").json() == []
        assert status["robot_reported"] is not None  # the robot's own report is still read
        # Identity lived in the old process: the same id is a new request here.
        assert after.post(request_id="persist-1").json()["seq"] == 1 and len(after.backend.starts) == 1


def test_switching_away_and_back_keeps_the_motion_with_its_robot():
    with Sim(unitree_selectable=True) as s:
        s.post("dance_charleston", request_id="A")
        assert s.client.post("/api/robots/active/unitree_r1").status_code == 200
        _error(s.client.get("/api/robots/unitree_r1/motions/status"), "CAPABILITY_UNAVAILABLE")  # B shows nothing of A
        s.clock.advance(1.0)
        assert s.client.post("/api/robots/active/booster_t2").status_code == 200
        back = s.status()
        assert back["active"]["request_id"] == "A" and back["active"]["state"] == "RUNNING"  # still A's, untouched
        s.clock.advance(pkg.APPROVED["dance_charleston"].simulated_duration_s)
        assert s.status()["last"]["state"] == "COMPLETED"
        assert s.backend.starts == [("A", "dance_charleston")] and s.feed.published == []  # no cancel, no stop


# ---- failure injection --------------------------------------------------------------------------------------


@pytest.mark.parametrize("scenario,after,state,events", [
    ("error", 0, "UNCONFIRMED", ["UNCONFIRMED"]),
    ("malformed", WAVE.simulated_duration_s + 0.1, "UNCONFIRMED", ["RUNNING", "UNCONFIRMED"]),
    ("duplicate_result", WAVE.simulated_duration_s + 0.1, "COMPLETED", ["RUNNING", "COMPLETED"]),
    ("late_result", WAVE.timeout_s + 2.0, "TIMED_OUT", ["RUNNING", "TIMED_OUT"]),
    ("no_response", 0, "UNCONFIRMED", ["UNCONFIRMED"]),
    ("contact_lost", WAVE.simulated_duration_s, "UNCONFIRMED", ["RUNNING", "UNCONFIRMED"]),
])
def test_injected_failures_end_truthfully(scenario, after, state, events):
    with Sim(scenario) as s:
        s.post(request_id="x")
        s.clock.advance(after)
        last = s.status()["last"]
        assert last["state"] == state and [e["state"] for e in last["events"]] == events


def test_an_unexpected_path_error_is_a_common_error_without_internals(monkeypatch):
    with Sim() as s:
        def broken(self, *a, **k):
            raise RuntimeError("secret internal detail")

        monkeypatch.setattr(MotionService, "request", broken)
        response = s.post(request_id="boom")
        detail = _error(response, "RUNTIME_UNAVAILABLE")
        assert detail["details"] == {"reason": "motion_path_error", "request_id": "boom"}
        assert "secret" not in response.text


# ---- the Stage 10 guard as a table --------------------------------------------------------------------------

TRANSITIONAL = {ConnectionState.CONNECTING, ConnectionState.RECONNECTING}


@pytest.mark.parametrize("runtime_state", list(RuntimeState))
def test_simulation_follows_the_lifecycle_guard_for_every_runtime_and_connection_state(runtime_state, monkeypatch):
    with Sim() as s:
        manager = s.app.state.services.runtime_manager
        adapter = s.app.state.services.registry.adapter("booster_t2")
        original = adapter.runtime_evidence
        for i, connection in enumerate(ConnectionState):
            monkeypatch.setattr(adapter, "runtime_evidence", lambda c=connection: original().model_copy(update={"connection": c}))
            manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=runtime_state)
            response = s.post("head_center", request_id=f"t{i}")
            s.clock.advance(5.0)
            if runtime_state != RuntimeState.RUNNING:
                assert _error(response, "RUNTIME_UNAVAILABLE")["details"]["reason"] == "runtime_state", connection
            elif connection in TRANSITIONAL:
                assert _error(response, "RUNTIME_UNAVAILABLE")["details"]["reason"] == "connection", connection
            else:
                # Stage 10 refuses only transitional links once the runtime runs (G49): accepted here.
                assert response.status_code == 200, (runtime_state, connection)
        manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=RuntimeState.RUNNING)


# ---- audit ------------------------------------------------------------------------------------------------------


def test_every_request_is_audited_with_its_identity_and_outcome():
    with Sim() as s:
        dry = s.post(mode="dry_run", request_id="audit-dry").json()
        s.post(request_id="audit-sim")
        s.clock.advance(WAVE.simulated_duration_s + 0.1)
        sim = s.status()["last"]
        for record in (dry, sim):
            assert {"robot_id", "request_id", "action_id", "mode", "requested_at", "events", "state", "message",
                    "backend", "source", "physical", "execution_mode"} <= set(record)
            assert record["physical"] is False and record["events"]
        messages = [e["message"] for e in s.client.get("/api/logs", params={"subsystem": "motions"}).json()]
        assert "booster_t2 dry_run Wave Hand (audit-dry): VALIDATED" in messages
        assert "booster_t2 simulate Wave Hand (audit-sim): RUNNING" in messages
        assert "booster_t2 simulate Wave Hand (audit-sim): COMPLETED" in messages
        assert all(len(m) < 300 for m in messages)  # no raw objects


def test_refusals_never_reach_the_action_port():
    with Sim() as s:
        for action, mode, code in (("wave_hand", "physical", ErrorCode.COMMAND_DISABLED),
                                   ("mode_damping", "simulate", ErrorCode.COMMAND_DISABLED),
                                   ("backflip", "simulate", ErrorCode.NOT_FOUND)):
            _error(s.post(action, mode=mode), code.value)
        assert s.backend.starts == []

