"""Stage 21: one command-permission policy (G49).

* The policy matrix itself (command_policy.command_refusal), every cell.
* The same matrix through HTTP for every command kind: teleop movement,
  teleop STOP, motion dry run, motion simulate, motion physical.
* Real link transitions from the (fake) ROS feed, the STALE boundary from
  the Stage 11 freshness threshold, recovery sequences, cross-robot
  isolation, failure injection, structured reasons, and an architecture
  guard that no command path bypasses the policy.
"""

from __future__ import annotations

import ast
import dataclasses
import itertools
import json
import subprocess
import sys
import time
from pathlib import Path

import pytest

from app.models.runtime import ConnectionHop, ConnectionState, RuntimeState
from app.services.command_policy import (
    CONNECTION_REASONS,
    CommandConditions,
    CommandKind,
    CommandReason,
    command_kind,
    command_path_connection,
    command_refusal,
)
from tests.conftest import FakeRosFeed
from tests.test_booster_motion_simulation import Sim
from tests.test_common_api import _error

K, R, C = CommandKind, RuntimeState, ConnectionState
BACKEND = Path(__file__).resolve().parents[1]
APP = BACKEND / "app"
SWITCHING = ("booster_t2", "unitree_r1")


def expected(kind: CommandKind, runtime: RuntimeState, link: ConnectionState, switching: bool):
    """The documented matrix (docs/stage21_runtime_command_guard.md), written out."""
    if switching:
        return CommandReason.SWITCHING
    if kind == K.SOFTWARE:
        return None
    if runtime == R.FAILED:
        return CommandReason.RUNTIME_FAILED
    if runtime != R.RUNNING:
        return CommandReason.RUNTIME_UNAVAILABLE
    if kind == K.STOP or link == C.CONNECTED:
        return None
    return {C.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED, C.CONNECTING: CommandReason.CONNECTING,
            C.RECONNECTING: CommandReason.RECONNECTING, C.STALE: CommandReason.TELEMETRY_STALE,
            C.OFFLINE: CommandReason.ROBOT_OFFLINE, C.ERROR: CommandReason.CONNECTION_ERROR}[link]


# ---- the policy ---------------------------------------------------------------------------------------


@pytest.mark.parametrize("kind,runtime,link,switching", list(itertools.product(K, R, C, (False, True))))
def test_every_cell_of_the_permission_matrix(kind, runtime, link, switching):
    refusal = command_refusal("booster_t2", "cmd", kind, CommandConditions(runtime, link, SWITCHING if switching else None))
    want = expected(kind, runtime, link, switching)
    assert (refusal.reason if refusal else None) == want
    if refusal is not None:
        assert refusal.message.startswith("cmd refused") and "Traceback" not in refusal.message


def test_g49_offline_stale_and_error_never_allow_movement():
    for link in (C.OFFLINE, C.STALE, C.ERROR, C.CONNECTING, C.RECONNECTING, C.DEGRADED):
        refusal = command_refusal("booster_t2", "cmd_vel", K.MOVEMENT, CommandConditions(R.RUNNING, link))
        assert refusal is not None and refusal.reason == CONNECTION_REASONS[link]
        assert refusal.details == {"connection_state": link.value}


def test_only_command_path_hops_decide_movement():
    optional = ConnectionHop(key="camera", label="Camera", state=C.DEGRADED, command_path=False)
    command = ConnectionHop(key="ros", label="ROS 2", state=C.CONNECTED)
    assert command_path_connection([command, optional], C.DEGRADED) == C.CONNECTED  # optional degradation: allowed
    assert command_path_connection([command.model_copy(update={"state": C.DEGRADED}), optional], C.CONNECTED) == C.DEGRADED
    assert command_path_connection([], C.STALE) == C.STALE  # no hop reported: the robot-level state


def test_motion_modes_map_to_kinds():
    assert [command_kind(m) for m in ("dry_run", "simulate", "physical")] == [K.SOFTWARE, K.SOFTWARE, K.MOVEMENT]


# ---- every command kind through HTTP --------------------------------------------------------------------


def _force(s: Sim, monkeypatch, link: ConnectionState, runtime: RuntimeState = R.RUNNING):
    """Booster's runtime record and command-path hops at the given states (the real guard decides)."""
    adapter = s.app.state.services.registry.adapter("booster_t2")
    original = type(adapter).runtime_evidence

    def evidence(self=adapter):
        e = original(self)
        return e.model_copy(update={"connection": link, "hops": [h.model_copy(update={"state": link}) for h in e.hops]})

    monkeypatch.setattr(adapter, "runtime_evidence", evidence)
    manager = s.app.state.services.runtime_manager
    manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=runtime)


