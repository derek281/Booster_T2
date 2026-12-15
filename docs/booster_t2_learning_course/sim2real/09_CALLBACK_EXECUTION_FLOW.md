# Sim-to-Real · Callback Execution Flow

The installed capture and stationary scan tools are evidence-gathering entry points. The native input monitor is its own package.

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

```mermaid
flowchart LR
  N0["Message or event arrives"]
  N1["Executor, server or main loop dispatch"]
  N2["capture"]
  N3["Validate and transform"]
  N4["Publish, persist or return"]
  N0 --> N1 --> N2 --> N3 --> N4
```

On shutdown, trace what owns the worker, socket, node or child process. A service responds when its handler returns; action lifecycle applies only where an action interface exists.

[Course index](../00_START_HERE.md)
