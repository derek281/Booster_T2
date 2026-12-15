# Motion retargeting · Callback Execution Flow

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

[bvh.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py) · lines 30–39 in the inspected worktree.

```python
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
```

```mermaid
flowchart LR
  N0["Message or event arrives"]
  N1["Executor, server or main loop dispatch"]
  N2["bvh"]
  N3["Validate and transform"]
  N4["Publish, persist or return"]
  N0 --> N1 --> N2 --> N3 --> N4
```

On shutdown, trace what owns the worker, socket, node or child process. A service responds when its handler returns; action lifecycle applies only where an action interface exists.

[Course index](../00_START_HERE.md)
