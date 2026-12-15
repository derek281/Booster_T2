# bvh.py

Convert motion recorded on a human skeleton to a trajectory for a Booster model.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

This file is the first implementation step to read. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["bvh_retarget.launch"]
  N1["bvh"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 12–16

```python
class Joint:
    """A joint's BVH hierarchy and columns in the motion table."""

    name: str
    parent: int
```

### Lines 23–27

```python
class BvhClip:
    """A source skeleton with its original timing and channel values."""

    joints: tuple
    frames: np.ndarray
```

### Lines 30–34

```python
    def forward_kinematics(self, frames):
        """Compute source positions and rotations while retaining BVH Euler order."""
        positions = np.empty((len(frames), len(self.joints), 3))
        rotations = np.empty((len(frames), len(self.joints), 3, 3))
        for index, joint in enumerate(self.joints):
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 12 | `class Joint` |
| 23 | `class BvhClip` |
| 30 | `def forward_kinematics` |
| 65 | `def read_bvh` |
| 79 | `def take` |
| 85 | `def expect` |
| 90 | `def offset` |
| 97 | `def parse_joint` |

## Data, math and interpretation

Parent and child transforms compose in hierarchy order. Robot joint limits and model geometry restrict the solution; visual agreement in a viewer says little about support forces.

A 30 Hz file advances one frame per 0.0333 s. Retiming to 60 Hz requires samples every 0.0167 s, with angular interpolation handled consistently.

The local preview and batch paths generate or play trajectories. Physical gait, balance and contact execution require independent evidence.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
