"""Booster T2 kinematics for mapping: the head camera mount and the ground under the trunk.

Read from the robot's own URDF (``assets/booster_assets/robots/T2/T2_31dof``),
standard library only. Two things are computed from ``/low_state``:

* the head camera chain ``trunk -> head_yaw_link -> head_pitch_link ->
  head_booster_stereo_rgb_link`` (an optical frame: z forward, x right, y down),
  moved by the head yaw / pitch joints;
* the ground frame under the trunk: gravity-aligned (the IMU's roll / pitch
  removed), on the floor below the lower foot (leg joint angles), so RTAB-Map's
  obstacle heights are heights above the floor.

The SDK's T2 joint layout (``JointIndexWith7DofArm``, 29 joints) has one waist
joint (yaw) and drives each ankle through two cranks; the URDF's waist pitch /
roll stay at zero and the feet are taken as flat on the floor.
"""

from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Mapping, Optional, Sequence

Vec = tuple[float, float, float]
Mat = tuple[Vec, Vec, Vec]

IDENTITY: Mat = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))

# dashboard/backend/mapping/kinematics.py -> booster_t2/assets/...
DEFAULT_URDF = Path(__file__).resolve().parents[3] / "assets" / "booster_assets" / "robots" / "T2" / "T2_31dof" / "T2_31dof.urdf"
# Trunk origin above the floor with straight legs (the robot's MuJoCo model: <body name="trunk" pos="0 0 0.979">).
STAND_HEIGHT_M = 0.979

BODY_LINK = "trunk"
HEAD_YAW_LINK = "head_yaw_link"
HEAD_PITCH_LINK = "head_pitch_link"
CAMERA_LINK = "head_booster_stereo_rgb_link"
ANKLE_LINKS = {"left": "left_ankle_roll_link", "right": "right_ankle_roll_link"}

# SDK joint index (JointIndexWith7DofArm) -> URDF joint. Cranks (21, 22, 27, 28) have no URDF joint.
SDK_JOINTS = {
    0: "aa_head_yaw_joint",
    1: "head_pitch_joint",
    16: "waist_yaw_joint",
    17: "left_hip_pitch_joint",
    18: "left_hip_roll_joint",
    19: "left_hip_yaw_joint",
    20: "left_knee_pitch_joint",
    23: "right_hip_pitch_joint",
    24: "right_hip_roll_joint",
    25: "right_hip_yaw_joint",
    26: "right_knee_pitch_joint",
}
T2_JOINT_COUNT = 29


# ---- rotations ---------------------------------------------------------------------------------


def mat_mul(a: Mat, b: Mat) -> Mat:
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))  # type: ignore[return-value]


def mat_vec(a: Mat, v: Sequence[float]) -> Vec:
    return tuple(a[i][0] * v[0] + a[i][1] * v[1] + a[i][2] * v[2] for i in range(3))  # type: ignore[return-value]


def transpose(a: Mat) -> Mat:
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))  # type: ignore[return-value]


def rot_x(angle: float) -> Mat:
    c, s = math.cos(angle), math.sin(angle)
    return ((1.0, 0.0, 0.0), (0.0, c, -s), (0.0, s, c))


def rot_y(angle: float) -> Mat:
    c, s = math.cos(angle), math.sin(angle)
    return ((c, 0.0, s), (0.0, 1.0, 0.0), (-s, 0.0, c))


def rot_z(angle: float) -> Mat:
    c, s = math.cos(angle), math.sin(angle)
    return ((c, -s, 0.0), (s, c, 0.0), (0.0, 0.0, 1.0))


def rpy_matrix(roll: float, pitch: float, yaw: float) -> Mat:
    """URDF / ROS convention: R = Rz(yaw) Ry(pitch) Rx(roll)."""
    return mat_mul(rot_z(yaw), mat_mul(rot_y(pitch), rot_x(roll)))


def axis_rotation(axis: Vec, angle: float) -> Mat:
    """Rodrigues: rotation of ``angle`` about the unit ``axis``."""
    x, y, z = axis
    n = math.sqrt(x * x + y * y + z * z)
    if n == 0.0 or angle == 0.0:
        return IDENTITY
    x, y, z = x / n, y / n, z / n
    c, s = math.cos(angle), math.sin(angle)
    t = 1.0 - c
    return ((t * x * x + c, t * x * y - s * z, t * x * z + s * y),
            (t * x * y + s * z, t * y * y + c, t * y * z - s * x),
            (t * x * z - s * y, t * y * z + s * x, t * z * z + c))


