"""Global health and status (Stage 11): ``HealthService``.

Robot-neutral. Lifecycle and connection truth come from the runtime manager
(Stage 10), robot evidence and issues from the robot's adapter
(``runtime_evidence``), capability support from the adapter's map. Nothing
here knows a robot, a transport or a topic, and nothing here loads, starts or
connects a runtime.

Rules (docs/stage11_global_health_status.md):

* status   integration pending / unavailable robots say so; otherwise the
           connection state.
* level    UNHEALTHY  runtime FAILED, connection ERROR, or an ERROR issue
           UNKNOWN    integration pending, unavailable, not RUNNING, OFFLINE, CONNECTING
           DEGRADED   STALE, DEGRADED, RECONNECTING, or a supported path unavailable
           HEALTHY    otherwise
  Warnings and informational issues are listed but do not change the level.
  Unsupported capabilities are never issues.
"""

from __future__ import annotations

import time
from typing import Optional

from app.models.health import CapabilityHealth, HealthLevel, RobotHealthSnapshot, RobotSummaryState
from app.models.robots import CAPABILITY_KEYS
from app.models.runtime import ConnectionState, RobotIssue, RuntimeState
from app.models.status import Severity
from app.robots.base import RobotAdapter
from app.robots.paths import PATH_KEYS
from app.robots.registry import RobotRegistry
from app.services.runtime_manager import RobotRuntimeManager

_SEVERITY_ORDER = {Severity.CRITICAL: 0, Severity.ERROR: 1, Severity.WARN: 2, Severity.INFO: 3, Severity.DEBUG: 4}
_FAULT = {Severity.ERROR, Severity.CRITICAL}
_UNKNOWN_LINKS = {ConnectionState.OFFLINE, ConnectionState.CONNECTING}
_DEGRADED_LINKS = {ConnectionState.STALE, ConnectionState.DEGRADED, ConnectionState.RECONNECTING}
_STATUS_BY_INTEGRATION = {
    "integration_pending": RobotSummaryState.INTEGRATION_PENDING,
    "unavailable": RobotSummaryState.UNAVAILABLE,
}


def _capabilities(adapter: RobotAdapter) -> list[CapabilityHealth]:
    entries = []
    for key in CAPABILITY_KEYS:
        support = adapter.capability_support(key)
        if key in PATH_KEYS:
            path = adapter.availability(key)  # type: ignore[arg-type]
            available: Optional[bool] = path.available
            detail = path.detail
        else:
            available = None
            detail = {
                "supported": "Supported; no dashboard path yet",
                "unsupported": "Not provided by this robot",
                "integration_pending": "The robot has it; the dashboard does not integrate it yet",
                "test_later": "Implemented; hardware test later",
            }[support]
        entries.append(CapabilityHealth(key=key, support=support, available=available, detail=detail))  # type: ignore[arg-type]
    return entries


class HealthService:
    def __init__(self, registry: RobotRegistry, manager: RobotRuntimeManager) -> None:
        self._registry = registry
        self._manager = manager

    def robot(self, robot_id: str) -> RobotHealthSnapshot:
        """Health of one robot (``"active"`` allowed)."""
        runtime, evidence = self._manager.observe(robot_id)
        adapter = self._registry.adapter(runtime.robot_id)
        assert adapter is not None
        descriptor = adapter.descriptor
        now = time.time() * 1000.0
        capabilities = _capabilities(adapter)
        issues = list(evidence.issues)

        def add(code: str, severity: Severity, message: str, subsystem: str, retryable: bool = False) -> None:
            if not any(i.code == code for i in issues):
                issues.append(RobotIssue(code=code, severity=severity, message=message, subsystem=subsystem,
                                         retryable=retryable, timestamp=now))

        state = runtime.runtime_state
        if state == RuntimeState.FAILED:
            add("RUNTIME_FAILED", Severity.ERROR, f"Runtime failed: {runtime.error or 'see the backend log'}", "runtime")
        elif runtime.error:
            add("RUNTIME_REFUSED", Severity.WARN, runtime.error, "runtime")
        # A runtime holding process resources (e.g. R1 DDS) that cannot be given
        # up. An attached runtime's wired paths are a backend property, not an issue.
        if runtime.runtime_loaded and not runtime.releasable and not runtime.adapter_attached:
            add("RUNTIME_NOT_RELEASABLE", Severity.INFO,
                f"Runtime cannot be released in this process: {runtime.release_detail}", "runtime")
        telemetry = runtime.telemetry
        if telemetry is not None and telemetry.received and telemetry.stale:
            add("TELEMETRY_STALE", Severity.WARN,
                f"Robot telemetry stale ({telemetry.age_ms} ms old, limit {telemetry.stale_after_ms} ms)",
                "telemetry", retryable=True)
        if runtime.selected and not runtime.commands_enabled and descriptor.integration_state not in _STATUS_BY_INTEGRATION:
            add("COMMANDS_UNAVAILABLE", Severity.INFO, f"Commands unavailable: {runtime.command_block_reason}", "commands",
                retryable=True)
        missing = [c.key for c in capabilities if c.support == "supported" and c.available is False]
        if missing and descriptor.integration_state not in _STATUS_BY_INTEGRATION:
            add("CAPABILITY_UNAVAILABLE", Severity.WARN, f"Supported but unavailable now: {', '.join(missing)}",
                "capabilities", retryable=True)
        pending = [c.key for c in capabilities if c.support == "integration_pending"]
        if pending and descriptor.integration_state not in _STATUS_BY_INTEGRATION:
            add("CAPABILITY_INTEGRATION_PENDING", Severity.INFO, f"Not integrated in the dashboard yet: {', '.join(pending)}",
                "capabilities")
        later = [c.key for c in capabilities if c.support == "test_later"]
        if later:
            add("CAPABILITY_TEST_LATER", Severity.INFO, f"Implemented, hardware test later: {', '.join(later)}",
                "capabilities")
        issues.sort(key=lambda i: _SEVERITY_ORDER.get(i.severity, 9))

        status = _STATUS_BY_INTEGRATION.get(descriptor.integration_state) or RobotSummaryState(runtime.connection_state.value)
        connection = runtime.connection_state
        if state == RuntimeState.FAILED or connection == ConnectionState.ERROR or any(i.severity in _FAULT for i in issues):
            level = HealthLevel.UNHEALTHY
        elif (
            descriptor.integration_state in _STATUS_BY_INTEGRATION
            or state != RuntimeState.RUNNING
            or connection in _UNKNOWN_LINKS
        ):
            level = HealthLevel.UNKNOWN
        elif connection in _DEGRADED_LINKS or missing:
            level = HealthLevel.DEGRADED
        else:
            level = HealthLevel.HEALTHY

        return RobotHealthSnapshot(
            robot_id=runtime.robot_id,
            server_time=now,
            name=descriptor.name,
            integration_state=descriptor.integration_state,
            selectable=descriptor.selectable,
            selected=runtime.selected,
            status=status,
            level=level,
            detail=runtime.detail,
            runtime=runtime,
            capabilities=capabilities,
            issues=issues,
            extensions=evidence.extensions,
        )

    def robots(self) -> list[RobotHealthSnapshot]:
        return [self.robot(descriptor.id) for descriptor in self._registry.list()]
