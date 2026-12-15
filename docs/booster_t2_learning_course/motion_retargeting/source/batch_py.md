# batch.py

Convert motion recorded on a human skeleton to a trajectory for a Booster model.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

This file is the related runtime or interface evidence. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["bvh_retarget.launch"]
  N1["batch"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 27–31

```python
def digest(data):
    return hashlib.sha256(data).hexdigest()


@contextmanager
```

### Lines 32–36

```python
def atomic_output(destination, mode):
    with NamedTemporaryFile(mode=mode, dir=destination.parent, delete=False) as temporary:
        path = Path(temporary.name)
        try:
            yield temporary
```

### Lines 43–47

```python
def write_manifest(path, records):
    with atomic_output(path, "w") as output:
        json.dump({"schema": 1, "motions": list(records.values())}, output, indent=2, allow_nan=False)


```

## Definitions to trace

| Line | Definition |
|---:|---|
| 27 | `def digest` |
| 32 | `def atomic_output` |
| 43 | `def write_manifest` |
| 48 | `def select_model` |
| 58 | `def load_preview` |
| 88 | `def validated_arrays` |
| 126 | `def run` |
| 140 | `def process` |
| 209 | `def main` |

## Data, math and interpretation

Parent and child transforms compose in hierarchy order. Robot joint limits and model geometry restrict the solution; visual agreement in a viewer says little about support forces.

A 30 Hz file advances one frame per 0.0333 s. Retiming to 60 Hz requires samples every 0.0167 s, with angular interpolation handled consistently.

The local preview and batch paths generate or play trajectories. Physical gait, balance and contact execution require independent evidence.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
