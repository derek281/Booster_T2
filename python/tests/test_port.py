"""BoosterActionPort: allowlist, policy, identity, lifecycle (deterministic, no hardware)."""

from __future__ import annotations

import pytest

from booster_t2_actions import (
    APPROVED,
    ActionBusy,
    ActionInterfaceUnavailable,
    ActionNotApproved,
    ActionProtected,
    ActionState,
    BackendUpdate,
    BoosterActionPort,
    CancelNotSupported,
    Hazard,
    MockActionBackend,
    PhysicalExecutionDisabled,
    RequestIdConflict,
    RosRpcActionBackend,
    Scenario,
    create_port,
)

S = ActionState


def port_with(clock, scenario=Scenario.SUCCESS, **kw):
    sim = MockActionBackend(scenario, **kw)
    return BoosterActionPort(simulation=sim, hardware=RosRpcActionBackend(None), clock=clock), sim


def states(record):
    return [e.state for e in record.events]


# ---- allowlist ------------------------------------------------------------------------------


def test_only_approved_actions_are_reachable(clock):
    port, sim = port_with(clock)
    for forbidden in ("WaveHand", "ChangeMode", "B1LocoClient::WaveHand", "Move", "LowCmd", "SetFsmId", "dance", "traj_load",
                      "wave_hand()", ""):
        with pytest.raises(ActionNotApproved):
            port.submit(f"r-{forbidden}", forbidden, "simulate")
    assert sim.starts == []


def test_approved_actions_map_to_one_api_and_body(clock):
    port, sim = port_with(clock, Scenario.IMMEDIATE)
    for i, spec in enumerate(a for a in APPROVED.values() if a.hazard != Hazard.PROTECTED):
        record = port.submit(f"r{i}", spec.action_id, "simulate", **({"closure": 0.5} if "grasp" in spec.action_id else {}))
        assert record.state == S.COMPLETED and record.label == spec.label
    assert [a for _, a in sim.starts] == [a.action_id for a in APPROVED.values() if a.hazard != Hazard.PROTECTED]
    assert APPROVED["wave_hand"].api_id == 2005 and dict(APPROVED["wave_hand"].body) == {"hand_index": 1, "hand_action": 0}


def test_protected_actions_are_refused_before_any_backend(clock):
    port, sim = port_with(clock)
    for action in ("mode_damping", "lie_down"):
        with pytest.raises(ActionProtected):
            port.submit("p", action, "simulate")
    assert sim.starts == []


# ---- physical policy --------------------------------------------------------------------------


def test_physical_is_refused_even_with_a_configured_rpc(clock):
    calls = []
    port = BoosterActionPort(
        simulation=MockActionBackend(),
        hardware=RosRpcActionBackend(lambda *a: calls.append(a) or (0, "")),
        clock=clock,
    )
    with pytest.raises(PhysicalExecutionDisabled):
        port.submit("h1", "wave_hand", "physical")
    assert calls == [] and port.facts().physical_enabled is False and port.facts().real_adapter is True


def test_create_port_cannot_enable_physical_execution(clock, monkeypatch):
    for name in ("BOOSTER_PHYSICAL", "BOOSTER_T2_PHYSICAL_EXECUTION", "DASHBOARD_PHYSICAL_EXECUTION"):
        monkeypatch.setenv(name, "1")
    facts = create_port(clock=clock).facts()
    assert facts.physical_enabled is False and facts.hardware_reason and facts.simulation is True
    assert facts.cancel is False


def test_physical_when_enabled_reaches_only_the_rpc_backend(clock):
    """The hardware path itself (enabled only here, in a test): acknowledgement, never completion."""
    sent = []
    port = BoosterActionPort(
        simulation=MockActionBackend(),
        hardware=RosRpcActionBackend(lambda api, body, t: sent.append((api, body)) or (0, "")),
        physical_enabled=True,
        clock=clock,
    )
    record = port.submit("h2", "wave_hand", "physical")
    assert sent == [(2005, '{"hand_action":0,"hand_index":1}')]
    assert record.state == S.ACKNOWLEDGED and record.terminal and record.backend == "hardware"
    clock.advance(100)
    assert port.get("h2").state == S.ACKNOWLEDGED  # nothing invents a completion


# ---- simulated lifecycle -----------------------------------------------------------------------


def test_success_runs_then_completes_on_the_clock(clock):
    port, _ = port_with(clock)
    record = port.submit("r1", "wave_hand", "simulate")
    assert record.state == S.RUNNING and record.started_at == clock.now and record.finished_at is None
    clock.advance(APPROVED["wave_hand"].simulated_duration_s - 0.01)
    assert port.get("r1").state == S.RUNNING
    clock.advance(0.02)
    done = port.get("r1")
    # The completion time is the backend's report time, not the time it was read.
    assert done.state == S.COMPLETED and done.finished_at == done.started_at + APPROVED["wave_hand"].simulated_duration_s
    assert states(done) == [S.RUNNING, S.COMPLETED]


