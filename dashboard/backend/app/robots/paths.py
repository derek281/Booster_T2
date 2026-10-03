"""Robot paths: what an adapter hands to the common backend (Stage 07).

A *path* is the robot-specific implementation of one common capability that
the dashboard serves today:

    telemetry  live snapshot, robot AI conversation  (Booster: StatusService)
    teleop     teleop commands                       (Booster: TeleopService)
    motions    catalog, dry runs, log                (Booster: MotionService)

plus the ``RuntimeHandle`` the backend starts and stops with the app.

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
from app.models.motions import MotionCatalogResponse, MotionMode, MotionRequestRecord
from app.models.status import DashboardSnapshot, DataSource

if TYPE_CHECKING:
    from app.config.settings import Settings
    from app.services.command_guard import ActiveRobotSource
    from app.services.log_service import LogService

# Capabilities with a backend path today (a subset of the nine capability areas).
PathKey = Literal["telemetry", "teleop", "motions"]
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
    robot_id: str

    def catalog(self) -> MotionCatalogResponse: ...

    def log(self, limit: int = 50) -> list[MotionRequestRecord]: ...

    def request(
        self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None
    ) -> MotionRequestRecord: ...


class RuntimeHandle(Protocol):
    """The attached runtime's lifecycle, driven by the app lifespan.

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
    # Started and stopped by the app lifespan; None = nothing to run.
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


class AdapterAttachError(RuntimeError):
    """An adapter cannot attach its runtime in this backend (yet)."""
