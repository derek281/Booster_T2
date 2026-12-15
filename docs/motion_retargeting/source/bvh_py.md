# bvh.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Read BVH motion and compute the source skeleton's forward kinematics.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from dataclasses import dataclass | Loads dependency and binds names | module |
| 4 | from pathlib import Path | Loads dependency and binds names | module |
| 5 | import re | Loads dependency and binds names | module |
| 6 |  | Separator | module |
| 7 | import numpy as np | Loads dependency and binds names | module |
| 8 | from scipy.spatial.transform import Rotation | Loads dependency and binds names | module |
| 9 |  | Separator | module |
| 10 |  | Separator | module |
| 11 | @dataclass(frozen=True) | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 12 | class Joint: | Defines class Joint. | Joint |
| 13 |     """A joint's BVH hierarchy and columns in the motion table.""" | Continuing expression, declaration or block. Inspect adjoining lines. | Joint |
| 14 |  | Separator | Joint |
| 15 |     name: str | Assigns from a type annotation | Joint |
| 16 |     parent: int | Assigns from a type annotation | Joint |
| 17 |     offset: tuple | Assigns from a type annotation | Joint |
| 18 |     channels: tuple | Assigns from a type annotation | Joint |
| 19 |     first_channel: int | Assigns from a type annotation | Joint |
| 20 |  | Separator | module |
| 21 |  | Separator | module |
| 22 | @dataclass(frozen=True) | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 23 | class BvhClip: | Defines class BvhClip. | BvhClip |
| 24 |     """A source skeleton with its original timing and channel values.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip |
| 25 |  | Separator | BvhClip |
| 26 |     joints: tuple | Assigns from a type annotation | BvhClip |
| 27 |     frames: np.ndarray | Assigns from a type annotation | BvhClip |
| 28 |     frame_time: float | Assigns from a type annotation | BvhClip |
| 29 |  | Separator | BvhClip |
| 30 |     def forward_kinematics(self, frames): | Defines forward_kinematics(self, frames). Compute source positions and rotations while retaining BVH Euler order. | BvhClip.forward_kinematics |
| 31 |         """Compute source positions and rotations while retaining BVH Euler order.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip.forward_kinematics |
| 32 |         positions = np.empty((len(frames), len(self.joints), 3)) | Assigns from np.empty((len(frames), len(self.joints), 3)) | BvhClip.forward_kinematics |
| 33 |         rotations = np.empty((len(frames), len(self.joints), 3, 3)) | Assigns from np.empty((len(frames), len(self.joints), 3, 3)) | BvhClip.forward_kinematics |
| 34 |         for index, joint in enumerate(self.joints): | Iterates enumerate(self.joints) as (index, joint) | BvhClip.forward_kinematics |
| 35 |             location = np.broadcast_to(joint.offset, (len(frames), 3)).copy() | Assigns from np.broadcast_to(joint.offset, (len(frames), 3)).copy() | BvhClip.forward_kinematics |
| 36 |             axes, angle_columns = [], [] | Assigns from ([], []) | BvhClip.forward_kinematics |
| 37 |             for column, channel in enumerate(joint.channels, start=joint.first_channel): | Iterates enumerate(joint.channels, start=joint.first_channel) as (column, channel) | BvhClip.forward_kinematics |
| 38 |                 if channel.endswith('position'): | Branches when channel.endswith('position') | BvhClip.forward_kinematics |
| 39 |                     location[:, 'XYZ'.index(channel[0])] += frames[:, column] | Assigns from frames[:, column] | BvhClip.forward_kinematics |
| 40 |                 else: | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip.forward_kinematics |
| 41 |                     axes.append(channel[0]) | Invokes axes.append | BvhClip.forward_kinematics |
| 42 |                     angle_columns.append(column) | Invokes angle_columns.append | BvhClip.forward_kinematics |
| 43 |             if axes: | Branches when axes | BvhClip.forward_kinematics |
| 44 |                 angles = frames[:, angle_columns] | Assigns from frames[:, angle_columns] | BvhClip.forward_kinematics |
| 45 |                 if len(axes) == 1: | Branches when len(axes) == 1 | BvhClip.forward_kinematics |
| 46 |                     angles = angles[:, 0] | Assigns from angles[:, 0] | BvhClip.forward_kinematics |
| 47 |                 local_rotation = Rotation.from_euler( | Assigns from Rotation.from_euler(''.join(axes), angles, degrees=True).as_matrix() | BvhClip.forward_kinematics |
| 48 |                     ''.join(axes), angles, degrees=True, | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip.forward_kinematics |
| 49 |                 ).as_matrix() | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip.forward_kinematics |
| 50 |             else: | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip.forward_kinematics |
| 51 |                 local_rotation = np.broadcast_to(np.eye(3), (len(frames), 3, 3)) | Assigns from np.broadcast_to(np.eye(3), (len(frames), 3, 3)) | BvhClip.forward_kinematics |
| 52 |  | Separator | BvhClip.forward_kinematics |
| 53 |             if joint.parent == -1: | Branches when joint.parent == -1 | BvhClip.forward_kinematics |
| 54 |                 positions[:, index] = location | Assigns from location | BvhClip.forward_kinematics |
| 55 |                 rotations[:, index] = local_rotation | Assigns from local_rotation | BvhClip.forward_kinematics |
| 56 |             else: | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip.forward_kinematics |
| 57 |                 parent_rotation = rotations[:, joint.parent] | Assigns from rotations[:, joint.parent] | BvhClip.forward_kinematics |
| 58 |                 positions[:, index] = ( | Assigns from positions[:, joint.parent] + (parent_rotation @ location[..., None])[..., 0] | BvhClip.forward_kinematics |
| 59 |                     positions[:, joint.parent] + (parent_rotation @ location[..., None])[..., 0] | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip.forward_kinematics |
| 60 |                 ) | Continuing expression, declaration or block. Inspect adjoining lines. | BvhClip.forward_kinematics |
| 61 |                 rotations[:, index] = parent_rotation @ local_rotation | Assigns from parent_rotation @ local_rotation | BvhClip.forward_kinematics |
| 62 |         return positions, rotations | Returns (positions, rotations) | BvhClip.forward_kinematics |
| 63 |  | Separator | module |
| 64 |  | Separator | module |
| 65 | def read_bvh(path: Path) -&gt; BvhClip: | Defines read_bvh(path: Path). Parse a single-root BVH and check that its motion table matches the hierarchy. | read_bvh |
| 66 |     """Parse a single-root BVH and check that its motion table matches the hierarchy.""" | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 67 |     text = path.read_text(encoding='utf-8-sig') | Assigns from path.read_text(encoding='utf-8-sig') | read_bvh |
| 68 |     motion = re.search( | Assigns from re.search('^\\s*MOTION\\s*$\\n\\s*Frames\\s*:\\s*(\\d+)\\s*$\\n\\s*Frame\\s+Time\\s*:\\s*(\\S+)\\s*$', text, flags=re.MULTILINE \| re.IGNORECASE) | read_bvh |
| 69 |         r'^\s*MOTION\s*$\n\s*Frames\s*:\s*(\d+)\s*$\n' | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 70 |         r'\s*Frame\s+Time\s*:\s*(\S+)\s*$', | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 71 |         text, flags=re.MULTILINE \| re.IGNORECASE, | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 72 |     ) | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 73 |     if motion is None: | Branches when motion is None | read_bvh |
| 74 |         raise ValueError('BVH is missing the MOTION frame count or frame time.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 75 |     tokens = iter(re.findall(r'[^\s{}]+\|[{}]', text[:motion.start()])) | Assigns from iter(re.findall('[^\\s{}]+\|[{}]', text[:motion.start()])) | read_bvh |
| 76 |     joints = [] | Assigns from [] | read_bvh |
| 77 |     channel_count = 0 | Assigns from 0 | read_bvh |
| 78 |  | Separator | read_bvh |
| 79 |     def take(): | Defines take(). Runs on invocation. | read_bvh.take |
| 80 |         token = next(tokens, None) | Assigns from next(tokens, None) | read_bvh.take |
| 81 |         if token is None: | Branches when token is None | read_bvh.take |
| 82 |             raise ValueError('Unexpected end of BVH hierarchy.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.take |
| 83 |         return token | Returns token | read_bvh.take |
| 84 |  | Separator | read_bvh |
| 85 |     def expect(value): | Defines expect(value). Runs on invocation. | read_bvh.expect |
| 86 |         token = take() | Assigns from take() | read_bvh.expect |
| 87 |         if token != value: | Branches when token != value | read_bvh.expect |
| 88 |             raise ValueError(f'Expected {value!r} in BVH hierarchy, found {token!r}.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.expect |
| 89 |  | Separator | read_bvh |
| 90 |     def offset(): | Defines offset(). Runs on invocation. | read_bvh.offset |
| 91 |         expect('OFFSET') | Invokes expect | read_bvh.offset |
| 92 |         values = tuple(float(take()) for _ in range(3)) | Assigns from tuple((float(take()) for _ in range(3))) | read_bvh.offset |
| 93 |         if not np.all(np.isfinite(values)): | Branches when not np.all(np.isfinite(values)) | read_bvh.offset |
| 94 |             raise ValueError('BVH has a non-finite joint offset.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.offset |
| 95 |         return values | Returns values | read_bvh.offset |
| 96 |  | Separator | read_bvh |
| 97 |     def parse_joint(parent): | Defines parse_joint(parent). Runs on invocation. | read_bvh.parse_joint |
| 98 |         nonlocal channel_count | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.parse_joint |
| 99 |         name = take() | Assigns from take() | read_bvh.parse_joint |
| 100 |         expect('{') | Invokes expect | read_bvh.parse_joint |
| 101 |         position = offset() | Assigns from offset() | read_bvh.parse_joint |
| 102 |         expect('CHANNELS') | Invokes expect | read_bvh.parse_joint |
| 103 |         count = int(take()) | Assigns from int(take()) | read_bvh.parse_joint |
| 104 |         if not 0 &lt;= count &lt;= 6: | Branches when not 0 &lt;= count &lt;= 6 | read_bvh.parse_joint |
| 105 |             raise ValueError(f'Unsupported channel count for BVH joint {name}.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.parse_joint |
| 106 |         channels = tuple(take() for _ in range(count)) | Assigns from tuple((take() for _ in range(count))) | read_bvh.parse_joint |
| 107 |         supported = {axis + kind for axis in 'XYZ' for kind in ('position', 'rotation')} | Assigns from {axis + kind for axis in 'XYZ' for kind in ('position', 'rotation')} | read_bvh.parse_joint |
| 108 |         if len(set(channels)) != count or not set(channels) &lt;= supported: | Branches when len(set(channels)) != count or not set(channels) &lt;= supported | read_bvh.parse_joint |
| 109 |             raise ValueError(f'Unsupported channels for BVH joint {name}: {channels}') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.parse_joint |
| 110 |         index = len(joints) | Assigns from len(joints) | read_bvh.parse_joint |
| 111 |         joints.append(Joint(name, parent, position, channels, channel_count)) | Invokes joints.append | read_bvh.parse_joint |
| 112 |         channel_count += count | Assigns from count | read_bvh.parse_joint |
| 113 |  | Separator | read_bvh.parse_joint |
| 114 |         token = take() | Assigns from take() | read_bvh.parse_joint |
| 115 |         while token != '}': | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.parse_joint |
| 116 |             if token == 'JOINT': | Branches when token == 'JOINT' | read_bvh.parse_joint |
| 117 |                 parse_joint(index) | Invokes parse_joint | read_bvh.parse_joint |
| 118 |             elif token == 'End': | Branches when token == 'End' | read_bvh.parse_joint |
| 119 |                 expect('Site') | Invokes expect | read_bvh.parse_joint |
| 120 |                 expect('{') | Invokes expect | read_bvh.parse_joint |
| 121 |                 offset() | Invokes offset | read_bvh.parse_joint |
| 122 |                 expect('}') | Invokes expect | read_bvh.parse_joint |
| 123 |             else: | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.parse_joint |
| 124 |                 raise ValueError(f'Unexpected token {token!r} after BVH joint {name}.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh.parse_joint |
| 125 |             token = take() | Assigns from take() | read_bvh.parse_joint |
| 126 |  | Separator | read_bvh |
| 127 |     expect('HIERARCHY') | Invokes expect | read_bvh |
| 128 |     expect('ROOT') | Invokes expect | read_bvh |
| 129 |     parse_joint(-1) | Invokes parse_joint | read_bvh |
| 130 |     if next(tokens, None) is not None: | Branches when next(tokens, None) is not None | read_bvh |
| 131 |         raise ValueError('Expected one root in the BVH hierarchy.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 132 |  | Separator | read_bvh |
| 133 |     count, frame_time = int(motion[1]), float(motion[2]) | Assigns from (int(motion[1]), float(motion[2])) | read_bvh |
| 134 |     if count &lt; 1 or channel_count &lt; 1 or not np.isfinite(frame_time) or frame_time &lt;= 0: | Branches when count &lt; 1 or channel_count &lt; 1 or (not np.isfinite(frame_time)) or (frame_time &lt;= 0) | read_bvh |
| 135 |         raise ValueError('BVH needs positive frame count, channel count, and frame time.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 136 |     frames = np.loadtxt(text[motion.end():].splitlines(), ndmin=2) | Assigns from np.loadtxt(text[motion.end():].splitlines(), ndmin=2) | read_bvh |
| 137 |     if frames.shape != (count, channel_count) or not np.all(np.isfinite(frames)): | Branches when frames.shape != (count, channel_count) or not np.all(np.isfinite(frames)) | read_bvh |
| 138 |         raise ValueError(f'Expected {count} finite BVH frames with {channel_count} channels.') | Continuing expression, declaration or block. Inspect adjoining lines. | read_bvh |
| 139 |     return BvhClip(tuple(joints), frames, frame_time) | Returns BvhClip(tuple(joints), frames, frame_time) | read_bvh |
