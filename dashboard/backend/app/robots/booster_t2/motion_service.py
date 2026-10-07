"""Booster T2 motion catalog, validation and action dispatch.

Dry runs validate only; simulation uses the action port's mock backend.
In ROS mode physical requests pass target/runtime policy, catalog support and
parameter validation, then reach the official SDK through the action port.
SDK acknowledgement and errors are recorded without claiming completion.
"""

from __future__ import annotations

import math
import threading
import time
from collections import OrderedDict
from typing import Any, Optional

from app.robots.booster_t2.motion_catalog import BY_ID, CATALOG_ROBOT_ID, CATEGORIES, MOTION_CATALOG, MotionAction, T2Support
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
from app.models.common import ErrorCode, ExecutionMode, execution_mode_for
from app.models.status import CapabilityState, LinkState, Severity
from app.robots.identity import RobotIdentityError
from app.services.command_guard import ActiveRobotSource, ensure_command_target
from app.services.command_policy import command_kind
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from app.services.physical_policy import PhysicalFacts, deny_all
from app.models.motions import PhysicalPrerequisite
from app.robots.booster_t2.status_service import StatusService

NO_PORT_DETAIL = "The Booster action interface is not loaded in this backend; requests are validated only."
PHYSICAL_DETAIL = "Physical execution is disabled by policy: no request reaches the robot."
PROTECTED_DETAIL = "Protected: may drop the robot. Dry run only until operator protection exists."
NOT_APPROVED_DETAIL = "Not an approved Booster action: dry run only."

_AVAILABILITY = {
    T2Support.SUPPORTED: (CapabilityState.DRY_RUN, "T2-supported SDK action"),
    T2Support.CONFIGURATION_DEPENDENT: (CapabilityState.TEST_LATER, "Depends on robot configuration: test later"),
    T2Support.REQUIRES_ARTIFACT: (CapabilityState.NOT_CONFIGURED, "Needs a trained trajectory artifact"),
    T2Support.NOT_T2_SUPPORTED: (CapabilityState.UNAVAILABLE, "Not supported on T2 (SDK 1.7.3)"),
    T2Support.EXCLUDED_BY_POLICY: (CapabilityState.UNAVAILABLE, "Excluded by project policy"),
}


class UnknownMotion(ApiProblem, KeyError):
    """HTTP 404 ``NOT_FOUND``: the action is not in this robot's catalog."""

    def __init__(self, action_id: str, robot_id: str) -> None:
        super().__init__(
            ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=robot_id, details={"action_id": action_id}
        )

    def __str__(self) -> str:  # KeyError would quote the message
        return self.message


class MotionRefused(ApiProblem, RuntimeError):
    """A motion request refused by policy or by the action interface (nothing dispatched)."""


def to_model(action: MotionAction, port: Any, simulation: bool = False, physical: bool = False) -> MotionActionModel:
    availability, detail = _AVAILABILITY[action.support]
    modes = [MotionMode.DRY_RUN]
    mode_detail: Optional[str] = None
    spec = port.spec(action.id) if port is not None else None
    protected = spec is not None and spec.hazard.value == "protected"
    if action.support == T2Support.SUPPORTED:
        if port is None:
            mode_detail = NO_PORT_DETAIL
        elif spec is None:
            mode_detail = NOT_APPROVED_DETAIL
        elif spec.hazard.value == "protected" and not physical:
            mode_detail = PROTECTED_DETAIL
        else:
            if simulation and not protected:
                modes.append(MotionMode.SIMULATE)
            if physical:
                modes.append(MotionMode.PHYSICAL)
    return MotionActionModel(
        id=action.id,
        label=action.label,
        category=action.category,
        group=action.group,
        description=action.description,
        availability=availability,
        availability_detail=detail,
        requirement=action.requirement,
        hazard=action.hazard,
        param=action.param,
        modes=modes,
        mode_detail=mode_detail,
        protected=protected,
        extensions={"t2_support": action.support.value, "sdk_call": action.sdk_call, "section": action.section},
    )


