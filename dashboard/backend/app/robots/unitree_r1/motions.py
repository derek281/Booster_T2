"""Unitree R1 motion path (Stage 19): catalog, validation, simulated commands.

Every action is one EXISTING ``R1CommandManager.execute(name, **kwargs)``
command of the Unitree project (verified against its source by
tests/test_unitree_motion_path.py). Order of every request:

    command guard (Stage 05 target, Stage 10 lifecycle)       ensure_command_target
    catalog lookup                                             404 NOT_FOUND
    physical                                                   409 COMMAND_DISABLED (disabled by policy)
    protected (simulate)                                       409 COMMAND_DISABLED (protection, Stage 43)
    dry_run                                                    VALIDATED, nothing dispatched
    simulate                                                   the REAL R1CommandManager with a simulated
                                                               RPC (simulation.py): gate, posture and task
                                                               policies are the Unitree project's own

The R1 controller acknowledges a command and reports no completion, so an
executed command ends ACKNOWLEDGED (or REJECTED / FAILED / UNCONFIRMED);
there is no running state and no cancel. Catalog, status and prerequisite
reads never build ``R1Robot`` and import nothing from the Unitree project.
Locomotion (move, set_velocity, stop_motion) belongs to teleop and is not a
motion here.
"""

from __future__ import annotations

import threading
import time
from collections import OrderedDict
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Callable, Mapping, Optional

from app.models.common import ErrorCode, ExecutionMode
from app.models.motions import (
    MotionActionModel,
    MotionCatalogResponse,
    MotionCategory,
    MotionCheck,
    MotionEvent,
    MotionExecution,
    MotionMode,
    MotionPrerequisite,
    MotionRequestRecord,
    MotionState,
    ReportedActions,
)
from app.models.status import CapabilityState, DataSource, Severity
from app.services.log_service import LogService
from app.services.physical_policy import PhysicalFacts, deny_all
from app.services.command_guard import ActiveRobotSource, ensure_command_target
from app.services.command_policy import command_kind
from app.services.errors import ApiProblem
from app.robots.unitree_r1.simulation import (
    SimulatedR1Rpc,
    UnitreeSimulationConfig,
    build_simulated_manager,
    command_outcome,
)

UNITREE_R1_ID = "unitree_r1"
PROTECTED_DETAIL = "Protected: may drop the robot. Dry run only until operator protection exists."
PHYSICAL_DETAIL = "Physical execution is disabled by policy: no request reaches the robot."
TEST_LATER = "Implemented in the R1 runtime; hardware test later"
_MS = 1000.0


@dataclass(frozen=True)
class R1Action:
    id: str
    label: str
    category: str
    group: str
    description: str
    # R1CommandManager.execute() name and keyword arguments.
    command: str
    kwargs: Mapping[str, Any] = field(default_factory=dict)
    # Vendor facts (FSM or task id and name), display only.
    vendor: Mapping[str, Any] = field(default_factory=dict)
    hazard: Optional[str] = None
    protected: bool = False


def _a(id: str, label: str, category: str, group: str, description: str, command: str, vendor: dict[str, Any],
       kwargs: Optional[dict[str, Any]] = None, hazard: Optional[str] = None, protected: bool = False) -> R1Action:
    return R1Action(id, label, category, group, description, command, MappingProxyType(dict(kwargs or {})),
                    MappingProxyType(vendor), hazard, protected)


CATEGORIES: tuple[tuple[str, str], ...] = (("posture", "Posture"), ("gesture", "Gestures"))

