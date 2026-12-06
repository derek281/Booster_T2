"""BoosterActionPort: the Booster application-level action authority (Stage 17).

One boundary around the robot's EXISTING built-in actions:

    submit(request_id, action_id, mode)
        allowlist (catalog.APPROVED)       unknown / not approved   -> ActionNotApproved
        hazard policy                      protected action         -> ActionProtected
        physical policy                    physical while disabled  -> PhysicalExecutionDisabled
        request identity                   same id, same request    -> the existing record
                                           same id, other request   -> RequestIdConflict
        one action at a time               another one active       -> ActionBusy
        backend                            simulation | hardware    -> ActionRecord

Callers name approved action ids only; the port picks the API id and body.
Validation of the request against the robot's state happens before the
port (the dashboard's Booster validation); the port enforces policy, not
catalog rules. It has no gait, balance, joint or motor logic and no cancel
(the SDK has none).

Physical execution is off unless the port is constructed with
``physical_enabled=True``; nothing in this repository does that, and no
environment variable or setting can.

The port is thread-safe. Time comes from an injected clock (epoch seconds);
``poll()`` releases backend reports and applies execution timeouts.
"""

from __future__ import annotations

import threading
import time
from collections import OrderedDict
from dataclasses import dataclass, field, replace
from typing import Callable, Optional

from booster_t2_actions.backends import ActionBackend, BackendUnavailable, BackendUpdate
from booster_t2_actions.catalog import APPROVED, ActionSpec, Hazard
from booster_t2_actions.lifecycle import INITIAL, TERMINAL, ActionState, InvalidTransition, check_transition

MODES = ("simulate", "physical")


class ActionPortError(RuntimeError):
    """A request the port refuses; nothing reached a backend."""


class ActionNotApproved(ActionPortError):
    def __init__(self, action_id: str) -> None:
        super().__init__(f"'{action_id}' is not an approved Booster action")
        self.action_id = action_id


class ActionProtected(ActionPortError):
    def __init__(self, spec: ActionSpec) -> None:
        super().__init__(f"{spec.label} is protected (it may drop the robot): not executable until operator protection exists")
        self.action_id = spec.action_id


class PhysicalExecutionDisabled(ActionPortError):
    def __init__(self) -> None:
        super().__init__("Physical execution is disabled by policy")


class RequestIdConflict(ActionPortError):
    def __init__(self, request_id: str) -> None:
        super().__init__(f"request id {request_id} is already used for a different request")
        self.request_id = request_id


class ActionBusy(ActionPortError):
    def __init__(self, active: "ActionRecord") -> None:
        super().__init__(f"{active.label} ({active.request_id}) is still {active.state.value.lower()}; one action at a time")
        self.active_request_id = active.request_id


class ActionInterfaceUnavailable(ActionPortError):
    pass


class CancelNotSupported(ActionPortError):
    def __init__(self) -> None:
        super().__init__("The Booster action interface has no cancel: the SDK offers none")


@dataclass(frozen=True)
class ActionEvent:
    state: ActionState
    at: float
    reason: str


@dataclass(frozen=True)
class ActionRecord:
    request_id: str
    action_id: str
    label: str
    mode: str
    # "simulation" | "hardware"
    backend: str
    state: ActionState
    reason: str
    code: Optional[int]
    requested_at: float
    updated_at: float
    # When the backend took the request (ACCEPTED / RUNNING / acknowledged), None if it never did.
    started_at: Optional[float]
    finished_at: Optional[float]
    events: tuple[ActionEvent, ...] = field(default_factory=tuple)

    @property
    def terminal(self) -> bool:
        return self.state in TERMINAL


@dataclass(frozen=True)
class PortFacts:
    action_interface: bool
    simulation: bool
    simulation_reason: Optional[str]
    real_adapter: bool
    hardware_reason: Optional[str]
    physical_enabled: bool
    cancel: bool


_STARTED = {ActionState.ACCEPTED, ActionState.RUNNING, ActionState.COMPLETED, ActionState.ACKNOWLEDGED, ActionState.FAILED}


