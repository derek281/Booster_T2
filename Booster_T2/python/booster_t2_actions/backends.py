"""Action backends behind the Booster action port (Stage 17).

A backend turns one approved action into backend reports. It is the only
part that would touch the robot, and the hardware one does so only through
the robot's own high-level RPC service (``rpc_backend.py``).

    start(request_id, spec, now) -> BackendUpdate          first report (or BackendUnavailable)
    drain(now) -> [(request_id, BackendUpdate, at)]         later reports with their time, in order

``MockActionBackend`` simulates the lifecycle deterministically: reports are
scheduled on the caller's clock and released by ``drain(now)``; nothing
sleeps and nothing runs in the background.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, Protocol, Union

from booster_t2_actions.catalog import ActionSpec
from booster_t2_actions.lifecycle import ActionState


@dataclass(frozen=True)
class BackendUpdate:
    state: ActionState
    reason: str
    # Robot RPC status code, when the report comes from the robot.
    code: Optional[int] = None


class BackendUnavailable(RuntimeError):
    """The backend cannot take a request now; nothing was sent."""


class ActionBackend(Protocol):
    # "simulation" | "hardware" | "none"
    kind: str

    def unavailable_reason(self) -> Optional[str]:
        """Why the backend cannot take requests now, or None."""
        ...

    def start(self, request_id: str, spec: ActionSpec, now: float) -> BackendUpdate: ...

    def drain(self, now: float) -> list[tuple[str, BackendUpdate, float]]: ...


class UnavailableBackend:
    """No backend bound: every request is refused before anything is sent."""

    kind = "none"

    def __init__(self, reason: str) -> None:
        self._reason = reason

    def unavailable_reason(self) -> Optional[str]:
        return self._reason

    def start(self, request_id: str, spec: ActionSpec, now: float) -> BackendUpdate:
        raise BackendUnavailable(self._reason)

    def drain(self, now: float) -> list[tuple[str, BackendUpdate, float]]:
        return []


class Scenario(str, Enum):
    """Simulated behaviour of one request."""

    # RUNNING, then COMPLETED after the action's simulated duration.
    SUCCESS = "success"
    # COMPLETED at once.
    IMMEDIATE = "immediate"
    # REJECTED by the robot (state transition failed, RPC 502).
    REJECT = "reject"
    # RUNNING, then FAILED after the simulated duration.
    FAIL = "fail"
    # RUNNING and never reports again (the port's execution timeout applies).
    HANG = "hang"
    # No response to the request: outcome unknown (RPC timeout, 100).
    NO_RESPONSE = "no_response"
    # RUNNING, then contact is lost half way: outcome unknown.
    CONTACT_LOST = "contact_lost"
    # The backend cannot take requests (nothing sent).
    UNAVAILABLE = "unavailable"
    # The backend raises an unexpected error while starting.
    ERROR = "error"
    # RUNNING, then an impossible report (back to ACCEPTED).
    MALFORMED = "malformed"
    # RUNNING, then COMPLETED reported twice.
    DUPLICATE_RESULT = "duplicate_result"
    # RUNNING, then COMPLETED only after the execution timeout.
    LATE_RESULT = "late_result"


ScenarioChoice = Union[Scenario, str]


@dataclass
class _Run:
    spec: ActionSpec
    scenario: Scenario
    events: list[tuple[float, str, BackendUpdate]] = field(default_factory=list)


class MockActionBackend:
    """Deterministic simulation of the Booster action service.

    ``scenario`` applies to every action unless ``per_action`` names one.
    ``starts`` records every request that reached the backend (to prove that
    duplicates and refused requests never do).
    """

    kind = "simulation"

    def __init__(
        self,
        scenario: ScenarioChoice = Scenario.SUCCESS,
        per_action: Optional[dict[str, ScenarioChoice]] = None,
    ) -> None:
        self.scenario = Scenario(scenario)
        self.per_action = {k: Scenario(v) for k, v in (per_action or {}).items()}
        self.starts: list[tuple[str, str]] = []
        self._events: list[tuple[float, int, str, BackendUpdate]] = []
        self._order = 0

    def unavailable_reason(self) -> Optional[str]:
        if self.scenario == Scenario.UNAVAILABLE:
            return "simulated action service unavailable"
        return None

    def inject(self, request_id: str, at: float, update: BackendUpdate) -> None:
        """Schedule an arbitrary report (stale or foreign responses in tests)."""
        self._order += 1
        self._events.append((at, self._order, request_id, update))

    def start(self, request_id: str, spec: ActionSpec, now: float) -> BackendUpdate:
        scenario = self.per_action.get(spec.action_id, self.scenario)
        if scenario == Scenario.UNAVAILABLE:
            raise BackendUnavailable("simulated action service unavailable")
        self.starts.append((request_id, spec.action_id))
        if scenario == Scenario.ERROR:
            raise RuntimeError("simulated backend error")
        d = spec.simulated_duration_s
        running = BackendUpdate(ActionState.RUNNING, f"simulated {spec.label} running")
        done = BackendUpdate(ActionState.COMPLETED, f"simulated {spec.label} completed")
        if scenario == Scenario.IMMEDIATE:
            return done
        if scenario == Scenario.REJECT:
            return BackendUpdate(ActionState.REJECTED, "robot refused: StateTransitionFailed (502)", 502)
        if scenario == Scenario.NO_RESPONSE:
            return BackendUpdate(ActionState.UNCONFIRMED, "no response from the action service: outcome unknown", 100)
        later: list[tuple[float, BackendUpdate]] = {
            Scenario.SUCCESS: [(now + d, done)],
            Scenario.FAIL: [(now + d, BackendUpdate(ActionState.FAILED, f"simulated {spec.label} failed"))],
            Scenario.HANG: [],
            Scenario.CONTACT_LOST: [(now + d / 2, BackendUpdate(ActionState.UNCONFIRMED, "contact lost: outcome unknown"))],
            Scenario.MALFORMED: [(now + d, BackendUpdate(ActionState.ACCEPTED, "malformed report"))],
            Scenario.DUPLICATE_RESULT: [(now + d, done), (now + d, done)],
            Scenario.LATE_RESULT: [(now + spec.timeout_s + 1.0, done)],
        }[scenario]
        for at, update in later:
            self.inject(request_id, at, update)
        return running

    def drain(self, now: float) -> list[tuple[str, BackendUpdate, float]]:
        due = sorted((e for e in self._events if e[0] <= now), key=lambda e: (e[0], e[1]))
        self._events = [e for e in self._events if e[0] > now]
        return [(request_id, update, at) for at, _, request_id, update in due]