CATALOG: tuple[R1Action, ...] = (
    _a("zero_torque", "Zero Torque", "posture", "State transitions", "Motors produce no torque.", "zero_torque",
       {"fsm_id": 0, "fsm_name": "ZeroTorque"}, hazard="No motor torque: the robot falls unless supported", protected=True),
    _a("damp", "Damp", "posture", "State transitions", "Damped joints; not a normal stop (R1 stop policy).", "damp",
       {"fsm_id": 1, "fsm_name": "Damp"}, hazard="Damped joints: the robot may sag or fall", protected=True),
    _a("stance", "Stance", "posture", "State transitions", "Stand in place.", "stance",
       {"fsm_id": 4, "fsm_name": "Stance"}, hazard="Whole-body motion: clear space around the robot"),
    _a("start", "Start", "posture", "State transitions", "Locomotion-ready state (R1Robot.start() is this command).", "start",
       {"fsm_id": 811, "fsm_name": "Start"}, hazard="Whole-body motion: clear space around the robot"),
    _a("lie_to_stand", "Lie to Stand", "posture", "Posture transitions", "Stand up from lying.", "lie_to_stand",
       {"fsm_id": 701, "fsm_name": "Lie2StandUp"}, hazard="Whole-body motion: clear space around the robot"),
    _a("stand_to_lie", "Stand to Lie", "posture", "Posture transitions", "Lie down from standing.", "stand_to_lie",
       {"fsm_id": 702, "fsm_name": "StandUp2Lie"}, hazard="The robot lowers itself to the ground", protected=True),
    _a("wave_hand_continuous", "Wave Hand (continuous)", "gesture", "Wave", "Keep waving.", "wave_hand",
       {"task_id": 1, "task_name": "WaveHandContinuous"}, kwargs={"continuous": True}),
    _a("wave_hand_stop", "Wave Hand Stop", "gesture", "Wave", "Task 0 (WaveHandStop); sent by wave_hand(continuous=False).",
       "wave_hand", {"task_id": 0, "task_name": "WaveHandStop"}, kwargs={"continuous": False}),
    _a("shake_hand_stage_2", "Shake Hand (stage 2)", "gesture", "Shake hand", "Handshake stage 2.", "shake_hand",
       {"task_id": 2, "task_name": "ShakeHandStage2"}, kwargs={"stage": 2}),
    _a("shake_hand_stage_3", "Shake Hand (stage 3)", "gesture", "Shake hand", "Handshake stage 3.", "shake_hand",
       {"task_id": 3, "task_name": "ShakeHandStage3"}, kwargs={"stage": 3}),
)
BY_ID: Mapping[str, R1Action] = MappingProxyType({a.id: a for a in CATALOG})


class UnknownR1Motion(ApiProblem, KeyError):
    def __init__(self, action_id: str) -> None:
        super().__init__(ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=UNITREE_R1_ID, details={"action_id": action_id})

    def __str__(self) -> str:
        return self.message


class R1MotionRefused(ApiProblem, RuntimeError):
    pass


def _call_text(action: R1Action) -> str:
    args = ", ".join(f"{k}={v!r}" for k, v in action.kwargs.items())
    return f"R1CommandManager.execute({action.command!r}{', ' + args if args else ''})"


