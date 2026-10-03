"""Robot-neutral safety status (Stage 24): ``GET /api/robots/{robot_id}/safety``.

Presents, side by side and never merged, what already exists:

    command permissions   Stage 21 command policy (RobotRuntimeManager.snapshot)       POLICY
    STOP semantics        Stage 21 (teleop STOP; not an emergency stop)               POLICY
    connection            runtime lifecycle, connection, telemetry freshness           RUNTIME
    physical execution    Stage 22 PhysicalExecutionService.evaluate                    POLICY / RUNTIME
    hardware acceptance   Stage 22 PRODUCTION_ACCEPTANCE (code only)                    POLICY
    robot prerequisites   the robot's physical facts (e.g. Unitree enabled / armed)     POLICY / RUNTIME / unknown
    robot-reported        RobotAdapter.safety_facts()                                    ROBOT / unknown
    hazardous actions     the robot's motion catalog (Stage 19 protection)               POLICY
    issues                Stage 11 robot health issues                                   RUNTIME / ROBOT

Read-only: it changes no policy, sends nothing and never creates, connects or
starts a robot runtime. It is not a safety authority.
"""

from __future__ import annotations

import time
from app.models.motions import PhysicalPrerequisite
from app.models.runtime import CommandPermission, ConnectionState, RuntimeState
from app.models.safety import (
    FactSource,
    FactStatus,
    HazardousAction,
    SafetyFact,
    SafetyIssue,
    SafetySnapshot,
    SafetySummary,
    unknown_fact as unknown,
)
from app.models.status import Severity
from app.services.health_service import HealthService
from app.services.physical_policy import PREREQUISITE_NAMES, PhysicalExecutionService, PhysicalFacts
from app.services.robot_scope import RobotScope
from app.services.runtime_manager import RobotRuntimeManager

STATEMENT = (
    "Observation only: the dashboard presents its own policies and what the backend and the robot report. "
    "It is not a safety system and is not the robot's safety authority."
)

STOP_DETAIL = (
    "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the "
    "runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency "
    "stop: the robot's own safety systems remain the authority."
)

ACCEPTANCE_DETAIL = (
    "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); "
    "not changeable from the dashboard, the API or the environment"
)

_KIND_LABELS = {
    "movement": "Movement commands (teleop motion, physical motions)",
    "stop": "Teleop STOP",
    "software": "Software-only requests (dry run, simulation)",
}

# Prerequisites decided by dashboard policy or configuration rather than observed.
_POLICY_PREREQUISITES = {"policy_enabled", "hardware_accepted", "commands_enabled", "port_physical_gate"}

_CONNECTION_STATUS = {
    ConnectionState.CONNECTED: FactStatus.OK,
    ConnectionState.ERROR: FactStatus.FAULT,
    ConnectionState.DEGRADED: FactStatus.WARNING,
    ConnectionState.STALE: FactStatus.WARNING,
    ConnectionState.CONNECTING: FactStatus.WARNING,
    ConnectionState.RECONNECTING: FactStatus.WARNING,
}


def _permission(p: CommandPermission) -> SafetyFact:
    return SafetyFact(
        key=f"command_{p.kind}",
        label=_KIND_LABELS.get(p.kind, p.kind),
        source=FactSource.POLICY,
        status=FactStatus.ALLOWED if p.allowed else FactStatus.DENIED,
        value="allowed" if p.allowed else (p.reason or "denied"),
        detail=p.message or "Permitted by the Stage 21 command policy",
    )


def _prerequisite(p: PhysicalPrerequisite) -> SafetyFact:
    if p.ok is None:
        return unknown(p.key, p.name, p.detail or "Not known in this backend")
    return SafetyFact(
        key=p.key,
        label=p.name,
        source=FactSource.POLICY if p.key in _POLICY_PREREQUISITES else FactSource.RUNTIME,
        status=FactStatus.MET if p.ok else FactStatus.NOT_MET,
        value="yes" if p.ok else "no",
        detail=p.detail,
    )


