"""Interface between the API layer and whatever produces telemetry.

Two implementations exist:

* ``RosManager`` (app.robots.booster_t2.ros.ros_manager): real ROS 2 topics via rclpy.
* ``MockFeed`` (app.robots.booster_t2.mock_feed): simulated bridge output, no ROS.

Both write raw bridge JSON into a ``TopicCache`` so the translation path is
identical in mock and ROS mode. Route handlers only ever see this protocol.
"""

from __future__ import annotations

from typing import Protocol

from app.models.robots import RobotId
from app.models.status import DataSource, Link
from app.robots.booster_t2.ros.topic_cache import TopicCache
from app.robots.booster_t2.subtitle_log import SubtitleLog


class TelemetryFeed(Protocol):
    source: DataSource
    # The robot this feed's data and command topics belong to (Stage 05).
    # Every robot-specific payload built from the feed carries it.
    robot_id: RobotId
    cache: TopicCache
    # Robot AI conversation (rt/ai_subtitle), read-only.
    subtitles: SubtitleLog

    async def start(self) -> None: ...

    async def stop(self) -> None: ...

    def backend_ros_link(self) -> Link: ...

    def ros_robot_link(self) -> Link: ...

    def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -> None: ...

    def publish_deadman(self, held: bool) -> None: ...

    def publish_execute_request(self, requested: bool) -> None: ...
