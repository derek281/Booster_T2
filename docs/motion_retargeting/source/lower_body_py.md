# lower_body.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/lower_body.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Retarget CMU leg motion to the Booster T2 in-place MuJoCo preview.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from dataclasses import dataclass | Loads dependency and binds names | module |
| 4 |  | Separator | module |
| 5 | import mujoco | Loads dependency and binds names | module |
| 6 | import numpy as np | Loads dependency and binds names | module |
| 7 | from scipy.optimize import least_squares | Loads dependency and binds names | module |
| 8 |  | Separator | module |
| 9 | from .upper_body import MAX_PREVIEW_JOINT_SPEED, SIDES, source_joint, unit | Loads dependency and binds names | module |
| 10 |  | Separator | module |
| 11 |  | Separator | module |
| 12 | LEG_JOINTS = ('hip_pitch', 'hip_roll', 'hip_yaw', 'knee_pitch', 'ankle_pitch', 'ankle_roll') | Assigns from ('hip_pitch', 'hip_roll', 'hip_yaw', 'knee_pitch', 'ankle_pitch', 'ankle_roll') | module |
| 13 | JOINT_NAMES = tuple(f'{side}_{joint}_joint' for side in SIDES for joint in LEG_JOINTS) | Assigns from tuple((f'{side}_{joint}_joint' for side in SIDES for joint in LEG_JOINTS)) | module |
| 14 |  | Separator | module |
| 15 |  | Separator | module |
| 16 | @dataclass(frozen=True) | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 17 | class LowerBodyMotion: | Defines class LowerBodyMotion. | LowerBodyMotion |
| 18 |     """Leg angles and base heights sampled at the preview frame interval.""" | Continuing expression, declaration or block. Inspect adjoining lines. | LowerBodyMotion |
| 19 |  | Separator | LowerBodyMotion |
| 20 |     joint_names: tuple | Assigns from a type annotation | LowerBodyMotion |
| 21 |     qpos_indices: np.ndarray | Assigns from a type annotation | LowerBodyMotion |
| 22 |     positions: np.ndarray | Assigns from a type annotation | LowerBodyMotion |
| 23 |     frame_time: float | Assigns from a type annotation | LowerBodyMotion |
| 24 |     height_index: int | Assigns from a type annotation | LowerBodyMotion |
| 25 |     heights: np.ndarray | Assigns from a type annotation | LowerBodyMotion |
| 26 |     root_xy: np.ndarray \| None = None | Assigns from None | LowerBodyMotion |
| 27 |     root_yaw: np.ndarray \| None = None | Assigns from None | LowerBodyMotion |
| 28 |  | Separator | module |
| 29 |  | Separator | module |
| 30 | def fit_leg(model, data, side, addresses, limits, targets, max_step, cancelled, initial=None): | Defines fit_leg(model, data, side, addresses, limits, targets, max_step, cancelled, initial=None). Fit thigh and shin directions plus foot orientation with bounded IK. | fit_leg |
| 31 |     """Fit thigh and shin directions plus foot orientation with bounded IK.""" | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg |
| 32 |     hip, knee, ankle, foot = [ | Assigns from [model.body(f'{side}_{name}_link').id for name in ('hip_yaw', 'knee_pitch', 'ankle_pitch', 'ankle_roll')] | fit_leg |
| 33 |         model.body(f'{side}_{name}_link').id | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg |
| 34 |         for name in ('hip_yaw', 'knee_pitch', 'ankle_pitch', 'ankle_roll') | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg |
| 35 |     ] | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg |
| 36 |     orientation_axes = (0, 2) | Assigns from (0, 2) | fit_leg |
| 37 |     neutral = [0., 0., 0., 0.1, 0., 0.] | Assigns from [0.0, 0.0, 0.0, 0.1, 0.0, 0.0] | fit_leg |
| 38 |     previous = np.clip(neutral if initial is None else initial, *limits) | Assigns from np.clip(neutral if initial is None else initial, *limits) | fit_leg |
| 39 |     result = np.empty((len(targets), len(addresses))) | Assigns from np.empty((len(targets), len(addresses))) | fit_leg |
| 40 |     for index, target in enumerate(targets): | Iterates enumerate(targets) as (index, target) | fit_leg |
| 41 |         if cancelled(): | Branches when cancelled() | fit_leg |
| 42 |             return None | Returns None | fit_leg |
| 43 |  | Separator | fit_leg |
| 44 |         def residual(angles): | Defines residual(angles). Runs on invocation. | fit_leg.residual |
| 45 |             data.qpos[addresses] = angles | Assigns from angles | fit_leg.residual |
| 46 |             mujoco.mj_kinematics(model, data) | Invokes mujoco.mj_kinematics | fit_leg.residual |
| 47 |             directions = unit(np.diff(data.xpos[[hip, knee, ankle]], axis=0)) | Assigns from unit(np.diff(data.xpos[[hip, knee, ankle]], axis=0)) | fit_leg.residual |
| 48 |             foot_axes = data.xmat[foot].reshape(3, 3)[:, orientation_axes].T | Assigns from data.xmat[foot].reshape(3, 3)[:, orientation_axes].T | fit_leg.residual |
| 49 |             return np.concatenate(( | Returns np.concatenate(((directions - target[:2]).ravel(), 0.55 * (foot_axes - target[2:]).ravel(), 0.04 * (angles - previous))) | fit_leg.residual |
| 50 |                 (directions - target[:2]).ravel(), | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg.residual |
| 51 |                 0.55 * (foot_axes - target[2:]).ravel(), | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg.residual |
| 52 |                 0.04 * (angles - previous), | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg.residual |
| 53 |             )) | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg.residual |
| 54 |  | Separator | fit_leg |
| 55 |         lower, upper = limits | Assigns from limits | fit_leg |
| 56 |         if index or initial is not None: | Branches when index or initial is not None | fit_leg |
| 57 |             lower = np.maximum(lower, previous - max_step) | Assigns from np.maximum(lower, previous - max_step) | fit_leg |
| 58 |             upper = np.minimum(upper, previous + max_step) | Assigns from np.minimum(upper, previous + max_step) | fit_leg |
| 59 |         fit = least_squares( | Assigns from least_squares(residual, previous, bounds=(lower, upper), max_nfev=22, ftol=0.0001, gtol=0.0001) | fit_leg |
| 60 |             residual, previous, bounds=(lower, upper), max_nfev=22, ftol=1e-4, gtol=1e-4, | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg |
| 61 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | fit_leg |
| 62 |         previous = fit.x | Assigns from fit.x | fit_leg |
| 63 |         result[index] = previous | Assigns from previous | fit_leg |
| 64 |     return result | Returns result | fit_leg |
| 65 |  | Separator | module |
| 66 |  | Separator | module |
| 67 | def lowest_sole(model, data, soles): | Defines lowest_sole(model, data, soles). Return the lowest world Z of both known T2 foot collision boxes. | lowest_sole |
| 68 |     """Return the lowest world Z of both known T2 foot collision boxes.""" | Continuing expression, declaration or block. Inspect adjoining lines. | lowest_sole |
| 69 |     vertical_axes = np.abs(data.geom_xmat[soles, 6:9]) | Assigns from np.abs(data.geom_xmat[soles, 6:9]) | lowest_sole |
| 70 |     return np.min( | Returns np.min(data.geom_xpos[soles, 2] - np.sum(vertical_axes * model.geom_size[soles], axis=1)) | lowest_sole |
| 71 |         data.geom_xpos[soles, 2] - np.sum(vertical_axes * model.geom_size[soles], axis=1), | Continuing expression, declaration or block. Inspect adjoining lines. | lowest_sole |
| 72 |     ) | Continuing expression, declaration or block. Inspect adjoining lines. | lowest_sole |
| 73 |  | Separator | module |
| 74 |  | Separator | module |
| 75 | def retarget_lower_body(clip, model, cancelled=lambda: False, *, travel=False): | Defines retarget_lower_body(clip, model, cancelled=lambda: False, *, travel=False). Convert Y-up CMU motion to leg joint poses and in-place pelvis movement. | retarget_lower_body |
| 76 |     """Convert Y-up CMU motion to leg joint poses and in-place pelvis movement.""" | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 77 |     legs = [ | Assigns from [(source_joint(clip, f'{side}upleg', f'{side}thigh', f'{short}femur'), source_joint(clip, f'{side}leg', f'{side}lowerleg', f'{short}tibia'), source_joint(clip, f'{side}fo | retarget_lower_body |
| 78 |         ( | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 79 |             source_joint(clip, f'{side}upleg', f'{side}thigh', f'{short}femur'), | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 80 |             source_joint(clip, f'{side}leg', f'{side}lowerleg', f'{short}tibia'), | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 81 |             source_joint(clip, f'{side}foot', f'{side}ankle', f'{short}foot'), | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 82 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 83 |         for side, short in zip(SIDES, ('l', 'r')) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 84 |     ] | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 85 |     rest, _ = clip.forward_kinematics(np.zeros((1, clip.frames.shape[1]))) | Assigns from clip.forward_kinematics(np.zeros((1, clip.frames.shape[1]))) | retarget_lower_body |
| 86 |     left = rest[0, legs[0][0]] - rest[0, legs[1][0]] | Assigns from rest[0, legs[0][0]] - rest[0, legs[1][0]] | retarget_lower_body |
| 87 |     left[1] = 0.0 | Assigns from 0.0 | retarget_lower_body |
| 88 |     left = unit(left) | Assigns from unit(left) | retarget_lower_body |
| 89 |     up = np.array([0., 1., 0.]) | Assigns from np.array([0.0, 1.0, 0.0]) | retarget_lower_body |
| 90 |     basis = np.column_stack((np.cross(left, up), left, up)) | Assigns from np.column_stack((np.cross(left, up), left, up)) | retarget_lower_body |
| 91 |  | Separator | retarget_lower_body |
| 92 |     # Keep both endpoints while limiting the number of IK solves on 120 Hz clips. | Comment or directive | retarget_lower_body |
| 93 |     duration = (len(clip.frames) - 1) * clip.frame_time | Assigns from (len(clip.frames) - 1) * clip.frame_time | retarget_lower_body |
| 94 |     count = min(len(clip.frames), int(np.ceil(duration * 40)) + 1) | Assigns from min(len(clip.frames), int(np.ceil(duration * 40)) + 1) | retarget_lower_body |
| 95 |     samples = np.linspace(0, len(clip.frames) - 1, count).round().astype(int) | Assigns from np.linspace(0, len(clip.frames) - 1, count).round().astype(int) | retarget_lower_body |
| 96 |     frame_time = duration / (count - 1) if count &gt; 1 else clip.frame_time | Assigns from duration / (count - 1) if count &gt; 1 else clip.frame_time | retarget_lower_body |
| 97 |     positions, rotations = clip.forward_kinematics(clip.frames[samples]) | Assigns from clip.forward_kinematics(clip.frames[samples]) | retarget_lower_body |
| 98 |     root_rotation = rotations[:, 0] | Assigns from rotations[:, 0] | retarget_lower_body |
| 99 |     joint_ids = np.array([model.joint(name).id for name in JOINT_NAMES]) | Assigns from np.array([model.joint(name).id for name in JOINT_NAMES]) | retarget_lower_body |
| 100 |     if ( | Branches when np.any(model.jnt_type[joint_ids] != mujoco.mjtJoint.mjJNT_HINGE) or not np.all(model.jnt_limited[joint_ids]) | retarget_lower_body |
| 101 |         np.any(model.jnt_type[joint_ids] != mujoco.mjtJoint.mjJNT_HINGE) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 102 |         or not np.all(model.jnt_limited[joint_ids]) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 103 |     ): | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 104 |         raise ValueError('The T2 leg joints must be limited hinges.') | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 105 |     root = model.joint('world_joint') | Assigns from model.joint('world_joint') | retarget_lower_body |
| 106 |     if root.type[0] != mujoco.mjtJoint.mjJNT_FREE: | Branches when root.type[0] != mujoco.mjtJoint.mjJNT_FREE | retarget_lower_body |
| 107 |         raise ValueError('The T2 model needs the world_joint free base.') | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 108 |     height_index = int(root.qposadr[0]) + 2 | Assigns from int(root.qposadr[0]) + 2 | retarget_lower_body |
| 109 |     addresses = model.jnt_qposadr[joint_ids] | Assigns from model.jnt_qposadr[joint_ids] | retarget_lower_body |
| 110 |     limits = model.jnt_range[joint_ids].T | Assigns from model.jnt_range[joint_ids].T | retarget_lower_body |
| 111 |     data = mujoco.MjData(model) | Assigns from mujoco.MjData(model) | retarget_lower_body |
| 112 |     output = [] | Assigns from [] | retarget_lower_body |
| 113 |     for index, (side, leg) in enumerate(zip(SIDES, legs)): | Iterates enumerate(zip(SIDES, legs)) as (index, (side, leg)) | retarget_lower_body |
| 114 |         directions = unit(np.diff(positions[:, leg], axis=1)) @ root_rotation @ basis | Assigns from unit(np.diff(positions[:, leg], axis=1)) @ root_rotation @ basis | retarget_lower_body |
| 115 |         foot_rotation = np.swapaxes(root_rotation, 1, 2) @ rotations[:, leg[-1]] | Assigns from np.swapaxes(root_rotation, 1, 2) @ rotations[:, leg[-1]] | retarget_lower_body |
| 116 |         foot_axes = np.swapaxes(basis.T @ foot_rotation @ basis, 1, 2)[:, (0, 2)] | Assigns from np.swapaxes(basis.T @ foot_rotation @ basis, 1, 2)[:, (0, 2)] | retarget_lower_body |
| 117 |         target = np.concatenate((directions, foot_axes), axis=1) | Assigns from np.concatenate((directions, foot_axes), axis=1) | retarget_lower_body |
| 118 |         columns = slice(index * len(LEG_JOINTS), (index + 1) * len(LEG_JOINTS)) | Assigns from slice(index * len(LEG_JOINTS), (index + 1) * len(LEG_JOINTS)) | retarget_lower_body |
| 119 |         angles = fit_leg( | Assigns from fit_leg(model, data, side, addresses[columns], limits[:, columns], target, MAX_PREVIEW_JOINT_SPEED * frame_time, cancelled) | retarget_lower_body |
| 120 |             model, data, side, addresses[columns], limits[:, columns], target, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 121 |             MAX_PREVIEW_JOINT_SPEED * frame_time, cancelled, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 122 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 123 |         if angles is None: | Branches when angles is None | retarget_lower_body |
| 124 |             return None | Returns None | retarget_lower_body |
| 125 |         output.append(angles) | Invokes output.append | retarget_lower_body |
| 126 |  | Separator | retarget_lower_body |
| 127 |     joints = np.column_stack(output) | Assigns from np.column_stack(output) | retarget_lower_body |
| 128 |     ankle_indices = [leg[-1] for leg in legs] | Assigns from [leg[-1] for leg in legs] | retarget_lower_body |
| 129 |     foot_level = positions[:, ankle_indices, 1].min(axis=1) | Assigns from positions[:, ankle_indices, 1].min(axis=1) | retarget_lower_body |
| 130 |     source_leg_length = np.linalg.norm(np.diff(rest[:, legs[0]], axis=1), axis=2).sum() | Assigns from np.linalg.norm(np.diff(rest[:, legs[0]], axis=1), axis=2).sum() | retarget_lower_body |
| 131 |     target_leg_length = sum( | Assigns from sum((np.linalg.norm(model.body(f'left_{part}_link').pos) for part in ('knee_pitch', 'ankle_pitch'))) | retarget_lower_body |
| 132 |         np.linalg.norm(model.body(f'left_{part}_link').pos) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 133 |         for part in ('knee_pitch', 'ankle_pitch') | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 134 |     ) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 135 |     lift = np.maximum(0., (foot_level - np.percentile(foot_level, 5)) | Assigns from np.maximum(0.0, (foot_level - np.percentile(foot_level, 5)) * target_leg_length / source_leg_length - 0.025) | retarget_lower_body |
| 136 |                       * target_leg_length / source_leg_length - 0.025) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 137 |     # Place the lowest sole above the floor while keeping source flight phases visible. | Comment or directive | retarget_lower_body |
| 138 |     soles = [model.geom(f'{side}_ankle_collision').id for side in SIDES] | Assigns from [model.geom(f'{side}_ankle_collision').id for side in SIDES] | retarget_lower_body |
| 139 |     heights = np.empty(count) | Assigns from np.empty(count) | retarget_lower_body |
| 140 |     data.qpos[height_index] = 0. | Assigns from 0.0 | retarget_lower_body |
| 141 |     for index, angles in enumerate(joints): | Iterates enumerate(joints) as (index, angles) | retarget_lower_body |
| 142 |         data.qpos[addresses] = angles | Assigns from angles | retarget_lower_body |
| 143 |         mujoco.mj_kinematics(model, data) | Invokes mujoco.mj_kinematics | retarget_lower_body |
| 144 |         heights[index] = 0.006 - lowest_sole(model, data, soles) + lift[index] | Assigns from 0.006 - lowest_sole(model, data, soles) + lift[index] | retarget_lower_body |
| 145 |     root_xy = root_yaw = None | Assigns from None | retarget_lower_body |
| 146 |     if travel: | Branches when travel | retarget_lower_body |
| 147 |         displacement = (positions[:, 0] - positions[0, 0]) @ basis | Assigns from (positions[:, 0] - positions[0, 0]) @ basis | retarget_lower_body |
| 148 |         root_xy = displacement[:, :2] * (target_leg_length / source_leg_length) | Assigns from displacement[:, :2] * (target_leg_length / source_leg_length) | retarget_lower_body |
| 149 |         heading = (root_rotation @ basis[:, 0]) @ basis | Assigns from root_rotation @ basis[:, 0] @ basis | retarget_lower_body |
| 150 |         root_yaw = np.unwrap(np.arctan2(heading[:, 1], heading[:, 0])) | Assigns from np.unwrap(np.arctan2(heading[:, 1], heading[:, 0])) | retarget_lower_body |
| 151 |     return LowerBodyMotion( | Returns LowerBodyMotion(JOINT_NAMES, addresses, joints, frame_time, height_index, heights, root_xy, root_yaw) | retarget_lower_body |
| 152 |         JOINT_NAMES, addresses, joints, frame_time, height_index, heights, root_xy, root_yaw, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
| 153 |     ) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_lower_body |
