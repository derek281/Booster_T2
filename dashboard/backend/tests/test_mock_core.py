"""MockTeleopCore must agree with ros_teleop_core.cpp decision rules."""

import time

from app.config.settings import Settings
from app.robots.booster_t2.mock_feed import MockFeed, MockTeleopCore


def core() -> MockTeleopCore:
    return MockTeleopCore(Settings())


def test_initial_no_command():
    c = core()
    assert c.decision["reason"] == "NO_COMMAND"
    assert c.decision["stop_required"] is True


def test_deadman_required():
    c = core()
    c.accept(0.08, 0.0, 0.0)
    assert c.decision["reason"] == "DEADMAN_NOT_HELD"
    assert c.decision["command"] == {"vx": 0.0, "vy": 0.0, "vyaw": 0.0}


def test_valid_dry_run_and_execute_request():
    c = core()
    c.set_deadman(True)
    c.accept(0.08, 0.06, 0.15)
    assert c.decision["valid"] is True
    assert c.decision["reason"] == "VALID_DRY_RUN"
    assert c.decision["dry_run_only"] is True
    c.set_execute_requested(True)
    c.accept(0.08, 0.06, 0.15)
    assert c.decision["reason"] == "VALID_EXECUTION_REQUEST_DRY_RUN"
    assert c.decision["dry_run_only"] is True


def test_limits_inclusive_and_rejected():
    c = core()
    c.set_deadman(True)
    c.accept(1.5, -0.5, 1.0)
    assert c.decision["valid"] is True
    c.accept(1.5001, 0.0, 0.0)
    assert c.decision["reason"] == "COMPONENT_LIMIT_REJECTED"


def test_non_finite():
    c = core()
    c.set_deadman(True)
    c.accept(float("nan"), 0.0, 0.0)
    assert c.decision["reason"] == "NON_FINITE_COMMAND"


def test_deadman_release_and_watchdog():
    c = core()
    c.set_deadman(True)
    c.accept(0.08, 0.0, 0.0)
    c.set_deadman(False)
    assert c.decision["reason"] == "DEADMAN_RELEASED"
    c._last_command = time.monotonic() - 1.0
    c.evaluate_watchdog()
    assert c.decision["reason"] == "WATCHDOG_TIMEOUT"


def test_mock_feed_never_reports_execution_enabled():
    feed = MockFeed(Settings(mock_scenario="demo"))
    for _ in range(450):  # > one 40 s demo cycle worth of ticks
        feed._started -= 0.1
        feed.tick()
    import json
    status = json.loads(feed.cache.get(Settings().topics.bridge_status).raw)
    assert status["execution_enabled"] is False
    assert json.loads(feed.cache.get(Settings().topics.teleop_status).raw)["dry_run_only"] is True
