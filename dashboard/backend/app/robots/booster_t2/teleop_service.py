"""Forwards operator teleop requests to the active feed.

Responsibilities are deliberately narrow:

* reject malformed / out-of-limit requests early with a clear message
  (the ROS teleop core re-validates independently and remains authoritative);
* forward requests to the existing ROS teleop topics;
* release a held deadman if the UI stops refreshing it (lease), so a closed
  browser tab cannot leave the deadman latched.

This is not a safety controller and does not decide whether motion is
authorized; the teleop core's decision is reported back via status.
"""

from __future__ import annotations

import threading
import time
from typing import Optional

from app.config.settings import Settings
from app.models.api import CmdVelRequest, CommandResult
from app.models.common import ErrorCode, execution_mode_for
from app.models.status import Severity
from app.robots.identity import source_robot_id
from app.services.command_guard import ActiveRobotSource, ensure_command_target
from app.services.command_policy import CommandKind
from app.services.errors import ApiProblem
from app.robots.booster_t2.feed import TelemetryFeed
from app.services.log_service import LogService


class CommandRejected(ApiProblem, ValueError):
    """HTTP 422 ``COMMAND_REJECTED``: the request breaks a backend limit."""

    def __init__(self, message: str, robot_id: str) -> None:
        super().__init__(ErrorCode.COMMAND_REJECTED, message, robot_id=robot_id)


class FeedUnavailable(ApiProblem, RuntimeError):
    """HTTP 503 ``RUNTIME_UNAVAILABLE`` (retryable): the feed could not publish."""

    def __init__(self, message: str, robot_id: str) -> None:
        super().__init__(ErrorCode.RUNTIME_UNAVAILABLE, message, robot_id=robot_id)


class TeleopService:
    def __init__(
        self, settings: Settings, feed: TelemetryFeed, logs: LogService, registry: ActiveRobotSource
    ) -> None:
        self._settings = settings
        self._feed = feed
        self._logs = logs
        self._registry = registry
        # The teleop topics belong to the feed's robot: that is the command target.
        self.robot_id = source_robot_id(feed, "teleop command path")
        self._lock = threading.Lock()
        self._deadman_refreshed: Optional[float] = None

    def _result(self, command: str, message: str, request_id: Optional[str]) -> CommandResult:
        return CommandResult(
            robot_id=self.robot_id,
            command=command,
            accepted=True,
            execution_mode=execution_mode_for(self._feed.source),
            request_id=request_id,
            message=message,
            forwarded=True,
            source=self._feed.source,
        )

    def _guard(self, command: str) -> None:
        """Reject before any side effect unless this path's robot is active (G23)."""
        try:
            # STOP only restricts motion; everything else enables or commands it (Stage 21 policy).
            kind = CommandKind.STOP if command == "stop" else CommandKind.MOVEMENT
            ensure_command_target(self._registry, self.robot_id, command, kind)
        except Exception as exc:
            self._logs.add(Severity.WARN, "teleop", f"Command not forwarded: {exc}")
            raise

    def _forward(self, action, *args) -> None:  # type: ignore[no-untyped-def]
        try:
            action(*args)
        except RuntimeError as exc:
            self._logs.add(Severity.ERROR, "teleop", f"Command not forwarded: {exc}")
            raise FeedUnavailable(str(exc), self.robot_id) from exc

    def cmd_vel(self, request: CmdVelRequest) -> CommandResult:
        self._guard("cmd_vel")
        limits = self._settings.limits
        for axis, value, limit in (
            ("vx", request.vx, limits.vx_max),
            ("vy", request.vy, limits.vy_max),
            ("vyaw", request.vyaw, limits.vyaw_max),
        ):
            if abs(value) > limit:
                message = f"{axis}={value} exceeds limit ±{limit}"
                self._logs.add(Severity.WARN, "teleop", f"cmd_vel rejected: {message}")
                raise CommandRejected(message, self.robot_id)
        self._forward(self._feed.publish_cmd_vel, request.vx, request.vy, request.vyaw)
        return self._result("cmd_vel", "cmd_vel forwarded to teleop core", request.request_id)

    def deadman(self, held: bool, request_id: Optional[str] = None) -> CommandResult:
        self._guard("deadman")
        with self._lock:
            self._deadman_refreshed = time.monotonic() if held else None
        self._forward(self._feed.publish_deadman, held)
        return self._result("deadman", f"deadman={'held' if held else 'released'} forwarded", request_id)

    def execute_request(self, requested: bool, request_id: Optional[str] = None) -> CommandResult:
        self._guard("execute_request")
        self._forward(self._feed.publish_execute_request, requested)
        self._logs.add(
            Severity.INFO, "teleop",
            f"Execution {'requested' if requested else 'request withdrawn'} by operator "
            "(core decides; execution remains dry-run)",
        )
        return self._result("execute_request", f"execute_request={requested} forwarded", request_id)

    def stop(self, request_id: Optional[str] = None) -> CommandResult:
        """High-level stop: zero velocity, release deadman and execute request.

        Uses the same teleop topics as every other request; it never issues
        actuator-level commands. Like every operator command it only goes to
        this path's robot; the deadman lease below still releases on its own.
        """
        self._guard("stop")
        with self._lock:
            self._deadman_refreshed = None
        self._forward(self._feed.publish_cmd_vel, 0.0, 0.0, 0.0)
        self._forward(self._feed.publish_deadman, False)
        self._forward(self._feed.publish_execute_request, False)
        self._logs.add(Severity.WARN, "teleop", "STOP requested from dashboard")
        return self._result("stop", "stop forwarded: zero cmd_vel, deadman released", request_id)

    def enforce_deadman_lease(self) -> None:
        with self._lock:
            refreshed = self._deadman_refreshed
            expired = (
                refreshed is not None
                and (time.monotonic() - refreshed) * 1000 > self._settings.deadman_lease_ms
            )
            if expired:
                self._deadman_refreshed = None
        if expired:
            try:
                self._feed.publish_deadman(False)
            except RuntimeError:
                pass
            self._logs.add(Severity.WARN, "teleop", "Deadman lease expired; released deadman")
