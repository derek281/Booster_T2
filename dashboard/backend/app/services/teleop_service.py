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
from app.models.status import Severity
from app.services.feed import TelemetryFeed
from app.services.log_service import LogService


class CommandRejected(ValueError):
    pass


class FeedUnavailable(RuntimeError):
    pass


class TeleopService:
    def __init__(self, settings: Settings, feed: TelemetryFeed, logs: LogService) -> None:
        self._settings = settings
        self._feed = feed
        self._logs = logs
        self._lock = threading.Lock()
        self._deadman_refreshed: Optional[float] = None

    def _result(self, message: str) -> CommandResult:
        return CommandResult(forwarded=True, source=self._feed.source, message=message)

    def _forward(self, action, *args) -> None:  # type: ignore[no-untyped-def]
        try:
            action(*args)
        except RuntimeError as exc:
            self._logs.add(Severity.ERROR, "teleop", f"Command not forwarded: {exc}")
            raise FeedUnavailable(str(exc)) from exc

    def cmd_vel(self, request: CmdVelRequest) -> CommandResult:
        limits = self._settings.limits
        for axis, value, limit in (
            ("vx", request.vx, limits.vx_max),
            ("vy", request.vy, limits.vy_max),
            ("vyaw", request.vyaw, limits.vyaw_max),
        ):
            if abs(value) > limit:
                message = f"{axis}={value} exceeds limit ±{limit}"
                self._logs.add(Severity.WARN, "teleop", f"cmd_vel rejected: {message}")
                raise CommandRejected(message)
        self._forward(self._feed.publish_cmd_vel, request.vx, request.vy, request.vyaw)
        return self._result("cmd_vel forwarded to teleop core")

    def deadman(self, held: bool) -> CommandResult:
        with self._lock:
            self._deadman_refreshed = time.monotonic() if held else None
        self._forward(self._feed.publish_deadman, held)
        return self._result(f"deadman={'held' if held else 'released'} forwarded")

    def execute_request(self, requested: bool) -> CommandResult:
        self._forward(self._feed.publish_execute_request, requested)
        self._logs.add(
            Severity.INFO, "teleop",
            f"Execution {'requested' if requested else 'request withdrawn'} by operator "
            "(core decides; execution remains dry-run)",
        )
        return self._result(f"execute_request={requested} forwarded")

    def stop(self) -> CommandResult:
        """High-level stop: zero velocity, release deadman and execute request.

        Uses the same teleop topics as every other request; it never issues
        actuator-level commands.
        """
        with self._lock:
            self._deadman_refreshed = None
        self._forward(self._feed.publish_cmd_vel, 0.0, 0.0, 0.0)
        self._forward(self._feed.publish_deadman, False)
        self._forward(self._feed.publish_execute_request, False)
        self._logs.add(Severity.WARN, "teleop", "STOP requested from dashboard")
        return self._result("stop forwarded: zero cmd_vel, deadman released")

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
