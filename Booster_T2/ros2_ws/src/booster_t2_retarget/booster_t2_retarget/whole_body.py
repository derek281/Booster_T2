"""Combine the head, arm, and leg retargeters on one playback timeline."""

import numpy as np

from .lower_body import LowerBodyMotion, retarget_lower_body
from .upper_body import retarget_upper_body


def retarget_whole_body(clip, model, cancelled=lambda: False):
    legs = retarget_lower_body(clip, model, cancelled, travel=True)
    if legs is None:
        return None
    upper = retarget_upper_body(clip, model, cancelled)
    if upper is None:
        return None
    source = np.arange(len(upper.positions)) * upper.frame_time
    playback = np.arange(len(legs.positions)) * legs.frame_time
    upper_positions = np.column_stack([
        np.interp(playback, source, angles) for angles in upper.positions.T
    ])
    return LowerBodyMotion(
        legs.joint_names + upper.joint_names,
        np.concatenate((legs.qpos_indices, upper.qpos_indices)),
        np.column_stack((legs.positions, upper_positions)),
        legs.frame_time,
        legs.height_index,
        legs.heights,
        legs.root_xy,
        legs.root_yaw,
    )