def quaternion(m: Mat) -> tuple[float, float, float, float]:
    """(x, y, z, w) of a rotation matrix."""
    trace = m[0][0] + m[1][1] + m[2][2]
    if trace > 0.0:
        s = 2.0 * math.sqrt(trace + 1.0)
        return ((m[2][1] - m[1][2]) / s, (m[0][2] - m[2][0]) / s, (m[1][0] - m[0][1]) / s, 0.25 * s)
    if m[0][0] > m[1][1] and m[0][0] > m[2][2]:
        s = 2.0 * math.sqrt(1.0 + m[0][0] - m[1][1] - m[2][2])
        return (0.25 * s, (m[0][1] + m[1][0]) / s, (m[0][2] + m[2][0]) / s, (m[2][1] - m[1][2]) / s)
    if m[1][1] > m[2][2]:
        s = 2.0 * math.sqrt(1.0 + m[1][1] - m[0][0] - m[2][2])
        return ((m[0][1] + m[1][0]) / s, 0.25 * s, (m[1][2] + m[2][1]) / s, (m[0][2] - m[2][0]) / s)
    s = 2.0 * math.sqrt(1.0 + m[2][2] - m[0][0] - m[1][1])
    return ((m[0][2] + m[2][0]) / s, (m[1][2] + m[2][1]) / s, 0.25 * s, (m[1][0] - m[0][1]) / s)


def quaternion_matrix(x: float, y: float, z: float, w: float) -> Mat:
    n = math.sqrt(x * x + y * y + z * z + w * w) or 1.0
    x, y, z, w = x / n, y / n, z / n, w / n
    return ((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)),
            (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)),
            (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)))


def yaw_of(m: Mat) -> float:
    return math.atan2(m[1][0], m[0][0])


def roll_pitch_of(m: Mat) -> tuple[float, float]:
    """Roll and pitch of R = Rz(yaw) Ry(pitch) Rx(roll)."""
    return math.atan2(m[2][1], m[2][2]), math.asin(max(-1.0, min(1.0, -m[2][0])))


@dataclass(frozen=True)
class Transform:
    """parent <- child: a point p in the child frame is ``rotation * p + translation`` in the parent."""

    rotation: Mat = IDENTITY
    translation: Vec = (0.0, 0.0, 0.0)

    def __mul__(self, other: "Transform") -> "Transform":
        t = mat_vec(self.rotation, other.translation)
        return Transform(mat_mul(self.rotation, other.rotation),
                         (t[0] + self.translation[0], t[1] + self.translation[1], t[2] + self.translation[2]))

    def inverse(self) -> "Transform":
        r = transpose(self.rotation)
        t = mat_vec(r, self.translation)
        return Transform(r, (-t[0], -t[1], -t[2]))

    @property
    def quaternion(self) -> tuple[float, float, float, float]:
        return quaternion(self.rotation)


# ---- URDF --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Joint:
    name: str
    type: str
    parent: str
    child: str
    origin: Transform
    axis: Vec

    def transform(self, angle: float = 0.0) -> Transform:
        """parent <- child at this joint angle (fixed joints ignore it)."""
        if self.type in ("revolute", "continuous") and angle:
            return self.origin * Transform(axis_rotation(self.axis, angle))
        return self.origin


def _floats(text: Optional[str], default: Vec) -> Vec:
    if not text:
        return default
    values = tuple(float(v) for v in text.split())
    if len(values) != 3:
        raise ValueError(f"expected 3 numbers, got '{text}'")
    return values  # type: ignore[return-value]


def load_joints(path: Path | str = DEFAULT_URDF) -> dict[str, Joint]:
    """Every URDF joint, by child link (each link has one parent joint)."""
    root = ET.parse(str(path)).getroot()
    joints: dict[str, Joint] = {}
    for el in root.findall("joint"):
        origin = el.find("origin")
        axis = el.find("axis")
        xyz = _floats(origin.get("xyz") if origin is not None else None, (0.0, 0.0, 0.0))
        rpy = _floats(origin.get("rpy") if origin is not None else None, (0.0, 0.0, 0.0))
        joint = Joint(name=el.get("name", ""), type=el.get("type", "fixed"), parent=el.find("parent").get("link"),  # type: ignore[union-attr]
                      child=el.find("child").get("link"), origin=Transform(rpy_matrix(*rpy), xyz),  # type: ignore[union-attr]
                      axis=_floats(axis.get("xyz") if axis is not None else None, (1.0, 0.0, 0.0)))
        joints[joint.child] = joint
    return joints


