"""Command target isolation (Stage 05.05, gap G23).

Each command path serves exactly one robot (``command_robot_id``): today the
Booster T2 ROS teleop topics and the T2 motion catalog. A command is only
accepted while that robot is the active robot. Otherwise it is rejected
before any side effect: it is never retargeted, never falls back to another
robot, and never changes the active robot.

Stage 10: when the active-robot source is the runtime manager it also
answers ``command_block`` (503 RUNTIME_UNAVAILABLE). Since Stage 21 the rule
is the one command policy (``command_policy``): movement needs a RUNNING
runtime and a CONNECTED command path; STOP needs a RUNNING runtime; dry runs
and simulations need neither. Same guard, same error model; no second one.
"""

from __future__ import annotations

from typing import Optional, Protocol

from app.models.common import ErrorCode
from app.models.robots import RobotDescriptor
from app.services.command_policy import CommandKind
from app.services.errors import ApiProblem

MISMATCH_CODE = ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH.value


class ActiveRobotSource(Protocol):
    """What the guard needs from the registry: the active robot only."""

    def active(self) -> RobotDescriptor: ...


class CommandGate(ActiveRobotSource, Protocol):
    """An active-robot source that also knows lifecycle state (RobotRuntimeManager)."""

    def command_block(self, robot_id: str, command: str, kind: "CommandKind" = ...) -> Optional[ApiProblem]: ...


class CommandTargetMismatch(ApiProblem, RuntimeError):
    """HTTP 409 ``ROBOT_COMMAND_TARGET_MISMATCH``; ``robot_id`` is the command's robot."""

    def __init__(self, active_robot_id: str, command_robot_id: str, command: str) -> None:
        self.active_robot_id = active_robot_id
        self.command_robot_id = command_robot_id
        self.command = command
        super().__init__(
            ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH,
            f"{command} refused: the active robot is {active_robot_id}, "
            f"but this command path serves {command_robot_id}",
            robot_id=command_robot_id,
            details={
                "active_robot_id": active_robot_id,
                "command_robot_id": command_robot_id,
                "command": command,
            },
        )


def ensure_command_target(
    registry: ActiveRobotSource, command_robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT
) -> None:
    """Raise CommandTargetMismatch unless the active robot is the command's robot,
    then the lifecycle refusal of a ``CommandGate`` source, if any.

    ``kind`` (Stage 21) selects the command policy row: movement (default, the
    strictest), stop, or software (dry run / simulation)."""
    active_id = registry.active().id
    if active_id != command_robot_id:
        raise CommandTargetMismatch(active_id, command_robot_id, command)
    gate = getattr(registry, "command_block", None)
    if gate is not None:
        problem = gate(command_robot_id, command, kind)
        if problem is not None:
            raise problem
