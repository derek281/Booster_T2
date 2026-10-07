"""Booster T2 motion catalog for the Motions page.

Every entry is a real Booster Robotics SDK 1.7.3 call (B1LocoClient) as
classified by this project: the Section 24 extended action catalog
(`build/booster_extended_action_catalog --json`), the posture (Section 12),
built-in action (Section 20), head (Section 18), end-effector capability
(Section 21), gripper (Section 22), dexterous hand (Section 23) and trained
trajectory (Section 27) modules. Nothing here is invented: actions the T2
does not support are listed as such, and tests/test_motions.py checks the
support states against the C++ catalog when it is built.

Supported entries can execute through the configured Booster action port.
Unsupported entries and actions missing required artifacts remain blocked.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class T2Support(str, Enum):
    """T2 support class of a catalog action. Booster-specific: reported to the
    dashboard only as the action's ``extensions["t2_support"]`` (Stage 16)."""

    SUPPORTED = "SUPPORTED"
    NOT_T2_SUPPORTED = "NOT_T2_SUPPORTED"
    CONFIGURATION_DEPENDENT = "CONFIGURATION_DEPENDENT"
    REQUIRES_ARTIFACT = "REQUIRES_ARTIFACT"
    EXCLUDED_BY_POLICY = "EXCLUDED_BY_POLICY"

# The robot this catalog describes; its records and dry runs belong to it.
CATALOG_ROBOT_ID = "booster_t2"


@dataclass(frozen=True)
class MotionAction:
    id: str
    label: str
    category: str
    group: str
    description: str
    sdk_call: str
    support: T2Support
    section: str
    # Key in the C++ Section 24 catalog, used by the drift test.
    catalog_key: Optional[str] = None
    requirement: Optional[str] = None
    hazard: Optional[str] = None
    # Name of the one numeric request parameter this action needs, if any.
    param: Optional[str] = None


CATEGORIES: tuple[tuple[str, str], ...] = (
    ("posture", "Posture"),
    ("builtin", "Built-in Actions"),
    ("head", "Head"),
    ("arms", "Arms"),
    ("gripper", "Gripper"),
    ("dexterous_hand", "Dexterous Hand"),
    ("trajectory", "Custom Trajectory"),
)

S = T2Support
GRIPPER_REQ = "Gripper end effector installed (JZ / YS gripper variant)"
HAND_REQ = "Dexterous hand installed and hand type verified (Section 23)"
ARTIFACT_REQ = "Trained trajectory artifact (model + parameters) required"

