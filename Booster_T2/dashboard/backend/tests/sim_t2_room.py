"""A synthetic Booster T2 walking in a furnished room: end-to-end test input for RTAB-Map mapping.

TEST ONLY. Run it on an isolated ROS domain, never on the robot's network::

    ROS_DOMAIN_ID=91 ROS_LOCALHOST_ONLY=1 python3 tests/sim_t2_room.py [--robot-imu] [--robot-tf] [--clock-offset -3]

Publishes what the T2 publishes, as the real robot would (all frames ray-cast,
deterministic):


* ``/camera/head/color/image_raw`` (rgb8), ``/camera/head/aligned_depth_to_color/image_raw``
  (16UC1, mm) and ``/camera/head/color/camera_info``, 8 Hz, in the frame
  ``head_camera_color_optical_frame`` (not the URDF name, as a camera driver would);
* ``/low_state`` (booster_interface/LowState, no header): IMU roll / pitch / yaw,
  gyro, accelerometer and the 29 SDK joint positions (head panning), 100 Hz;
* ``--robot-imu``: also ``/imu/data`` (sensor_msgs/Imu, frame ``imu_link``);
* ``--robot-tf``: also the robot's own ``/tf`` (trunk -> head chain -> camera frame).

Stamps use the robot clock: this computer's + ``--clock-offset`` s, never stepping (monotonic).
The trunk follows an ellipse (two laps close the loop) with a walking sway.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

for _var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, "1")  # one frame at a time: BLAS threads only spin

import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mapping.kinematics import CAMERA_LINK, T2Kinematics, Transform, mat_mul, rot_x, rot_y, rot_z  # noqa: E402

W, H, FX, FY = 480, 272, 330.0, 330.0
CX, CY = (W - 1) / 2.0, (H - 1) / 2.0
CAMERA_FRAME = "head_camera_color_optical_frame"
ROOM = ((-3.5, -3.0, 0.0), (4.5, 3.0, 2.6))
OBSTACLES = [
    ((1.4, -2.6, 0.0), (2.4, -1.8, 0.75)),  # table
    ((-3.3, 1.2, 0.0), (-2.6, 2.8, 1.9)),  # cabinet
    ((0.4, 1.6, 0.0), (0.8, 2.0, 2.6)),  # pillar
    ((3.2, 0.4, 0.0), (4.0, 1.2, 0.55)),  # crate
    ((-1.0, -2.9, 0.0), (0.6, -2.2, 0.8)),  # sofa
]
BASE_COLORS = np.array([[0.55, 0.5, 0.45], [0.75, 0.7, 0.6], [0.6, 0.65, 0.75], [0.7, 0.55, 0.5], [0.5, 0.65, 0.55], [0.65, 0.6, 0.7]])
SPEED, A, B, CENTER = 0.3, 1.9, 1.0, (0.5, -0.1)
HEAD_PITCH = -0.25  # looking 14 degrees up from the mount's 35 degrees down


def trunk_pose(t: float) -> tuple[float, float, float, float, float]:
    """x, y, yaw, roll, pitch of the trunk at time t (constant speed along the ellipse)."""
    perimeter = 2 * math.pi * math.sqrt((A * A + B * B) / 2)
    theta = 2 * math.pi * SPEED * t / perimeter
    x, y = CENTER[0] + A * math.cos(theta), CENTER[1] + B * math.sin(theta)
    yaw = math.atan2(B * math.cos(theta), -A * math.sin(theta))
    roll = 0.03 * math.sin(2 * math.pi * 0.9 * t)
    pitch = 0.02 + 0.015 * math.sin(2 * math.pi * 1.8 * t)
    return x, y, yaw, roll, pitch


def head_yaw(t: float) -> float:
    return 0.25 * math.sin(2 * math.pi * 0.07 * t)


def joints(t: float) -> list[float]:
    q = [0.0] * 29
    q[0], q[1] = head_yaw(t), HEAD_PITCH
    return q


def world_trunk(kin: T2Kinematics, t: float) -> Transform:
    x, y, yaw, roll, pitch = trunk_pose(t)
    angles = kin.angles(joints(t))
    tilt = mat_mul(rot_y(pitch), rot_x(roll))
    return Transform(rot_z(yaw), (x, y, 0.0)) * Transform(tilt, (0.0, 0.0, kin.height(angles, roll, pitch)))


def _hash(i: np.ndarray, j: np.ndarray, s: int) -> np.ndarray:
    h = (i * 73856093) ^ (j * 19349663) ^ (s * 83492791)
    h = (h ^ (h >> 13)) * 1274126177
    return ((h >> 8) & 0xFFFF).astype(np.float32) / 65535.0


_U, _V = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
D_CAM = np.stack([((_U - CX) / FX).ravel(), ((_V - CY) / FY).ravel(), np.ones(W * H, dtype=np.float32)])  # (3, N)


def _slab(o: np.ndarray, inv: np.ndarray, lo: tuple, hi: tuple) -> tuple[list, list, list]:
    t1 = [(lo[i] - o[i]) * inv[i] for i in range(3)]
    t2 = [(hi[i] - o[i]) * inv[i] for i in range(3)]
    return t1, [np.minimum(a, b) for a, b in zip(t1, t2)], [np.maximum(a, b) for a, b in zip(t1, t2)]


def render(cam: Transform) -> tuple[np.ndarray, np.ndarray]:
    R = np.array(cam.rotation, dtype=np.float32)
    o = [float(v) for v in cam.translation]
    d = R @ D_CAM
    with np.errstate(divide="ignore", invalid="ignore"):
        inv = [1.0 / d[i] for i in range(3)]
        t1, _, far = _slab(o, inv, *ROOM)
        best = np.minimum(np.minimum(far[0], far[1]), far[2])
        axis = np.where(far[0] == best, 0, np.where(far[1] == best, 1, 2))
        t1_axis = np.choose(axis, t1)
        side = np.where(t1_axis == best, 0, 1)
        surface = axis * 2 + side
        for k, box in enumerate(OBSTACLES):
            _, near, far = _slab(o, inv, *box)
            tmin = np.maximum(np.maximum(near[0], near[1]), near[2])
            tmax = np.minimum(np.minimum(far[0], far[1]), far[2])
            hit = (tmax >= tmin) & (tmin > 0.05) & (tmin < best)
            if not hit.any():
                continue
            ax = np.where(near[0] == tmin, 0, np.where(near[1] == tmin, 1, 2))
            best = np.where(hit, tmin, best)
            surface = np.where(hit, 6 + k * 6 + ax * 2, surface)
            axis = np.where(hit, ax, axis)
    p = [o[i] + d[i] * best for i in range(3)]
    # Texture coordinates: the two axes of the surface plane.
    a = np.where(axis == 0, p[1], p[0])
    b = np.where(axis == 2, p[1], p[2])
    big_i, big_j = np.floor(a / 0.3).astype(np.int64), np.floor(b / 0.3).astype(np.int64)
    small_i, small_j = np.floor(a / 0.08).astype(np.int64), np.floor(b / 0.08).astype(np.int64)
    rgb = np.empty((H * W, 3), dtype=np.uint8)
    for c in range(3):
        base = BASE_COLORS[surface % len(BASE_COLORS), c]
        value = base * (0.45 + 0.55 * _hash(big_i, big_j, surface * 3 + c)) * (0.7 + 0.3 * _hash(small_i, small_j, surface * 7 + c))
        rgb[:, c] = (np.clip(value, 0, 1) * 255).astype(np.uint8)
    depth = np.clip(best * 1000.0, 0, 65535).astype(np.uint16).reshape(H, W)
    return rgb.reshape(H, W, 3), depth


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--robot-imu", action="store_true")
    parser.add_argument("--robot-tf", action="store_true")
    parser.add_argument("--clock-offset", type=float, default=-3.0)
    parser.add_argument("--camera-hz", type=float, default=8.0)
    parser.add_argument("--truth", help="write the start time here (ground truth = trunk_pose(t - start))")
    parser.add_argument("--duration", type=float, default=0.0, help="stop after this many seconds (0 = run until killed)")
    args = parser.parse_args()

    import rclpy
    import rclpy.executors
    import tf2_ros
    from booster_interface.msg import LowState, MotorState
    from builtin_interfaces.msg import Time as TimeMsg
    from geometry_msgs.msg import TransformStamped
    from sensor_msgs.msg import CameraInfo, Image, Imu

    rclpy.init()
    node = rclpy.create_node("sim_t2_room")
    kin = T2Kinematics()
    color_pub = node.create_publisher(Image, "/camera/head/color/image_raw", 5)
    depth_pub = node.create_publisher(Image, "/camera/head/aligned_depth_to_color/image_raw", 5)
    info_pub = node.create_publisher(CameraInfo, "/camera/head/color/camera_info", 5)
    low_pub = node.create_publisher(LowState, "/low_state", 50)
    imu_pub = node.create_publisher(Imu, "/imu/data", 50) if args.robot_imu else None
    tf_pub = tf2_ros.TransformBroadcaster(node) if args.robot_tf else None
    # The robot's clock never steps (this computer's wall clock can): stamps follow the monotonic clock.
    start = time.monotonic()
    robot_epoch = time.time() - start + args.clock_offset
    if args.truth:
        Path(args.truth).write_text(json.dumps({"start_monotonic": start, "clock_offset": args.clock_offset}))

    def stamp(local: float) -> TimeMsg:
        s = local + robot_epoch
        return TimeMsg(sec=int(math.floor(s)), nanosec=int((s - math.floor(s)) * 1e9))

    def tfm(parent: str, child: str, t: Transform, st: TimeMsg) -> TransformStamped:
        m = TransformStamped()
        m.header.stamp, m.header.frame_id, m.child_frame_id = st, parent, child
        m.transform.translation.x, m.transform.translation.y, m.transform.translation.z = t.translation
        (m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.w) = t.quaternion
        return m

    last_r = [None]

    def low_state() -> None:
        now = time.monotonic()
        t = now - start
        x, y, yaw, roll, pitch = trunk_pose(t)
        R = world_trunk(kin, t).rotation
        msg = LowState()
        msg.imu_state.rpy = [float(roll), float(pitch), float(yaw)]
        gyro = [0.0, 0.0, 0.0]
        if last_r[0] is not None:
            prev, dt = last_r[0]
            rel = mat_mul(tuple(zip(*prev)), R)  # prev^T R
            gyro = [(rel[2][1] - rel[1][2]) / 2 / dt, (rel[0][2] - rel[2][0]) / 2 / dt, (rel[1][0] - rel[0][1]) / 2 / dt]
        last_r[0] = (R, 0.01)
        g = (R[2][0] * 9.81, R[2][1] * 9.81, R[2][2] * 9.81)  # R^T (0, 0, g)
        msg.imu_state.gyro = [float(v) for v in gyro]
        msg.imu_state.acc = [float(v) for v in g]
        msg.motor_state_serial = [MotorState(q=float(q)) for q in joints(t)]
        low_pub.publish(msg)
        st = stamp(now)
        if imu_pub is not None:
            imu = Imu()
            imu.header.stamp, imu.header.frame_id = st, "imu_link"
            (imu.orientation.x, imu.orientation.y, imu.orientation.z, imu.orientation.w) = Transform(R).quaternion
            imu.angular_velocity.x, imu.angular_velocity.y, imu.angular_velocity.z = gyro
            imu.linear_acceleration.x, imu.linear_acceleration.y, imu.linear_acceleration.z = g
            imu_pub.publish(imu)
        if tf_pub is not None:
            angles = kin.angles(joints(t))
            links = [tfm(link.parent, link.child, link.transform, st) for link in kin.head_links(angles)]
            mount = kin.camera_link()
            links += [tfm(mount.parent, mount.child, mount.transform, st), tfm(CAMERA_LINK, CAMERA_FRAME, Transform(), st),
                      tfm("trunk", "imu_link", Transform(), st)]
            tf_pub.sendTransform(links)

    def camera() -> None:
        now = time.monotonic()
        t = now - start
        if args.duration and t > args.duration:
            raise SystemExit(0)
        cam = world_trunk(kin, t) * kin.camera_in_body(kin.angles(joints(t)))
        rgb, depth = render(cam)
        st = stamp(now)
        for pub, data, enc, step in ((color_pub, rgb, "rgb8", W * 3), (depth_pub, depth, "16UC1", W * 2)):
            img = Image()
            img.header.stamp, img.header.frame_id = st, CAMERA_FRAME
            img.height, img.width, img.encoding, img.step = H, W, enc, step
            img.data = data.tobytes()
            pub.publish(img)
        info = CameraInfo()
        info.header.stamp, info.header.frame_id = st, CAMERA_FRAME
        info.width, info.height, info.distortion_model = W, H, "plumb_bob"
        info.d = [0.0] * 5
        info.k = [FX, 0.0, CX, 0.0, FY, CY, 0.0, 0.0, 1.0]
        info.r = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]
        info.p = [FX, 0.0, CX, 0.0, 0.0, FY, CY, 0.0, 0.0, 0.0, 1.0, 0.0]
        info_pub.publish(info)

    import threading

    stop = threading.Event()

    def camera_loop() -> None:
        next_t = time.monotonic()
        while not stop.is_set():
            try:
                camera()
            except SystemExit:
                stop.set()
                rclpy.try_shutdown()
                return
            next_t += 1.0 / args.camera_hz
            stop.wait(max(0.0, next_t - time.monotonic()))

    node.create_timer(0.01, low_state)
    threading.Thread(target=camera_loop, daemon=True).start()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit, rclpy.executors.ExternalShutdownException):
        pass
    stop.set()
    node.destroy_node()
    rclpy.try_shutdown()
    return 0


if __name__ == "__main__":
    sys.exit(main())
