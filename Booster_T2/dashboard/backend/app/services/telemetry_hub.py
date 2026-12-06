"""Single background loop that produces snapshots for all WebSocket clients.

One snapshot is built per tick regardless of the number of clients. Each
subscriber gets a size-1 queue holding only the newest snapshot, so a slow
client never builds up a backlog of old data.

Dual-robot mock mode: every hosted robot's snapshot is built each tick (its
transitions logged under its own robot), and the one streamed is the selected
robot's when it has a telemetry path here, else the owner's (the browser then
hides it as another robot's data).
"""

from __future__ import annotations

import asyncio
import contextlib
import logging
from typing import Callable, Optional

from app.models.status import DashboardSnapshot, Severity
from app.robots.paths import TelemetryPath, TeleopPath
from app.services.log_service import LogService

logger = logging.getLogger(__name__)


# Transition key / subsystem -> log category (Stage 30).
_CATEGORY = {"ros": "connection", "robot_link": "connection", "application": "runtime", "execution": "safety", "fall": "safety",
             "robot_mode": "health", "teleop": "teleop"}


class EventMonitor:
    """Turns state transitions in successive snapshots into log entries."""

    def __init__(self, logs: LogService) -> None:
        self._logs = logs
        self._previous: dict[str, str] = {}

    def _changed(self, key: str, value: str) -> Optional[str]:
        old = self._previous.get(key)
        self._previous[key] = value
        return old if old != value else None

    def observe(self, snap: DashboardSnapshot) -> None:
        def note(key: str, value: str, subsystem: str, label: str, healthy: set[str]) -> None:
            """Log a transition: INFO when entering a healthy value, else WARN (never ERROR: a state, not a fault)."""
            category = _CATEGORY.get(key, _CATEGORY.get(subsystem))
            if key not in self._previous:
                self._previous[key] = value
                self._logs.add(Severity.INFO, subsystem, f"{label}: {value}", robot_id=snap.robot_id, category=category,
                               code="state_transition", execution_mode=snap.source.value, details={"to": value})
                return
            old = self._changed(key, value)
            if old is not None:
                severity = Severity.INFO if value in healthy else Severity.WARN
                self._logs.add(severity, subsystem, f"{label}: {old} -> {value}", robot_id=snap.robot_id, category=category,
                               code="state_transition", execution_mode=snap.source.value, details={"from": old, "to": value})

        note("backend_ros", snap.connections.backend_ros.state.value, "ros",
             "Backend<->ROS link", {"CONNECTED", "MOCK"})
        note("app_state", snap.robot.application_state.value, "application",
             "Application state", {"STARTUP", "IDLE", "READY", "ACTIVE", "PAUSED"})
        # Entering EXECUTING is deliberately a warning-level event.
        note("execution", snap.robot.execution.value, "execution",
             "Execution state", {"DRY_RUN", "EXEC_REQUESTED"})
        note("robot_link", snap.robot_state.link.state.value, "robot", "Robot link",
             {"CONNECTED", "MOCK"})
        note("fall", snap.robot_state.fall_state or "NO_DATA", "robot", "Fall state",
             {"IS_READY", "NO_DATA"})
        note("robot_mode", snap.robot_state.mode or "NO_DATA", "robot", "Robot mode",
             {"DAMPING", "PREPARE", "WALKING", "CUSTOM", "SOCCER", "NO_DATA"})
        note("teleop", snap.teleop.state.value, "teleop", "Teleop state",
             {"IDLE", "DRY_RUN", "ACTIVE", "STOP_REQUIRED"})
        for topic, fresh in (("bridge status", snap.bridge.freshness), ("teleop status", snap.teleop.freshness)):
            if not fresh.received and fresh.stale_after_ms == 0:
                continue  # no such stream for this robot (e.g. the R1 has no bridge)
            value = "NO_DATA" if not fresh.received else ("STALE" if fresh.stale else "FRESH")
            note(f"topic:{topic}", value, "ros", f"Topic {topic}", {"FRESH"})


class TelemetryHub:
    def __init__(
        self,
        status: TelemetryPath,
        teleop: Optional[TeleopPath],
        logs: LogService,
        rate_hz: float,
        others: Optional[Callable[[], list[TelemetryPath]]] = None,
        active: Optional[Callable[[], str]] = None,
    ) -> None:
        self._status = status
        self._teleop = teleop
        self._logs = logs
        # Other hosted robots' telemetry (dual-robot mock mode) and the selected robot.
        self._others = others or (lambda: [])
        self._active = active
        self._monitors: dict[str, EventMonitor] = {}
        self._period = 1.0 / rate_hz
        self._subscribers: set[asyncio.Queue[DashboardSnapshot]] = set()
        self._task: Optional[asyncio.Task[None]] = None
        self.latest: Optional[DashboardSnapshot] = None

    def set_rate(self, rate_hz: float) -> None:
        """Snapshot rate, applied from the next tick (Stage 31 live configuration; 0.5..20 Hz validated before)."""
        self._period = 1.0 / rate_hz

    @property
    def rate_hz(self) -> float:
        return 1.0 / self._period

    async def start(self) -> None:
        self._task = asyncio.create_task(self._run(), name="telemetry-hub")

    async def stop(self) -> None:
        if self._task is not None:
            self._task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._task

    def tick(self) -> DashboardSnapshot:
        if self._teleop is not None:
            self._teleop.enforce_deadman_lease()
        snaps = [self._status.snapshot()]
        for path in self._others():
            try:
                snaps.append(path.snapshot())
            except Exception:  # noqa: BLE001 - one robot's failing feed never stalls another's
                logger.exception("Telemetry snapshot of %s failed", getattr(path, "robot_id", "?"))
        for each in snaps:
            self._monitors.setdefault(each.robot_id, EventMonitor(self._logs)).observe(each)
        selected = self._active() if self._active is not None else None
        snap = next((s for s in snaps if s.robot_id == selected), snaps[0])
        self.latest = snap
        for queue in self._subscribers:
            if queue.full():
                queue.get_nowait()
            queue.put_nowait(snap)
        return snap

    async def _run(self) -> None:
        while True:
            try:
                self.tick()
            except Exception:  # noqa: BLE001 - keep the loop alive
                logger.exception("Telemetry tick failed")
            await asyncio.sleep(self._period)

    def subscribe(self) -> asyncio.Queue[DashboardSnapshot]:
        queue: asyncio.Queue[DashboardSnapshot] = asyncio.Queue(maxsize=1)
        if self.latest is not None:
            queue.put_nowait(self.latest)
        self._subscribers.add(queue)
        return queue

    def unsubscribe(self, queue: asyncio.Queue[DashboardSnapshot]) -> None:
        self._subscribers.discard(queue)
