"""Track the starting map position and estimate velocity from stamped poses."""

import math


class NavigationMotion:
    def __init__(self):
        self.origin = None
        self.previous = None
        self.velocity = None

    def update(self, pose, stamp):
        if pose is None or stamp is None:
            self.previous = self.velocity = None
        else:
            x, y, yaw = pose["x"], pose["y"], pose["yaw"]
            if self.origin is None:
                self.origin = {"x": x, "y": y}
            if self.previous is not None:
                px, py, pyaw, then = self.previous
                elapsed = stamp - then
                if 0 < elapsed <= 1.0:
                    self.velocity = {
                        "linear_mps": math.hypot(x - px, y - py) / elapsed,
                        "angular_radps": math.remainder(yaw - pyaw, math.tau) / elapsed,
                    }
                elif elapsed != 0:
                    self.velocity = None
            if self.previous is None or stamp != self.previous[3]:
                self.previous = (x, y, yaw, stamp)
        return {"origin": self.origin, "velocity": self.velocity}