MOTION_CATALOG: tuple[MotionAction, ...] = (
    # -- posture ------------------------------------------------------------
    MotionAction("mode_prepare", "Prepare (Stand)", "posture", "Robot Modes",
                 "Two-foot standing posture before walking",
                 "ChangeMode(RobotMode::kPrepare)", S.SUPPORTED, "Section 12"),
    MotionAction("mode_walking", "Walking Mode", "posture", "Robot Modes",
                 "Enable locomotion and walking-mode actions",
                 "ChangeMode(RobotMode::kWalking)", S.SUPPORTED, "Sections 13-17"),
    MotionAction("mode_damping", "Damping", "posture", "Robot Modes",
                 "All motors enter damping mode",
                 "ChangeMode(RobotMode::kDamping)", S.SUPPORTED, "SDK",
                 hazard="Motors go limp: the robot may fall unless supported"),
    MotionAction("get_up", "Get Up", "posture", "Transitions",
                 "Recover to standing from lying (V1)",
                 "GetUp()", S.SUPPORTED, "Section 12", catalog_key="GET_UP_V1"),
    MotionAction("get_up_walking", "Get Up → Walking", "posture", "Transitions",
                 "Get up and enter walking mode (V1)",
                 "GetUpWithMode(RobotMode::kWalking)", S.SUPPORTED, "Section 24",
                 catalog_key="GET_UP_WITH_MODE_WALKING_V1"),
    MotionAction("lie_down", "Lie Down", "posture", "Transitions",
                 "Lower the robot to a lying posture",
                 "LieDown()", S.SUPPORTED, "Section 24", catalog_key="LIE_DOWN"),
    MotionAction("get_up_soccer", "Get Up → Soccer", "posture", "Transitions",
                 "Get up into soccer mode",
                 "GetUpWithMode(RobotMode::kSoccer)", S.NOT_T2_SUPPORTED, "Section 24",
                 catalog_key="GET_UP_WITH_MODE_SOCCER"),
    # -- built-in actions --------------------------------------------------------
    MotionAction("wave_hand", "Wave Hand", "builtin", "Gestures",
                 "Built-in hand-waving gesture", "WaveHand()", S.SUPPORTED, "Section 20",
                 catalog_key="WAVE_HAND"),
    MotionAction("handshake", "Handshake", "builtin", "Gestures",
                 "Built-in handshake gesture", "Handshake()", S.SUPPORTED, "Section 20",
                 catalog_key="HANDSHAKE"),
    MotionAction("hand_on_chest", "Hand on Chest Greeting", "builtin", "Gestures",
                 "Built-in greeting gesture", "HandOnChestGreeting()", S.SUPPORTED, "Section 20",
                 catalog_key="HAND_ON_CHEST_GREETING"),
    MotionAction("dance_bow_and_arrow", "Bow and Arrow", "builtin", "Whole-Body Dances",
                 "Whole-body dance", "WholeBodyDance(WholeBodyDanceId::kBowAndArrow)",
                 S.SUPPORTED, "Section 20", catalog_key="WHOLE_BODY_DANCE",
                 hazard="Whole-body motion: clear space around the robot"),
    MotionAction("dance_charleston", "Charleston", "builtin", "Whole-Body Dances",
                 "Whole-body dance", "WholeBodyDance(WholeBodyDanceId::kCharlestonDance)",
                 S.SUPPORTED, "Section 20", catalog_key="WHOLE_BODY_DANCE",
                 hazard="Whole-body motion: clear space around the robot"),
    MotionAction("dance", "Dance (gesture set)", "builtin", "Whole-Body Dances",
                 "SDK Dance() family", "Dance(...)", S.NOT_T2_SUPPORTED, "Section 24",
                 catalog_key="DANCE"),
    MotionAction("lion_dance", "Lion Dance", "builtin", "Whole-Body Dances",
                 "Lion dance prepare / start / move", "LionDancePrepare/Start/Move()",
                 S.NOT_T2_SUPPORTED, "Section 24", catalog_key="LION_DANCE_PREPARE"),
    MotionAction("shoot", "Shoot", "builtin", "Soccer & Gait",
                 "Powerful soccer shot", "Shoot()", S.CONFIGURATION_DEPENDENT, "Section 24",
                 catalog_key="SHOOT"),
    MotionAction("visual_kick", "Visual Kick", "builtin", "Soccer & Gait",
                 "Vision-guided kick", "VisualKick()", S.CONFIGURATION_DEPENDENT, "Section 24",
                 catalog_key="VISUAL_KICK"),
    MotionAction("wbc_gait_enter", "Enter WBC Gait", "builtin", "Soccer & Gait",
                 "Whole-body-control gait", "EnterWBCGait()", S.CONFIGURATION_DEPENDENT,
                 "Section 24", catalog_key="ENTER_WBC_GAIT"),
    MotionAction("wbc_gait_exit", "Exit WBC Gait", "builtin", "Soccer & Gait",
                 "Leave whole-body-control gait", "ExitWBCGait()", S.CONFIGURATION_DEPENDENT,
                 "Section 24", catalog_key="EXIT_WBC_GAIT"),
    # -- head (RotateHead within the project's ±0.30 rad limits) ----------------
    MotionAction("head_center", "Center", "head", "Head Presets",
                 "pitch 0.00, yaw 0.00 rad", "RotateHead(0.0, 0.0)", S.SUPPORTED, "Section 18"),
    MotionAction("head_yaw_pos", "Yaw +0.30", "head", "Head Presets",
                 "yaw +0.30 rad (limit)", "RotateHead(0.0, +0.30)", S.SUPPORTED, "Section 18"),
    MotionAction("head_yaw_neg", "Yaw −0.30", "head", "Head Presets",
                 "yaw −0.30 rad (limit)", "RotateHead(0.0, -0.30)", S.SUPPORTED, "Section 18"),
    MotionAction("head_pitch_pos", "Pitch +0.30", "head", "Head Presets",
                 "pitch +0.30 rad (limit)", "RotateHead(+0.30, 0.0)", S.SUPPORTED, "Section 18"),
    MotionAction("head_pitch_neg", "Pitch −0.30", "head", "Head Presets",
                 "pitch −0.30 rad (limit)", "RotateHead(-0.30, 0.0)", S.SUPPORTED, "Section 18"),
    # -- arms (SDK 1.7.3 documents Cartesian hand motion for K1/T1, not T2) -----
    MotionAction("hand_ee_move", "Hand End-Effector Move", "arms", "Cartesian Control",
                 "Cartesian single-hand motion", "MoveHandEndEffector / V2",
                 S.NOT_T2_SUPPORTED, "Section 21"),
    MotionAction("dual_hand_ee_move", "Dual-Hand End-Effector Move", "arms", "Cartesian Control",
                 "Cartesian dual-hand motion", "MoveDualHandEndEffector",
                 S.NOT_T2_SUPPORTED, "Section 21"),
    MotionAction("hand_ee_stop", "Stop Hand End-Effector", "arms", "Cartesian Control",
                 "Stop the K1/T1 Cartesian planner", "StopHandEndEffector",
                 S.NOT_T2_SUPPORTED, "Section 21"),
    MotionAction("upper_body_custom", "Upper-Body Custom Control", "arms", "Custom Control",
                 "Direct upper-body control", "UpperBodyCustomControl",
                 S.EXCLUDED_BY_POLICY, "Section 24", catalog_key="UPPER_BODY_CUSTOM_CONTROL"),
    # -- gripper ----------------------------------------------------------------
    *(
        MotionAction(f"gripper_{verb}_{side}", f"{label} {side.capitalize()}", "gripper",
                     "Gripper", f"{label} the {side} gripper (position mode)",
                     f"ControlGripper({side.upper()}, POSITION)", S.SUPPORTED, "Section 22",
                     requirement=GRIPPER_REQ)
        for side in ("left", "right")
        for verb, label in (("open", "Open"), ("close", "Close"))
    ),
    # -- dexterous hand ------------------------------------------------------------
    *(
        MotionAction(f"hand_{verb}_{side}", f"{label} {side.capitalize()} Hand", "dexterous_hand",
                     "Dexterous Hand", f"{label} the {side} hand (all axes)",
                     f"ControlDexterousHand({side.upper()}, ...)", S.SUPPORTED, "Section 23",
                     requirement=HAND_REQ)
        for side in ("left", "right")
        for verb, label in (("open", "Open"), ("close", "Close"))
    ),
    # Same SDK call with every finger at one closure (0 = open, 1 = closed).
    *(
        MotionAction(f"hand_grasp_{side}", f"Custom Grasp {side.capitalize()} Hand", "dexterous_hand",
                     "Dexterous Hand", f"Close all axes of the {side} hand to a set closure (0 open, 1 closed)",
                     f"ControlDexterousHand({side.upper()}, finger angles)", S.SUPPORTED, "Section 23",
                     requirement=HAND_REQ, param="closure")
        for side in ("left", "right")
    ),
    # -- custom trained trajectory --------------------------------------------------
    MotionAction("traj_load", "Load Trajectory", "trajectory", "Lifecycle",
                 "Load a custom trained trajectory", "LoadCustomTrainedTraj",
                 S.REQUIRES_ARTIFACT, "Section 27", catalog_key="LOAD_CUSTOM_TRAINED_TRAJ",
                 requirement=ARTIFACT_REQ),
    MotionAction("traj_activate", "Activate Trajectory", "trajectory", "Lifecycle",
                 "Run the loaded trajectory", "ActivateCustomTrainedTraj",
                 S.REQUIRES_ARTIFACT, "Section 27", catalog_key="ACTIVATE_CUSTOM_TRAINED_TRAJ",
                 requirement=ARTIFACT_REQ),
    MotionAction("traj_unload", "Unload Trajectory", "trajectory", "Lifecycle",
                 "Unload the trajectory", "UnloadCustomTrainedTraj",
                 S.REQUIRES_ARTIFACT, "Section 27", catalog_key="UNLOAD_CUSTOM_TRAINED_TRAJ",
                 requirement=ARTIFACT_REQ),
    MotionAction("traj_status", "Trajectory Status", "trajectory", "Lifecycle",
                 "Query trained trajectory status (read-only)", "GetTrainedTrajStatus",
                 S.SUPPORTED, "Section 27", catalog_key="GET_TRAINED_TRAJ_STATUS"),
    MotionAction("traj_record", "Record Trajectory", "trajectory", "Record & Replay",
                 "Record a demonstration", "RecordTrajectory",
                 S.NOT_T2_SUPPORTED, "Section 24", catalog_key="RECORD_TRAJECTORY"),
    MotionAction("traj_replay", "Replay Trajectory", "trajectory", "Record & Replay",
                 "Replay a recorded demonstration", "ReplayTrajectory",
                 S.NOT_T2_SUPPORTED, "Section 24", catalog_key="REPLAY_TRAJECTORY"),
)

BY_ID: dict[str, MotionAction] = {a.id: a for a in MOTION_CATALOG}

# Section 24 C++ catalog state -> dashboard support class.
CPP_STATE_TO_SUPPORT: dict[str, T2Support] = {
    "ALREADY_IMPLEMENTED": S.SUPPORTED,
    "T2_SUPPORTED": S.SUPPORTED,
    "T2_SUPPORTED_REQUIRES_ARTIFACT": S.REQUIRES_ARTIFACT,
    "NOT_T2_SUPPORTED": S.NOT_T2_SUPPORTED,
    "CONFIGURATION_DEPENDENT": S.CONFIGURATION_DEPENDENT,
    "EXCLUDED_BY_POLICY": S.EXCLUDED_BY_POLICY,
}
