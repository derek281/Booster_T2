# Motion retargeting · Programming Concepts

Identify what happens immediately, what depends on an event, and what initializes once.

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

A declaration establishes names or state. A callback/worker gets data later. Find its caller and every output branch before changing it.

[Course index](../00_START_HERE.md)
