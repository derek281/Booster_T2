"""Lifecycle of one Booster action request (Stage 17).

Only states some backend of this package can report:

* ``ACCEPTED`` / ``RUNNING`` / ``COMPLETED`` / ``FAILED``: the simulation
  backend reports progress and an outcome.
* ``ACKNOWLEDGED``: the robot's RPC service accepted the request (status 0).
  The SDK reports acceptance, not completion, so this is final for the
  hardware backend: nothing here may claim the motion finished.
* ``REJECTED``: the request was refused (by policy, or by the robot: bad
  request, conflict, refused, state transition failed).
* ``TIMED_OUT``: a request that reported RUNNING did not finish within its
  execution timeout.
* ``UNCONFIRMED``: the outcome is unknown (no RPC response, contact lost, an
  impossible backend report). Never shown as completed or failed.

There is no ``VALIDATING`` (validation is synchronous, before submission)
and no ``CANCELLING`` / ``CANCELLED`` (the Booster SDK has no action cancel).
"""

from __future__ import annotations

from enum import Enum


class ActionState(str, Enum):
    ACCEPTED = "ACCEPTED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    FAILED = "FAILED"
    REJECTED = "REJECTED"
    TIMED_OUT = "TIMED_OUT"
    UNCONFIRMED = "UNCONFIRMED"


TERMINAL = frozenset({
    ActionState.COMPLETED,
    ActionState.ACKNOWLEDGED,
    ActionState.FAILED,
    ActionState.REJECTED,
    ActionState.TIMED_OUT,
    ActionState.UNCONFIRMED,
})

# First state of a request, as reported by a backend's start().
INITIAL = frozenset({
    ActionState.ACCEPTED,
    ActionState.RUNNING,
    ActionState.COMPLETED,
    ActionState.ACKNOWLEDGED,
    ActionState.FAILED,
    ActionState.REJECTED,
    ActionState.UNCONFIRMED,
})

TRANSITIONS: dict[ActionState, frozenset[ActionState]] = {
    ActionState.ACCEPTED: frozenset({
        ActionState.RUNNING,
        ActionState.COMPLETED,
        ActionState.FAILED,
        ActionState.TIMED_OUT,
        ActionState.UNCONFIRMED,
    }),
    ActionState.RUNNING: frozenset({
        ActionState.COMPLETED,
        ActionState.FAILED,
        ActionState.TIMED_OUT,
        ActionState.UNCONFIRMED,
    }),
    **{state: frozenset() for state in TERMINAL},
}


class InvalidTransition(ValueError):
    """A state change the lifecycle does not allow."""


def check_transition(old: ActionState, new: ActionState) -> None:
    if new not in TRANSITIONS[old]:
        raise InvalidTransition(f"{old.value} -> {new.value} is not a valid action transition")
