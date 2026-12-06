from __future__ import annotations

import dataclasses
import json
import sys
import time
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

LOCAL = {"base_url": "http://127.0.0.1:8000", "client": ("127.0.0.1", 50000)}

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.config.settings import Settings  # noqa: E402
from app.main import create_app  # noqa: E402
from app.models.status import DataSource, Link, LinkState  # noqa: E402
from app.robots.base import RobotAdapter  # noqa: E402
from app.robots.booster_t2 import BoosterT2Adapter  # noqa: E402
from app.robots.registry import RobotRegistry  # noqa: E402
from app.robots.booster_t2.ros.topic_cache import TopicCache  # noqa: E402
from app.robots.booster_t2.subtitle_log import SubtitleLog  # noqa: E402


class LiveTopicCache(TopicCache):
    """A TopicCache whose ``live`` topics always read as just received (no flaky freshness)."""

    def __init__(self) -> None:
        super().__init__()
        self.live: set[str] = set()

    def get(self, topic):  # type: ignore[no-untyped-def]
        message = super().get(topic)
        if message is not None and topic in self.live:
            return dataclasses.replace(message, received_mono=time.monotonic(), received_wall_ms=time.time() * 1000.0)
        return message


class FakeRosFeed:
    """Stands in for RosManager: ROS-mode semantics, test-controlled cache.

    No robot data until ``robot_live()``: with the Stage 21 command policy the
    robot hop is then OFFLINE and movement commands are refused, as for a real
    robot that sends nothing.
    """

    source = DataSource.ROS
    robot_id = "booster_t2"

    def __init__(self) -> None:
        self.cache = LiveTopicCache()
        self.subtitles = SubtitleLog()
        self.link = Link(state=LinkState.CONNECTED, detail="test")
        self.published: list[tuple] = []
        self.fail = False

    async def start(self) -> None: ...

    async def stop(self) -> None: ...

    def robot_live(self, live: bool = True) -> "FakeRosFeed":
        """The robot sends its state topics (always fresh) — or, with ``live=False``, stops (they go stale)."""
        from tests.test_robot_state import SETTINGS, conv as converter, low_state

        topics = (SETTINGS.robot_topics.low_state, SETTINGS.robot_topics.robot_states)
        if live:
            self.cache.put(topics[0], json.dumps({**converter.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}))
            self.cache.put(topics[1], json.dumps({"current_mode": 1, "current_body_control": 2, "current_actions": []}))
            self.cache.live.update(topics)
        else:
            self.cache.live.difference_update(topics)
        return self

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


class FixedActiveRegistry(RobotRegistry):
    """Test-only registry with a fixed active robot (Stage 05).

    Lets tests make a robot "active" that the real registry refuses to
    select (Unitree R1 is integration_pending), without weakening the real
    registry's rule. Lookups behave like the real registry; ``adapters``
    replaces the registered adapters (Stage 06 tests).
    """

    def __init__(self, robot_id: str, adapters=None) -> None:
        super().__init__(adapters)
        assert self.get(robot_id) is not None, robot_id
        self._active_robot_id = robot_id


class DescriptorAdapter(RobotAdapter):
    """Test adapter: a fixed descriptor and no runtime at all."""

    def __init__(self, descriptor) -> None:
        self._descriptor = descriptor

    @property
    def descriptor(self):
        return self._descriptor


def robot_variant(robot_id: str, **changes) -> DescriptorAdapter:
    """A registered robot's descriptor with changed fields (e.g. integration_state)."""
    base = RobotRegistry().get(robot_id)
    capabilities = base.capabilities.model_copy(update=changes.pop("capabilities", {}))
    return DescriptorAdapter(base.model_copy(update={**changes, "capabilities": capabilities}))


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


@pytest.fixture
def two_robots():
    """Booster owns the runtime; a test-only selectable Unitree without command paths (Stages 14-15)."""
    feed = FakeRosFeed()
    registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="available")])
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        yield client, feed


@pytest.fixture
def live_ros_client(ros_feed):
    """ROS mode with the robot's state topics live: robot hop CONNECTED (Stage 21 movement policy)."""
    ros_feed.robot_live()
    app = create_app(Settings(mock_mode=False), feed=ros_feed, run_background=False)
    with TestClient(app, **LOCAL) as client:
        yield client
