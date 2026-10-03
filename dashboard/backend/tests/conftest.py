from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

LOCAL = {"base_url": "http://127.0.0.1:8000", "client": ("127.0.0.1", 50000)}

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.config.settings import Settings  # noqa: E402
from app.main import create_app  # noqa: E402
from app.models.status import DataSource, Link, LinkState  # noqa: E402
from app.ros.topic_cache import TopicCache  # noqa: E402
from app.services.subtitle_log import SubtitleLog  # noqa: E402


class FakeRosFeed:
    """Stands in for RosManager: ROS-mode semantics, test-controlled cache."""

    source = DataSource.ROS
    robot_id = "booster_t2"

    def __init__(self) -> None:
        self.cache = TopicCache()
        self.subtitles = SubtitleLog()
        self.link = Link(state=LinkState.CONNECTED, detail="test")
        self.published: list[tuple] = []
        self.fail = False

    async def start(self) -> None: ...

    async def stop(self) -> None: ...

    def backend_ros_link(self) -> Link:
        return self.link

    def ros_robot_link(self) -> Link:
        return Link(state=LinkState.UNKNOWN, detail="not reported")

    def _record(self, *item) -> None:
        if self.fail:
            raise RuntimeError("ROS 2 not running")
        self.published.append(item)

    def publish_cmd_vel(self, vx, vy, vyaw) -> None:
        self._record("cmd_vel", vx, vy, vyaw)

    def publish_deadman(self, held) -> None:
        self._record("deadman", held)

    def publish_execute_request(self, requested) -> None:
        self._record("execute", requested)


@pytest.fixture
def mock_client():
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
    with TestClient(app, **LOCAL) as client:
        yield client


@pytest.fixture
def ros_feed():
    return FakeRosFeed()


@pytest.fixture
def ros_client(ros_feed):
    app = create_app(Settings(mock_mode=False), feed=ros_feed, run_background=False)
    with TestClient(app, **LOCAL) as client:
        yield client


class FixedActiveRegistry:
    """Test-only active-robot source (Stage 05).

    Lets tests make a robot "active" that the real registry refuses to
    select (Unitree R1 is integration_pending), without weakening the real
    registry's rule. Only ``active()`` is used by the services.
    """

    def __init__(self, robot_id: str) -> None:
        from app.robots.registry import registry

        self._descriptor = registry.get(robot_id)
        assert self._descriptor is not None, robot_id

    def active(self):
        return self._descriptor


@pytest.fixture
def mismatch_feed():
    return FakeRosFeed()


@pytest.fixture
def mismatch_client(mismatch_feed):
    """Booster feed served while the active robot is Unitree R1."""
    app = create_app(
        Settings(mock_mode=False),
        feed=mismatch_feed,
        run_background=False,
        registry=FixedActiveRegistry("unitree_r1"),
    )
    with TestClient(app, **LOCAL) as client:
        yield client
