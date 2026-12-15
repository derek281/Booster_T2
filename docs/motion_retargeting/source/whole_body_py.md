# whole_body.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/whole_body.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Combine the head, arm, and leg retargeters on one playback timeline.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | import numpy as np | Loads dependency and binds names | module |
| 4 |  | Separator | module |
| 5 | from .lower_body import LowerBodyMotion, retarget_lower_body | Loads dependency and binds names | module |
| 6 | from .upper_body import retarget_upper_body | Loads dependency and binds names | module |
| 7 |  | Separator | module |
| 8 |  | Separator | module |
| 9 | def retarget_whole_body(clip, model, cancelled=lambda: False): | Defines retarget_whole_body(clip, model, cancelled=lambda: False). Runs on invocation. | retarget_whole_body |
| 10 |     legs = retarget_lower_body(clip, model, cancelled, travel=True) | Assigns from retarget_lower_body(clip, model, cancelled, travel=True) | retarget_whole_body |
| 11 |     if legs is None: | Branches when legs is None | retarget_whole_body |
| 12 |         return None | Returns None | retarget_whole_body |
| 13 |     upper = retarget_upper_body(clip, model, cancelled) | Assigns from retarget_upper_body(clip, model, cancelled) | retarget_whole_body |
| 14 |     if upper is None: | Branches when upper is None | retarget_whole_body |
| 15 |         return None | Returns None | retarget_whole_body |
| 16 |     source = np.arange(len(upper.positions)) * upper.frame_time | Assigns from np.arange(len(upper.positions)) * upper.frame_time | retarget_whole_body |
| 17 |     playback = np.arange(len(legs.positions)) * legs.frame_time | Assigns from np.arange(len(legs.positions)) * legs.frame_time | retarget_whole_body |
| 18 |     upper_positions = np.column_stack([ | Assigns from np.column_stack([np.interp(playback, source, angles) for angles in upper.positions.T]) | retarget_whole_body |
| 19 |         np.interp(playback, source, angles) for angles in upper.positions.T | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 20 |     ]) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 21 |     return LowerBodyMotion( | Returns LowerBodyMotion(legs.joint_names + upper.joint_names, np.concatenate((legs.qpos_indices, upper.qpos_indices)), np.column_stack((legs.positions, upper_positions)), legs.fr | retarget_whole_body |
| 22 |         legs.joint_names + upper.joint_names, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 23 |         np.concatenate((legs.qpos_indices, upper.qpos_indices)), | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 24 |         np.column_stack((legs.positions, upper_positions)), | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 25 |         legs.frame_time, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 26 |         legs.height_index, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 27 |         legs.heights, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 28 |         legs.root_xy, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 29 |         legs.root_yaw, | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
| 30 |     ) | Continuing expression, declaration or block. Inspect adjoining lines. | retarget_whole_body |
