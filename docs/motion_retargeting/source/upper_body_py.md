# upper_body.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/upper_body.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Fit CMU arm directions and head orientation to the T2 MuJoCo model.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from dataclasses import dataclass | Loads dependency and binds names | module |
| 4 | import re | Loads dependency and binds names | module |
| 5 |  | Separator | module |
| 6 | import mujoco | Loads dependency and binds names | module |
| 7 | import numpy as np | Loads dependency and binds names | module |
| 8 | from scipy.optimize import least_squares | Loads dependency and binds names | module |
| 9 |  | Separator | module |
| 10 |  | Separator | module |
| 11 | SIDES = ('left', 'right') | Assigns from ('left', 'right') | module |
| 12 | ARM_JOINTS = ('shoulder_pitch', 'shoulder_roll', 'elbow_pitch', 'elbow_yaw') | Assigns from ('shoulder_pitch', 'shoulder_roll', 'elbow_pitch', 'elbow_yaw') | module |
| 13 | HEAD_JOINTS = ('aa_head_yaw_joint', 'head_pitch_joint') | Assigns from ('aa_head_yaw_joint', 'head_pitch_joint') | module |
| 14 | MAX_PREVIEW_JOINT_SPEED = 4.0  # radians per source second | Assigns from 4.0 | module |
| 15 | JOINT_NAMES = tuple( | Assigns from tuple((f'{side}_{joint}_joint' for side in SIDES for joint in ARM_JOINTS)) + HEAD_JOINTS | module |
| 16 |     f'{side}_{joint}_joint' for side in SIDES for joint in ARM_JOINTS | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 17 | ) + HEAD_JOINTS | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 18 |  | Separator | module |
| 19 |  | Separator | module |
| 20 | @dataclass(frozen=True) | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 21 | class UpperBodyMotion: | Defines class UpperBodyMotion. | UpperBodyMotion |
| 22 |     """Bounded T2 joint positions sampled at the source BVH frame interval.""" | Continuing expression, declaration or block. Inspect adjoining lines. | UpperBodyMotion |
| 23 |  | Separator | UpperBodyMotion |
| 24 |     joint_names: tuple | Assigns from a type annotation | UpperBodyMotion |
| 25 |     qpos_indices: np.ndarray | Assigns from a type annotation | UpperBodyMotion |
| 26 |     positions: np.ndarray | Assigns from a type annotation | UpperBodyMotion |
| 27 |     frame_time: float | Assigns from a type annotation | UpperBodyMotion |
| 28 |  | Separator | module |
| 29 |  | Separator | module |
| 30 | def source_joint(clip, *aliases): | Defines source_joint(clip, *aliases). Resolve common CMU BVH joint names without guessing among duplicates. | source_joint |
| 31 |     """Resolve common CMU BVH joint names without guessing among duplicates.""" | Continuing expression, declaration or block. Inspect adjoining lines. | source_joint |
| 32 |     for alias in aliases: | Iterates aliases as alias | source_joint |
| 33 |         matches = [ | Assigns from [i for i, joint in enumerate(clip.joints) if re.sub('[^a-z0-9]', '', joint.name.rsplit(':', 1)[-1].lower()) == alias] | source_joint |
| 34 |             i for i, joint in enumerate(clip.joints) | Continuing expression, declaration or block. Inspect adjoining lines. | source_joint |
| 35 |             if re.sub(r'[^a-z0-9]', '', joint.name.rsplit(':', 1)[-1].lower()) == alias | Continuing expression, declaration or block. Inspect adjoining lines. | source_joint |
| 36 |         ] | Continuing expression, declaration or block. Inspect adjoining lines. | source_joint |
| 37 |         if len(matches) == 1: | Branches when len(matches) == 1 | source_joint |
| 38 |             return matches[0] | Returns matches[0] | source_joint |
| 39 |     raise ValueError(f'BVH skeleton needs a joint named one of: {", ".join(aliases)}.') | Continuing expression, declaration or block. Inspect adjoining lines. | source_joint |
| 40 |  | Separator | module |
| 41 |  | Separator | module |
| 42 | def unit(vectors): | Defines unit(vectors). Normalize the target bone directions. | unit |
| 43 |     """Normalize the target bone directions.""" | Continuing expression, declaration or block. Inspect adjoining lines. | unit |
| 44 |     lengths = np.linalg.norm(vectors, axis=-1, keepdims=True) | Assigns from np.linalg.norm(vectors, axis=-1, keepdims=True) | unit |
| 45 |     if np.any(lengths &lt;= 1e-10): | Branches when np.any(lengths &lt;= 1e-10) | unit |
| 46 |         raise ValueError('A source or target arm bone has no length.') | Continuing expression, declaration or block. Inspect adjoining lines. | unit |
| 47 |     return vectors / lengths | Returns vectors / lengths | unit |
| 48 |  | Separator | module |
| 49 |  | Separator | module |
| 50 | def fit_arm(model, data, side, addresses, bounds, targets, max_step, initial=None, cancelled=lambda: False): | Defines fit_arm(model, data, side, addresses, bounds, targets, max_step, initial=None, cancelled=lambda: False). Solve bounded arm inverse kinematics in source frame order. | fit_arm |
| 51 |     """Solve bounded arm inverse kinematics in source frame order.""" | Continuing expression, declaration or block. Inspect adjoining lines. | fit_arm |
| 52 |     markers = [ | Assigns from [model.body(f'{side}_{body}_link').id for body in ('shoulder_roll', 'elbow_pitch', 'wrist_pitch')] | fit_arm |
| 53 |         model.body(f'{side}_{body}_link').id | Continuing expression, declaration or block. Inspect adjoining lines. | fit_arm |
| 54 |         for body in ('shoulder_roll', 'elbow_pitch', 'wrist_pitch') | Continuing expression, declaration or block. Inspect adjoining lines. | fit_arm |
| 55 |     ] | Continuing expression, declaration or block. Inspect adjoining lines. | fit_arm |
| 56 |     neutral = np.zeros(4) | Assigns from np.zeros(4) | fit_arm |
| 57 |     neutral[1] = -1.3 if side == 'left' else 1.3 | Assigns from -1.3 if side == 'left' else 1.3 | fit_arm |
| 58 |     previous = np.clip(neutral if initial is None else initial, *bounds) | Assigns from np.clip(neutral if initial is None else initial, *bounds) | fit_arm |
| 59 |     result = np.empty((len(targets), 4)) | Assigns from np.empty((len(targets), 4)) | fit_arm |
| 60 |  | Separator | fit_arm |
| 61 |     for index, target in enumerate(targets): | Iterates enumerate(targets) as (index, target) | fit_arm |
| 62 |         if cancelled(): | Branches when cancelled() | fit_arm |
| 63 |             return None | Returns None | fit_arm |
| 64 |         def residual(angles): | Defines residual(angles). Runs on invocation. | fit_arm.residual |
| 65 |             data.qpos[addresses] = angles | Assigns from angles | fit_arm.residual |
| 66 |             mujoco.mj_kinematics(model, data) | Invokes mujoco.mj_kinematics | fit_arm.residual |
| 67 |             directions = unit(np.diff(data.xpos[markers], axis=0)) | Assigns from unit(np.diff(data.xpos[markers], axis=0)) | fit_arm.residual |
| 68 |             return np.concatenate(((directions - target).ravel(), 0.035 * (angles - previous))) | Returns np.concatenate(((directions - target).ravel(), 0.035 * (angles - previous))) | fit_arm.residual |
| 69 |  | Separator | fit_arm |
| 70 |         lower, upper = bounds | Assigns from bounds | fit_arm |
| 71 |         if index or initial is not None: | Branches when index or initial is not None | fit_arm |
| 72 |             lower = np.maximum(lower, previous - max_step) | Assigns from np.maximum(lower, previous - max_step) | fit_arm |
| 73 |             upper = np.minimum(upper, previous + max_step) | Assigns from np.minimum(upper, previous + max_step) | fit_arm |
| 74 |         solution = least_squares( | Assigns from least_squares(residual, previous, bounds=(lower, upper), max_nfev=24, ftol=0.0001, gtol=0.0001) | fit_arm |
| 75 |             residual, previous, bounds=(lower, upper), max_nfev=24, ftol=1e-4, gtol=1e-4, | Continuing expression, declaration or block. Inspect adjoining lines. | fit_arm |
| 76 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | fit_arm |
| 77 |         previous = solution.x | Assigns from solution.x | fit_arm |
| 78 |         result[index] = previous | Assigns from previous | fit_arm |
| 79 |     return result | Returns result | fit_arm |
| 80 |  | Separator | module |
| 81 |  | Separator | module |
| 82 | def retarget_upper_body(clip, model, cancelled=lambda: False): | Defines retarget_upper_body(clip, model, cancelled=lambda: False). Convert a Y-up CMU clip to shoulder, elbow, and head joint positions. | retarget_upper_body |
| 83 |     """Convert a Y-up CMU clip to shoulder, elbow, and head joint positions.""" | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 84 |     arms = [ | Assigns from [(source_joint(clip, f'{side}arm', f'{side}upperarm', f'{short}shldr'), source_joint(clip, f'{side}forearm', f'{side}lowerarm', f'{short}forearm'), source_joint(clip, f'{ | retarget_upper_body |
| 85 |         ( | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 86 |             source_joint(clip, f'{side}arm', f'{side}upperarm', f'{short}shldr'), | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 87 |             source_joint(clip, f'{side}forearm', f'{side}lowerarm', f'{short}forearm'), | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 88 |             source_joint(clip, f'{side}hand', f'{side}wrist', f'{short}hand', f'{short}wrist'), | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 89 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 90 |         for side, short in zip(SIDES, ('l', 'r')) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 91 |     ] | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 92 |     chest = source_joint(clip, 'spine1', 'chest', 'upperchest', 'thorax', 'upperback', 'spine') | Assigns from source_joint(clip, 'spine1', 'chest', 'upperchest', 'thorax', 'upperback', 'spine') | retarget_upper_body |
| 93 |     head = source_joint(clip, 'head') | Assigns from source_joint(clip, 'head') | retarget_upper_body |
| 94 |     positions, rotations = clip.forward_kinematics(clip.frames) | Assigns from clip.forward_kinematics(clip.frames) | retarget_upper_body |
| 95 |     rest, _ = clip.forward_kinematics(np.zeros((1, clip.frames.shape[1]))) | Assigns from clip.forward_kinematics(np.zeros((1, clip.frames.shape[1]))) | retarget_upper_body |
| 96 |     left_axis = rest[0, arms[0][0]] - rest[0, arms[1][0]] | Assigns from rest[0, arms[0][0]] - rest[0, arms[1][0]] | retarget_upper_body |
| 97 |     left_axis[1] = 0.0 | Assigns from 0.0 | retarget_upper_body |
| 98 |     left_axis = unit(left_axis) | Assigns from unit(left_axis) | retarget_upper_body |
| 99 |     up_axis = np.array([0.0, 1.0, 0.0]) | Assigns from np.array([0.0, 1.0, 0.0]) | retarget_upper_body |
| 100 |     # Columns are MuJoCo forward, left and up expressed in the BVH rest frame. | Comment or directive | retarget_upper_body |
| 101 |     basis = np.column_stack((np.cross(left_axis, up_axis), left_axis, up_axis)) | Assigns from np.column_stack((np.cross(left_axis, up_axis), left_axis, up_axis)) | retarget_upper_body |
| 102 |     chest_rotation = rotations[:, chest] | Assigns from rotations[:, chest] | retarget_upper_body |
| 103 |  | Separator | retarget_upper_body |
| 104 |     joint_ids = np.array([model.joint(name).id for name in JOINT_NAMES]) | Assigns from np.array([model.joint(name).id for name in JOINT_NAMES]) | retarget_upper_body |
| 105 |     if ( | Branches when np.any(model.jnt_type[joint_ids] != mujoco.mjtJoint.mjJNT_HINGE) or not np.all(model.jnt_limited[joint_ids]) | retarget_upper_body |
| 106 |         np.any(model.jnt_type[joint_ids] != mujoco.mjtJoint.mjJNT_HINGE) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 107 |         or not np.all(model.jnt_limited[joint_ids]) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 108 |     ): | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 109 |         raise ValueError('The T2 arm and head joints must be limited hinges.') | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 110 |     addresses = model.jnt_qposadr[joint_ids] | Assigns from model.jnt_qposadr[joint_ids] | retarget_upper_body |
| 111 |     limits = model.jnt_range[joint_ids].T | Assigns from model.jnt_range[joint_ids].T | retarget_upper_body |
| 112 |     max_step = MAX_PREVIEW_JOINT_SPEED * clip.frame_time | Assigns from MAX_PREVIEW_JOINT_SPEED * clip.frame_time | retarget_upper_body |
| 113 |     data = mujoco.MjData(model) | Assigns from mujoco.MjData(model) | retarget_upper_body |
| 114 |     output = [] | Assigns from [] | retarget_upper_body |
| 115 |     for arm_index, (side, arm) in enumerate(zip(SIDES, arms)): | Iterates enumerate(zip(SIDES, arms)) as (arm_index, (side, arm)) | retarget_upper_body |
| 116 |         columns = slice(arm_index * len(ARM_JOINTS), (arm_index + 1) * len(ARM_JOINTS)) | Assigns from slice(arm_index * len(ARM_JOINTS), (arm_index + 1) * len(ARM_JOINTS)) | retarget_upper_body |
| 117 |         vectors = unit(np.diff(positions[:, arm], axis=1)) | Assigns from unit(np.diff(positions[:, arm], axis=1)) | retarget_upper_body |
| 118 |         targets = vectors @ chest_rotation @ basis | Assigns from vectors @ chest_rotation @ basis | retarget_upper_body |
| 119 |         angles = fit_arm(model, data, side, addresses[columns], limits[:, columns], | Assigns from fit_arm(model, data, side, addresses[columns], limits[:, columns], targets, max_step, cancelled=cancelled) | retarget_upper_body |
| 120 |                          targets, max_step, cancelled=cancelled) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_upper_body |
| 121 |         if angles is None: | Branches when angles is None | retarget_upper_body |
| 122 |             return None | Returns None | retarget_upper_body |
| 123 |         output.append(angles) | Invokes output.append | retarget_upper_body |
| 124 |  | Separator | retarget_upper_body |
| 125 |     relative_head = np.swapaxes(chest_rotation, 1, 2) @ rotations[:, head] | Assigns from np.swapaxes(chest_rotation, 1, 2) @ rotations[:, head] | retarget_upper_body |
| 126 |     forward = (relative_head @ basis[:, 0]) @ basis | Assigns from relative_head @ basis[:, 0] @ basis | retarget_upper_body |
| 127 |     yaw = np.arctan2(forward[:, 1], forward[:, 0]) | Assigns from np.arctan2(forward[:, 1], forward[:, 0]) | retarget_upper_body |
| 128 |     pitch = np.arctan2(-forward[:, 2], np.hypot(forward[:, 0], forward[:, 1])) | Assigns from np.arctan2(-forward[:, 2], np.hypot(forward[:, 0], forward[:, 1])) | retarget_upper_body |
| 129 |     head_angles = np.clip(np.column_stack((yaw, pitch)), limits[0, -2:], limits[1, -2:]) | Assigns from np.clip(np.column_stack((yaw, pitch)), limits[0, -2:], limits[1, -2:]) | retarget_upper_body |
| 130 |     for index in range(1, len(head_angles)): | Iterates range(1, len(head_angles)) as index | retarget_upper_body |
| 131 |         previous = head_angles[index - 1] | Assigns from head_angles[index - 1] | retarget_upper_body |
| 132 |         head_angles[index] = np.clip(head_angles[index], previous - max_step, previous + max_step) | Assigns from np.clip(head_angles[index], previous - max_step, previous + max_step) | retarget_upper_body |
| 133 |     output.append(head_angles) | Invokes output.append | retarget_upper_body |
| 134 |     joints = np.clip(np.column_stack(output), limits[0], limits[1]) | Assigns from np.clip(np.column_stack(output), limits[0], limits[1]) | retarget_upper_body |
| 135 |     return UpperBodyMotion(JOINT_NAMES, addresses, joints, clip.frame_time) | Returns UpperBodyMotion(JOINT_NAMES, addresses, joints, clip.frame_time) | retarget_upper_body |
