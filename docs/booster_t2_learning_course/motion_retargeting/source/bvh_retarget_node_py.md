# bvh_retarget_node.py

Convert motion recorded on a human skeleton to a trajectory for a Booster model.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

This file is the next implementation boundary to compare. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["bvh_retarget.launch"]
  N1["bvh_retarget_node"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 24–28

```python
class BvhRetargetNode(Node):
    """Publish timed poses and optionally display a MuJoCo preview."""

    def configure(self):
        """Load the BVH clip and prepare the MuJoCo playback state."""
```

### Lines 27–31

```python
    def configure(self):
        """Load the BVH clip and prepare the MuJoCo playback state."""
        bvh = self.declare_parameter('bvh_path', '').value
        dataset = self.declare_parameter('dataset_dir', '').value
        library = self.declare_parameter('library_path', '').value
```

### Lines 29–33

```python
        bvh = self.declare_parameter('bvh_path', '').value
        dataset = self.declare_parameter('dataset_dir', '').value
        library = self.declare_parameter('library_path', '').value
        model = self.declare_parameter('model_path', '').value
        self.mode = self.declare_parameter('mode', 'upper').value
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 24 | `class BvhRetargetNode` |
| 27 | `def configure` |
| 68 | `def reset_pose` |
| 76 | `def set_motion` |
| 88 | `def apply_pose` |
| 107 | `def play` |
| 117 | `def advance` |
| 151 | `def main` |

## Data, math and interpretation

Parent and child transforms compose in hierarchy order. Robot joint limits and model geometry restrict the solution; visual agreement in a viewer says little about support forces.

A 30 Hz file advances one frame per 0.0333 s. Retiming to 60 Hz requires samples every 0.0167 s, with angular interpolation handled consistently.

The local preview and batch paths generate or play trajectories. Physical gait, balance and contact execution require independent evidence.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
