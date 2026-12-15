# setup.py

Make differences in clocks, frame conventions, units, hardware and observation quality visible before using robot control.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

The installed capture and stationary scan tools are evidence-gathering entry points. The native input monitor is its own package.

This file is the related runtime or interface evidence. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["setup"]
  N1["setup"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 1–5

```python
from glob import glob

from setuptools import setup


```

## Definitions to trace

| Line | Definition |
|---:|---|


## Data, math and interpretation

Observation compatibility means checking both element order and dimensions, then signs, units, stamps and frame IDs. A learned policy can be sensitive to each mismatch.

If a sensor reports 90 degrees and the model expects radians, multiply by π/180 to obtain π/2. A factor-of-57 error can pass a shape check.

The capture and stationary audit tools should be studied separately from vendor locomotion backends and any physical execution gate.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
