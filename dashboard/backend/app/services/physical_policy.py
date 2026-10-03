"""Physical execution policy (Stage 22): the one gate for real robot motion.

Physical execution needs EVERY prerequisite below; the production policy
denies it for every robot (hardware acceptance NOT_ACCEPTED, policy
disabled), and nothing at runtime can change that: no environment variable,
no setting, no API or UI field. A future hardware-acceptance stage changes
``PRODUCTION_ACCEPTANCE`` / ``PRODUCTION_POLICY`` in code, under review.

This is not the only physical gate. Before it: the command guard (movement
kind, Stage 21). After it: each robot's own gates (the Booster action port's
``physical_enabled``, the Unitree adapter's ``command_execution_enabled`` and
R1 session gate). Tests inject an accepting policy (``create_app(...,
physical_policy=...)``) to prove those still refuse.

Prerequisites (names are the ``missing`` reasons):

    physical_requested        the request asks for mode "physical"
    supports_physical         the robot has a hardware adapter for its action authority
    backend_configured        that adapter is configured (service / interface / DDS)
    policy_enabled            the project policy enables physical execution
    target_active             the robot is the active robot
    not_switching             no robot switch in progress
    runtime_ready             the robot's runtime is RUNNING
    link_connected            the command path is CONNECTED (not connecting / offline / error / degraded)
    telemetry_fresh           robot telemetry is not stale
    capability_available      the robot's motions path is available
    robot_prerequisites_met   robot-specific prerequisites (e.g. Unitree enabled / initialized / armed)
    hardware_accepted         hardware acceptance is ACCEPTED for this robot
"""

from __future__ import annotations

from dataclasses import dataclass, fields
from enum import Enum
from types import MappingProxyType
from typing import Any, Mapping, Optional

from app.models.common import ErrorCode
from app.models.motions import PhysicalExecutionStatus, PhysicalPrerequisite
from app.services.command_policy import CommandKind, CommandReason
from app.services.errors import ApiProblem


class HardwareAcceptance(str, Enum):
    NOT_ACCEPTED = "NOT_ACCEPTED"
    ACCEPTED = "ACCEPTED"


# Changed only by a hardware-acceptance stage, in code. Never from the environment or the UI.
PRODUCTION_ACCEPTANCE: Mapping[str, HardwareAcceptance] = MappingProxyType({
    "booster_t2": HardwareAcceptance.NOT_ACCEPTED,
    "unitree_r1": HardwareAcceptance.NOT_ACCEPTED,
})


@dataclass(frozen=True)
class PhysicalInputs:
    """Every prerequisite as a fact (True = met). Field names are the reason codes."""

    physical_requested: bool
    supports_physical: bool
    backend_configured: bool
    policy_enabled: bool
    target_active: bool
    not_switching: bool
    runtime_ready: bool
    link_connected: bool
    telemetry_fresh: bool
    capability_available: bool
    robot_prerequisites_met: bool
    hardware_accepted: bool


PREREQUISITE_NAMES = tuple(f.name for f in fields(PhysicalInputs))


def decide(inputs: PhysicalInputs) -> tuple[bool, list[str]]:
    """Allowed only when every prerequisite is met; otherwise the unmet ones, in order."""
    missing = [name for name in PREREQUISITE_NAMES if getattr(inputs, name) is not True]
    return (not missing), missing


@dataclass(frozen=True)
class PhysicalFacts:
    """What a robot's motion path knows about its own physical side (never builds a runtime)."""

    supports_physical: bool
    backend_configured: bool
    backend_detail: str
    robot_prerequisites: tuple[PhysicalPrerequisite, ...] = ()


class PhysicalExecutionPolicy:
    """Hardware acceptance per robot and the project switch. Production: everything denied."""

    def __init__(self, acceptance: Optional[Mapping[str, Any]] = None, policy_enabled: bool = False) -> None:
        source = PRODUCTION_ACCEPTANCE if acceptance is None else acceptance
        # Malformed acceptance data is refused outright, never read as accepted.
        self._acceptance = {robot: HardwareAcceptance(value) for robot, value in source.items()}
        if policy_enabled is not True and policy_enabled is not False:
            raise ValueError("policy_enabled must be a bool")
        self.policy_enabled = policy_enabled

    def acceptance(self, robot_id: str) -> HardwareAcceptance:
        return self._acceptance.get(robot_id, HardwareAcceptance.NOT_ACCEPTED)


PRODUCTION_POLICY = PhysicalExecutionPolicy()

# The command guard's checks, in the order it makes them (Stage 21).
_GUARD_ORDER = ("not_switching", "runtime_ready", "link_connected", "telemetry_fresh")

# Command-policy refusal reasons -> the prerequisite they leave unmet.
_GUARD_PREREQUISITE = {
    CommandReason.SWITCHING.value: "not_switching",
    CommandReason.RUNTIME_FAILED.value: "runtime_ready",
    CommandReason.RUNTIME_UNAVAILABLE.value: "runtime_ready",
    CommandReason.CONNECTING.value: "link_connected",
    CommandReason.RECONNECTING.value: "link_connected",
    CommandReason.ROBOT_OFFLINE.value: "link_connected",
    CommandReason.CONNECTION_ERROR.value: "link_connected",
    CommandReason.COMMAND_PATH_DEGRADED.value: "link_connected",
    CommandReason.TELEMETRY_STALE.value: "telemetry_fresh",
}