@pytest.mark.parametrize("scenario,first,final", [
    (Scenario.IMMEDIATE, S.COMPLETED, S.COMPLETED),
    (Scenario.REJECT, S.REJECTED, S.REJECTED),
    (Scenario.FAIL, S.RUNNING, S.FAILED),
    (Scenario.NO_RESPONSE, S.UNCONFIRMED, S.UNCONFIRMED),
    (Scenario.CONTACT_LOST, S.RUNNING, S.UNCONFIRMED),
    (Scenario.MALFORMED, S.RUNNING, S.UNCONFIRMED),
    (Scenario.ERROR, S.UNCONFIRMED, S.UNCONFIRMED),
])
def test_scenarios_end_truthfully(clock, scenario, first, final):
    port, _ = port_with(clock, scenario)
    assert port.submit("r", "wave_hand", "simulate").state == first
    clock.advance(60)
    record = port.get("r")
    assert record.state == final and record.terminal
    assert S.COMPLETED not in states(record) or final == S.COMPLETED


def test_reject_carries_the_robot_code(clock):
    port, _ = port_with(clock, Scenario.REJECT)
    record = port.submit("r", "get_up", "simulate")
    assert record.code == 502 and "StateTransitionFailed" in record.reason and record.started_at is None


def test_hang_times_out_and_a_late_result_never_rewrites_it(clock):
    for scenario in (Scenario.HANG, Scenario.LATE_RESULT):
        port, _ = port_with(clock, scenario)
        port.submit("r", "head_center", "simulate")
        clock.advance(APPROVED["head_center"].timeout_s + 0.5)
        assert port.get("r").state == S.TIMED_OUT
        clock.advance(10)  # the late COMPLETED arrives
        assert port.get("r").state == S.TIMED_OUT
        assert port.ignored_reports == (1 if scenario == Scenario.LATE_RESULT else 0)


def test_duplicate_and_foreign_reports_are_ignored(clock):
    port, sim = port_with(clock, Scenario.DUPLICATE_RESULT)
    port.submit("r", "wave_hand", "simulate")
    sim.inject("unknown-id", clock.now + 1, BackendUpdate(S.COMPLETED, "foreign"))
    clock.advance(30)
    record = port.get("r")
    assert record.state == S.COMPLETED and states(record) == [S.RUNNING, S.COMPLETED]
    assert port.ignored_reports == 2


def test_unavailable_backend_refuses_before_sending(clock):
    port, sim = port_with(clock, Scenario.UNAVAILABLE)
    with pytest.raises(ActionInterfaceUnavailable):
        port.submit("r", "wave_hand", "simulate")
    assert sim.starts == [] and port.records() == [] and port.facts().simulation is False


# ---- identity and concurrency --------------------------------------------------------------------


def test_duplicate_request_id_returns_the_same_request_without_a_second_start(clock):
    port, sim = port_with(clock)
    first = port.submit("dup", "wave_hand", "simulate")
    again = port.submit("dup", "wave_hand", "simulate")
    assert again == first and sim.starts == [("dup", "wave_hand")]
    clock.advance(10)
    assert port.submit("dup", "wave_hand", "simulate").state == S.COMPLETED  # after completion too
    assert sim.starts == [("dup", "wave_hand")]


def test_same_request_id_for_another_request_is_a_conflict(clock):
    port, sim = port_with(clock)
    port.submit("dup", "wave_hand", "simulate")
    for action, mode in (("handshake", "simulate"), ("wave_hand", "physical")):
        with pytest.raises((RequestIdConflict, PhysicalExecutionDisabled)):
            port.submit("dup", action, mode)
    with pytest.raises(RequestIdConflict):
        port.submit("dup", "handshake", "simulate")
    assert len(sim.starts) == 1


def test_one_action_at_a_time(clock):
    port, sim = port_with(clock)
    port.submit("a", "dance_charleston", "simulate")
    with pytest.raises(ActionBusy) as busy:
        port.submit("b", "wave_hand", "simulate")
    assert busy.value.active_request_id == "a" and len(sim.starts) == 1
    clock.advance(APPROVED["dance_charleston"].simulated_duration_s + 0.1)
    assert port.submit("b", "wave_hand", "simulate").state == S.RUNNING


def test_cancel_is_not_supported(clock):
    port, _ = port_with(clock)
    port.submit("a", "wave_hand", "simulate")
    with pytest.raises(CancelNotSupported):
        port.cancel("a")
    assert port.get("a").state == S.RUNNING  # untouched


def test_metadata_reads_never_reach_a_backend(clock):
    class Exploding(MockActionBackend):
        def start(self, *a, **k):
            raise AssertionError("metadata read started an action")

    def no_call(*a):
        raise AssertionError("metadata read called the robot")

    port = BoosterActionPort(simulation=Exploding(), hardware=RosRpcActionBackend(no_call), clock=clock)
    port.facts(), port.approved(), port.spec("wave_hand"), port.records(), port.active(), port.get("x")


def test_a_time_jump_never_lets_a_late_result_beat_the_deadline(clock):
    port, _ = port_with(clock, Scenario.LATE_RESULT)
    port.submit("r", "head_center", "simulate")
    clock.advance(APPROVED["head_center"].timeout_s + 5.0)  # one jump past the deadline and the late report
    record = port.get("r")
    assert record.state == S.TIMED_OUT and port.ignored_reports == 1
    assert record.finished_at == record.started_at + APPROVED["head_center"].timeout_s  # timed out at its deadline


def test_a_report_before_the_deadline_wins_even_in_one_jump(clock):
    port, _ = port_with(clock)
    port.submit("r", "head_center", "simulate")
    clock.advance(APPROVED["head_center"].timeout_s + 5.0)
    record = port.get("r")
    assert record.state == S.COMPLETED and record.finished_at == record.started_at + APPROVED["head_center"].simulated_duration_s
