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
        # Stage 30 audit: the last forwarded value per command, and identical repeats since (keep-alives).
        self._last_forwarded: dict[str, tuple[object, int]] = {}

    def _log(self, severity: Severity, message: str, code: str, request_id: Optional[str] = None, **details: object) -> None:
        self._logs.add(severity, "teleop", message, robot_id=self.robot_id, category="teleop", code=code, request_id=request_id,
                       execution_mode=execution_mode_for(self._feed.source).value, details=details or None)

    def _audit_forward(self, command: str, value: object, message: str, request_id: Optional[str]) -> None:
        """Log every forwarded command; an identical keep-alive repeat is counted into the next change."""
        with self._lock:
            last = self._last_forwarded.get(command)
            if last is not None and last[0] == value:
                self._last_forwarded[command] = (value, last[1] + 1)
                return
            repeats = last[1] if last is not None else 0
            self._last_forwarded[command] = (value, 0)
        self._log(Severity.INFO, message, "command_forwarded", request_id, command=command,
                  **({"previous_repeats": repeats} if repeats else {}))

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

    def _guard(self, command: str, request_id: Optional[str] = None) -> None:
        """Reject before any side effect unless this path's robot is active (G23)."""
        try:
            # STOP only restricts motion; everything else enables or commands it (Stage 21 policy).
            kind = CommandKind.STOP if command == "stop" else CommandKind.MOVEMENT
            ensure_command_target(self._registry, self.robot_id, command, kind)
        except Exception as exc:
            self._log(Severity.WARN, f"Command not forwarded: {exc}", "command_refused", request_id, command=command)
            raise

    def _forward(self, action, *args) -> None:  # type: ignore[no-untyped-def]
        try:
            action(*args)
        except RuntimeError as exc:
            self._log(Severity.ERROR, f"Command not forwarded: {exc}", "command_failed")
            raise FeedUnavailable(str(exc), self.robot_id) from exc

    def cmd_vel(self, request: CmdVelRequest) -> CommandResult:
        self._guard("cmd_vel", request.request_id)
        limits = self._settings.limits
        for axis, value, limit in (
            ("vx", request.vx, limits.vx_max),
            ("vy", request.vy, limits.vy_max),
            ("vyaw", request.vyaw, limits.vyaw_max),
        ):
            if abs(value) > limit:
                message = f"{axis}={value} exceeds limit ±{limit}"
                self._log(Severity.WARN, f"cmd_vel rejected: {message}", "command_rejected", request.request_id, command="cmd_vel")
                raise CommandRejected(message, self.robot_id)
        self._forward(self._feed.publish_cmd_vel, request.vx, request.vy, request.vyaw)
        velocity = (request.vx, request.vy, request.vyaw)
        self._audit_forward("cmd_vel", velocity, f"cmd_vel forwarded: vx={request.vx} vy={request.vy} vyaw={request.vyaw}", request.request_id)
        return self._result("cmd_vel", "cmd_vel forwarded to teleop core", request.request_id)

    def deadman(self, held: bool, request_id: Optional[str] = None) -> CommandResult:
        self._guard("deadman", request_id)
        with self._lock:
            self._deadman_refreshed = time.monotonic() if held else None
        self._forward(self._feed.publish_deadman, held)
        self._audit_forward("deadman", held, f"deadman {'held' if held else 'released'} forwarded", request_id)
        return self._result("deadman", f"deadman={'held' if held else 'released'} forwarded", request_id)

    def execute_request(self, requested: bool, request_id: Optional[str] = None) -> CommandResult:
        self._guard("execute_request", request_id)
        self._forward(self._feed.publish_execute_request, requested)
        self._log(Severity.INFO, f"Execution {'requested' if requested else 'request withdrawn'} by operator "
                  "(core decides; execution remains dry-run)", "command_forwarded", request_id, command="execute_request")
        return self._result("execute_request", f"execute_request={requested} forwarded", request_id)

    def stop(self, request_id: Optional[str] = None) -> CommandResult:
        """High-level stop: zero velocity, release deadman and execute request.

        Uses the same teleop topics as every other request; it never issues
        actuator-level commands. Like every operator command it only goes to
        this path's robot; the deadman lease below still releases on its own.
        """
        self._guard("stop", request_id)
        with self._lock:
            self._deadman_refreshed = None
        self._forward(self._feed.publish_cmd_vel, 0.0, 0.0, 0.0)
        self._forward(self._feed.publish_deadman, False)
        self._forward(self._feed.publish_execute_request, False)
        with self._lock:  # after a STOP the next command is logged even if it repeats an earlier one
            self._last_forwarded.clear()
        self._log(Severity.WARN, "STOP requested from dashboard", "command_forwarded", request_id, command="stop")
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
            with self._lock:
                self._last_forwarded["deadman"] = (False, 0)
            self._log(Severity.WARN, "Deadman lease expired; released deadman", "deadman_lease_expired")
