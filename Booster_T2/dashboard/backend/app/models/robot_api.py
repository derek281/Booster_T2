"""Models of the canonical robot-scoped routes ``/api/robots/{robot_id}/...`` (Stage 06).

Every model names its robot in a required ``robot_id``: the robot in the
request path after resolution, i.e. the robot the data is about.
"""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field

from app.models.common import ErrorCode, ExecutionMode
from app.models.robots import CapabilityKey, CapabilitySupport, IntegrationState, RobotId
from app.models.status import CapabilityStatus, DataSource


class RobotPathStatus(BaseModel):
    """Whether this backend can serve one capability for the robot now."""

    key: CapabilityKey
    available: bool
    detail: str
    # Error a request on this path would get; None when available.
    error_code: Optional[ErrorCode] = None


class RobotRuntimeStatus(BaseModel):
    """Lightweight runtime summary from the robot's adapter (Stage 07).

    Answering it never creates a runtime, connects or opens a transport.
    Lifecycle and connection: ``RobotRuntimeSnapshot`` (Stage 10); health:
    ``RobotHealthSnapshot`` (Stage 11).
    """

    # A runtime or data source for this robot exists in this backend process.
    loaded: bool
    # The adapter's dashboard paths (telemetry / teleop / motions) are bound to it.
    attached: bool
    # Whether any path of this robot can command physical motion. False for
    # every robot until Stage 43.
    physical_commands_enabled: bool
    detail: str
    # Stage 10 lifecycle facts. Can this process give the runtime up (stop
    # and unload) without exiting, and if not, why.
    releasable: bool = True
    release_detail: Optional[str] = None
    # Why the runtime cannot be loaded here (e.g. missing configuration), or None.
    unavailable_reason: Optional[str] = None


class RobotStatusResponse(BaseModel):
    """GET /api/robots/{robot_id}/status: what the dashboard can do with this robot.

    Metadata only. Answering it never loads a robot runtime. Connection and
    health states are Stages 10 and 11.
    """

    robot_id: RobotId
    server_time: float = Field(description="Unix epoch milliseconds")
    name: str
    integration_state: IntegrationState
    selectable: bool
    # Whether the operator has selected this robot. Selection only: it does
    # not grant command authority and says nothing about the data source.
    selected: bool
    # Source of this robot's data in this backend; None when it has none.
    source: Optional[DataSource]
    # Mode of this robot's command paths; None when it has none.
    execution_mode: Optional[ExecutionMode]
    # Backend paths that exist today: telemetry, teleop, motions.
    paths: list[RobotPathStatus]
    runtime: RobotRuntimeStatus


class RobotCapabilityEntry(BaseModel):
    key: CapabilityKey
    support: CapabilitySupport


class RobotCapabilitiesResponse(BaseModel):
    """GET /api/robots/{robot_id}/capabilities.

    ``capabilities``: descriptor level, all nine areas, always present.
    ``runtime``: the runtime capability states reported by this robot's data
    source (vocabulary of that runtime), None when the backend has no data
    source for the robot.
    """

    robot_id: RobotId
    server_time: float = Field(description="Unix epoch milliseconds")
    integration_state: IntegrationState
    capabilities: list[RobotCapabilityEntry]
    runtime: Optional[list[CapabilityStatus]]
