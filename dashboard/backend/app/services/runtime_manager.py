"""Robot runtime and connection lifecycle (Stage 10): ``RobotRuntimeManager``.

The one owner of runtime lifecycle state in a backend process:

    Browser -> common API -> RobotRuntimeManager -> RobotRegistry -> RobotAdapter
            -> robot runtime lifecycle (Booster feed / R1 state reception)

It coordinates adapter resolution, runtime loading, start and stop, robot
switching, lifecycle errors and snapshots. It is not a command authority: it
implements no command, and it only *refuses* commands (through the existing
command guard, ``command_block``) while a robot is in no state to take one.

Policy (docs/stage10_runtime_connection_manager.md):

* One runtime per process. The first robot whose runtime is loaded owns the
  process runtime slot (``owner_robot_id``); loading another robot is refused
  until the owner is released. Every other robot is metadata-only here.
  Dual-robot mock mode is the one exception: while the owner is a mock feed,
  another robot's *simulated* runtime (``RobotAdapter.simulated_runtime``: no
  transport, no vendor stack, nothing process-global) may be co-hosted
  (``hosted_robot_ids``). A real runtime is never co-hosted.
* Selection does not move runtime ownership. Switching the active robot
  changes the operator's focus and the command target (Stage 05 guard), sends
  nothing to either robot, and never loads or stops a runtime.
* A runtime that cannot be stopped in-process (``RuntimeNotReleasable``, e.g.
  the R1's process-global DDS) keeps running and says so; nothing pretends it
  was released.
* The active robot itself stays in the registry (single source); the
  manager delegates ``active()`` to it.
"""

from __future__ import annotations

import logging
import threading
import time
from dataclasses import dataclass, replace
from typing import Any, Optional

from app.config.settings import Settings
from app.models.common import ErrorCode
from app.models.robots import RobotDescriptor
from app.models.runtime import CommandPermission, ConnectionState, RobotRuntimeSnapshot, RuntimeEvidence, RuntimeState
from app.models.status import DataSource, Severity
from app.robots.base import RobotAdapter
from app.robots.paths import (
    PATH_KEYS,
    AdapterAttachError,
    AdapterContext,
    RobotPaths,
    RuntimeNotReleasable,
    RuntimeUnavailable,
)
from app.robots.registry import RobotRegistry
from app.services.command_policy import CommandConditions, CommandKind, CommandReason, command_path_connection, command_refusal
from app.services.errors import ApiProblem
from app.services.physical_policy import PRODUCTION_POLICY, PhysicalExecutionPolicy, PhysicalExecutionService
from app.services.log_service import LogService
from app.services.robot_scope import RobotScope

logger = logging.getLogger(__name__)

# Lifecycle states in which a runtime object exists in this process.
_LOADED_STATES = frozenset({RuntimeState.LOADED, RuntimeState.STARTING, RuntimeState.RUNNING, RuntimeState.STOPPING})
# Connection states in which only STOP is accepted (Stage 01 section 11).


class RuntimeOwnershipConflict(RuntimeUnavailable):
    """Another robot owns this process's runtime slot (one runtime per process)."""


@dataclass(frozen=True)
class _Record:
    state: RuntimeState = RuntimeState.UNLOADED
    # Unix epoch ms of the last transition; None = never transitioned.
    last_transition: Optional[float] = None
    # Operator-facing reason of the last failure or refusal (never a traceback).
    error: Optional[str] = None
    # Standing fact about the runtime, e.g. "held until process exit".
    note: Optional[str] = None