_LABELS = {
    "physical_requested": "Physical mode requested",
    "supports_physical": "Robot has a hardware adapter",
    "backend_configured": "Hardware backend configured",
    "policy_enabled": "Physical execution policy enabled",
    "target_active": "Robot is the active robot",
    "not_switching": "No robot switch in progress",
    "runtime_ready": "Runtime running",
    "link_connected": "Command path connected",
    "telemetry_fresh": "Telemetry fresh",
    "capability_available": "Motions capability available",
    "robot_prerequisites_met": "Robot-specific prerequisites met",
    "hardware_accepted": "Hardware acceptance complete",
}


class PhysicalExecutionService:
    """Evaluates the policy for one robot from that robot's own state (registry, guard, path facts)."""

    def __init__(self, registry: Any, gate: Any, policy: PhysicalExecutionPolicy = PRODUCTION_POLICY) -> None:
        self._registry = registry
        self._gate = gate
        self.policy = policy

    def evaluate(self, robot_id: str, facts: PhysicalFacts, requested: bool = True) -> PhysicalExecutionStatus:
        adapter = self._registry.adapter(robot_id)
        guard = {name: True for name in _GUARD_ORDER}
        # What the status shows: the guard stops at its first refusal, so the checks after it
        # were not evaluated (unknown), never shown as met (Stage 24). The decision is unchanged.
        shown: dict[str, Optional[bool]] = dict(guard)
        block = self._gate.command_block(robot_id, "physical motion", CommandKind.MOVEMENT)
        if block is not None:
            unmet = _GUARD_PREREQUISITE.get((block.details or {}).get("reason", ""), "runtime_ready")
            guard[unmet] = False
            shown[unmet] = False
            for later in _GUARD_ORDER[_GUARD_ORDER.index(unmet) + 1:]:
                shown[later] = None
            if unmet == "telemetry_fresh":  # one link state: a stale link is not known to be connected
                shown["link_connected"] = None
        capability = adapter is not None and adapter.availability("motions").available
        accepted = self.policy.acceptance(robot_id)
        inputs = PhysicalInputs(
            physical_requested=requested,
            supports_physical=facts.supports_physical,
            backend_configured=facts.backend_configured,
            policy_enabled=self.policy.policy_enabled,
            target_active=self._registry.active().id == robot_id,
            capability_available=capability,
            robot_prerequisites_met=bool(facts.robot_prerequisites) and all(p.ok is True for p in facts.robot_prerequisites),
            hardware_accepted=accepted == HardwareAcceptance.ACCEPTED,
            **guard,
        )
        allowed, missing = decide(inputs)
        details = {
            "backend_configured": facts.backend_detail,
            "hardware_accepted": f"hardware acceptance {accepted.value}",
            "runtime_ready": block.message if block is not None else "",
            "link_connected": block.message if block is not None else "",
            "telemetry_fresh": block.message if block is not None else "",
            "not_switching": block.message if block is not None else "",
        }
        prerequisites = [
            PhysicalPrerequisite(
                key=name,
                name=_LABELS[name],
                ok=shown[name] if name in shown else getattr(inputs, name),
                detail="not evaluated: an earlier check refused" if name in shown and shown[name] is None else details.get(name, ""),
            )
            for name in PREREQUISITE_NAMES if name != "physical_requested"
        ] + list(facts.robot_prerequisites)
        return PhysicalExecutionStatus(
            robot_id=robot_id,
            software_execution_ready=capability,
            physical_backend_configured=facts.backend_configured,
            hardware_acceptance=accepted.value,
            physical_policy_enabled=self.policy.policy_enabled,
            physical_execution_allowed=allowed,
            prerequisites=prerequisites,
            reasons=[m for m in missing if m != "physical_requested"],
            detail=(
                "Physical execution allowed by the software policy"
                if allowed
                else "Physical execution disabled: " + ", ".join(_LABELS[m].lower() for m in missing if m != "physical_requested")
            ),
        )

    def require(self, robot_id: str, facts: PhysicalFacts) -> PhysicalExecutionStatus:
        """Raise 409 COMMAND_DISABLED unless the policy allows physical execution for this robot now."""
        status = self.evaluate(robot_id, facts, requested=True)
        if not status.physical_execution_allowed:
            raise ApiProblem(
                ErrorCode.COMMAND_DISABLED,
                status.detail,
                robot_id=robot_id,
                details={
                    "reason": CommandReason.PHYSICAL_EXECUTION_DISABLED.value,
                    "missing": status.reasons,
                    "hardware_acceptance": status.hardware_acceptance,
                    "physical_backend_configured": status.physical_backend_configured,
                },
            )
        return status


def deny_all() -> PhysicalExecutionService:
    """A gate for paths built without one: refuses everything (secure default)."""

    class _Never:
        def adapter(self, robot_id: str) -> None:
            return None

        def active(self) -> Any:
            return type("Nobody", (), {"id": ""})()

    class _Blocked:
        def command_block(self, robot_id: str, command: str, kind: CommandKind) -> ApiProblem:
            return ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "no command gate", details={"reason": "runtime_unavailable"})

    return PhysicalExecutionService(_Never(), _Blocked(), PRODUCTION_POLICY)
