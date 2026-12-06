"""Every allowed and forbidden action-state transition."""

from __future__ import annotations

import itertools

import pytest

from booster_t2_actions.lifecycle import TERMINAL, TRANSITIONS, ActionState, InvalidTransition, check_transition

S = ActionState
ALLOWED = {
    (S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT),
    (S.ACCEPTED, S.UNCONFIRMED),
    (S.RUNNING, S.COMPLETED), (S.RUNNING, S.FAILED), (S.RUNNING, S.TIMED_OUT), (S.RUNNING, S.UNCONFIRMED),
}


@pytest.mark.parametrize("old,new", list(itertools.product(S, S)))
def test_transition_table(old, new):
    if (old, new) in ALLOWED:
        check_transition(old, new)
    else:
        with pytest.raises(InvalidTransition):
            check_transition(old, new)


def test_terminal_states_have_no_exit():
    assert all(TRANSITIONS[s] == frozenset() for s in TERMINAL)
    assert set(S) - TERMINAL == {S.ACCEPTED, S.RUNNING}
