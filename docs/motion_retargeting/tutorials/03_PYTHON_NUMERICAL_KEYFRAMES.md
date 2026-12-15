# Tutorial 3 — Build a numerical preview trajectory

This example creates a small joint vector for analysis. It does not contact ROS or any robot.

```python
import numpy as np

seconds = np.array([0.0, 1.0, 2.0])
radians = np.array([0.0, 0.15, 0.0])
sample_time = np.linspace(0.0, 2.0, 81)
preview_position = np.interp(sample_time, seconds, radians)
preview_velocity = np.diff(preview_position) / np.diff(sample_time)
print(preview_position.shape, np.max(np.abs(preview_velocity)))
```

Linear interpolation gives a continuous position but abrupt velocity changes at the keyframes. Compare a smoothstep interpolation, then verify model joint bounds, speed, acceleration and endpoints. To study this in the full existing pipeline, use an editor to export an explicitly supported Y-up BVH with suitable hand, elbow, shoulder and chest hierarchy. The angles above are sample data, not physical joint limits.