class RobotRuntimeManager:
    def __init__(
        self,
        registry: RobotRegistry,
        settings: Settings,
        logs: LogService,
        physical_policy: PhysicalExecutionPolicy = PRODUCTION_POLICY,
    ) -> None:
        self._registry = registry
        self._scope = RobotScope(registry)
        self._settings = settings
        self._logs = logs
        self._lock = threading.RLock()
        # Serializes loads: at most one construction per runtime, one owner.
        self._load_lock = threading.Lock()
        self._records: dict[str, _Record] = {d.id: _Record() for d in registry.list()}
        self._owner: Optional[str] = None
        # Simulated runtimes co-hosted beside a mock-feed owner (dual-robot mock mode).
        self._hosted: set[str] = set()
        # (from robot, to robot) while the active robot changes.
        self._switching: Optional[tuple[str, str]] = None
        # Stage 22: the physical execution gate, judged with this manager's command guard.
        self.physical = PhysicalExecutionService(registry, self, physical_policy)
        # Stage 19: every adapter gets the command guard (this manager) once, runtime or not.
        for adapter in registry.adapters():
            adapter.bind(AdapterContext(settings=settings, logs=logs, active=self, physical=self.physical))

    # ---- ownership -------------------------------------------------------

    @property
    def owner_robot_id(self) -> Optional[str]:
        """Robot whose runtime this process owns, None before any load."""
        return self._owner

    @property
    def hosted_robot_ids(self) -> tuple[str, ...]:
        """Every robot whose runtime is loaded in this process: the owner first, then co-hosted simulations."""
        with self._lock:
            return tuple(([self._owner] if self._owner else []) + sorted(self._hosted))

    def _co_hostable(self, adapter: RobotAdapter) -> bool:
        """A simulated runtime beside a mock-feed owner (both hold no process resources)."""
        if self._owner is None:
            return False
        owner_telemetry = self._adapter(self._owner).paths.telemetry
        return (owner_telemetry is not None and owner_telemetry.source == DataSource.MOCK
                and adapter.simulated_runtime(self._settings))

    def state(self, robot_id: str) -> RuntimeState:
        return self._records[robot_id].state

    def _adapter(self, robot_id: str) -> RobotAdapter:
        return self._scope.resolve(robot_id)

    def _transition(
        self, robot_id: str, state: RuntimeState, *, error: Optional[str] = None, note: Optional[str] = None
    ) -> None:
        with self._lock:
            old = self._records[robot_id]
            self._records[robot_id] = _Record(
                state=state, last_transition=time.time() * 1000.0, error=error, note=note if note is not None else old.note
            )
        severity = Severity.ERROR if state == RuntimeState.FAILED else Severity.WARN if error else Severity.INFO
        reason = f" ({error})" if error else ""
        self._logs.add(severity, "runtime", f"{robot_id} runtime: {old.state.value} -> {state.value}{reason}", robot_id=robot_id,
                       category="runtime", code="runtime_transition", details={"from": old.state.value, "to": state.value})

    def _refuse(self, robot_id: str, error: str) -> None:
        """Record a refusal without a state change."""
        with self._lock:
            self._records[robot_id] = replace(self._records[robot_id], error=error)
        self._logs.add(Severity.WARN, "runtime", f"{robot_id} runtime: {error}", robot_id=robot_id, category="runtime", code="runtime_refused")

    # ---- lifecycle -------------------------------------------------------

    def load(self, robot_id: str, feed: Any = None) -> RobotPaths:
        """Build ``robot_id``'s runtime in this process (once) and return its paths.

        Raises ``RuntimeOwnershipConflict`` while another robot owns the slot,
        ``RuntimeUnavailable`` / ``AdapterAttachError`` when the robot cannot
        be hosted here (state UNAVAILABLE), anything else on failure (FAILED).
        """
        adapter = self._adapter(robot_id)
        with self._load_lock:
            with self._lock:
                record = self._records[robot_id]
                if (self._owner == robot_id or robot_id in self._hosted) and record.state in _LOADED_STATES:
                    return adapter.paths
                co_hosted = self._owner is not None and self._owner != robot_id
                if co_hosted and not self._co_hostable(adapter):
                    message = (
                        f"refused: this backend process owns the {self._owner} runtime "
                        "(one robot runtime per process)"
                    )
                    self._refuse(robot_id, message)
                    raise RuntimeOwnershipConflict(message)
                if not co_hosted:
                    self._owner = robot_id
            self._transition(robot_id, RuntimeState.LOADING)
            context = AdapterContext(settings=self._settings, logs=self._logs, active=self, feed=feed, physical=self.physical)
            try:
                paths = adapter.load_runtime(context)
            except (RuntimeUnavailable, AdapterAttachError) as exc:
                if not co_hosted:
                    self._owner = None
                self._transition(robot_id, RuntimeState.UNAVAILABLE, error=str(exc))
                raise
            except Exception as exc:
                if not co_hosted:
                    self._owner = None
                logger.exception("Loading the %s runtime failed", robot_id)
                self._transition(robot_id, RuntimeState.FAILED, error=f"load failed ({type(exc).__name__}); see the backend log")
                raise
            if co_hosted:
                with self._lock:
                    self._hosted.add(robot_id)
            self._transition(robot_id, RuntimeState.LOADED)
            return paths

    async def start(self, robot_id: Optional[str] = None) -> RuntimeState:
        """Start the loaded runtime's transport / state reception. Never raises.

        A refusal (``RuntimeUnavailable``, e.g. DDS not owned) leaves it LOADED
        with the reason; any other exception marks it FAILED.
        """
        robot_id = robot_id or self._owner
        if robot_id is None:
            return RuntimeState.UNLOADED
        state = self.state(robot_id)
        if state != RuntimeState.LOADED:
            return state
        handle = self._adapter(robot_id).paths.runtime
        if handle is None:
            self._refuse(robot_id, "start refused: the runtime has nothing to start")
            return state
        self._transition(robot_id, RuntimeState.STARTING)
        try:
            await handle.start()
        except RuntimeUnavailable as exc:
            self._transition(robot_id, RuntimeState.LOADED, error=f"start refused: {exc}")
        except Exception as exc:  # noqa: BLE001 - recorded as FAILED, reported by health
            logger.exception("Starting the %s runtime failed", robot_id)
            self._transition(robot_id, RuntimeState.FAILED, error=f"start failed ({type(exc).__name__}); see the backend log")
        else:
            self._transition(robot_id, RuntimeState.RUNNING)
        return self.state(robot_id)

    async def start_all(self) -> None:
        """Start every loaded runtime: the owner, then co-hosted simulations. Never raises."""
        for robot_id in self.hosted_robot_ids:
            await self.start(robot_id)

    async def stop_all(self) -> None:
        """Stop co-hosted simulations, then the owner. Never raises."""
        for robot_id in reversed(self.hosted_robot_ids):
            await self.stop(robot_id)

    async def stop(self, robot_id: Optional[str] = None) -> RuntimeState:
        """Stop the runtime's transport. Never raises.

        ``RuntimeNotReleasable``: it keeps running until the process exits,
        and the snapshot says so.
        """
        robot_id = robot_id or self._owner
        if robot_id is None:
            return RuntimeState.UNLOADED
        state = self.state(robot_id)
        if state != RuntimeState.RUNNING:
            return state
        handle = self._adapter(robot_id).paths.runtime
        self._transition(robot_id, RuntimeState.STOPPING)
        try:
            if handle is not None:
                await handle.stop()
        except RuntimeNotReleasable as exc:
            self._transition(robot_id, RuntimeState.RUNNING, note=f"Held until process exit: {exc}")
        except Exception as exc:  # noqa: BLE001
            logger.exception("Stopping the %s runtime failed", robot_id)
            self._transition(robot_id, RuntimeState.FAILED, error=f"stop failed ({type(exc).__name__}); see the backend log")
        else:
            self._transition(robot_id, RuntimeState.LOADED)
        return self.state(robot_id)

    async def release(self, robot_id: str) -> None:
        """Stop and unload ``robot_id``'s runtime and free the process slot.

        Raises ``RuntimeNotReleasable`` (state unchanged) when the runtime
        cannot be given up inside this process.
        """
        if self.state(robot_id) == RuntimeState.RUNNING:
            await self.stop(robot_id)
        if self.state(robot_id) == RuntimeState.RUNNING:
            raise RuntimeNotReleasable(self._records[robot_id].note or "runtime cannot be stopped in this process")
        try:
            self._adapter(robot_id).release_runtime()
        except RuntimeNotReleasable as exc:
            self._refuse(robot_id, f"release refused: {exc}")
            raise
        with self._lock:
            if self._owner == robot_id:
                self._owner = None
            self._hosted.discard(robot_id)
        self._transition(robot_id, RuntimeState.UNLOADED, note="")

    # ---- active robot ------------------------------------------------------

    def active(self) -> RobotDescriptor:
        """The registry's active robot (the registry stays the single source)."""
        return self._registry.active()

    def select(self, robot_id: str) -> RobotDescriptor:
        """Change the active robot (Stage 10 switching policy).

        404 / 409 / 503 as before for unknown or unusable robots; the previous
        active robot stays on any error. While switching, every command is
        refused (``command_block``). Nothing is sent to either robot and no
        runtime is loaded, started or stopped.
        """
        adapter = self._adapter(robot_id)
        descriptor = adapter.descriptor
        problem = RobotScope.integration_problem(descriptor)
        if problem is not None:
            raise problem
        with self._lock:
            current = self._registry.active().id
            if current == descriptor.id:
                return descriptor
            if self._switching is not None:
                raise ApiProblem(
                    ErrorCode.RUNTIME_UNAVAILABLE,
                    f"Another robot switch is in progress ({self._switching[0]} -> {self._switching[1]})",
                    robot_id=descriptor.id,
                    details={"reason": "switching"},
                )
            self._switching = (current, descriptor.id)
        try:
            selected = self._registry.select(descriptor.id)
        except Exception as exc:
            self._refuse(descriptor.id, f"selection failed: {exc}")
            if isinstance(exc, ApiProblem):
                raise
            raise ApiProblem(
                ErrorCode.ROBOT_UNAVAILABLE, f"Could not select {descriptor.name}: {exc}", robot_id=descriptor.id
            ) from exc
        finally:
            with self._lock:
                self._switching = None
        self._logs.add(
            Severity.INFO, "runtime",
            f"Active robot: {current} -> {selected.id} (runtime owner: {self._owner or 'none'}; no runtime moved)",
            # Global: the operator's selection, not an event of either robot.
            category="runtime", code="active_robot_changed", details={"from": current, "to": selected.id},
        )
        return selected

    # ---- command isolation during transitions -----------------------------

    def _lifecycle_block(
        self, robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT, evidence: Optional[RuntimeEvidence] = None
    ) -> Optional[ApiProblem]:
        """The command policy (``command_policy``) applied to this robot's own state."""
        with self._lock:
            switching = self._switching
            state = self._records[robot_id].state
        if kind != CommandKind.SOFTWARE and switching is None and state == RuntimeState.RUNNING:
            evidence = evidence or self._adapter(robot_id).runtime_evidence()
            link = command_path_connection(evidence.hops, evidence.connection)
        else:
            link = ConnectionState.OFFLINE  # not consulted: switching, software, or no running runtime
        refusal = command_refusal(robot_id, command, kind, CommandConditions(state, link, switching))
        if refusal is None:
            return None
        return ApiProblem(
            ErrorCode.RUNTIME_UNAVAILABLE,
            refusal.message,
            robot_id=robot_id,
            details={"reason": refusal.reason.value, **refusal.details},
        )

    def command_block(self, robot_id: str, command: str, kind: CommandKind = CommandKind.MOVEMENT) -> Optional[ApiProblem]:
        """Why a command of ``kind`` for ``robot_id`` must be refused now (lifecycle), or None.

        Called by the existing command guard after its target check; the
        manager implements no command and never retargets one.
        """
        return self._lifecycle_block(robot_id, command, kind)

    # ---- snapshots -------------------------------------------------------

    def observe(self, robot_id: str) -> tuple[RobotRuntimeSnapshot, RuntimeEvidence]:
        """Runtime snapshot plus the adapter evidence it was built from.

        Never loads, starts or connects anything (``"active"`` allowed).
        """
        adapter = self._scope.resolve(robot_id, allow_active=True)
        rid = adapter.robot_id
        with self._lock:
            record = self._records[rid]
            owner = self._owner
            co_hosted = rid in self._hosted
        facts = adapter.runtime_status()
        evidence = adapter.runtime_evidence()

        state = record.state
        if state == RuntimeState.UNLOADED:
            if facts.loaded:
                state = RuntimeState.LOADED  # built outside the manager (gated adapter call)
            elif facts.unavailable_reason:
                state = RuntimeState.UNAVAILABLE

        if state == RuntimeState.RUNNING:
            connection, hops, telemetry = evidence.connection, evidence.hops, evidence.telemetry
        else:
            connection = {
                RuntimeState.LOADING: ConnectionState.CONNECTING,
                RuntimeState.STARTING: ConnectionState.CONNECTING,
                RuntimeState.FAILED: ConnectionState.ERROR,
            }.get(state, ConnectionState.OFFLINE)
            hops = [
                h if h.state == connection else h.model_copy(update={"state": connection, "detail": f"Runtime {state.value.lower()}"})
                for h in evidence.hops
            ]
            telemetry = None

        selected = self._registry.active().id == rid
        permissions = [
            self._permission(kind, self._command_problem(adapter, selected, evidence, kind)) for kind in CommandKind
        ]
        block = self._command_problem(adapter, selected, evidence, CommandKind.MOVEMENT)
        if state == RuntimeState.RUNNING:
            detail = evidence.detail
        elif state == RuntimeState.UNAVAILABLE:
            detail = facts.unavailable_reason or record.error or "Runtime unavailable"
        elif owner is not None and owner != rid and not facts.loaded:
            detail = f"Metadata only: this backend process owns the {owner} runtime (one robot runtime per process)"
        else:
            detail = facts.detail
        if record.note:
            detail = f"{detail}. {record.note}"

        snapshot = RobotRuntimeSnapshot(
            robot_id=rid,
            server_time=time.time() * 1000.0,
            selected=selected,
            runtime_owner=owner == rid or co_hosted,
            adapter_attached=facts.attached,
            runtime_state=state,
            runtime_loaded=facts.loaded,
            transport_initialized=evidence.transport_initialized,
            state_reception_started=evidence.state_reception_started,
            connection_state=connection,
            hops=hops,
            telemetry=telemetry,
            commands_enabled=block is None,
            command_block_code=block.code if block else None,
            command_block_reason=block.message if block else None,
            command_permissions=permissions,
            physical_commands_enabled=facts.physical_commands_enabled,
            data_source=adapter.data_source,
            execution_mode=adapter.execution_mode,
            releasable=facts.releasable,
            release_detail=facts.release_detail,
            detail=detail,
            last_transition=record.last_transition,
            error=record.error,
        )
        return snapshot, evidence

    def snapshot(self, robot_id: str) -> RobotRuntimeSnapshot:
        return self.observe(robot_id)[0]

    @staticmethod
    def _permission(kind: CommandKind, problem: Optional[ApiProblem]) -> CommandPermission:
        if problem is None:
            return CommandPermission(kind=kind.value, allowed=True)
        reason = (problem.details or {}).get("reason")
        if reason is None:
            reason = {
                ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: CommandReason.COMMANDS_DISABLED.value,
                ErrorCode.CAPABILITY_UNAVAILABLE: CommandReason.CAPABILITY_UNAVAILABLE.value,
                ErrorCode.CAPABILITY_UNSUPPORTED: CommandReason.CAPABILITY_UNAVAILABLE.value,
            }.get(problem.code, CommandReason.COMMANDS_DISABLED.value)
        return CommandPermission(kind=kind.value, allowed=False, code=problem.code, reason=reason, message=problem.message)

    def _command_problem(
        self, adapter: RobotAdapter, selected: bool, evidence: RuntimeEvidence, kind: CommandKind = CommandKind.MOVEMENT
    ) -> Optional[ApiProblem]:
        """Why a command of ``kind`` for this robot would be refused now, or None."""
        problem = RobotScope.integration_problem(adapter.descriptor)
        if problem is not None:
            return problem
        commands = [adapter.availability(key) for key in PATH_KEYS if key != "telemetry"]
        if not any(p.available for p in commands):
            first = commands[0]
            return ApiProblem(first.error_code or ErrorCode.CAPABILITY_UNAVAILABLE, first.detail, robot_id=adapter.robot_id)
        if not selected:
            return ApiProblem(
                ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH,
                f"{adapter.descriptor.name} is not the active robot; its commands are refused",
                robot_id=adapter.robot_id,
            )
        return self._lifecycle_block(adapter.robot_id, f"{kind.value} command", kind, evidence)
