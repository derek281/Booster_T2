"""Approved Booster T2 high-level actions (Stage 17 allowlist).

Each entry is one EXISTING built-in action of the Booster locomotion service,
named by its ``LocoApiId`` and the JSON body its ``*Parameter::ToJson()``
produces (``sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp``;
python/tests/test_sdk_contract.py checks both against that header). Requests
name an action id; nothing outside this table can be sent, and no caller can
name an SDK method, an API id or a body.

Grippers and Inspire dexterous hands use fixed vendor-scale profiles. Custom
trajectories require configured artifacts; unsupported/model-dependent APIs
and locomotion velocity (owned by teleop) remain outside this table.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from types import MappingProxyType
from typing import Any, Mapping


class Hazard(str, Enum):
    # Upper-body gesture or head motion.
    NONE = "none"
    # Whole-body or posture motion: clear space around the robot.
    MOTION = "motion"
    # May drop the robot (motors limp, lying down). Not executable until the
    # operator protection policy exists (Stage 43); dry run only.
    PROTECTED = "protected"


# LocoApiId values used here (b1_loco_api.hpp, enum class LocoApiId).
LOCO_API_IDS: Mapping[str, int] = MappingProxyType({
    "ControlGripper": 2010,
    "ControlDexterousHand": 2013,
    "GetTrainedTrajStatus": 2047,
    "ChangeMode": 2000,
    "RotateHead": 2004,
    "WaveHand": 2005,
    "LieDown": 2007,
    "GetUp": 2008,
    "Handshake": 2015,
    "GetUpWithMode": 2025,
    "WholeBodyDance": 2029,
    "HandOnChestGreeting": 2050,
})

# RPC status codes (sdk/.../rpc/error.hpp).
RPC_STATUS: Mapping[int, str] = MappingProxyType({
    -1: "Invalid",
    0: "Success",
    100: "Timeout",
    400: "BadRequest",
    409: "Conflict",
    429: "RequestTooFrequent",
    500: "InternalServerError",
    501: "ServerRefused",
    502: "StateTransitionFailed",
})

# Enum values used in bodies (robot_shared.hpp, b1_api_const.hpp, b1_loco_api.hpp).
ROBOT_MODE = MappingProxyType({"kDamping": 0, "kPrepare": 1, "kWalking": 2})
HAND_INDEX_RIGHT = 1  # HandIndex::kRightHand
HAND_ACTION_OPEN = 0  # HandAction::kHandOpen (start)
GET_UP_V1 = 0  # GetUpVersion::kV1
WHOLE_BODY_DANCE = MappingProxyType({"kBowAndArrow": 10, "kCharlestonDance": 11})


@dataclass(frozen=True)
class ActionSpec:
    action_id: str
    label: str
    api: str
    body: Mapping[str, Any]
    hazard: Hazard
    # Simulation only: how long the simulated action runs.
    simulated_duration_s: float
    # Execution timeout for a request that reports RUNNING.
    timeout_s: float

    @property
    def api_id(self) -> int:
        return LOCO_API_IDS[self.api]


def _spec(action_id: str, label: str, api: str, body: dict[str, Any], hazard: Hazard, duration: float) -> ActionSpec:
    return ActionSpec(action_id, label, api, MappingProxyType(dict(body)), hazard, duration, duration * 3 + 5.0)


_HEAD = 0.30  # rad, the dashboard catalog's head presets

APPROVED: Mapping[str, ActionSpec] = MappingProxyType({
    s.action_id: s
    for s in (
        _spec("mode_prepare", "Prepare (Stand)", "ChangeMode", {"mode": ROBOT_MODE["kPrepare"]}, Hazard.MOTION, 3.0),
        _spec("mode_walking", "Walking Mode", "ChangeMode", {"mode": ROBOT_MODE["kWalking"]}, Hazard.MOTION, 2.0),
        _spec("mode_damping", "Damping", "ChangeMode", {"mode": ROBOT_MODE["kDamping"]}, Hazard.PROTECTED, 1.0),
        _spec("get_up", "Get Up", "GetUp", {"version": GET_UP_V1}, Hazard.MOTION, 8.0),
        _spec("get_up_walking", "Get Up → Walking", "GetUpWithMode",
              {"mode": ROBOT_MODE["kWalking"], "version": GET_UP_V1}, Hazard.MOTION, 8.0),
        _spec("lie_down", "Lie Down", "LieDown", {}, Hazard.PROTECTED, 6.0),
        _spec("wave_hand", "Wave Hand", "WaveHand",
              {"hand_index": HAND_INDEX_RIGHT, "hand_action": HAND_ACTION_OPEN}, Hazard.NONE, 4.0),
        _spec("handshake", "Handshake", "Handshake", {"hand_action": HAND_ACTION_OPEN}, Hazard.NONE, 5.0),
        _spec("hand_on_chest", "Hand on Chest Greeting", "HandOnChestGreeting", {"up": True}, Hazard.NONE, 3.0),
        _spec("dance_bow_and_arrow", "Bow and Arrow", "WholeBodyDance",
              {"dance_id": WHOLE_BODY_DANCE["kBowAndArrow"]}, Hazard.MOTION, 10.0),
        _spec("dance_charleston", "Charleston", "WholeBodyDance",
              {"dance_id": WHOLE_BODY_DANCE["kCharlestonDance"]}, Hazard.MOTION, 12.0),
        _spec("traj_status", "Trajectory Status", "GetTrainedTrajStatus", {}, Hazard.NONE, 1.0),
        *(_spec(f"gripper_{verb}_{side}", f"{verb} {side} gripper", "ControlGripper",
                {"hand_index": index, "mode": 0,
                 "motion_param": {"position": position, "force": 100, "speed": 200}}, Hazard.NONE, 1.0)
          for side, index in (("left", 0), ("right", 1))
          for verb, position in (("open", 1000), ("close", 0))),
        *(_spec(f"hand_{verb}_{side}", f"{verb} {side} hand", "ControlDexterousHand",
                {"hand_index": index, "hand_type": 0,
                 "finger_params": [{"seq": seq, "angle": angle, "force": 400, "speed": 800} for seq in range(6)]},
                Hazard.NONE, 1.0)
          for side, index in (("left", 0), ("right", 1))
          for verb, angle in (("open", 1000), ("close", 350), ("grasp", 350))),
        _spec("head_center", "Center", "RotateHead", {"pitch": 0.0, "yaw": 0.0}, Hazard.NONE, 1.0),
        _spec("head_yaw_pos", "Yaw +0.30", "RotateHead", {"pitch": 0.0, "yaw": _HEAD}, Hazard.NONE, 1.0),
        _spec("head_yaw_neg", "Yaw −0.30", "RotateHead", {"pitch": 0.0, "yaw": -_HEAD}, Hazard.NONE, 1.0),
        _spec("head_pitch_pos", "Pitch +0.30", "RotateHead", {"pitch": _HEAD, "yaw": 0.0}, Hazard.NONE, 1.0),
        _spec("head_pitch_neg", "Pitch −0.30", "RotateHead", {"pitch": -_HEAD, "yaw": 0.0}, Hazard.NONE, 1.0),
    )
})
