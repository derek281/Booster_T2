"""Unitree R1 lifecycle boundary (Stage 10) and evidence (Stage 11).

``R1Robot`` has no lifecycle methods of its own: ``R1Robot.start()`` is a
locomotion command, and nothing stops the state reader or DDS. This module is
the one place that turns the runtime into something the dashboard's runtime
manager can start:

* ``UnitreeStateReception.start()`` calls ``R1Robot.start_state_reader()``
  (DDS subscriptions to rt/lowstate and rt/secondary_imu) and nothing else,
  and only when this process owns DDS (``DASHBOARD_UNITREE_R1_INITIALIZE_DDS``).
  Without DDS ownership there is no participant to subscribe on; it refuses.
* ``UnitreeStateReception.stop()`` raises ``RuntimeNotReleasable``: there is
  no reader or DDS shutdown, and the dashboard does not invent one.

``unitree_evidence()`` reads ``R1Robot.get_stream_health()`` (the runtime's own
per-stream freshness, 1.0 s timeout) of an already loaded runtime. It never
builds one.
"""

from __future__ import annotations

import time
from typing import Any, Optional

from app.models.runtime import ConnectionHop, ConnectionState, RobotIssue, RuntimeEvidence, worst_connection
from app.models.status import Freshness, Severity
from app.robots.paths import RuntimeNotReleasable, RuntimeUnavailable
from app.robots.unitree_r1.runtime import INITIALIZE_DDS_ENV, UnitreeR1RuntimeConfig

NO_SHUTDOWN_DETAIL = (
    "R1Robot has no state-reader or DDS shutdown, and ChannelFactoryInitialize is process-global: "
    "this backend process keeps them until it exits"
)

# Status of one stream in R1StateReader.get_stream_health() -> connection state.
_STREAM = {
    "OK": ConnectionState.CONNECTED,
    "STALE": ConnectionState.STALE,
    "WAITING": ConnectionState.CONNECTING,
}


class UnitreeStateReception:
    """RuntimeHandle for a loaded R1Robot: starts state reception only."""

    def __init__(self, runtime: Any, config: UnitreeR1RuntimeConfig) -> None:
        self._runtime = runtime
        self._config = config

    async def start(self) -> None:
        if not self._config.initialize_dds:
            raise RuntimeUnavailable(
                f"state reception needs DDS owned by this process ({INITIALIZE_DDS_ENV}=true)"
            )
        self._runtime.start_state_reader()

    async def stop(self) -> None:
        if self._config.initialize_dds or getattr(self._runtime, "state_started", False):
            raise RuntimeNotReleasable(NO_SHUTDOWN_DETAIL)


def _issue(code: str, severity: Severity, message: str, subsystem: str, now: float, retryable: bool = False) -> RobotIssue:
    return RobotIssue(code=code, severity=severity, message=message, subsystem=subsystem, retryable=retryable, timestamp=now)


def stream_freshness(stream: dict[str, Any]) -> Freshness:
    """Stage 11 freshness of one R1 stream from the runtime's own health (status, age, timeout)."""
    age = stream.get("age_sec")
    timeout_ms = int(round(float(stream.get("timeout_sec") or 0.0) * 1000))
    return Freshness(
        received=int(stream.get("count") or 0) > 0,
        # The runtime keeps monotonic times only; no wall-clock receive time.
        last_update=None,
        age_ms=int(round(age * 1000)) if age is not None else None,
        stale=stream.get("status") != "OK",
        stale_after_ms=timeout_ms,
    )