# Action-port refusals (by class name: the port package is loaded lazily) -> common errors.
_PORT_ERRORS: dict[str, tuple[ErrorCode, str]] = {
    "ActionBusy": (ErrorCode.MOTION_CONFLICT, "busy"),
    "RequestIdConflict": (ErrorCode.REQUEST_ID_CONFLICT, "request_id_conflict"),
    "ActionNotApproved": (ErrorCode.COMMAND_DISABLED, "not_approved"),
    "ActionProtected": (ErrorCode.COMMAND_DISABLED, "protected"),
    "PhysicalExecutionDisabled": (ErrorCode.COMMAND_DISABLED, "physical_execution_disabled"),
    "ActionInterfaceUnavailable": (ErrorCode.RUNTIME_UNAVAILABLE, "action_interface_unavailable"),
}

_MS = 1000.0


class MotionService:
    def __init__(
        self,
        status: StatusService,
        logs: LogService,
        registry: ActiveRobotSource,
        actions: Any = None,
        physical: Any = None,
        history: int = 200,
    ) -> None:
        # The catalog belongs to one robot and is checked against that robot's
        # live state: refuse to pair it with another robot's feed.
        if status.robot_id != CATALOG_ROBOT_ID:
            raise RobotIdentityError(
                f"motion catalog is for {CATALOG_ROBOT_ID}, but the telemetry feed serves {status.robot_id}"
            )
        self.robot_id = CATALOG_ROBOT_ID
        self._status = status
        self._logs = logs
        self._registry = registry
        # The Booster action port (Stage 17), None = not loaded (validation only).
        self._actions = actions
        # The physical execution policy gate (Stage 22); None = deny all.
        self._physical = physical if physical is not None else deny_all()
        self._lock = threading.Lock()
        self._history = history
        self._records: "OrderedDict[str, MotionRequestRecord]" = OrderedDict()
        self._seq = 0
        # (request id, state) pairs already written to the log.
        self._audited: set[tuple[str, MotionState]] = set()

    # ---- facts ----------------------------------------------------------------

    def execution(self) -> MotionExecution:
        if self._actions is None:
            return MotionExecution(
                dry_run=True, software_execution=False, simulation=False, real_adapter=False,
                physical_execution=False, cancel=False, detail=NO_PORT_DETAIL,
            )
        facts = self._actions.facts()
        parts = [
            "Requests go to the Booster action interface."
            + (" Simulation runs the action lifecycle without the robot." if facts.simulation else f" Simulation unavailable: {facts.simulation_reason}."),
            f"Hardware adapter: {facts.hardware_reason}." if facts.hardware_reason else "Hardware adapter configured.",
            "Physical execution is disabled by policy." if not facts.physical_enabled else "Physical execution is enabled.",
            "No cancel: the Booster SDK has none.",
        ]
        return MotionExecution(
            dry_run=True,
            software_execution=facts.action_interface,
            simulation=facts.simulation,
            real_adapter=facts.real_adapter,
            # Both gates: the physical execution policy (Stage 22) and the port's own physical switch.
            physical_execution=facts.physical_enabled and self._physical.evaluate(self.robot_id, self.physical_facts()).physical_execution_allowed,
            cancel=facts.cancel,
            detail=" ".join(parts),
        )

    def catalog(self) -> MotionCatalogResponse:
        execution = self.execution()
        # Catalog modes describe configured paths; live runtime refusal is
        # evaluated again for each request. Discovery must not leave a card
        # permanently disabled after the ROS connection recovers.
        facts = self._actions.facts() if self._actions is not None else None
        physical_path = bool(facts and facts.physical_enabled and facts.hardware_reason is None)
        actions = [to_model(a, self._actions, execution.simulation, physical_path) for a in MOTION_CATALOG]
        categories = [
            MotionCategory(
                key=key,
                label=label,
                total=sum(1 for a in actions if a.category == key),
                available=sum(1 for a in actions if a.category == key and a.availability == CapabilityState.DRY_RUN),
            )
            for key, label in CATEGORIES
        ]
        return MotionCatalogResponse(robot_id=self.robot_id, categories=categories, actions=actions, execution=execution)

    def _execution_path_check(self, mode: MotionMode, action_id: str) -> str:
        if mode == MotionMode.PHYSICAL:
            return "Official Booster SDK RPC via /booster_t2/actions/rpc; robot acknowledgement is reported"
        if mode == MotionMode.SIMULATE:
            return "Simulation through the Booster action interface: nothing reaches the robot"
        return "Dry run: validated only. " + PHYSICAL_DETAIL

    # ---- requests ---------------------------------------------------------------

    def request(
        self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None
    ) -> MotionRequestRecord:
        try:
            ensure_command_target(self._registry, self.robot_id, f"motion request {action_id}", command_kind(mode))
        except Exception as exc:
            self._logs.add(Severity.WARN, "motions", f"Motion request refused: {exc}", robot_id=self.robot_id, category="motion",
                           code="command_refused", request_id=request_id, execution_mode=mode.value, details={"action_id": action_id})
            raise
        action = BY_ID.get(action_id)
        if action is None:
            raise UnknownMotion(action_id, self.robot_id)
        if mode == MotionMode.PHYSICAL:
            try:
                self._physical.require(self.robot_id, self.physical_facts())
            except ApiProblem as exc:
                self._logs.add(Severity.WARN, "motions", f"Physical request refused for {action.label}: {exc.message}",
                               robot_id=self.robot_id, category="motion", code="physical_refused", request_id=request_id,
                               execution_mode=mode.value, details={"action_id": action_id})
                raise

        snap = self._status.snapshot()
        model = to_model(action, None)
        supported = action.support == T2Support.SUPPORTED
        checks = [
            MotionCheck(
                name="T2 support",
                ok=supported,
                detail=f"{model.availability_detail} ({action.section}, {action.sdk_call})",
                blocking=True,
            )
        ]
        param_ok = True
        if action.param == "closure":
            param_ok = closure is not None and math.isfinite(closure) and 0.0 <= closure <= 1.0
            checks.append(
                MotionCheck(
                    name="Closure",
                    ok=param_ok,
                    detail=(
                        f"{closure:.2f} (0 open, 1 closed)"
                        if param_ok
                        else "A closure between 0.0 (open) and 1.0 (closed) is required"
                    ),
                    blocking=True,
                )
            )
        else:
            closure = None
        if action.requirement:
            checks.append(MotionCheck(name="Requirement", ok=None, detail=f"{action.requirement}; not verified by the dashboard"))
        if action.hazard:
            checks.append(MotionCheck(name="Hazard", ok=None, detail=action.hazard))

        link = snap.robot_state.link
        checks.append(
            MotionCheck(
                name="Robot link",
                ok=link.state in (LinkState.CONNECTED, LinkState.MOCK),
                detail=f"{link.state.value}: {link.detail}",
            )
        )
        mode_topic = next(t for t in snap.robot_state.topics if t.key == "robot_states")
        mode_live = mode_topic.freshness.received and not mode_topic.freshness.stale
        checks.append(
            MotionCheck(
                name="Robot mode",
                ok=None,
                detail=(
                    f"{snap.robot_state.mode} (body control {snap.robot_state.body_control}); "
                    "mode acceptability is decided by the core action validator"
                    if mode_live
                    else "Unknown: no fresh /robot_states"
                ),
            )
        )
        checks.append(MotionCheck(name="Execution path", ok=None, detail=self._execution_path_check(mode, action.id)))

        valid = supported and param_ok
        if not supported:
            message = f"Rejected: {model.availability_detail}."
        elif not param_ok:
            message = "Rejected: closure must be between 0.0 and 1.0."
        elif mode == MotionMode.DRY_RUN:
            message = "Validated only. Nothing was sent to the robot."
        else:
            message = f"Validated; sent to the Booster action interface ({mode.value})."
        label = f"{action.label} ({closure:.2f})" if param_ok and closure is not None else action.label
        now = time.time() * _MS
        state = MotionState.VALIDATED if valid else MotionState.REJECTED
        base = dict(
            robot_id=self.robot_id,
            command="motion_request",
            execution_mode=ExecutionMode.PHYSICAL if mode == MotionMode.PHYSICAL else execution_mode_for(snap.source),
            request_id=request_id,
            requested_at=now,
            action_id=action.id,
            label=label,
            category=action.category,
            mode=mode,
            checks=checks,
            source=snap.source,
            closure=closure if param_ok else None,
        )
        if mode == MotionMode.DRY_RUN or not valid:  # physical was refused above unless the policy allowed it
            # Validation is synchronous: the request is terminal when recorded.
            record = self._record(dict(
                base, accepted=valid, state=state, message=message, updated_at=now, finished_at=now,
                events=[MotionEvent(state=state, at=now, reason=message)],
            ))
            self._audit(record)
            return record
        return self._simulate(action, base, request_id, "physical" if mode == MotionMode.PHYSICAL else "simulate")

    def physical_facts(self) -> PhysicalFacts:
        """Booster's physical side: the action port's hardware adapter and its own physical switch."""
        if self._actions is None:
            return PhysicalFacts(False, False, NO_PORT_DETAIL, (
                PhysicalPrerequisite(key="action_interface", name="Booster action interface loaded", ok=False, detail=NO_PORT_DETAIL),
            ))
        facts = self._actions.facts()
        return PhysicalFacts(
            supports_physical=facts.real_adapter,
            backend_configured=facts.hardware_reason is None,
            backend_detail=facts.hardware_reason or "Booster RPC service configured",
            robot_prerequisites=(
                PhysicalPrerequisite(key="action_interface", name="Booster action interface loaded", ok=True),
                PhysicalPrerequisite(key="port_physical_gate", name="Booster action port physical switch", ok=facts.physical_enabled,
                                     detail="The port is built with physical execution off"),
            ),
        )

    def _simulate(self, action: MotionAction, base: dict[str, Any], request_id: Optional[str], port_mode: str = "simulate") -> MotionRequestRecord:
        if self._actions is None:
            raise MotionRefused(ErrorCode.COMMAND_DISABLED, NO_PORT_DETAIL, robot_id=self.robot_id, details={"reason": "no_action_interface"})
        if request_id is None:
            raise ValueError("simulate needs a request id")  # MotionRequests always gives one
        try:
            if action.param == "closure":
                port_record = self._actions.submit(request_id, action.id, port_mode, closure=base.get("closure"))
            else:
                port_record = self._actions.submit(request_id, action.id, port_mode)
        except Exception as exc:
            mapped = _PORT_ERRORS.get(type(exc).__name__)
            if mapped is None:
                raise MotionRefused(
                    ErrorCode.RUNTIME_UNAVAILABLE, f"Booster action interface error ({type(exc).__name__})",
                    robot_id=self.robot_id, details={"reason": "action_interface_error"},
                ) from exc
            code, reason = mapped
            details: dict[str, Any] = {"reason": reason}
            if getattr(exc, "active_request_id", None):
                details["active_request_id"] = exc.active_request_id
            self._logs.add(Severity.WARN, "motions", f"Simulation of {action.label} refused: {exc}", robot_id=self.robot_id,
                           category="motion", code="command_refused", request_id=request_id, execution_mode=port_mode,
                           details={"action_id": action.id, "reason": reason})
            raise MotionRefused(code, str(exc), robot_id=self.robot_id, details=details) from exc
        backend = "hardware" if port_mode == "physical" else "simulation"
        record = self._record(self._merge(dict(base, accepted=True, message="", state=MotionState.ACCEPTED, backend=backend,
                                               physical=port_mode == "physical"), port_record))
        self._audit(record)
        return record

    @staticmethod
    def _merge(fields: dict[str, Any], port_record: Any) -> dict[str, Any]:
        state = MotionState(port_record.state.value)
        return dict(
            fields,
            state=state,
            accepted=state != MotionState.REJECTED,
            message=port_record.reason,
            # One clock per record: the action port's, for every time of a dispatched request.
            requested_at=port_record.requested_at * _MS,
            started_at=port_record.started_at * _MS if port_record.started_at is not None else None,
            updated_at=port_record.updated_at * _MS,
            finished_at=port_record.finished_at * _MS if port_record.finished_at is not None else None,
            events=[MotionEvent(state=MotionState(e.state.value), at=e.at * _MS, reason=e.reason) for e in port_record.events],
        )

    def _record(self, fields: dict[str, Any]) -> MotionRequestRecord:
        with self._lock:
            self._seq += 1
            record = MotionRequestRecord(seq=self._seq, **fields)
            if record.request_id is not None:
                self._records[record.request_id] = record
            else:
                self._records[f"#{record.seq}"] = record
            while len(self._records) > self._history:
                self._records.popitem(last=False)
            return record

    def _audit(self, record: MotionRequestRecord) -> None:
        """One log line per lifecycle state reached (request, then its terminal state once)."""
        key = (record.request_id or f"#{record.seq}", record.state)
        with self._lock:
            if key in self._audited:
                return
            self._audited.add(key)
        ok = record.state in (MotionState.VALIDATED, MotionState.ACCEPTED, MotionState.RUNNING, MotionState.COMPLETED)
        self._logs.add(
            Severity.INFO if ok else Severity.WARN,
            "motions",
            f"{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.value}",
            robot_id=self.robot_id, category="motion", code=f"motion_{record.state.value.lower()}", request_id=record.request_id,
            execution_mode=record.mode.value, details={"action_id": record.action_id, "backend": record.backend, "physical": record.physical},
        )

    def _refresh(self, record: MotionRequestRecord) -> MotionRequestRecord:
        """A dispatched request's current state, from the action port (validation records are final)."""
        if record.backend == "validation" or self._actions is None or record.request_id is None:
            return record
        port_record = self._actions.get(record.request_id)
        if port_record is None:
            return record
        kept = record.model_dump(exclude={"state", "accepted", "message", "requested_at", "started_at", "updated_at", "finished_at", "events"})
        current = MotionRequestRecord(**self._merge(kept, port_record))
        if current.finished_at is not None:
            self._audit(current)
        return current

    # ---- reads -------------------------------------------------------------------

    def get(self, request_id: str) -> Optional[MotionRequestRecord]:
        with self._lock:
            record = self._records.get(request_id)
        return self._refresh(record) if record is not None else None

    def reported_actions(self) -> Optional[ReportedActions]:
        """What the robot reports doing (/robot_states current_actions); read-only."""
        snap = self._status.snapshot()
        topic = next((t for t in snap.robot_state.topics if t.key == "robot_states"), None)
        if topic is None:
            return None
        received, stale = topic.freshness.received, topic.freshness.stale
        detail = (
            f"{topic.topic}: actions the robot reports running (not requested by the dashboard)"
            if received
            else f"No {topic.topic} received yet"
        )
        return ReportedActions(
            actions=list(snap.robot_state.actions) if received else [], received=received, stale=stale, detail=detail
        )

    def prerequisites(self) -> list[MotionPrerequisite]:
        """The Booster action port reports no session prerequisites."""
        return []

    def log(self, limit: int = 50) -> list[MotionRequestRecord]:
        with self._lock:
            records = list(self._records.values())[-limit:][::-1]
        return [self._refresh(r) for r in records]
