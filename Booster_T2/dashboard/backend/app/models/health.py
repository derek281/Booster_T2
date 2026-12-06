"""Robot-neutral health and status (Stage 11).

Three layers, never merged:

* runtime state     ``RuntimeState``      lifecycle (Stage 10 manager)
* connection state  ``ConnectionState``   evidence that robot data arrives (Stage 01 section 11)
* health            ``HealthLevel``       a summary of condition, from the two above plus issues

``RobotSummaryState`` is the one word the shell shows for a robot: its
connection state, except that integration pending and unavailable robots say
so instead (they are not offline and not in error).
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field

from app.models.robots import CapabilityKey, CapabilitySupport, IntegrationState, RobotId
from app.models.runtime import RobotIssue, RobotRuntimeSnapshot


class HealthLevel(str, Enum):
    HEALTHY = "HEALTHY"  # connected, fresh, no fault
    DEGRADED = "DEGRADED"  # working with partial / stale / slow data
    UNHEALTHY = "UNHEALTHY"  # a fault: runtime failed, link error, robot fault
    UNKNOWN = "UNKNOWN"  # no evidence: offline, not running, integration pending


class RobotSummaryState(str, Enum):
    CONNECTED = "CONNECTED"
    CONNECTING = "CONNECTING"
    RECONNECTING = "RECONNECTING"
    DEGRADED = "DEGRADED"
    STALE = "STALE"
    OFFLINE = "OFFLINE"
    ERROR = "ERROR"
    INTEGRATION_PENDING = "INTEGRATION_PENDING"
    UNAVAILABLE = "UNAVAILABLE"


class CapabilityHealth(BaseModel):
    """One capability area as it affects health (Stage 11 section 10)."""

    key: CapabilityKey
    support: CapabilitySupport
    # Whether the backend path serves it now; None for areas without a backend path.
    available: Optional[bool]
    detail: str


class RobotHealthSnapshot(BaseModel):
    """GET /api/robots/{robot_id}/health: one robot's condition, robot-neutral.

    Robot-specific detail only in ``extensions``. Building it never loads or
    connects a runtime.
    """

    robot_id: RobotId
    server_time: float = Field(description="Unix epoch milliseconds")
    name: str
    integration_state: IntegrationState
    selectable: bool
    selected: bool
    status: RobotSummaryState
    level: HealthLevel
    detail: str
    runtime: RobotRuntimeSnapshot
    capabilities: list[CapabilityHealth]
    # Most severe first.
    issues: list[RobotIssue]
    extensions: dict[str, Any] = Field(default_factory=dict)


class BackendHealth(BaseModel):
    level: HealthLevel
    version: str
    uptime_s: float
    detail: str
