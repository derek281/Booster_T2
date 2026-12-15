# bvh_retarget.launch.py

Convert motion recorded on a human skeleton to a trajectory for a Booster model.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

This file is the startup/configuration reference. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["bvh_retarget.launch"]
  N1["bvh_retarget.launch"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 10–14

```python
def generate_launch_description():
    """Declare an input BVH, a T2 model, and playback options."""
    return LaunchDescription([
        DeclareLaunchArgument(
            'bvh_path', default_value='', description='Path to one CMU BVH clip',
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 10 | `def generate_launch_description` |

## Data, math and interpretation

Parent and child transforms compose in hierarchy order. Robot joint limits and model geometry restrict the solution; visual agreement in a viewer says little about support forces.

A 30 Hz file advances one frame per 0.0333 s. Retiming to 60 Hz requires samples every 0.0167 s, with angular interpolation handled consistently.

The local preview and batch paths generate or play trajectories. Physical gait, balance and contact execution require independent evidence.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
