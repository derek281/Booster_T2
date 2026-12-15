# Additional Code Implementation Guide

This is a proposed patch plan only. Start with the validated defect. Add a pure parser in a future source change, call it from map_received before building FrontierGrid, and on rejection clear invalid grid and route state, publish an empty path, and latch safe fault according to the authority policy. Verify via unit test before wiring a hardware graph.

Illustrative pure helper for review. Its output is the configured axis-aligned occupancy matrix. It has no ROS or physical side effects.

```python
def checked_cells(data, width, height):
    import numpy as np

    if width <= 0 or height <= 0 or width * height > 1_000_000:
        raise ValueError("invalid map dimensions")
    values = np.asarray(data)
    if values.ndim != 1 or values.size != width * height:
        raise ValueError("invalid occupancy data length")
    if values.dtype.kind not in "iu" or np.any(values < -1) or np.any(values > 100):
        raise ValueError("invalid occupancy values")
    return values.astype(np.int8, copy=False).reshape(height, width)
```

Proposed next files are occupancy_input.py and exploration_status.py in booster_t2_slam, with focused tests under that package's test directory. Modify physical_frontier.py only after approval. Add a pure mission coordinator for checkpoints and fault-latched resume, then evaluate a separate goal adapter against the Nav2 test graph if Nav2 execution is selected. Preserve existing simulation profiles. Independently verify mocked stop, stale data and restart contracts before making any actual bridge change.

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [frontier_route.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py)

[Start here](00_START_HERE.md)
