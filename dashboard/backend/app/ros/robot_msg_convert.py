"""Convert booster_interface messages into canonical plain dicts.

Pure functions over duck-typed message objects (attribute access only), so
they are testable without ROS. The mock feed produces dicts of the same
shape, which keeps one translation path for mock and real data.

Enum values come from the Booster SDK (robot/common/robot_shared.hpp,
idl/b1/FallDownState.h).
"""

from __future__ import annotations

import math
from typing import Any, Iterable, Optional

ROBOT_MODES = {-1: "UNKNOWN", 0: "DAMPING", 1: "PREPARE", 2: "WALKING", 3: "CUSTOM", 4: "SOCCER"}

BODY_CONTROLS = {
    0: "UNKNOWN",
    1: "DAMPING",
    2: "PREPARE",
    3: "HUMANLIKE_GAIT",
    4: "PRONE_BODY",
    5: "SOCCER_GAIT",
    6: "CUSTOM",
    7: "GET_UP",
    8: "WHOLE_BODY_DANCE",
    9: "SHOOT",
    10: "INSIDE_FOOT",
    11: "GOALIE",
    12: "WBC_GAIT",
    13: "LION_DANCE_PREPARE_POSE",
    14: "VISUAL_KICK_V1",
}

ACTIONS = {
    0: "UNKNOWN",
    1: "HAND_SHAKE",
    2: "HAND_WAVE",
    3: "HAND_CONTROL",
    4: "DANCE_NEW_YEAR",
    5: "DANCE_NEZHA",
    6: "DANCE_TOWARDS_FUTURE",
    7: "GESTURE_DABBING",
    8: "GESTURE_ULTRAMAN",
    9: "GESTURE_RESPECT",
    10: "GESTURE_CHEER",
    11: "GESTURE_LUCKY_CAT",
    12: "GESTURE_BOXING",
    13: "ZERO_TORQUE_DRAG",
    14: "RECORD_TRAJ",
    15: "RUN_RECORDED_TRAJ",
}

FALL_STATES = {0: "IS_READY", 1: "IS_FALLING", 2: "HAS_FALLEN", 3: "IS_GETTING_UP"}


def _f(value: Any) -> Optional[float]:
    try:
        v = float(value)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _vec(values: Iterable[Any]) -> list[Optional[float]]:
    return [_f(v) for v in values]


def low_state_to_dict(msg: Any) -> dict[str, Any]:
    imu = msg.imu_state
    # Serial = joint-space states; fall back to parallel if not populated.
    motors = list(msg.motor_state_serial) or list(msg.motor_state_parallel)
    temps = [int(m.temperature) for m in motors]
    hottest = max(range(len(temps)), key=temps.__getitem__) if temps else None
    return {
        "imu": {"rpy": _vec(imu.rpy), "gyro": _vec(imu.gyro), "acc": _vec(imu.acc)},
        "motors": {
            "count": len(motors),
            "max_temp_c": max(temps) if temps else None,
            "mean_temp_c": round(sum(temps) / len(temps), 1) if temps else None,
            "hottest_index": hottest,
            "lost_total": int(sum(int(m.lost) for m in motors)),
        },
    }


def robot_states_to_dict(msg: Any) -> dict[str, Any]:
    return {
        "current_mode": int(msg.current_mode),
        "current_body_control": int(msg.current_body_control),
        "current_actions": [int(a) for a in msg.current_actions],
    }


def odometer_to_dict(msg: Any) -> dict[str, Any]:
    return {"x": _f(msg.x), "y": _f(msg.y), "theta": _f(msg.theta)}


def fall_down_to_dict(msg: Any) -> dict[str, Any]:
    return {
        "fall_down_state": int(msg.fall_down_state),
        "is_recovery_available": bool(msg.is_recovery_available),
    }