class BoosterActionPort:
    def __init__(
        self,
        *,
        simulation: ActionBackend,
        hardware: ActionBackend,
        physical_enabled: bool = False,
        clock: Callable[[], float] = time.time,
        history: int = 200,
    ) -> None:
        self._simulation = simulation
        self._hardware = hardware
        self._physical_enabled = bool(physical_enabled)
        self._clock = clock
        self._history = history
        self._records: "OrderedDict[str, ActionRecord]" = OrderedDict()
        self._specs: dict[str, ActionSpec] = {}
        self._lock = threading.Lock()
        # Backend reports that matched no open request (late, duplicate, foreign).
        self.ignored_reports = 0

    # ---- metadata (never touches a backend's transport) -------------------

    def facts(self) -> PortFacts:
        sim = self._simulation.unavailable_reason()
        hw = self._hardware.unavailable_reason()
        return PortFacts(
            action_interface=True,
            simulation=self._simulation.kind == "simulation" and sim is None,
            simulation_reason=sim,
            real_adapter=self._hardware.kind == "hardware",
            hardware_reason=hw,
            physical_enabled=self._physical_enabled,
            cancel=False,
        )

    @staticmethod
    def spec(action_id: str) -> Optional[ActionSpec]:
        return APPROVED.get(action_id)

    @staticmethod
    def approved() -> list[ActionSpec]:
        return list(APPROVED.values())

    # ---- requests -----------------------------------------------------------

    def submit(self, request_id: str, action_id: str, mode: str, closure: Optional[float] = None) -> ActionRecord:
        if mode not in MODES:
            raise ValueError(f"mode must be one of {MODES}")
        spec = APPROVED.get(action_id)
        if spec is None:
            raise ActionNotApproved(action_id)
        if spec.hazard == Hazard.PROTECTED and not (mode == "physical" and self._physical_enabled):
            raise ActionProtected(spec)
        if mode == "physical" and not self._physical_enabled:
            raise PhysicalExecutionDisabled()
        if action_id.startswith("hand_grasp_"):
            import math
            if closure is None or not math.isfinite(closure) or not 0 <= closure <= 1:
                raise ValueError("closure must be between 0 and 1")
            body = dict(spec.body)
            body["finger_params"] = [dict(f, angle=round(1000 - closure * 650)) for f in body["finger_params"]]
            spec = replace(spec, body=body)
        with self._lock:
            now = self._clock()
            self._advance(now)
            existing = self._records.get(request_id)
            if existing is not None:
                if (existing.action_id, existing.mode, dict(self._specs[request_id].body)) == (action_id, mode, dict(spec.body)):
                    return existing  # idempotent: no second backend start
                raise RequestIdConflict(request_id)
            active = self._active()
            if active is not None:
                raise ActionBusy(active)
            backend = self._simulation if mode == "simulate" else self._hardware
            reason = backend.unavailable_reason()
            if reason is not None:
                raise ActionInterfaceUnavailable(reason)
            try:
                update = backend.start(request_id, spec, now)
            except BackendUnavailable as exc:
                raise ActionInterfaceUnavailable(str(exc)) from exc
            except Exception as exc:  # noqa: BLE001 - whether anything was sent is unknown
                update = BackendUpdate(ActionState.UNCONFIRMED, f"backend error ({type(exc).__name__}): outcome unknown")
            if update.state not in INITIAL:
                update = BackendUpdate(ActionState.UNCONFIRMED, f"invalid first report {update.state.value}: outcome unknown")
            record = ActionRecord(
                request_id=request_id,
                action_id=action_id,
                label=spec.label,
                mode=mode,
                backend=backend.kind,
                state=update.state,
                reason=update.reason,
                code=update.code,
                requested_at=now,
                updated_at=now,
                started_at=now if update.state in _STARTED else None,
                finished_at=now if update.state in TERMINAL else None,
                events=(ActionEvent(update.state, now, update.reason),),
            )
            self._specs[request_id] = spec
            self._store(record)
            return record

    def cancel(self, request_id: str) -> ActionRecord:
        raise CancelNotSupported()

    # ---- reads ----------------------------------------------------------------

    def poll(self) -> None:
        with self._lock:
            self._advance(self._clock())

    def get(self, request_id: str) -> Optional[ActionRecord]:
        with self._lock:
            self._advance(self._clock())
            return self._records.get(request_id)

    def active(self) -> Optional[ActionRecord]:
        with self._lock:
            self._advance(self._clock())
            return self._active()

    def records(self, limit: int = 50) -> list[ActionRecord]:
        """Newest first."""
        with self._lock:
            self._advance(self._clock())
            return list(reversed(self._records.values()))[:limit]

    # ---- internals ----------------------------------------------------------

    def _active(self) -> Optional[ActionRecord]:
        return next((r for r in reversed(self._records.values()) if not r.terminal), None)

    def _store(self, record: ActionRecord) -> None:
        self._records[record.request_id] = record
        while len(self._records) > self._history:
            old, _ = self._records.popitem(last=False)
            self._specs.pop(old, None)

    def _apply(self, record: ActionRecord, update: BackendUpdate, now: float) -> ActionRecord:
        try:
            check_transition(record.state, update.state)
        except InvalidTransition:
            update = BackendUpdate(
                ActionState.UNCONFIRMED,
                f"impossible report {record.state.value} -> {update.state.value}: outcome unknown",
                update.code,
            )
        return replace(
            record,
            state=update.state,
            reason=update.reason,
            code=update.code if update.code is not None else record.code,
            updated_at=now,
            started_at=record.started_at if record.started_at is not None else (now if update.state in _STARTED else None),
            finished_at=now if update.state in TERMINAL else None,
            events=record.events + (ActionEvent(update.state, now, update.reason),),
        )

    def _advance(self, now: float) -> None:
        """Apply backend reports and execution deadlines up to ``now``, in time order.

        Ordering matters when time jumps: a report that arrives after a
        request's deadline never beats the timeout, and one before it does.
        """
        steps: list[tuple[float, int, str, str, Optional[BackendUpdate]]] = []
        for backend in (self._simulation, self._hardware):
            for request_id, update, at in backend.drain(now):
                steps.append((at, len(steps), backend.kind, request_id, update))
        for request_id, record in self._records.items():
            spec = self._specs.get(request_id)
            if record.terminal or spec is None or record.started_at is None:
                continue
            deadline = record.started_at + spec.timeout_s
            if deadline < now:
                steps.append((deadline, len(steps), "deadline", request_id, None))
        for at, _, kind, request_id, update in sorted(steps, key=lambda s: (s[0], s[1])):
            record = self._records.get(request_id)
            if update is None:  # an execution deadline
                if record is not None and not record.terminal:
                    spec = self._specs[request_id]
                    self._records[request_id] = self._apply(
                        record,
                        BackendUpdate(ActionState.TIMED_OUT, f"{spec.label} did not finish within {spec.timeout_s:.0f} s"),
                        at,
                    )
                continue
            if record is None or record.terminal or record.backend != kind:
                self.ignored_reports += 1  # late, duplicate or foreign: never rewrites a result
                continue
            self._records[request_id] = self._apply(record, update, at)