class UnitreeMotionPath:
    """The Unitree R1 motions path; exists without a runtime (catalog, status, validation)."""

    robot_id = UNITREE_R1_ID

    def __init__(
        self,
        guard: ActiveRobotSource,
        source_dir: Callable[[], str],
        logs: Optional[LogService] = None,
        physical: Any = None,
        physical_facts: Optional[Callable[[], PhysicalFacts]] = None,
        physical_dispatch: Optional[Callable[..., Any]] = None,
        simulation: Optional[UnitreeSimulationConfig] = None,
        rpc: Optional[SimulatedR1Rpc] = None,
        clock: Callable[[], float] = time.time,
        history: int = 200,
    ) -> None:
        self._guard = guard
        self._source_dir = source_dir
        self._logs = logs
        # Stage 22: the physical execution policy gate (None = deny all), the adapter's physical
        # facts (never builds a runtime) and its physical dispatch (R1Robot.command, adapter-gated).
        self._physical = physical if physical is not None else deny_all()
        self._physical_facts = physical_facts
        self._physical_dispatch = physical_dispatch
        self._sim_config = simulation if simulation is not None else UnitreeSimulationConfig.from_env()
        self.rpc = rpc if rpc is not None else SimulatedR1Rpc(self._sim_config.scenario)
        self._clock = clock
        self._history = history
        self._manager: Any = None
        self._sim_error: Optional[str] = None
        self._lock = threading.Lock()
        self._records: "OrderedDict[str, MotionRequestRecord]" = OrderedDict()
        self._seq = 0

    # ---- facts -----------------------------------------------------------------

    def _simulation_manager(self) -> Any:
        """The simulated command chain, built once on the first simulated request."""
        if self._manager is None and self._sim_error is None:
            try:
                self._manager = build_simulated_manager(self._source_dir(), self._sim_config, self.rpc)
            except (ImportError, OSError, ValueError, RuntimeError) as exc:
                self._sim_error = f"R1 command chain not loadable here ({type(exc).__name__})"
        return self._manager

    def execution(self) -> MotionExecution:
        physical = self._physical.evaluate(self.robot_id, self.physical_facts()).physical_execution_allowed
        return MotionExecution(
            dry_run=True,
            software_execution=True,
            simulation=self._sim_error is None,
            real_adapter=True,
            physical_execution=physical,
            cancel=False,
            detail=(
                "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain "
                "(execution gate, posture and task policies) with a simulated RPC; the R1 controller "
                "acknowledges commands and reports no completion. Hardware: R1Robot.command, physical "
                "execution disabled by policy. No cancel: the R1 runtime has none."
            ),
        )

    def prerequisites(self) -> list[MotionPrerequisite]:
        """The R1 command session (enable_commands, initialized, armed) of the simulated chain."""
        manager = self._manager
        if manager is not None:
            status = manager.get_status()
            source = "simulated session"
            enabled, initialized, armed = status["enable_commands"], status["initialized"], status["armed"]
            posture = status.get("accepted_posture") or "UNKNOWN"
        else:
            session = self._sim_config.session
            source = "simulated session (configured, not built yet)"
            enabled = session != "disabled"
            initialized = session in ("initialized", "armed")
            armed = session == "armed"
            posture = self._sim_config.posture
        return [
            MotionPrerequisite(name="Commands enabled", ok=bool(enabled), detail=f"enable_commands, {source}"),
            MotionPrerequisite(name="Initialized", ok=bool(initialized), detail=f"command client initialized, {source}"),
            MotionPrerequisite(name="Armed", ok=bool(armed), detail=f"command session armed, {source}"),
            MotionPrerequisite(name="Accepted posture", ok=None, detail=f"{posture} (requested, not physically confirmed)"),
        ]

    def catalog(self) -> MotionCatalogResponse:
        actions = []
        for a in CATALOG:
            modes = [MotionMode.DRY_RUN] if a.protected else [MotionMode.DRY_RUN, MotionMode.SIMULATE]
            actions.append(MotionActionModel(
                id=a.id, label=a.label, category=a.category, group=a.group, description=a.description,
                availability=CapabilityState.DRY_RUN, availability_detail=TEST_LATER, hazard=a.hazard,
                modes=modes, mode_detail=PROTECTED_DETAIL if a.protected else None, protected=a.protected,
                extensions={"command": a.command, **dict(a.kwargs), **dict(a.vendor)},
            ))
        categories = [
            MotionCategory(key=k, label=lbl, total=sum(1 for x in actions if x.category == k),
                           available=sum(1 for x in actions if x.category == k))
            for k, lbl in CATEGORIES
        ]
        return MotionCatalogResponse(robot_id=self.robot_id, categories=categories, actions=actions, execution=self.execution())

    # ---- requests -------------------------------------------------------------------

    def request(
        self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None
    ) -> MotionRequestRecord:
        ensure_command_target(self._guard, self.robot_id, f"motion request {action_id}", command_kind(mode))
        action = BY_ID.get(action_id)
        if action is None:
            raise UnknownR1Motion(action_id)
        if mode == MotionMode.PHYSICAL:
            self._physical.require(self.robot_id, self.physical_facts())
            if action.protected:
                raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PROTECTED_DETAIL, robot_id=self.robot_id, details={"reason": "protected"})
            return self._dispatch_physical(action, request_id)
        if mode == MotionMode.SIMULATE and action.protected:
            raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PROTECTED_DETAIL, robot_id=self.robot_id, details={"reason": "protected"})

        checks = [
            MotionCheck(name="Command", ok=True, detail=f"{_call_text(action)} (Unitree R1 command manager)", blocking=True),
            *[MotionCheck(name=p.name, ok=p.ok, detail=p.detail) for p in self.prerequisites()],
        ]
        if action.hazard:
            checks.append(MotionCheck(name="Hazard", ok=None, detail=action.hazard))
        checks.append(MotionCheck(name="Posture", ok=None, detail="Transitions are decided by the R1 posture policy"))

        with self._lock:
            now = self._clock()
            base = dict(
                robot_id=self.robot_id, command="motion_request",
                execution_mode=ExecutionMode.MOCK if mode == MotionMode.SIMULATE else ExecutionMode.DRY_RUN,
                request_id=request_id, action_id=action.id, label=action.label, category=action.category,
                # No robot data is involved: validation and simulation only (DataSource is Booster-shaped, G6).
                mode=mode, checks=checks, source=DataSource.MOCK,
                requested_at=now * _MS, updated_at=now * _MS, finished_at=now * _MS,
            )
            if mode == MotionMode.DRY_RUN:
                message = "Validated only. Nothing was sent to the robot."
                return self._store(dict(base, accepted=True, state=MotionState.VALIDATED, message=message,
                                        events=[MotionEvent(state=MotionState.VALIDATED, at=now * _MS, reason=message)]))
            manager = self._simulation_manager()
            if manager is None:
                raise R1MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, self._sim_error or "simulation unavailable",
                                      robot_id=self.robot_id, details={"reason": "action_interface_unavailable"})
            try:
                outcome = command_outcome(action.label, manager.execute(action.command, **dict(action.kwargs)))
            except Exception as exc:  # noqa: BLE001 - every outcome is recorded truthfully
                outcome = command_outcome(action.label, error=exc)
            done = self._clock() * _MS
            started = base["requested_at"] if outcome.state == MotionState.ACKNOWLEDGED else None
            return self._store(dict(
                base, backend="simulation", accepted=outcome.state != MotionState.REJECTED, state=outcome.state,
                message=outcome.reason, started_at=started, updated_at=done, finished_at=done,
                events=[MotionEvent(state=outcome.state, at=done, reason=outcome.reason)],
            ))

    def physical_facts(self) -> PhysicalFacts:
        if self._physical_facts is None:
            return PhysicalFacts(False, False, "No Unitree hardware adapter bound")
        return self._physical_facts()

    def _dispatch_physical(self, action: R1Action, request_id: Optional[str]) -> MotionRequestRecord:
        """Reached only when the policy allows it (never in production): the adapter's own gate decides next."""
        if self._physical_dispatch is None:
            raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PHYSICAL_DETAIL, robot_id=self.robot_id,
                                  details={"reason": "physical_execution_disabled"})
        try:
            self._physical_dispatch(action.command, **dict(action.kwargs))
        except PermissionError as exc:
            raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, str(exc), robot_id=self.robot_id,
                                  details={"reason": "commands_disabled"}) from exc
        except Exception as exc:  # noqa: BLE001 - e.g. no interface configured: nothing was sent
            raise R1MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, f"Unitree R1 runtime unavailable ({type(exc).__name__})",
                                  robot_id=self.robot_id, details={"reason": "runtime_unavailable"}) from exc
        raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, "Unexpected physical dispatch result", robot_id=self.robot_id,
                              details={"reason": "physical_execution_disabled"})

    def _store(self, fields: dict[str, Any]) -> MotionRequestRecord:
        self._seq += 1
        record = MotionRequestRecord(seq=self._seq, **fields)
        if self._logs is not None:
            self._logs.add(
                Severity.INFO if record.state in (MotionState.VALIDATED, MotionState.ACKNOWLEDGED) else Severity.WARN,
                "motions",
                f"{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.value}",
                robot_id=self.robot_id, category="motion", code=f"motion_{record.state.value.lower()}", request_id=record.request_id,
                execution_mode=record.mode.value, details={"action_id": record.action_id, "backend": record.backend, "physical": record.physical},
            )
        self._records[record.request_id or f"#{record.seq}"] = record
        while len(self._records) > self._history:
            self._records.popitem(last=False)
        return record

    # ---- reads -------------------------------------------------------------------------

    def get(self, request_id: str) -> Optional[MotionRequestRecord]:
        with self._lock:
            return self._records.get(request_id)

    def log(self, limit: int = 50) -> list[MotionRequestRecord]:
        with self._lock:
            return list(self._records.values())[-limit:][::-1]

    def reported_actions(self) -> Optional[ReportedActions]:
        return None  # the R1 reports no action activity to the dashboard
