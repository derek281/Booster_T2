"""Recognize the corridor stair course from live RGB-D and cross it in MuJoCo."""

import math
import time

import numpy as np
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from scipy.spatial.transform import Rotation
from sensor_msgs.msg import PointCloud2
from sensor_msgs_py import point_cloud2
from tf2_ros import Buffer, TransformException, TransformListener

from run_t2_walk import STOP_COMMAND
from t2_corridor_stairs import END, START, WALKABLE_RISE, WIDTH, treads


CLOUD_TOPIC = "/booster_t2/gazebo/cloud"
STEEP_APPROACH = START - 0.60


class StairTraversal:
    def __init__(self, node, odom_frame, rise):
        self.buffer = Buffer()
        self.listener = TransformListener(self.buffer, node)
        self.frame = odom_frame
        self.subscription = node.create_subscription(
            PointCloud2, CLOUD_TOPIC, self.receive, qos_profile_sensor_data,
        )
        self.cloud = None
        self.received_at = -math.inf
        self.points = None
        self.confirmations = 0
        self.recognized = False
        self.reached_landing = False
        self.done = False
        self.stopped_at = None
        self.treads = tuple(treads(rise))
        self.can_cross = rise <= WALKABLE_RISE

    def receive(self, msg):
        if msg.header.frame_id == "camera_optical_frame" and msg.data:
            self.cloud = msg

    def update_cloud(self):
        if self.cloud is None:
            return
        msg = self.cloud
        try:
            tf = self.buffer.lookup_transform(self.frame, msg.header.frame_id,
                                              Time.from_msg(msg.header.stamp))
        except TransformException:
            return
        xyz = point_cloud2.read_points_numpy(msg, field_names=("x", "y", "z"), skip_nans=True)
        xyz = xyz[np.isfinite(xyz).all(axis=1)]
        translation, q = tf.transform.translation, tf.transform.rotation
        points = Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(xyz)
        self.points = points + (translation.x, translation.y, translation.z)
        self.received_at = time.monotonic()
        self.cloud = None
        if not self.recognized:
            self.confirmations = self.confirmations + 1 if self.matches_descent() else 0

    def matches_descent(self):
        x, y, z = self.points.T
        for start, length, height in self.treads[:5 if self.can_cross else 2]:
            on_tread = ((x > start + 0.04) & (x < start + length - 0.04)
                        & (abs(z - height) < 0.018) & (abs(y) < WIDTH / 2 - 0.05))
            if np.count_nonzero(on_tread) < 10 or np.ptp(y[on_tread]) < 0.27:
                return False
        return True

    def blocked(self, forward):
        x, y, z = self.points.T
        expected = np.zeros_like(z)
        for start, length, height in self.treads:
            band = (x > start - 0.06) & (x < start + length + 0.06)
            expected[band] = height
        far = forward + 1.05
        if not self.can_cross:
            # The descending flight is outside the floor we intend to walk on.
            far = min(far, START - 0.08)
        return np.count_nonzero(
            (x > forward + 0.27) & (x < far) & (abs(y) < 0.30)
            & (z > expected + 0.12) & (z < 1.55)
        ) >= 12

    def command(self, data):
        self.update_cloud()
        if data.time < 3:
            return STOP_COMMAND
        if data.time > 40:
            if not self.recognized:
                raise RuntimeError("Stair recognition timed out before confirming the descending profile.")
            if not self.can_cross:
                raise RuntimeError("The T2 did not reach the stopping point on the stair approach.")
            raise RuntimeError("Stair traversal timed out before the T2 reached the far floor.")
        if not self.recognized and self.confirmations >= 3:
            self.recognized = True
            if not self.can_cross:
                print("RGB-D recognized the 25 cm stairs. Walking to the stopping distance.",
                      flush=True)
            else:
                print("RGB-D recognized five descending treads. Starting stair traversal.", flush=True)
        if time.monotonic() - self.received_at > 1.0:
            return STOP_COMMAND

        x, y, _, w, qx, qy, qz = data.qpos[:7]
        yaw = math.atan2(2 * (w*qz + qx*qy), 1 - 2 * (qy*qy + qz*qz))
        steering = float(np.clip(-y, -0.16, 0.16)), float(np.clip(-2*yaw, -0.55, 0.55))
        if not self.can_cross:
            if x < STEEP_APPROACH and self.stopped_at is None and not self.blocked(x):
                return 0.16, *steering
            if self.recognized and (x >= STEEP_APPROACH or self.stopped_at is not None):
                if self.stopped_at is None:
                    self.stopped_at = data.time
                self.done = data.time - self.stopped_at >= 1.5
                if self.done:
                    print(f"T2 stopped {START - x:.2f} m before the 25 cm staircase. "
                          "The current walking policy cannot traverse this height.", flush=True)
            return STOP_COMMAND
        if not self.recognized:
            return STOP_COMMAND
        if self.blocked(x):
            return STOP_COMMAND
        if abs(y) > WIDTH / 2 - 0.12 and START < x < END:
            raise RuntimeError("The T2 drifted too close to the staircase edge.")
        if not self.reached_landing and x >= self.treads[4][0] + 0.20:
            self.reached_landing = True
            print("T2 reached the lower landing. Crossing it and climbing to corridor level.", flush=True)
        if x >= END + 0.38 or self.stopped_at is not None:
            if self.stopped_at is None:
                self.stopped_at = data.time
            self.done = data.time - self.stopped_at >= 1.5
            return STOP_COMMAND
        return 0.30, *steering
