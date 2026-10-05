"""The ROS domain the dashboard joins is the one its settings report (env, persisted or default)."""

from __future__ import annotations

import asyncio
import sys
import types

import pytest

from app.config.settings import Settings, load_settings
from app.robots.booster_t2.ros.ros_manager import RosManager


@pytest.fixture
def fake_rclpy(monkeypatch):
    """Records rclpy.init's arguments; create_node fails so start() stops right after init."""
    calls: list[dict] = []
    rclpy = types.ModuleType("rclpy")
    rclpy.init = lambda **kwargs: calls.append(kwargs)

    def create_node(*_a, **_k):
        raise RuntimeError("stop after init")

    rclpy.create_node = create_node
    context = types.ModuleType("rclpy.context")
    context.Context = object
    executors = types.ModuleType("rclpy.executors")
    executors.SingleThreadedExecutor = object
    for name, module in (("rclpy", rclpy), ("rclpy.context", context), ("rclpy.executors", executors)):
        monkeypatch.setitem(sys.modules, name, module)
    for name in ("status_bridge", "teleop_bridge"):
        stub = types.ModuleType(f"app.robots.booster_t2.ros.{name}")
        stub.StatusBridge = stub.TeleopBridge = object
        monkeypatch.setitem(sys.modules, stub.__name__, stub)
    return calls


@pytest.mark.parametrize("domain_id", [0, 20, 232])
def test_rclpy_joins_the_configured_domain(fake_rclpy, domain_id):
    asyncio.run(RosManager(Settings(ros_domain_id=domain_id)).start())
    assert len(fake_rclpy) == 1
    assert fake_rclpy[0]["domain_id"] == domain_id


def test_persisted_domain_applies_without_the_environment_variable(fake_rclpy, monkeypatch):
    monkeypatch.delenv("ROS_DOMAIN_ID", raising=False)
    asyncio.run(RosManager(Settings(ros_domain_id=20)).start())
    assert fake_rclpy[0]["domain_id"] == 20


@pytest.mark.parametrize("raw, reported", [("300", 232), ("abc", 0), ("-1", 0)])
def test_out_of_range_environment_joins_the_domain_it_reports(fake_rclpy, monkeypatch, raw, reported):
    monkeypatch.setenv("ROS_DOMAIN_ID", raw)
    settings = load_settings()
    assert settings.ros_domain_id == reported
    asyncio.run(RosManager(settings).start())
    assert fake_rclpy[0]["domain_id"] == reported
