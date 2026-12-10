"""Read BVH motion and compute the source skeleton's forward kinematics."""

from dataclasses import dataclass
from pathlib import Path
import re

import numpy as np
from scipy.spatial.transform import Rotation


@dataclass(frozen=True)
class Joint:
    """A joint's BVH hierarchy and columns in the motion table."""

    name: str
    parent: int
    offset: tuple
    channels: tuple
    first_channel: int


@dataclass(frozen=True)
class BvhClip:
    """A source skeleton with its original timing and channel values."""

    joints: tuple
    frames: np.ndarray
    frame_time: float

    def forward_kinematics(self, frames):
        """Compute source positions and rotations while retaining BVH Euler order."""
        positions = np.empty((len(frames), len(self.joints), 3))
        rotations = np.empty((len(frames), len(self.joints), 3, 3))
        for index, joint in enumerate(self.joints):
            location = np.broadcast_to(joint.offset, (len(frames), 3)).copy()
            axes, angle_columns = [], []
            for column, channel in enumerate(joint.channels, start=joint.first_channel):
                if channel.endswith('position'):
                    location[:, 'XYZ'.index(channel[0])] += frames[:, column]
                else:
                    axes.append(channel[0])
                    angle_columns.append(column)
            if axes:
                angles = frames[:, angle_columns]
                if len(axes) == 1:
                    angles = angles[:, 0]
                local_rotation = Rotation.from_euler(
                    ''.join(axes), angles, degrees=True,
                ).as_matrix()
            else:
                local_rotation = np.broadcast_to(np.eye(3), (len(frames), 3, 3))

            if joint.parent == -1:
                positions[:, index] = location
                rotations[:, index] = local_rotation
            else:
                parent_rotation = rotations[:, joint.parent]
                positions[:, index] = (
                    positions[:, joint.parent] + (parent_rotation @ location[..., None])[..., 0]
                )
                rotations[:, index] = parent_rotation @ local_rotation
        return positions, rotations


def read_bvh(path: Path) -> BvhClip:
    """Parse a single-root BVH and check that its motion table matches the hierarchy."""
    text = path.read_text(encoding='utf-8-sig')
    motion = re.search(
        r'^\s*MOTION\s*$\n\s*Frames\s*:\s*(\d+)\s*$\n'
        r'\s*Frame\s+Time\s*:\s*(\S+)\s*$',
        text, flags=re.MULTILINE | re.IGNORECASE,
    )
    if motion is None:
        raise ValueError('BVH is missing the MOTION frame count or frame time.')
    tokens = iter(re.findall(r'[^\s{}]+|[{}]', text[:motion.start()]))
    joints = []
    channel_count = 0

    def take():
        token = next(tokens, None)
        if token is None:
            raise ValueError('Unexpected end of BVH hierarchy.')
        return token

    def expect(value):
        token = take()
        if token != value:
            raise ValueError(f'Expected {value!r} in BVH hierarchy, found {token!r}.')

    def offset():
        expect('OFFSET')
        values = tuple(float(take()) for _ in range(3))
        if not np.all(np.isfinite(values)):
            raise ValueError('BVH has a non-finite joint offset.')
        return values

    def parse_joint(parent):
        nonlocal channel_count
        name = take()
        expect('{')
        position = offset()
        expect('CHANNELS')
        count = int(take())
        if not 0 <= count <= 6:
            raise ValueError(f'Unsupported channel count for BVH joint {name}.')
        channels = tuple(take() for _ in range(count))
        supported = {axis + kind for axis in 'XYZ' for kind in ('position', 'rotation')}
        if len(set(channels)) != count or not set(channels) <= supported:
            raise ValueError(f'Unsupported channels for BVH joint {name}: {channels}')
        index = len(joints)
        joints.append(Joint(name, parent, position, channels, channel_count))
        channel_count += count

        token = take()
        while token != '}':
            if token == 'JOINT':
                parse_joint(index)
            elif token == 'End':
                expect('Site')
                expect('{')
                offset()
                expect('}')
            else:
                raise ValueError(f'Unexpected token {token!r} after BVH joint {name}.')
            token = take()

    expect('HIERARCHY')
    expect('ROOT')
    parse_joint(-1)
    if next(tokens, None) is not None:
        raise ValueError('Expected one root in the BVH hierarchy.')

    count, frame_time = int(motion[1]), float(motion[2])
    if count < 1 or channel_count < 1 or not np.isfinite(frame_time) or frame_time <= 0:
        raise ValueError('BVH needs positive frame count, channel count, and frame time.')
    frames = np.loadtxt(text[motion.end():].splitlines(), ndmin=2)
    if frames.shape != (count, channel_count) or not np.all(np.isfinite(frames)):
        raise ValueError(f'Expected {count} finite BVH frames with {channel_count} channels.')
    return BvhClip(tuple(joints), frames, frame_time)
