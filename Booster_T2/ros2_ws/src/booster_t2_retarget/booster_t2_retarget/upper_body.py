"""Fit CMU arm directions and head orientation to the T2 MuJoCo model."""

from dataclasses import dataclass
import re

import mujoco
import numpy as np
from scipy.optimize import least_squares


SIDES = ('left', 'right')
ARM_JOINTS = ('shoulder_pitch', 'shoulder_roll', 'elbow_pitch', 'elbow_yaw')
HEAD_JOINTS = ('aa_head_yaw_joint', 'head_pitch_joint')
MAX_PREVIEW_JOINT_SPEED = 4.0  # radians per source second
JOINT_NAMES = tuple(
    f'{side}_{joint}_joint' for side in SIDES for joint in ARM_JOINTS
) + HEAD_JOINTS


@dataclass(frozen=True)
class UpperBodyMotion:
    """Bounded T2 joint positions sampled at the source BVH frame interval."""

    joint_names: tuple
    qpos_indices: np.ndarray
    positions: np.ndarray
    frame_time: float


def source_joint(clip, *aliases):
    """Resolve common CMU BVH joint names without guessing among duplicates."""
    for alias in aliases:
        matches = [
            i for i, joint in enumerate(clip.joints)
            if re.sub(r'[^a-z0-9]', '', joint.name.rsplit(':', 1)[-1].lower()) == alias
        ]
        if len(matches) == 1:
            return matches[0]
    raise ValueError(f'BVH skeleton needs a joint named one of: {", ".join(aliases)}.')


def unit(vectors):
    """Normalize the target bone directions."""
    lengths = np.linalg.norm(vectors, axis=-1, keepdims=True)
    if np.any(lengths <= 1e-10):
        raise ValueError('A source or target arm bone has no length.')
    return vectors / lengths


def fit_arm(model, data, side, addresses, bounds, targets, max_step, initial=None, cancelled=lambda: False):
    """Solve bounded arm inverse kinematics in source frame order."""
    markers = [
        model.body(f'{side}_{body}_link').id
        for body in ('shoulder_roll', 'elbow_pitch', 'wrist_pitch')
    ]
    neutral = np.zeros(4)
    neutral[1] = -1.3 if side == 'left' else 1.3
    previous = np.clip(neutral if initial is None else initial, *bounds)
    result = np.empty((len(targets), 4))

    for index, target in enumerate(targets):
        if cancelled():
            return None
        def residual(angles):
            data.qpos[addresses] = angles
            mujoco.mj_kinematics(model, data)
            directions = unit(np.diff(data.xpos[markers], axis=0))
            return np.concatenate(((directions - target).ravel(), 0.035 * (angles - previous)))

        lower, upper = bounds
        if index or initial is not None:
            lower = np.maximum(lower, previous - max_step)
            upper = np.minimum(upper, previous + max_step)
        solution = least_squares(
            residual, previous, bounds=(lower, upper), max_nfev=24, ftol=1e-4, gtol=1e-4,
        )
        previous = solution.x
        result[index] = previous
    return result


def retarget_upper_body(clip, model, cancelled=lambda: False):
    """Convert a Y-up CMU clip to shoulder, elbow, and head joint positions."""
    arms = [
        (
            source_joint(clip, f'{side}arm', f'{side}upperarm', f'{short}shldr'),
            source_joint(clip, f'{side}forearm', f'{side}lowerarm', f'{short}forearm'),
            source_joint(clip, f'{side}hand', f'{side}wrist', f'{short}hand', f'{short}wrist'),
        )
        for side, short in zip(SIDES, ('l', 'r'))
    ]
    chest = source_joint(clip, 'spine1', 'chest', 'upperchest', 'thorax', 'upperback', 'spine')
    head = source_joint(clip, 'head')
    positions, rotations = clip.forward_kinematics(clip.frames)
    rest, _ = clip.forward_kinematics(np.zeros((1, clip.frames.shape[1])))
    left_axis = rest[0, arms[0][0]] - rest[0, arms[1][0]]
    left_axis[1] = 0.0
    left_axis = unit(left_axis)
    up_axis = np.array([0.0, 1.0, 0.0])
    # Columns are MuJoCo forward, left and up expressed in the BVH rest frame.
    basis = np.column_stack((np.cross(left_axis, up_axis), left_axis, up_axis))
    chest_rotation = rotations[:, chest]

    joint_ids = np.array([model.joint(name).id for name in JOINT_NAMES])
    if (
        np.any(model.jnt_type[joint_ids] != mujoco.mjtJoint.mjJNT_HINGE)
        or not np.all(model.jnt_limited[joint_ids])
    ):
        raise ValueError('The T2 arm and head joints must be limited hinges.')
    addresses = model.jnt_qposadr[joint_ids]
    limits = model.jnt_range[joint_ids].T
    max_step = MAX_PREVIEW_JOINT_SPEED * clip.frame_time
    data = mujoco.MjData(model)
    output = []
    for arm_index, (side, arm) in enumerate(zip(SIDES, arms)):
        columns = slice(arm_index * len(ARM_JOINTS), (arm_index + 1) * len(ARM_JOINTS))
        vectors = unit(np.diff(positions[:, arm], axis=1))
        targets = vectors @ chest_rotation @ basis
        angles = fit_arm(model, data, side, addresses[columns], limits[:, columns],
                         targets, max_step, cancelled=cancelled)
        if angles is None:
            return None
        output.append(angles)

    relative_head = np.swapaxes(chest_rotation, 1, 2) @ rotations[:, head]
    forward = (relative_head @ basis[:, 0]) @ basis
    yaw = np.arctan2(forward[:, 1], forward[:, 0])
    pitch = np.arctan2(-forward[:, 2], np.hypot(forward[:, 0], forward[:, 1]))
    head_angles = np.clip(np.column_stack((yaw, pitch)), limits[0, -2:], limits[1, -2:])
    for index in range(1, len(head_angles)):
        previous = head_angles[index - 1]
        head_angles[index] = np.clip(head_angles[index], previous - max_step, previous + max_step)
    output.append(head_angles)
    joints = np.clip(np.column_stack(output), limits[0], limits[1])
    return UpperBodyMotion(JOINT_NAMES, addresses, joints, clip.frame_time)