def unitree_evidence(runtime: Optional[Any], config: UnitreeR1RuntimeConfig, integration_pending: bool) -> RuntimeEvidence:
    """Evidence from adapter state and configuration; ``runtime`` None = not loaded."""
    now = time.time() * 1000.0
    issues: list[RobotIssue] = []
    if integration_pending:
        issues.append(_issue(
            "INTEGRATION_PENDING", Severity.INFO,
            "Unitree R1 has no dashboard telemetry or command paths yet", "dashboard", now,
        ))
    reason = config.unavailable_reason()
    if reason:
        issues.append(_issue("INTERFACE_NOT_CONFIGURED", Severity.INFO, f"R1 runtime unavailable: {reason}", "runtime", now))
    elif not config.initialize_dds:
        issues.append(_issue(
            "DDS_NOT_OWNED", Severity.INFO,
            f"This backend does not initialize DDS for the R1 ({INITIALIZE_DDS_ENV} not set); state reception cannot start",
            "runtime", now,
        ))
    extensions: dict[str, Any] = {
        "network_interface": config.network_interface,
        "initialize_dds": config.initialize_dds,
        "hardware_tested": False,
        "physical_state_reception": "test_later",
    }

    if runtime is None:
        issues.append(_issue("RUNTIME_NOT_LOADED", Severity.INFO, "R1Robot runtime not loaded in this backend process", "runtime", now))
        return RuntimeEvidence(
            connection=ConnectionState.OFFLINE,
            detail=f"R1Robot runtime not loaded ({config.describe()})",
            hops=[
                ConnectionHop(key="runtime", label="R1 runtime", state=ConnectionState.OFFLINE, detail="Not loaded"),
                ConnectionHop(key="dds", label="DDS", state=ConnectionState.OFFLINE, detail="Not initialized by this process"),
            ],
            telemetry=None,
            transport_initialized=False,
            state_reception_started=False,
            issues=issues,
            extensions=extensions,
        )

    started = bool(getattr(runtime, "state_started", False))
    transport = bool(config.initialize_dds)
    extensions["state_reader_started"] = started
    runtime_hop = ConnectionHop(key="runtime", label="R1 runtime", state=ConnectionState.CONNECTED, detail="R1Robot loaded")
    if not started:
        issues.append(_issue(
            "STATE_READER_NOT_STARTED", Severity.INFO, "R1 state reader not started: no robot data", "runtime", now,
        ))
        return RuntimeEvidence(
            connection=ConnectionState.OFFLINE,
            detail="R1Robot loaded; state reader not started",
            hops=[runtime_hop, ConnectionHop(key="dds", label="DDS", state=ConnectionState.OFFLINE, detail="No subscriptions")],
            telemetry=None,
            transport_initialized=transport,
            state_reception_started=False,
            issues=issues,
            extensions=extensions,
        )

    streams = runtime.get_stream_health()
    states = []
    for key in ("lowstate", "secondary_imu"):
        stream = streams.get(key) or {}
        state = _STREAM.get(stream.get("status"), ConnectionState.CONNECTING)
        states.append(state)
        if state == ConnectionState.STALE:
            issues.append(_issue(
                "TELEMETRY_STALE", Severity.WARN, f"{stream.get('topic', key)} stale", "telemetry", now, retryable=True,
            ))
    dds_state = worst_connection(states)
    issues.append(_issue(
        "PHYSICAL_TEST_LATER", Severity.INFO, "R1 state reception is implemented; hardware test later", "runtime", now,
    ))
    summary = ", ".join(f"{k} {(streams.get(k) or {}).get('status', 'UNKNOWN')}" for k in ("lowstate", "secondary_imu"))
    return RuntimeEvidence(
        connection=worst_connection([runtime_hop.state, dds_state]),
        detail=f"R1 streams: {summary}",
        hops=[runtime_hop, ConnectionHop(key="dds", label="DDS", state=dds_state, detail="rt/lowstate, rt/secondary_imu")],
        telemetry=stream_freshness(streams.get("lowstate") or {}),
        transport_initialized=transport,
        state_reception_started=True,
        issues=issues,
        extensions=extensions,
    )


def unitree_mock_evidence(runtime: Any) -> RuntimeEvidence:
    """Evidence of the dashboard's simulated R1 (mock mode, ``mock_runtime.SimulatedR1Robot``)."""
    now = time.time() * 1000.0
    started = runtime.state_started
    hop = ConnectionHop(key="feed", label="Mock feed", state=ConnectionState.CONNECTED if started else ConnectionState.CONNECTING,
                        detail="Simulated R1 state reader; DDS and the robot are not used")
    issues = [RobotIssue(code="DATA_SIMULATED", severity=Severity.INFO, message="Mock mode: all R1 data is simulated",
                         subsystem="dashboard", retryable=False, timestamp=now)]
    return RuntimeEvidence(
        connection=hop.state,
        detail="Mock feed: simulated R1 data",
        hops=[hop],
        telemetry=stream_freshness(runtime.get_stream_health()["lowstate"]) if started else None,
        transport_initialized=None,
        state_reception_started=None,
        issues=issues,
        extensions={"network_interface": "simulation", "initialize_dds": False, "hardware_tested": False, "simulated": True},
    )
