"""Publishes operator requests to the existing ROS teleop topics.

This is the only place the dashboard writes to ROS. It publishes the same
high-level messages an operator tool would (Twist / Bool) to the Section 35
teleop node, which owns validation, watchdog and dry-run enforcement.
Nothing here talks to the Booster SDK or to any joint-level interface.
"""

from __future__ import annotations

from typing import Any

from app.config.settings import TopicNames


class TeleopBridge:
    def __init__(self, node: Any, topics: TopicNames) -> None:
        from geometry_msgs.msg import Twist
        from std_msgs.msg import Bool

        self._twist_type = Twist
        self._bool_type = Bool
        # Depth 1 for cmd_vel: a backlog of old velocity requests is useless.
        self._cmd_vel = node.create_publisher(Twist, topics.teleop_cmd_vel, 1)
        self._deadman = node.create_publisher(Bool, topics.teleop_deadman, 10)
        self._execute = node.create_publisher(
            Bool, topics.teleop_execute_enable, 10
        )

    def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -> None:
        msg = self._twist_type()
        msg.linear.x = float(vx)
        msg.linear.y = float(vy)
        msg.angular.z = float(vyaw)
        self._cmd_vel.publish(msg)

    def publish_deadman(self, held: bool) -> None:
        self._deadman.publish(self._bool_type(data=bool(held)))

    def publish_execute_request(self, requested: bool) -> None:
        self._execute.publish(self._bool_type(data=bool(requested)))
