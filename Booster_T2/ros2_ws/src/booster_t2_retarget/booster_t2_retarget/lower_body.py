"""Retarget CMU leg motion to the Booster T2 in-place MuJoCo preview."""

from dataclasses import dataclass

import mujoco
import numpy as np
from scipy.optimize import least_squares

from .upper_body import MAX_PREVIEW_JOINT_SPEED, SIDES, source_joint, unit


LEG_JOINTS = ('hip_pitch', 'hip_roll', 'hip_yaw', 'knee_pitch', 'ankle_pitch', 'ankle_roll')
JOINT_NAMES = tuple(f'{side}_{joint}_joint' for side in SIDES for joint in LEG_JOINTS)


@dataclass(frozen=True)
class LowerBodyMotion:
    """Leg angles and base heights sampled at the preview frame interval."""

    joint_names: tuple
    qpos_indices: np.ndarray
    positions: np.ndarray
    frame_time: float
    height_index: int
    heights: np.ndarray
    root_xy: np.ndarray | None = None
    root_yaw: np.ndarray | None = None


def fit_leg(model, data, side, addresses, limits, targets, max_step, cancelled, initial=None):
    """Fit thigh and shin directions plus foot orientation with bounded IK."""
    hip, knee, ankle, foot = [
        model.body(f'{side}_{name}_link').id
        for name in ('hip_yaw', 'knee_pitch', 'ankle_pitch', 'ankle_roll')
    ]
    orientation_axes = (0, 2)
    neutral = [0., 0., 0., 0.1, 0., 0.]
    previous = np.clip(neutral if initial is None else initial, *limits)
    result = np.empty((len(targets), len(addresses)))
    for index, target in enumerate(targets):
        if cancelled():
            return None

        def residual(angles):
            data.qpos[addresses] = angles
            mujoco.mj_kinematics(model, data)
            directions = unit(np.diff(data.xpos[[hip, knee, ankle]], axis=0))
            foot_axes = data.xmat[foot].reshape(3, 3)[:, orientation_axes].T
            return np.concatenate((
                (directions - target[:2]).ravel(),
                0.55 * (foot_axes - target[2:]).ravel(),
                0.04 * (angles - previous),
            ))

        lower, upper = limits
        if index or initial is not None:
            lower = np.maximum(lower, previous - max_step)
            upper = np.minimum(upper, previous + max_step)
        fit = least_squares(
            residual, previous, bounds=(lower, upper), max_nfev=22, ftol=1e-4, gtol=1e-4,
        )
        previous = fit.x
        result[index] = previous
    return result


def lowest_sole(model, data, soles):
    """Return the lowest world Z of both known T2 foot collision boxes."""
    vertical_axes = np.abs(data.geom_xmat[soles, 6:9])
    return np.min(
        data.geom_xpos[soles, 2] - np.sum(vertical_axes * model.geom_size[soles], axis=1),
    )


def retarget_lower_body(clip, model, cancelled=lambda: False, *, travel=False):
    """Convert Y-up CMU motion to leg joint poses and in-place pelvis movement."""
    legs = [
        (
            source_joint(clip, f'{side}upleg', f'{side}thigh', f'{short}femur'),
            source_joint(clip, f'{side}leg', f'{side}lowerleg', f'{short}tibia'),
            source_joint(clip, f'{side}foot', f'{side}ankle', f'{short}foot'),
        )
        for side, short in zip(SIDES, ('l', 'r'))
    ]
    rest, _ = clip.forward_kinematics(np.zeros((1, clip.frames.shape[1])))
    left = rest[0, legs[0][0]] - rest[0, legs[1][0]]
    left[1] = 0.0
    left = unit(left)
    up = np.array([0., 1., 0.])
    basis = np.column_stack((np.cross(left, up), left, up))

    # Keep both endpoints while limiting the number of IK solves on 120 Hz clips.
    duration = (len(clip.frames) - 1) * clip.frame_time
    count = min(len(clip.frames), int(np.ceil(duration * 40)) + 1)
    samples = np.linspace(0, len(clip.frames) - 1, count).round().astype(int)
    frame_time = duration / (count - 1) if count > 1 else clip.frame_time
    positions, rotations = clip.forward_kinematics(clip.frames[samples])
    root_rotation = rotations[:, 0]
    joint_ids = np.array([model.joint(name).id for name in JOINT_NAMES])
    if (
        np.any(model.jnt_type[joint_ids] != mujoco.mjtJoint.mjJNT_HINGE)
        or not np.all(model.jnt_limited[joint_ids])
    ):
        raise ValueError('The T2 leg joints must be limited hinges.')
    root = model.joint('world_joint')
    if root.type[0] != mujoco.mjtJoint.mjJNT_FREE:
        raise ValueError('The T2 model needs the world_joint free base.')
    height_index = int(root.qposadr[0]) + 2
    addresses = model.jnt_qposadr[joint_ids]
    limits = model.jnt_range[joint_ids].T
    data = mujoco.MjData(model)
    output = []
    for index, (side, leg) in enumerate(zip(SIDES, legs)):
        directions = unit(np.diff(positions[:, leg], axis=1)) @ root_rotation @ basis
        foot_rotation = np.swapaxes(root_rotation, 1, 2) @ rotations[:, leg[-1]]
        foot_axes = np.swapaxes(basis.T @ foot_rotation @ basis, 1, 2)[:, (0, 2)]
        target = np.concatenate((directions, foot_axes), axis=1)
        columns = slice(index * len(LEG_JOINTS), (index + 1) * len(LEG_JOINTS))
        angles = fit_leg(
            model, data, side, addresses[columns], limits[:, columns], target,
            MAX_PREVIEW_JOINT_SPEED * frame_time, cancelled,
        )
        if angles is None:
            return None
        output.append(angles)

    joints = np.column_stack(output)
    ankle_indices = [leg[-1] for leg in legs]
    foot_level = positions[:, ankle_indices, 1].min(axis=1)
    source_leg_length = np.linalg.norm(np.diff(rest[:, legs[0]], axis=1), axis=2).sum()
    target_leg_length = sum(
        np.linalg.norm(model.body(f'left_{part}_link').pos)
        for part in ('knee_pitch', 'ankle_pitch')
    )
    lift = np.maximum(0., (foot_level - np.percentile(foot_level, 5))
                      * target_leg_length / source_leg_length - 0.025)
    # Place the lowest sole above the floor while keeping source flight phases visible.
    soles = [model.geom(f'{side}_ankle_collision').id for side in SIDES]
    heights = np.empty(count)
    data.qpos[height_index] = 0.
    for index, angles in enumerate(joints):
        data.qpos[addresses] = angles
        mujoco.mj_kinematics(model, data)
        heights[index] = 0.006 - lowest_sole(model, data, soles) + lift[index]
    root_xy = root_yaw = None
    if travel:
        displacement = (positions[:, 0] - positions[0, 0]) @ basis
        root_xy = displacement[:, :2] * (target_leg_length / source_leg_length)
        heading = (root_rotation @ basis[:, 0]) @ basis
        root_yaw = np.unwrap(np.arctan2(heading[:, 1], heading[:, 0]))
    return LowerBodyMotion(
        JOINT_NAMES, addresses, joints, frame_time, height_index, heights, root_xy, root_yaw,
    )