class SafetyService:
    def __init__(
        self, scope: RobotScope, runtime: RobotRuntimeManager, health: HealthService, physical: PhysicalExecutionService
    ) -> None:
        self._scope = scope
        self._runtime = runtime
        self._health = health
        self._physical = physical

    def snapshot(self, robot_id: str) -> SafetySnapshot:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        rid = adapter.robot_id
        runtime = self._runtime.snapshot(rid)
        health = self._health.robot(rid)
        path = adapter.paths.motions if adapter.availability("motions").available else None
        no_path = f"No motions path for {adapter.descriptor.name} in this backend"
        facts = path.physical_facts() if path is not None else PhysicalFacts(False, False, no_path)
        physical = self._physical.evaluate(rid, facts)

        permissions = [_permission(p) for p in runtime.command_permissions]
        allowed = {p.kind: p.allowed for p in runtime.command_permissions}
        stop = SafetyFact(
            key="stop_semantics", label="STOP semantics", source=FactSource.POLICY, status=FactStatus.INFO,
            value="teleop stop", detail=STOP_DETAIL,
        )

        running = runtime.runtime_state == RuntimeState.RUNNING
        connection_status = _CONNECTION_STATUS.get(runtime.connection_state)
        if connection_status is None:  # OFFLINE: expected without a runtime here, a warning when one runs
            connection_status = FactStatus.WARNING if running else FactStatus.INFO
        telemetry = runtime.telemetry
        if telemetry is None or not telemetry.received:
            telemetry_fact = unknown(
                "telemetry", "Telemetry freshness",
                "No telemetry source in this backend" if telemetry is None else "Nothing received yet",
            )
        else:
            telemetry_fact = SafetyFact(
                key="telemetry", label="Telemetry freshness", source=FactSource.RUNTIME,
                status=FactStatus.WARNING if telemetry.stale else FactStatus.OK,
                value="STALE" if telemetry.stale else "FRESH",
                detail=f"{telemetry.age_ms} ms old (stale after {telemetry.stale_after_ms} ms)", freshness=telemetry,
            )
        connection = [
            SafetyFact(
                key="runtime_state", label="Runtime", source=FactSource.RUNTIME,
                status=FactStatus.OK if running else FactStatus.FAULT if runtime.runtime_state == RuntimeState.FAILED else FactStatus.INFO,
                value=runtime.runtime_state.value, detail=runtime.detail,
            ),
            SafetyFact(
                key="connection", label="Connection", source=FactSource.RUNTIME, status=connection_status,
                value=runtime.connection_state.value,
                detail="; ".join(f"{h.label}: {h.state.value}" for h in runtime.hops) or runtime.detail,
            ),
            telemetry_fact,
        ]

        physical_fact = SafetyFact(
            key="physical_execution", label="Physical execution", source=FactSource.POLICY,
            status=FactStatus.ALLOWED if physical.physical_execution_allowed else FactStatus.DENIED,
            value="allowed" if physical.physical_execution_allowed else "denied", detail=physical.detail,
        )
        common = [p for p in physical.prerequisites if p.key in PREREQUISITE_NAMES and p.key != "hardware_accepted"]
        specific = [p for p in physical.prerequisites if p.key not in PREREQUISITE_NAMES]
        acceptance = SafetyFact(
            key="hardware_acceptance", label="Hardware acceptance", source=FactSource.POLICY,
            status=FactStatus.MET if physical.hardware_acceptance == "ACCEPTED" else FactStatus.NOT_MET,
            value=physical.hardware_acceptance, detail=ACCEPTANCE_DETAIL,
        )

        hazardous: list[HazardousAction] = []
        hazard_detail = no_path
        if path is not None:
            hazard_detail = "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only"
            hazardous = [
                HazardousAction(
                    action_id=a.id, label=a.label, hazard=a.hazard, protected=a.protected,
                    modes=[m.value for m in a.modes], detail=a.mode_detail or "",
                )
                for a in path.catalog().actions
                if a.protected or a.hazard
            ]

        issues = [
            SafetyIssue(
                severity=i.severity, code=i.code, message=i.message, subsystem=i.subsystem,
                source=FactSource.ROBOT if i.subsystem == "robot" else FactSource.RUNTIME,
            )
            for i in health.issues
        ]
        snapshot = SafetySnapshot(
            robot_id=rid,
            server_time=time.time() * 1000.0,
            name=adapter.descriptor.name,
            summary=SafetySummary(
                movement_commands=FactStatus.ALLOWED if allowed.get("movement") else FactStatus.DENIED,
                stop_command=FactStatus.ALLOWED if allowed.get("stop") else FactStatus.DENIED,
                physical_execution=physical_fact.status,
                hardware_acceptance=physical.hardware_acceptance,
                unknown_facts=0,
                warnings=0,
                faults=0,
                statement=STATEMENT,
            ),
            command_permissions=permissions,
            stop=stop,
            connection=connection,
            physical_execution=physical_fact,
            physical_prerequisites=[_prerequisite(p) for p in common],
            hardware_acceptance=acceptance,
            robot_prerequisites=[_prerequisite(p) for p in specific],
            robot_reported=adapter.safety_facts(),
            hazardous_actions=hazardous,
            hazardous_actions_detail=hazard_detail,
            issues=issues,
        )
        all_facts = snapshot.facts()
        snapshot.summary.unknown_facts = sum(f.status == FactStatus.UNKNOWN for f in all_facts)
        snapshot.summary.warnings = sum(f.status == FactStatus.WARNING for f in all_facts) + sum(
            i.severity == Severity.WARN for i in issues
        )
        snapshot.summary.faults = sum(f.status == FactStatus.FAULT for f in all_facts) + sum(
            i.severity in (Severity.ERROR, Severity.CRITICAL) for i in issues
        )
        return snapshot