def _commands(s: Sim, i: int):
    return {
        "teleop movement": (K.MOVEMENT, s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05})),
        "teleop stop": (K.STOP, s.client.post("/api/robots/booster_t2/teleop/stop")),
        "dry_run": (K.SOFTWARE, s.post("head_center", mode="dry_run", request_id=f"d{i}")),
        "simulate": (K.SOFTWARE, s.post("head_center", mode="simulate", request_id=f"s{i}")),
        "physical": (K.MOVEMENT, s.post("head_center", mode="physical", request_id=f"p{i}")),
    }


@pytest.mark.parametrize("runtime", list(R))
def test_every_command_kind_for_every_runtime_and_connection_state(runtime, monkeypatch):
    with Sim() as s:
        for i, link in enumerate(C):
            _force(s, monkeypatch, link, runtime)
            for name, (kind, response) in _commands(s, i).items():
                want = expected(kind, runtime, link, False)
                if want is not None:
                    assert _error(response, "RUNTIME_UNAVAILABLE")["details"]["reason"] == want.value, (name, runtime, link)
                elif name == "physical":
                    # Passed the guard: refused by the physical execution policy, never executed.
                    assert _error(response, "COMMAND_DISABLED")["details"]["reason"] == "physical_execution_disabled", link
                else:
                    assert response.status_code == 200, (name, runtime, link, response.text)
            s.clock.advance(5.0)  # the simulated action ends before the next round
        moving = [p for p in s.feed.published if p not in (("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False))]
        assert moving == ([("cmd_vel", 0.05, 0.0, 0.0)] if runtime == R.RUNNING else [])  # movement only when CONNECTED


def test_switching_refuses_every_kind(monkeypatch):
    with Sim() as s:
        monkeypatch.setattr(s.app.state.services.runtime_manager, "_switching", SWITCHING)
        for name, (_, response) in _commands(s, 0).items():
            assert _error(response, "RUNTIME_UNAVAILABLE")["details"]["reason"] == "switching", name
        assert s.feed.published == [] and s.backend.starts == []


# ---- real link transitions ---------------------------------------------------------------------------------


def _permissions(s: Sim) -> dict:
    snap = s.client.get("/api/robots/booster_t2/runtime").json()
    return {p["kind"]: (p["allowed"], p["reason"]) for p in snap["command_permissions"]}


def _age(feed: FakeRosFeed, seconds: float):
    """The robot's state topics were last received ``seconds`` ago (fake clock on the cache)."""
    feed.robot_live(False)
    for topic in list(feed.cache._entries):
        if topic in ("/low_state", "/robot_states"):
            m = feed.cache._entries[topic]
            feed.cache._entries[topic] = dataclasses.replace(m, received_mono=time.monotonic() - seconds)


def test_recovery_offline_connecting_connected_changes_permission_each_step():
    with Sim() as s:
        s.feed.robot_live(False)
        s.feed.cache.clear()  # the robot has sent nothing: robot hop OFFLINE
        assert _permissions(s)["movement"] == (True, None)
        assert s.client.get("/api/robots/booster_t2/runtime").json()["connection_state"] == "OFFLINE"
        assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200
        assert s.feed.published[-1] == ("cmd_vel", 0.05, 0.0, 0.0)
        s.feed.robot_live()
        s.feed.link = s.feed.link.model_copy(update={"state": "UNKNOWN", "detail": "Discovering ROS graph"})
        assert _permissions(s)["movement"] == (False, "connecting")
        s.feed.link = s.feed.link.model_copy(update={"state": "CONNECTED", "detail": "test"})
        assert _permissions(s)["movement"] == (True, None)  # no cached permission
        assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200


def _frozen_status_clock(monkeypatch) -> list[float]:
    """Pin the clock the Booster status service reads freshness with (no real-time margin in the test)."""
    from types import SimpleNamespace

    from app.robots.booster_t2 import status_service

    clock = [time.monotonic()]
    monkeypatch.setattr(status_service, "time", SimpleNamespace(monotonic=lambda: clock[0], time=time.time))
    return clock


def _age_at(feed: FakeRosFeed, now: float, seconds: float):
    """As ``_age``, measured from the pinned clock ``now``."""
    feed.robot_live(False)
    for topic in list(feed.cache._entries):
        if topic in ("/low_state", "/robot_states"):
            m = feed.cache._entries[topic]
            feed.cache._entries[topic] = dataclasses.replace(m, received_mono=now - seconds)


def test_stale_boundaries_follow_the_stage11_thresholds(monkeypatch):
    low_state, robot_states = 1.0, 3.0  # Settings.robot_stale_ms, robot_states_stale_ms
    with Sim() as s:
        clock = _frozen_status_clock(monkeypatch)
        _age_at(s.feed, clock[0], low_state - 0.2)
        assert _permissions(s)["movement"] == (True, None)
        _age_at(s.feed, clock[0], low_state + 0.2)  # low_state stale, /robot_states still fresh: the robot hop is DEGRADED
        assert _permissions(s)["movement"] == (True, None)
        _age_at(s.feed, clock[0], robot_states + 0.2)  # all robot data stopped: STALE
        assert _permissions(s)["movement"] == (True, None)
        assert _permissions(s)["stop"] == (True, None) and _permissions(s)["software"] == (True, None)
        s.feed.robot_live()  # data again: connected
        clock[0] = time.monotonic()
        assert _permissions(s)["movement"] == (True, None)


def test_recovery_connected_stale_reconnecting_connected(monkeypatch):
    with Sim() as s:
        assert _permissions(s)["movement"] == (True, None)
        _age(s.feed, 5.0)
        assert _permissions(s)["movement"] == (True, None)
        _force(s, monkeypatch, C.RECONNECTING)  # no adapter reports RECONNECTING today: forced on the hops
        assert _permissions(s)["movement"] == (False, "reconnecting") and _permissions(s)["stop"] == (True, None)
        monkeypatch.undo()
        s.feed.robot_live()
        assert _permissions(s)["movement"] == (True, None)


def test_error_and_degraded_links_from_the_ros_hop():
    with Sim() as s:
        for state, reason in (("ERROR", "connection_error"), ("DEGRADED", "command_path_degraded"), ("DISCONNECTED", "robot_offline")):
            s.feed.link = s.feed.link.model_copy(update={"state": state})
            assert _permissions(s)["movement"] == (False, reason), state
            assert _permissions(s)["software"] == (True, None)


# ---- cross-robot ------------------------------------------------------------------------------------------------


def test_a_command_is_judged_only_by_its_own_robots_state(monkeypatch):
    with Sim(unitree_selectable=True) as s:
        unitree = s.app.state.services.registry.adapter("unitree_r1")
        calls = []
        original = unitree.runtime_evidence
        monkeypatch.setattr(unitree, "runtime_evidence", lambda: calls.append(1) or original())
        assert s.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.05}).status_code == 200
        assert calls == []  # Unitree's state is never consulted for a Booster command
        manager = s.app.state.services.runtime_manager
        # Unitree's own (unloaded) runtime decides its movement, whatever Booster's state.
        block = manager.command_block("unitree_r1", "physical", K.MOVEMENT)
        assert block.details["reason"] == "runtime_unavailable" and block.robot_id == "unitree_r1"
        assert manager.command_block("unitree_r1", "dry run", K.SOFTWARE) is None


# ---- failure injection ------------------------------------------------------------------------------------------


def test_no_command_escapes_injected_failures(monkeypatch):
    with Sim("unavailable") as s:
        assert _error(s.post(request_id="u"), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "action_interface_unavailable"
        for link, runtime in ((C.ERROR, R.RUNNING), (C.STALE, R.RUNNING), (C.CONNECTED, R.FAILED)):
            _force(s, monkeypatch, link, runtime)
            for name in ("teleop movement", "physical"):
                assert _commands(s, 0)[name][1].status_code == 503, (name, link, runtime)
        # Only STOP reached ROS (zero velocity, releases): no movement escaped.
        assert all(p in (("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)) for p in s.feed.published)
        assert s.backend.starts == []


def test_unitree_prerequisites_are_not_bypassed_in_a_booster_owned_process():
    """Software modes no longer need Unitree's runtime; its own gate (enabled / initialized / armed) still decides."""
    code = (
        "import sys, json; sys.path.insert(0, %r)\n"
        "from fastapi.testclient import TestClient\n"
        "from app.config.settings import Settings\n"
        "from app.main import create_app\n"
        "from app.robots.booster_t2 import BoosterT2Adapter\n"
        "from app.robots.registry import RobotRegistry\n"
        "from app.robots.unitree_r1 import UnitreeR1Adapter\n"
        "from app.robots.unitree_r1.simulation import UnitreeSimulationConfig\n"
        "from tests.conftest import LOCAL, FakeRosFeed\n"
        "out = {}\n"
        "for session in ('disabled', 'armed'):\n"
        "    u = UnitreeR1Adapter(simulation=UnitreeSimulationConfig(session=session, posture='DAMP'))\n"
        "    app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False,\n"
        "                     registry=RobotRegistry([BoosterT2Adapter(), u]))\n"
        "    with TestClient(app, **LOCAL) as c:\n"
        "        c.post('/api/robots/active/unitree_r1')\n"
        "        r = c.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'simulate'}).json()\n"
        "        p = c.post('/api/robots/unitree_r1/motions/stance/request', json={'mode': 'physical'}).json()\n"
        "        out[session] = [r['state'], r['message'], p['detail']['details']['reason']]\n"
        "print(json.dumps(out))" % str(BACKEND)
    )
    run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, timeout=180)
    assert run.returncode == 0, run.stderr[-2000:]
    out = json.loads(run.stdout.strip().splitlines()[-1])
    assert out["disabled"][0] == "REJECTED" and "enable_commands=False" in out["disabled"][1]
    assert out["armed"][0] == "ACKNOWLEDGED"
    assert out["disabled"][2] == out["armed"][2] == "runtime_unavailable"  # physical: Unitree's runtime is not running


def test_unitree_simulation_coexists_with_rclpy_in_one_process():
    pytest.importorskip("rclpy")
    code = (
        "import sys; sys.path.insert(0, %r)\n"
        "import rclpy; rclpy.init(); node = rclpy.create_node('coexist_probe')\n"
        "from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig\n"
        "from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig, build_simulated_manager\n"
        "m = build_simulated_manager(str(UnitreeR1RuntimeConfig().source_dir), UnitreeSimulationConfig(session='armed', posture='DAMP'), SimulatedR1Rpc())\n"
        "print(m.execute('stance')); node.destroy_node(); rclpy.shutdown()" % str(BACKEND)
    )
    run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=BACKEND, timeout=180)
    assert run.returncode == 0 and run.stdout.strip().endswith("0"), run.stderr[-2000:]


# ---- snapshot and architecture ------------------------------------------------------------------------------------


def test_the_runtime_snapshot_reports_one_permission_per_kind():
    with Sim() as s:
        snap = s.client.get("/api/robots/booster_t2/runtime").json()
        assert [p["kind"] for p in snap["command_permissions"]] == ["movement", "stop", "software"]
        assert snap["commands_enabled"] is snap["command_permissions"][0]["allowed"]
        unitree = s.client.get("/api/robots/unitree_r1/runtime").json()["command_permissions"]
        assert {p["kind"]: p["reason"] for p in unitree} == {"movement": "commands_disabled", "stop": "commands_disabled", "software": "commands_disabled"}


COMMAND_PATHS = {
    "robots/booster_t2/teleop_service.py": ("cmd_vel", "deadman", "execute_request", "stop"),
    "robots/booster_t2/motion_service.py": ("request",),
    "robots/unitree_r1/motions.py": ("request",),
}


def test_every_command_path_goes_through_the_guard_with_an_explicit_kind():
    for module, methods in COMMAND_PATHS.items():
        tree = ast.parse((APP / module).read_text())
        functions = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
        guard_calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "ensure_command_target"]
        assert guard_calls and all(len(c.args) == 4 for c in guard_calls), module  # target, robot, command, kind
        for name in methods:
            body = ast.unparse(functions[name])
            assert "ensure_command_target" in body or "self._guard(" in body, (module, name)


def test_no_command_path_decides_on_connection_states_itself():
    """Only the policy (and the evidence / health that report states) compare connection states."""
    # safety_service (Stage 24) only maps states to display statuses; it decides no command.
    allowed = {"services/command_policy.py", "services/runtime_manager.py", "services/health_service.py", "robots/base.py",
               "services/safety_service.py",
               "models/runtime.py", "models/health.py", "robots/booster_t2/evidence.py", "robots/unitree_r1/lifecycle.py"}
    for path in sorted(APP.rglob("*.py")):
        rel = path.relative_to(APP).as_posix()
        if rel in allowed:
            continue
        tree = ast.parse(path.read_text())
        uses = [ast.unparse(n) for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                and n.value.id == "ConnectionState" and n.attr in {"OFFLINE", "STALE", "ERROR", "CONNECTING", "RECONNECTING", "DEGRADED"}]
        assert uses == [], (rel, uses)


def test_the_manager_delegates_to_the_policy():
    tree = ast.parse((APP / "services" / "runtime_manager.py").read_text())
    block = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "_lifecycle_block")
    assert "command_refusal(" in ast.unparse(block)
    assert "_TRANSITIONAL_LINKS" not in (APP / "services" / "runtime_manager.py").read_text()