def chain(joints: Mapping[str, Joint], base: str, tip: str) -> list[Joint]:
    """Joints from ``base`` down to ``tip``."""
    out: list[Joint] = []
    link = tip
    while link != base:
        joint = joints.get(link)
        if joint is None:
            raise ValueError(f"{tip} is not below {base} in the URDF")
        out.append(joint)
        link = joint.parent
    return out[::-1]


def chain_transform(joints: Iterable[Joint], angles: Mapping[str, float]) -> Transform:
    t = Transform()
    for joint in joints:
        t = t * joint.transform(angles.get(joint.name, 0.0))
    return t


# ---- the T2 ------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Link:
    """One TF edge to publish: parent <- child."""

    parent: str
    child: str
    transform: Transform


class T2Kinematics:
    def __init__(self, urdf: Path | str = DEFAULT_URDF, stand_height_m: float = STAND_HEIGHT_M) -> None:
        self.joints = load_joints(urdf)
        self.head_yaw = self.joints[HEAD_YAW_LINK]
        self.head_pitch = self.joints[HEAD_PITCH_LINK]
        self.camera_mount = self.joints[CAMERA_LINK]
        if self.head_yaw.parent != BODY_LINK or self.head_pitch.parent != HEAD_YAW_LINK or self.camera_mount.parent != HEAD_PITCH_LINK:
            raise ValueError("unexpected T2 head chain in the URDF")
        self.legs = {side: chain(self.joints, BODY_LINK, link) for side, link in ANKLE_LINKS.items()}
        # Sole below the ankle roll joint: straight legs put the trunk at the stand height.
        lowest = min(chain_transform(c, {}).translation[2] for c in self.legs.values())
        self.sole_below_ankle_m = stand_height_m + lowest

    @staticmethod
    def angles(positions: Sequence[float]) -> dict[str, float]:
        """URDF joint angles from the SDK's 29 joint positions (other layouts: none)."""
        if len(positions) != T2_JOINT_COUNT:
            return {}
        return {name: float(positions[i]) for i, name in SDK_JOINTS.items() if math.isfinite(positions[i])}

    def head_links(self, angles: Mapping[str, float]) -> list[Link]:
        """The moving head joints: trunk <- head_yaw_link <- head_pitch_link."""
        return [Link(BODY_LINK, HEAD_YAW_LINK, self.head_yaw.transform(angles.get(self.head_yaw.name, 0.0))),
                Link(HEAD_YAW_LINK, HEAD_PITCH_LINK, self.head_pitch.transform(angles.get(self.head_pitch.name, 0.0)))]

    def camera_link(self) -> Link:
        """head_pitch_link <- head_booster_stereo_rgb_link (fixed)."""
        return Link(HEAD_PITCH_LINK, CAMERA_LINK, self.camera_mount.origin)

    def camera_in_body(self, angles: Mapping[str, float]) -> Transform:
        a, b = self.head_links(angles)
        return a.transform * b.transform * self.camera_link().transform

    def height(self, angles: Mapping[str, float], roll: float, pitch: float) -> float:
        """Trunk origin above the floor: the lower foot, with the trunk tilted by the IMU's roll / pitch."""
        tilt = mat_mul(rot_y(pitch), rot_x(roll))
        lowest = min(mat_vec(tilt, chain_transform(c, angles).translation)[2] for c in self.legs.values())
        return self.sole_below_ankle_m - lowest

    def ground(self, angles: Mapping[str, float], roll: float, pitch: float) -> Transform:
        """trunk <- ground frame: on the floor below the trunk, z up (gravity), x along the trunk's heading."""
        tilt = mat_mul(rot_y(pitch), rot_x(roll))
        down = (0.0, 0.0, -self.height(angles, roll, pitch))
        back = transpose(tilt)
        return Transform(back, mat_vec(back, down))
