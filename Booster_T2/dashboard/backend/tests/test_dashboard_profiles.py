from __future__ import annotations

import json
from types import SimpleNamespace

import pytest

from app.api import simulation
from app.api.errors import ApiProblem
from app.config.settings import Settings, load_settings
from app.main import create_app
from app.models.common import ErrorCode
from app.services.retarget_library import retarget_library
from tests.conftest import FakeRosFeed


def test_direct_ros_launch_defaults_to_monitoring(monkeypatch):
    monkeypatch.setenv("DASHBOARD_MOCK_MODE", "false")
    monkeypatch.delenv("DASHBOARD_PROFILE", raising=False)
    settings = load_settings()
    assert settings.monitoring_only
    assert not settings.simulation_enabled


@pytest.mark.parametrize("profile", ["demonstration", "monitoring", "guarded_control"])
def test_non_simulation_profiles_reject_virtual_commands(profile, tmp_path, monkeypatch):
    monkeypatch.setattr(simulation, "FRAME_DIR", tmp_path)
    (tmp_path / "gazebo.jpg").write_bytes(b"test")
    services = SimpleNamespace(settings=Settings(mock_mode=profile == "demonstration", profile=profile))
    status = simulation.status(services)
    assert status["profile"] == profile
    assert not status["enabled"] and not status["gazebo"] and status["robot"] is None
    with pytest.raises(ApiProblem) as refused:
        simulation.require_simulation(SimpleNamespace(method="POST"), services)
    assert refused.value.code == ErrorCode.RUNTIME_UNAVAILABLE


def test_monitoring_has_no_command_path():
    feed = FakeRosFeed()
    app = create_app(Settings(mock_mode=False, profile="monitoring"), feed=feed, run_background=False)
    assert app.state.services.teleop is None
    assert not feed.published


def test_simulation_ros_can_observe_but_has_no_ros_teleop(tmp_path, monkeypatch):
    monkeypatch.setattr(simulation, "FRAME_DIR", tmp_path)
    (tmp_path / "gazebo.jpg").write_bytes(b"test")
    (tmp_path / "physical-rviz.jpg").write_bytes(b"test")
    feed = FakeRosFeed()
    app = create_app(Settings(mock_mode=False, profile="simulation_ros"), feed=feed, run_background=False)
    assert app.state.services.teleop is None
    status = simulation.status(app.state.services)
    assert status["enabled"] and status["gazebo"] and not status["physical-rviz"]
    assert not feed.published


def test_simulation_command_refuses_another_selected_robot():
    services = SimpleNamespace(
        settings=Settings(profile="simulation"),
        registry=SimpleNamespace(active=lambda: SimpleNamespace(id="unitree_r1")),
    )
    with pytest.raises(ApiProblem) as refused:
        simulation.require_simulation(SimpleNamespace(method="POST"), services)
    assert refused.value.code == ErrorCode.COMMAND_DISABLED


def test_retarget_library_reports_only_local_success_artifacts(tmp_path, monkeypatch):
    monkeypatch.setenv("DASHBOARD_RETARGET_LIBRARY", str(tmp_path))
    (tmp_path / "clip.npz").write_bytes(b"artifact placeholder")
    record = {"status": "success", "output": "clip.npz", "mode": "whole", "duration_s": 1.2,
              "label": "Test clip", "output_frames": 48, "source": "/private/path/test.bvh"}
    (tmp_path / "manifest.json").write_text(json.dumps({
        "schema": 1, "motions": [record, {**record, "output": "../outside.npz"}, {"status": "failed"}],
    }))
    assert retarget_library()["clips"] == [
        {"artifact": "clip.npz", "label": "Test clip", "mode": "whole", "duration_s": 1.2, "frames": 48},
    ]


def test_simulation_ipc_commands_use_the_simulator_socket(tmp_path, monkeypatch):
    monkeypatch.setattr(simulation, "FRAME_DIR", tmp_path)
    (tmp_path / "robot.json").write_text(json.dumps({
        "activity": "Fixture", "position": [0, 0, 0], "heading_deg": 0,
        "speed_mps": 0, "sim_seconds": 0, "automatic": True,
    }))
    packets = []

    class Datagram:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return None

        def setblocking(self, _):
            pass

        def sendto(self, payload, address):
            packets.append((payload, address))

    monkeypatch.setattr(simulation.socket, "socket", lambda *_: Datagram())
    assert simulation.submit_motion(simulation.MotionInput(command="manual")) == {"accepted": True}
    assert packets == [(b"manual", str(tmp_path / "control.sock"))]
