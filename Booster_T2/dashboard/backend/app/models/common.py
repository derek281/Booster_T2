"""Common API contract (Stage 06): errors, command requests and outcomes.

Conventions (docs/stage06_common_backend_api.md):

* Success is HTTP 2xx with the resource model itself. A robot-scoped model
  carries a required ``robot_id``: the robot that produced the data or owns
  the command path, never the active selection.
* Failure is HTTP 4xx/5xx with ``{"detail": ApiErrorBody}``. ``detail`` is
  FastAPI's error key, which the frontend already reads.
* Wall-clock timestamps are Unix epoch milliseconds. Durations and ages are
  milliseconds with an ``_ms`` suffix.
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field

from app.models.robots import RobotId
from app.models.status import DataSource


class ErrorCode(str, Enum):
    # Request
    INVALID_REQUEST = "INVALID_REQUEST"
    EXPLICIT_ROBOT_REQUIRED = "EXPLICIT_ROBOT_REQUIRED"
    NOT_FOUND = "NOT_FOUND"
    METHOD_NOT_ALLOWED = "METHOD_NOT_ALLOWED"
    HTTP_ERROR = "HTTP_ERROR"
    LOCAL_ONLY = "LOCAL_ONLY"
    # Robot
    ROBOT_NOT_FOUND = "ROBOT_NOT_FOUND"
    ROBOT_INTEGRATION_PENDING = "ROBOT_INTEGRATION_PENDING"
    ROBOT_UNAVAILABLE = "ROBOT_UNAVAILABLE"
    # Capability
    CAPABILITY_UNSUPPORTED = "CAPABILITY_UNSUPPORTED"
    CAPABILITY_UNAVAILABLE = "CAPABILITY_UNAVAILABLE"
    # Command
    COMMAND_DISABLED = "COMMAND_DISABLED"
    COMMAND_REJECTED = "COMMAND_REJECTED"
    ROBOT_COMMAND_TARGET_MISMATCH = "ROBOT_COMMAND_TARGET_MISMATCH"
    RUNTIME_UNAVAILABLE = "RUNTIME_UNAVAILABLE"
    # Motions (Stage 18)
    MOTION_CONFLICT = "MOTION_CONFLICT"
    REQUEST_ID_CONFLICT = "REQUEST_ID_CONFLICT"
    # Configuration (Stage 31): the change names an older revision than the current one.
    REVISION_CONFLICT = "REVISION_CONFLICT"


# One HTTP status per code. HTTP_ERROR is the fallback for other statuses.
ERROR_STATUS: dict[ErrorCode, int] = {
    ErrorCode.INVALID_REQUEST: 422,
    ErrorCode.EXPLICIT_ROBOT_REQUIRED: 400,
    ErrorCode.NOT_FOUND: 404,
    ErrorCode.METHOD_NOT_ALLOWED: 405,
    ErrorCode.LOCAL_ONLY: 403,
    ErrorCode.ROBOT_NOT_FOUND: 404,
    ErrorCode.ROBOT_INTEGRATION_PENDING: 409,
    ErrorCode.ROBOT_UNAVAILABLE: 503,
    ErrorCode.CAPABILITY_UNSUPPORTED: 501,
    ErrorCode.CAPABILITY_UNAVAILABLE: 503,
    ErrorCode.COMMAND_DISABLED: 409,
    ErrorCode.COMMAND_REJECTED: 422,
    ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: 409,
    ErrorCode.RUNTIME_UNAVAILABLE: 503,
    ErrorCode.MOTION_CONFLICT: 409,
    ErrorCode.REQUEST_ID_CONFLICT: 409,
    ErrorCode.REVISION_CONFLICT: 409,
}

# Codes where the same request may succeed later without any change.
RETRYABLE_CODES: frozenset[ErrorCode] = frozenset({ErrorCode.ROBOT_UNAVAILABLE, ErrorCode.RUNTIME_UNAVAILABLE})


class ApiErrorBody(BaseModel):
    code: ErrorCode
    message: str = Field(description="Human-readable reason, shown to the operator")
    # Robot the error is about, when there is one (never guessed).
    robot_id: Optional[RobotId] = None
    retryable: bool = False
    details: Optional[dict[str, Any]] = None


class ApiErrorResponse(BaseModel):
    """Body of every API error response."""

    detail: ApiErrorBody


class ExecutionMode(str, Enum):
    """What happens to an accepted command (decided by the path, never by the request).

    MOCK      handled by the mock feed; no robot involved
    DRY_RUN   validated by the robot's path; nothing executes physically
    PHYSICAL  dispatched through a configured robot hardware path
    """

    MOCK = "MOCK"
    DRY_RUN = "DRY_RUN"
    PHYSICAL = "PHYSICAL"


def execution_mode_for(source: DataSource) -> ExecutionMode:
    """Mode of a command path that serves data from ``source``.

    The ROS paths end in the dry-run teleop core and the dashboard's dry-run
    motion validator (Stage 01 section 6.1; ``/api/config`` execution facts).
    """
    return ExecutionMode.MOCK if source == DataSource.MOCK else ExecutionMode.DRY_RUN


class CommandRequestBase(BaseModel):
    """Fields every command body may carry. The target robot is in the URL."""

    request_id: Optional[str] = Field(
        None,
        min_length=1,
        max_length=64,
        pattern=r"^[A-Za-z0-9._:-]+$",
        description="Client correlation id, echoed in the command outcome",
    )


class CommandOutcome(BaseModel):
    """Common result of a robot command that passed the backend checks.

    A command the backend refuses is an error response instead, never a 2xx
    with ``accepted`` false. ``accepted`` false is reserved for commands whose
    evaluation itself is the result (e.g. a motion dry run that fails a check).
    """

    # Robot that owns the command path that handled the request.
    robot_id: RobotId
    command: str
    accepted: bool
    execution_mode: ExecutionMode
    request_id: Optional[str] = None
    message: str
