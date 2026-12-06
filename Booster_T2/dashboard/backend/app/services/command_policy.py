"""Command permission policy (Stage 21): the one lifecycle and connection rule.

Every command path (Teleop, Motions, later ones) reaches it through the
command guard (``ensure_command_target`` -> ``RobotRuntimeManager.command_block``),
always with the target robot's own state. Robot-specific prerequisites
(Booster deadman / lease, Unitree enabled / initialized / armed, validation)
stay in each robot's path; physical execution has its own policy (Stage 22).

Command kinds:

* ``movement``: moves the robot or enables motion (teleop velocity,
  deadman, execute request; physical motion requests).
* ``stop``: the teleop STOP (zero velocity, deadman and execute released);
  it only restricts motion.
* ``software``: dry runs and simulations; nothing reaches the robot.

Matrix (first refusal wins):

==================  ==========  ==========  ==========
condition           movement    stop        software
==================  ==========  ==========  ==========
switching           refused     refused     refused
runtime FAILED      refused     refused     allowed
runtime not RUNNING refused     refused     allowed
link CONNECTED      allowed     allowed     allowed
link DEGRADED       refused*    allowed     allowed
link CONNECTING     refused     allowed     allowed
link RECONNECTING   refused     allowed     allowed
link STALE          refused     allowed     allowed
link OFFLINE        refused     allowed     allowed
link ERROR          refused     allowed     allowed
==================  ==========  ==========  ==========

The link is the worst state of the hops on the command path
(``ConnectionHop.command_path``): *a degraded hop off the command path does
not refuse movement. STOP keeps the Stage 10 rule: it passes every link state
while the runtime runs (it only restricts motion; the robot's path reports
a publish failure itself). Software modes need neither the runtime nor the
link, only the target and no switch.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Iterable, Optional

from app.models.runtime import ConnectionHop, ConnectionState, RuntimeState, worst_connection


class CommandKind(str, Enum):
    MOVEMENT = "movement"
    STOP = "stop"
    SOFTWARE = "software"


class CommandReason(str, Enum):
    """Structured refusal reasons (``details.reason`` of the common error)."""

    SWITCHING = "switching"
    RUNTIME_FAILED = "runtime_failed"
    RUNTIME_UNAVAILABLE = "runtime_unavailable"
    CONNECTING = "connecting"
    RECONNECTING = "reconnecting"
    TELEMETRY_STALE = "telemetry_stale"
    ROBOT_OFFLINE = "robot_offline"
    CONNECTION_ERROR = "connection_error"
    COMMAND_PATH_DEGRADED = "command_path_degraded"
    # Raised by the paths and policies around this one (same vocabulary).
    COMMANDS_DISABLED = "commands_disabled"
    CAPABILITY_UNAVAILABLE = "capability_unavailable"
    PHYSICAL_EXECUTION_DISABLED = "physical_execution_disabled"


CONNECTION_REASONS: dict[ConnectionState, CommandReason] = {
    ConnectionState.DEGRADED: CommandReason.COMMAND_PATH_DEGRADED,
    ConnectionState.CONNECTING: CommandReason.CONNECTING,
    ConnectionState.RECONNECTING: CommandReason.RECONNECTING,
    ConnectionState.STALE: CommandReason.TELEMETRY_STALE,
    ConnectionState.OFFLINE: CommandReason.ROBOT_OFFLINE,
    ConnectionState.ERROR: CommandReason.CONNECTION_ERROR,
}


def command_kind(mode: Any) -> CommandKind:
    """The policy row of a motion request mode: dry runs and simulations are software-only."""
    value = getattr(mode, "value", mode)
    return CommandKind.SOFTWARE if value in ("dry_run", "simulate") else CommandKind.MOVEMENT


def command_path_connection(hops: Iterable[ConnectionHop], fallback: ConnectionState) -> ConnectionState:
    """Worst state of the hops a command travels; ``fallback`` when no hop is reported."""
    states = [h.state for h in hops if h.command_path]
    return worst_connection(states) if states else fallback


@dataclass(frozen=True)
class CommandConditions:
    """One robot's state as the policy sees it (never another robot's)."""

    runtime_state: RuntimeState
    command_connection: ConnectionState
    switching: Optional[tuple[str, str]] = None


@dataclass(frozen=True)
class Refusal:
    reason: CommandReason
    message: str
    details: dict[str, Any] = field(default_factory=dict)


def command_refusal(robot_id: str, command: str, kind: CommandKind, conditions: CommandConditions) -> Optional[Refusal]:
    """Why ``command`` (of ``kind``) for ``robot_id`` must be refused now, or None."""
    if conditions.switching is not None:
        a, b = conditions.switching
        return Refusal(CommandReason.SWITCHING, f"{command} refused: the active robot is switching ({a} -> {b})",
                       {"from_robot_id": a, "to_robot_id": b})
    if kind == CommandKind.SOFTWARE:
        return None
    state = conditions.runtime_state
    if state != RuntimeState.RUNNING:
        reason = CommandReason.RUNTIME_FAILED if state == RuntimeState.FAILED else CommandReason.RUNTIME_UNAVAILABLE
        return Refusal(reason, f"{command} refused: the {robot_id} runtime is {state.value}", {"runtime_state": state.value})
    if kind == CommandKind.STOP:
        return None
    link = conditions.command_connection
    if link != ConnectionState.CONNECTED:
        only_stop = "; only STOP is accepted"
        return Refusal(CONNECTION_REASONS[link], f"{command} refused: {robot_id} is {link.value}{only_stop}",
                       {"connection_state": link.value})
    return None
