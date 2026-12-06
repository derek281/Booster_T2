"""Robot paths: what an adapter hands to the common backend (Stage 07).

A *path* is the robot-specific implementation of one common capability that
the dashboard serves today:

    telemetry  live snapshot, robot AI conversation  (Booster: StatusService)
    teleop     teleop commands                       (Booster: TeleopService)
    motions    catalog, dry runs, log                (Booster: MotionService)
    navigation navigation state, goals, cancel       (Stage 26; no robot has one yet)

plus the ``RuntimeHandle`` the runtime manager (``RobotRuntimeManager``, Stage
10) starts and stops.

The common backend sees only these protocols. Which object implements them,
and how it reaches the robot (ROS topics, DDS, an SDK), is the adapter's
business. Every path declares the robot it serves (``robot_id``); an adapter
only ever exposes paths of its own robot.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Literal, Optional, Protocol, get_args

from app.models.ai import AiState
from app.models.api import CmdVelRequest, CommandResult
from app.models.motions import MotionCatalogResponse, MotionMode, MotionPrerequisite, MotionRequestRecord, ReportedActions
from app.models.navigation import NavigationGoalRecord, NavigationSnapshot, Pose
from app.models.status import DashboardSnapshot, DataSource

if TYPE_CHECKING:
    from app.config.settings import Settings
    from app.services.command_guard import ActiveRobotSource
    from app.services.log_service import LogService

# Capabilities with a backend path (a subset of the nine capability areas).
PathKey = Literal["telemetry", "teleop", "motions", "navigation"]
PATH_KEYS: tuple[str, ...] = get_args(PathKey)


class TelemetryPath(Protocol):
    @property
    def robot_id(self) -> str: ...

    @property
    def source(self) -> DataSource: ...

    def snapshot(self) -> DashboardSnapshot: ...

    def ai_state(self, limit: int = 100) -> AiState:
        """The robot's AI conversation as seen in its telemetry (read-only)."""
        ...


class TeleopPath(Protocol):
    robot_id: str

    def cmd_vel(self, request: CmdVelRequest) -> CommandResult: ...

    def deadman(self, held: bool, request_id: Optional[str] = None) -> CommandResult: ...

    def execute_request(self, requested: bool, request_id: Optional[str] = None) -> CommandResult: ...

    def stop(self, request_id: Optional[str] = None) -> CommandResult: ...

    def enforce_deadman_lease(self) -> None: ...


class MotionPath(Protocol):
    """A robot's motions (Stage 16 contract): its catalog (with what its path
    can do, ``MotionCatalogResponse.execution``), request handling (validation
    and, where the robot's own action authority exists, execution), its
    request records (newest first) and the robot's own activity report.

    ``request`` runs the command guard before anything else, handles the
    modes its ``execution`` facts allow and refuses the others with a common
    error. It never executes anything its robot's authority does not.
    """

    robot_id: str

    def catalog(self) -> MotionCatalogResponse: ...

    def log(self, limit: int = 50) -> list[MotionRequestRecord]: ...

    def request(
        self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None
    ) -> MotionRequestRecord: ...

    def reported_actions(self) -> Optional[ReportedActions]:
        """What the robot reports doing, from its telemetry; None = no such report."""
        ...

    def get(self, request_id: str) -> Optional[MotionRequestRecord]:
        """One request of this robot by its id (current state), None = unknown here."""
        ...

    def prerequisites(self) -> list[MotionPrerequisite]:
        """What the robot's action authority requires before it executes; [] = nothing."""
        ...

    def physical_facts(self) -> Any:
        """The robot's physical side (``PhysicalFacts``, Stage 22); never builds a runtime."""
        ...


class NavigationPath(Protocol):
    """A robot's own navigation interface (Stage 26): its state, goals and cancel.

    The common ``NavigationService`` runs the command guard (and, for physical
    goals, the physical execution policy) before calling ``goal`` / ``cancel``;
    a path only offers what the robot's navigation really does
    (``snapshot().commands``) and never moves the robot by itself: no planner,
    path follower or velocity controller lives in the dashboard.
    """

    robot_id: str

    def snapshot(self) -> NavigationSnapshot: ...

    def goal(self, pose: Pose, mode: MotionMode, request_id: Optional[str] = None) -> NavigationGoalRecord: ...

    def cancel(self, goal_id: Optional[str] = None, request_id: Optional[str] = None) -> NavigationGoalRecord: ...

    def physical_facts(self) -> Any:
        """The navigation side of the physical policy (``PhysicalFacts``, Stage 22)."""
        ...


class RuntimeHandle(Protocol):
    """A loaded runtime's lifecycle, driven by ``RobotRuntimeManager`` (Stage 10).

    ``start`` begins the transport / state reception; it never commands the
    robot. ``stop`` raises ``RuntimeNotReleasable`` when the runtime cannot be
    stopped inside this process.

    Nothing else about the runtime (transport, topics, feed class) is visible
    to the common backend.
    """

    async def start(self) -> None: ...

    async def stop(self) -> None: ...


@dataclass(frozen=True)
class RobotPaths:
    """The paths an attached adapter serves; None = no such path."""

    telemetry: Optional[TelemetryPath] = None
    teleop: Optional[TeleopPath] = None
    motions: Optional[MotionPath] = None
    navigation: Optional[NavigationPath] = None
    # Started and stopped by the runtime manager; None = nothing to run.
    runtime: Optional[RuntimeHandle] = None

    def get(self, key: str) -> object | None:
        if key not in PATH_KEYS:
            raise ValueError(f"no backend path for {key!r}; paths exist for {PATH_KEYS}")
        return getattr(self, key)


NO_PATHS = RobotPaths()


@dataclass(frozen=True)
class AdapterContext:
    """What the common backend gives an adapter when it attaches it."""

    settings: "Settings"
    logs: "LogService"
    # Active-robot source for the Stage 05 command target guard (the registry).
    active: "ActiveRobotSource"
    # Injected data source (tests). Its type is the adapter's business; it must
    # declare the robot it serves (``robot_id``). None = the adapter creates its own.
    feed: Optional[Any] = None
    # The physical execution policy gate (Stage 22, app.services.physical_policy). None = deny all.
    physical: Optional[Any] = None


class AdapterAttachError(RuntimeError):
    """An adapter cannot attach its runtime in this backend (yet)."""


# ---- runtime lifecycle (Stage 10) ---------------------------------------------------------------


class RuntimeUnavailable(RuntimeError):
    """The runtime cannot be loaded or started here: configuration or ownership is
    missing (e.g. no network interface, DDS not owned by this process). A refusal,
    not a fault: nothing was built or started."""


class RuntimeNotReleasable(RuntimeError):
    """The runtime cannot be stopped or unloaded inside this process (e.g. a
    process-global DDS participant without a shutdown). It lives until the
    process exits."""
