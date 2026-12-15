# Sim-to-Real · Programming Concepts

Identify what happens immediately, what depends on an event, and what initializes once.

[capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) · lines 20–29 in the inspected worktree.

```python
class Capture(Node):
    def __init__(self):
        super().__init__("sim2real_motion_capture")
        self.mode = self.declare_parameter("mode", "SIM").value
        if self.mode not in ("SIM", "SHADOW", "REAL"):
            raise ValueError("Select SIM, SHADOW, or REAL")
        self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser()
        self.declare_parameter("preview_file", "")
        self.last_comparison = 0.0
        self.latest = None
```

A declaration establishes names or state. A callback/worker gets data later. Find its caller and every output branch before changing it.

[Course index](../00_START_HERE.md)
