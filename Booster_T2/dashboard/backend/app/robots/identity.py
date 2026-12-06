"""Source identity of robot data (Stage 05).

``robot_id`` on a payload names the robot that PRODUCED the data: the feed,
catalog or command path that owns it. It is never copied from the active
robot (``registry.active()``), which is the user's selection. The two may
differ, and that difference must stay visible.
"""

from __future__ import annotations

from typing import get_args

from app.models.robots import RobotId

KNOWN_ROBOT_IDS: frozenset[str] = frozenset(get_args(RobotId))


class RobotIdentityError(RuntimeError):
    """A producer of robot data cannot state which robot it serves."""


def source_robot_id(owner: object, what: str = "data source") -> RobotId:
    """The robot id an owner declares (``owner.robot_id``), validated.

    Raises instead of guessing: a payload without a trustworthy source
    identity must not be produced.
    """
    value = getattr(owner, "robot_id", None)
    if value not in KNOWN_ROBOT_IDS:
        raise RobotIdentityError(
            f"{what} {type(owner).__name__} declares no valid robot_id (got {value!r}); "
            f"expected one of {sorted(KNOWN_ROBOT_IDS)}"
        )
    return value  # type: ignore[return-value]
