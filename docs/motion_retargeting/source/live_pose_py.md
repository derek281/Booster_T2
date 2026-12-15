# live_pose.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Map visible MediaPipe limbs to bounded in-place T2 MuJoCo poses.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from dataclasses import dataclass | Loads dependency and binds names | module |
| 4 |  | Separator | module |
| 5 | import mujoco | Loads dependency and binds names | module |
| 6 | import numpy as np | Loads dependency and binds names | module |
| 7 |  | Separator | module |
| 8 | from .lower_body import fit_leg, LEG_JOINTS, lowest_sole | Loads dependency and binds names | module |
| 9 | from .upper_body import ARM_JOINTS, fit_arm, MAX_PREVIEW_JOINT_SPEED, SIDES, unit | Loads dependency and binds names | module |
| 10 |  | Separator | module |
| 11 |  | Separator | module |
| 12 | @dataclass(frozen=True) | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 13 | class Limb: | Defines class Limb. | Limb |
| 14 |     """The T2 hinge addresses and joint limits for one arm or leg.""" | Continuing expression, declaration or block. Inspect adjoining lines. | Limb |
| 15 |  | Separator | Limb |
| 16 |     addresses: np.ndarray | Assigns from a type annotation | Limb |
| 17 |     bounds: np.ndarray | Assigns from a type annotation | Limb |
| 18 |  | Separator | module |
| 19 |  | Separator | module |
| 20 | class LivePose: | Defines class LivePose. | LivePose |
| 21 |     """Keep a persistent IK seed and ground the lowest foot during pose replay.""" | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose |
| 22 |  | Separator | LivePose |
| 23 |     def __init__(self, model): | Defines __init__(self, model). Runs on invocation. | LivePose.__init__ |
| 24 |         self.model = model | Assigns from model | LivePose.__init__ |
| 25 |         self.data = mujoco.MjData(model) | Assigns from mujoco.MjData(model) | LivePose.__init__ |
| 26 |         self.arms = {side: self.limb(side, ARM_JOINTS) for side in SIDES} | Assigns from {side: self.limb(side, ARM_JOINTS) for side in SIDES} | LivePose.__init__ |
| 27 |         self.legs = {side: self.limb(side, LEG_JOINTS) for side in SIDES} | Assigns from {side: self.limb(side, LEG_JOINTS) for side in SIDES} | LivePose.__init__ |
| 28 |         root = model.joint('world_joint') | Assigns from model.joint('world_joint') | LivePose.__init__ |
| 29 |         if root.type[0] != mujoco.mjtJoint.mjJNT_FREE: | Branches when root.type[0] != mujoco.mjtJoint.mjJNT_FREE | LivePose.__init__ |
| 30 |             raise ValueError('Live pose preview needs the T2 world_joint free base.') | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.__init__ |
| 31 |         self.height_index = int(root.qposadr[0]) + 2 | Assigns from int(root.qposadr[0]) + 2 | LivePose.__init__ |
| 32 |         self.soles = [model.geom(f'{side}_ankle_collision').id for side in SIDES] | Assigns from [model.geom(f'{side}_ankle_collision').id for side in SIDES] | LivePose.__init__ |
| 33 |         for side, roll in (('left', -1.3), ('right', 1.3)): | Iterates (('left', -1.3), ('right', 1.3)) as (side, roll) | LivePose.__init__ |
| 34 |             arm = self.arms[side] | Assigns from self.arms[side] | LivePose.__init__ |
| 35 |             self.data.qpos[arm.addresses] = np.clip([0., roll, 0., 0.], *arm.bounds) | Assigns from np.clip([0.0, roll, 0.0, 0.0], *arm.bounds) | LivePose.__init__ |
| 36 |         self.ground() | Invokes self.ground | LivePose.__init__ |
| 37 |  | Separator | LivePose |
| 38 |     def limb(self, side, joints): | Defines limb(self, side, joints). Resolve and validate a set of T2 hinge joints. | LivePose.limb |
| 39 |         """Resolve and validate a set of T2 hinge joints.""" | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.limb |
| 40 |         ids = [self.model.joint(f'{side}_{name}_joint').id for name in joints] | Assigns from [self.model.joint(f'{side}_{name}_joint').id for name in joints] | LivePose.limb |
| 41 |         if ( | Branches when np.any(self.model.jnt_type[ids] != mujoco.mjtJoint.mjJNT_HINGE) or not np.all(self.model.jnt_limited[ids]) | LivePose.limb |
| 42 |             np.any(self.model.jnt_type[ids] != mujoco.mjtJoint.mjJNT_HINGE) | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.limb |
| 43 |             or not np.all(self.model.jnt_limited[ids]) | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.limb |
| 44 |         ): | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.limb |
| 45 |             raise ValueError(f'{side} T2 limb joints must be limited hinges.') | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.limb |
| 46 |         return Limb(self.model.jnt_qposadr[ids], self.model.jnt_range[ids].T) | Returns Limb(self.model.jnt_qposadr[ids], self.model.jnt_range[ids].T) | LivePose.limb |
| 47 |  | Separator | LivePose |
| 48 |     def ground(self): | Defines ground(self). Adjust pelvis height to keep the lowest modeled sole at the floor. | LivePose.ground |
| 49 |         """Adjust pelvis height to keep the lowest modeled sole at the floor.""" | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.ground |
| 50 |         self.data.qpos[self.height_index] = 0. | Assigns from 0.0 | LivePose.ground |
| 51 |         mujoco.mj_kinematics(self.model, self.data) | Invokes mujoco.mj_kinematics | LivePose.ground |
| 52 |         self.data.qpos[self.height_index] = 0.006 - lowest_sole(self.model, self.data, self.soles) | Assigns from 0.006 - lowest_sole(self.model, self.data, self.soles) | LivePose.ground |
| 53 |         mujoco.mj_forward(self.model, self.data) | Invokes mujoco.mj_forward | LivePose.ground |
| 54 |  | Separator | LivePose |
| 55 |     def update(self, names, pose, elapsed): | Defines update(self, names, pose, elapsed). Fit sufficiently visible limbs from one synchronous camera result. | LivePose.update |
| 56 |         """Fit sufficiently visible limbs from one synchronous camera result.""" | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 57 |         points = { | Assigns from {name: np.array([world['x'], world['y'], world['z']], dtype=float) for name, image, world in zip(names, pose['image_landmarks'], pose['world_landmarks'], strict=True) if  | LivePose.update |
| 58 |             name: np.array([world['x'], world['y'], world['z']], dtype=float) | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 59 |             for name, image, world in zip( | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 60 |                 names, pose['image_landmarks'], pose['world_landmarks'], strict=True, | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 61 |             ) | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 62 |             if image.get('visibility') is not None and image['visibility'] &gt;= 0.5 | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 63 |             and all(world.get(axis) is not None for axis in ('x', 'y', 'z')) | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 64 |         } | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 65 |         up = np.array([0., -1., 0.]) | Assigns from np.array([0.0, -1.0, 0.0]) | LivePose.update |
| 66 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 67 |             shoulder_line = points['left_shoulder'] - points['right_shoulder'] | Assigns from points['left_shoulder'] - points['right_shoulder'] | LivePose.update |
| 68 |             hip_line = points['left_hip'] - points['right_hip'] | Assigns from points['left_hip'] - points['right_hip'] | LivePose.update |
| 69 |             side_line = shoulder_line + hip_line | Assigns from shoulder_line + hip_line | LivePose.update |
| 70 |             lateral = unit(side_line - up * np.dot(side_line, up)) | Assigns from unit(side_line - up * np.dot(side_line, up)) | LivePose.update |
| 71 |         except (KeyError, ValueError): | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.update |
| 72 |             return False | Returns False | LivePose.update |
| 73 |         basis = np.column_stack((np.cross(lateral, up), lateral, up)) | Assigns from np.column_stack((np.cross(lateral, up), lateral, up)) | LivePose.update |
| 74 |         max_step = MAX_PREVIEW_JOINT_SPEED * np.clip(elapsed, 1.0 / 120.0, 0.10) | Assigns from MAX_PREVIEW_JOINT_SPEED * np.clip(elapsed, 1.0 / 120.0, 0.1) | LivePose.update |
| 75 |         fitted = False | Assigns from False | LivePose.update |
| 76 |         for side in SIDES: | Iterates SIDES as side | LivePose.update |
| 77 |             fitted \|= self.fit(points, basis, side, self.arms[side], max_step) | Assigns from self.fit(points, basis, side, self.arms[side], max_step) | LivePose.update |
| 78 |             fitted \|= self.fit(points, basis, side, self.legs[side], max_step, leg=True) | Assigns from self.fit(points, basis, side, self.legs[side], max_step, leg=True) | LivePose.update |
| 79 |         if fitted: | Branches when fitted | LivePose.update |
| 80 |             self.ground() | Invokes self.ground | LivePose.update |
| 81 |         return fitted | Returns fitted | LivePose.update |
| 82 |  | Separator | LivePose |
| 83 |     def fit(self, points, basis, side, limb, max_step, leg=False): | Defines fit(self, points, basis, side, limb, max_step, leg=False). Fit a single limb and retain its previous pose if points are obscured. | LivePose.fit |
| 84 |         """Fit a single limb and retain its previous pose if points are obscured.""" | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 85 |         markers = ('hip', 'knee', 'ankle') if leg else ('shoulder', 'elbow', 'wrist') | Assigns from ('hip', 'knee', 'ankle') if leg else ('shoulder', 'elbow', 'wrist') | LivePose.fit |
| 86 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 87 |             chain = [points[f'{side}_{marker}'] for marker in markers] | Assigns from [points[f'{side}_{marker}'] for marker in markers] | LivePose.fit |
| 88 |             target = unit(np.diff(chain, axis=0)) @ basis | Assigns from unit(np.diff(chain, axis=0)) @ basis | LivePose.fit |
| 89 |         except (KeyError, ValueError): | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 90 |             return False | Returns False | LivePose.fit |
| 91 |         start = self.data.qpos[limb.addresses].copy() | Assigns from self.data.qpos[limb.addresses].copy() | LivePose.fit |
| 92 |         if leg: | Branches when leg | LivePose.fit |
| 93 |             axes = self.foot_axes(points, basis, side) | Assigns from self.foot_axes(points, basis, side) | LivePose.fit |
| 94 |             target = np.concatenate((target, axes)) | Assigns from np.concatenate((target, axes)) | LivePose.fit |
| 95 |             angles = fit_leg( | Assigns from fit_leg(self.model, self.data, side, limb.addresses, limb.bounds, target[None], max_step, lambda: False, initial=start)[0] | LivePose.fit |
| 96 |                 self.model, self.data, side, limb.addresses, limb.bounds, | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 97 |                 target[None], max_step, lambda: False, initial=start, | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 98 |             )[0] | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 99 |         else: | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 100 |             angles = fit_arm( | Assigns from fit_arm(self.model, self.data, side, limb.addresses, limb.bounds, target[None], max_step, initial=start)[0] | LivePose.fit |
| 101 |                 self.model, self.data, side, limb.addresses, limb.bounds, | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 102 |                 target[None], max_step, initial=start, | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 103 |             )[0] | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.fit |
| 104 |         self.data.qpos[limb.addresses] = angles | Assigns from angles | LivePose.fit |
| 105 |         return True | Returns True | LivePose.fit |
| 106 |  | Separator | LivePose |
| 107 |     def foot_axes(self, points, basis, side): | Defines foot_axes(self, points, basis, side). Estimate foot direction from heel and toe or preserve its prior orientation. | LivePose.foot_axes |
| 108 |         """Estimate foot direction from heel and toe or preserve its prior orientation.""" | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.foot_axes |
| 109 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.foot_axes |
| 110 |             forward = unit((points[f'{side}_foot_index'] - points[f'{side}_heel']) @ basis) | Assigns from unit((points[f'{side}_foot_index'] - points[f'{side}_heel']) @ basis) | LivePose.foot_axes |
| 111 |             lateral = unit(np.cross([0., 0., 1.], forward)) | Assigns from unit(np.cross([0.0, 0.0, 1.0], forward)) | LivePose.foot_axes |
| 112 |             return np.array([forward, np.cross(forward, lateral)]) | Returns np.array([forward, np.cross(forward, lateral)]) | LivePose.foot_axes |
| 113 |         except (KeyError, ValueError): | Continuing expression, declaration or block. Inspect adjoining lines. | LivePose.foot_axes |
| 114 |             mujoco.mj_kinematics(self.model, self.data) | Invokes mujoco.mj_kinematics | LivePose.foot_axes |
| 115 |             foot = self.data.body(f'{side}_ankle_roll_link') | Assigns from self.data.body(f'{side}_ankle_roll_link') | LivePose.foot_axes |
| 116 |             return foot.xmat.reshape(3, 3)[:, (0, 2)].T | Returns foot.xmat.reshape(3, 3)[:, (0, 2)].T | LivePose.foot_axes |
