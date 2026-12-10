"""Map visible MediaPipe limbs to bounded in-place T2 MuJoCo poses."""

from dataclasses import dataclass

import mujoco
import numpy as np

from .lower_body import fit_leg, LEG_JOINTS, lowest_sole
from .upper_body import ARM_JOINTS, fit_arm, MAX_PREVIEW_JOINT_SPEED, SIDES, unit


@dataclass(frozen=True)
class Limb:
    """The T2 hinge addresses and joint limits for one arm or leg."""

    addresses: np.ndarray
    bounds: np.ndarray


class LivePose:
    """Keep a persistent IK seed and ground the lowest foot during pose replay."""

    def __init__(self, model):
        self.model = model
        self.data = mujoco.MjData(model)
        self.arms = {side: self.limb(side, ARM_JOINTS) for side in SIDES}
        self.legs = {side: self.limb(side, LEG_JOINTS) for side in SIDES}
        root = model.joint('world_joint')
        if root.type[0] != mujoco.mjtJoint.mjJNT_FREE:
            raise ValueError('Live pose preview needs the T2 world_joint free base.')
        self.height_index = int(root.qposadr[0]) + 2
        self.soles = [model.geom(f'{side}_ankle_collision').id for side in SIDES]
        for side, roll in (('left', -1.3), ('right', 1.3)):
            arm = self.arms[side]
            self.data.qpos[arm.addresses] = np.clip([0., roll, 0., 0.], *arm.bounds)
        self.ground()

    def limb(self, side, joints):
        """Resolve and validate a set of T2 hinge joints."""
        ids = [self.model.joint(f'{side}_{name}_joint').id for name in joints]
        if (
            np.any(self.model.jnt_type[ids] != mujoco.mjtJoint.mjJNT_HINGE)
            or not np.all(self.model.jnt_limited[ids])
        ):
            raise ValueError(f'{side} T2 limb joints must be limited hinges.')
        return Limb(self.model.jnt_qposadr[ids], self.model.jnt_range[ids].T)

    def ground(self):
        """Adjust pelvis height to keep the lowest modeled sole at the floor."""
        self.data.qpos[self.height_index] = 0.
        mujoco.mj_kinematics(self.model, self.data)
        self.data.qpos[self.height_index] = 0.006 - lowest_sole(self.model, self.data, self.soles)
        mujoco.mj_forward(self.model, self.data)

    def update(self, names, pose, elapsed):
        """Fit sufficiently visible limbs from one synchronous camera result."""
        points = {
            name: np.array([world['x'], world['y'], world['z']], dtype=float)
            for name, image, world in zip(
                names, pose['image_landmarks'], pose['world_landmarks'], strict=True,
            )
            if image.get('visibility') is not None and image['visibility'] >= 0.5
            and all(world.get(axis) is not None for axis in ('x', 'y', 'z'))
        }
        up = np.array([0., -1., 0.])
        try:
            shoulder_line = points['left_shoulder'] - points['right_shoulder']
            hip_line = points['left_hip'] - points['right_hip']
            side_line = shoulder_line + hip_line
            lateral = unit(side_line - up * np.dot(side_line, up))
        except (KeyError, ValueError):
            return False
        basis = np.column_stack((np.cross(lateral, up), lateral, up))
        max_step = MAX_PREVIEW_JOINT_SPEED * np.clip(elapsed, 1.0 / 120.0, 0.10)
        fitted = False
        for side in SIDES:
            fitted |= self.fit(points, basis, side, self.arms[side], max_step)
            fitted |= self.fit(points, basis, side, self.legs[side], max_step, leg=True)
        if fitted:
            self.ground()
        return fitted

    def fit(self, points, basis, side, limb, max_step, leg=False):
        """Fit a single limb and retain its previous pose if points are obscured."""
        markers = ('hip', 'knee', 'ankle') if leg else ('shoulder', 'elbow', 'wrist')
        try:
            chain = [points[f'{side}_{marker}'] for marker in markers]
            target = unit(np.diff(chain, axis=0)) @ basis
        except (KeyError, ValueError):
            return False
        start = self.data.qpos[limb.addresses].copy()
        if leg:
            axes = self.foot_axes(points, basis, side)
            target = np.concatenate((target, axes))
            angles = fit_leg(
                self.model, self.data, side, limb.addresses, limb.bounds,
                target[None], max_step, lambda: False, initial=start,
            )[0]
        else:
            angles = fit_arm(
                self.model, self.data, side, limb.addresses, limb.bounds,
                target[None], max_step, initial=start,
            )[0]
        self.data.qpos[limb.addresses] = angles
        return True

    def foot_axes(self, points, basis, side):
        """Estimate foot direction from heel and toe or preserve its prior orientation."""
        try:
            forward = unit((points[f'{side}_foot_index'] - points[f'{side}_heel']) @ basis)
            lateral = unit(np.cross([0., 0., 1.], forward))
            return np.array([forward, np.cross(forward, lateral)])
        except (KeyError, ValueError):
            mujoco.mj_kinematics(self.model, self.data)
            foot = self.data.body(f'{side}_ankle_roll_link')
            return foot.xmat.reshape(3, 3)[:, (0, 2)].T
