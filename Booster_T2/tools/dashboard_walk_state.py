"""Publish the current simulated pelvis pose independently of ROS discovery."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile
import time

import numpy as np
from scipy.spatial.transform import Rotation


class DashboardWalkState:
    def __init__(self, directory):
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.path = directory / "robot.json"
        self.next_update = 0.0
        self.previous = None

    def publish(self, data, activity, control=None):
        now = time.monotonic()
        if now < self.next_update:
            return
        self.next_update = now + 0.2
        position = data.qpos[:3].copy()
        if not np.isfinite(data.qpos[:7]).all() or not np.isfinite(data.time):
            return
        qw, qx, qy, qz = data.qpos[3:7]
        forward = Rotation.from_quat((qx, qy, qz, qw)).apply([1, 0, 0])
        speed = 0.0
        if self.previous is not None:
            previous_position, previous_time = self.previous
            elapsed = data.time - previous_time
            if elapsed > 0:
                speed = float(np.linalg.norm(position[:2] - previous_position[:2]) / elapsed)
        self.previous = position, data.time
        state = {
            "activity": activity,
            "automatic": control.automatic if control is not None else None,
            "position": position.tolist(),
            "heading_deg": float(np.degrees(np.arctan2(forward[1], forward[0]))),
            "speed_mps": speed,
            "sim_seconds": data.time,
        }
        with NamedTemporaryFile(mode="w", dir=self.path.parent, delete=False) as temporary:
            path = Path(temporary.name)
            try:
                json.dump(state, temporary, allow_nan=False)
                temporary.close()
                path.replace(self.path)
            finally:
                path.unlink(missing_ok=True)
