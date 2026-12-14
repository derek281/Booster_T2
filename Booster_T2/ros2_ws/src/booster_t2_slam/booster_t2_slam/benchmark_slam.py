"""Exercise only the native Gazebo SLAM sensor carrier and compare pose tracks."""

import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import time

import numpy as np
import rclpy
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from rosgraph_msgs.msg import Clock
from rtabmap_msgs.msg import Info
from sensor_msgs.msg import JointState
from tf2_msgs.msg import TFMessage
from tf2_ros import Buffer, TransformException, TransformListener


def angle(rotation):
    x, y, z, w = rotation.x, rotation.y, rotation.z, rotation.w
    return math.atan2(2 * (w*z + x*y), 1 - 2 * (y*y + z*z))


def wrap(value):
    return np.arctan2(np.sin(value), np.cos(value))


def coordinates(transform):
    p, q = transform.translation, transform.rotation
    return [p.x, p.y, angle(q)]


def errors(truth, estimated):
    if len(truth) < 3 or len(estimated) < 3:
        return None
    reference = np.asarray(truth)
    estimate = np.asarray(estimated)
    times = estimate[:, 0]
    indices = np.clip(np.searchsorted(reference[:, 0], times), 1, len(reference)-1)
    previous = indices - 1
    indices = np.where(abs(reference[previous, 0] - times) < abs(reference[indices, 0] - times),
                       previous, indices)
    valid = abs(reference[indices, 0] - times) <= 0.12
    ref, est = reference[indices[valid]], estimate[valid]
    if len(ref) < 3:
        return None

    def relative_start(track):
        # Match only the initial frame, with no fitted scale or trajectory alignment.
        yaw = track[0, 3]
        rotation = np.array([[math.cos(yaw), -math.sin(yaw)], [math.sin(yaw), math.cos(yaw)]])
        xy = (track[:, 1:3] - track[0, 1:3]) @ rotation
        return np.column_stack((xy, wrap(track[:, 3] - yaw)))

    ref_local, est_local = relative_start(ref), relative_start(est)
    position = np.linalg.norm(ref_local[:, :2] - est_local[:, :2], axis=1)
    yaw_error = wrap(ref_local[:, 2] - est_local[:, 2])
    lag = np.searchsorted(est[:, 0], est[:, 0] + 1.)
    idx = np.flatnonzero(lag < len(est))
    end = lag[idx]

    def relative_increments(track):
        delta = track[end, :2] - track[idx, :2]
        cosine, sine = np.cos(track[idx, 2]), np.sin(track[idx, 2])
        return np.column_stack((cosine*delta[:, 0] + sine*delta[:, 1],
                                -sine*delta[:, 0] + cosine*delta[:, 1]))

    rpe = np.linalg.norm(relative_increments(ref_local)-relative_increments(est_local), axis=1)
    return {
        "matched_samples": int(len(ref)), "ate_xy_rmse_m": float(np.sqrt(np.mean(position**2))),
        "yaw_rmse_deg": float(np.rad2deg(np.sqrt(np.mean(yaw_error**2)))),
        "rpe_xy_1s_rmse_m": float(np.sqrt(np.mean(rpe**2))) if len(rpe) else None,
        "ground_truth_displacement_m": float(np.linalg.norm(ref_local[-1, :2])),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--rtabmap-pid", type=int, help="Sample CPU and memory for this local PID")
    args = parser.parse_args()
    if not os.getenv("GZ_PARTITION"):
        parser.error("Set GZ_PARTITION to the running, isolated Gazebo validation simulation.")

    def gz_publish(topic, msg_type, payload):
        subprocess.run(["gz", "topic", "-t", topic, "-m", f"gz.msgs.{msg_type}", "-p", payload],
                       check=True, timeout=6, capture_output=True)

    true_path, estimated_path, updates = [], [], []
    sim = [None]
    advanced_at = [None]
    joints = {}
    results = {}

    def clock_update(message):
        stamp = message.clock.sec + 1e-9 * message.clock.nanosec
        if sim[0] != stamp:
            sim[0] = stamp
            advanced_at[0] = time.monotonic()

    def truth_update(message):
        for transform in message.transforms:
            if transform.child_frame_id.split("::")[-1] == "booster_rgbd_rig":
                stamp = transform.header.stamp
                true_path.append([stamp.sec + stamp.nanosec * 1e-9, *coordinates(transform.transform)])

    def joint_update(message):
        joints.update(zip(message.name, message.position, strict=True))

    def read_estimate():
        try:
            tf = buffer.lookup_transform("map", "base_footprint", Time())
            stamp = tf.header.stamp
            seconds = stamp.sec + stamp.nanosec * 1e-9
            if not estimated_path or seconds > estimated_path[-1][0] + 0.095:
                estimated_path.append([seconds, *coordinates(tf.transform)])
        except TransformException:
            pass

    def step(duration):
        limit = sim[0] + duration
        deadline = time.monotonic() + max(25., 6. * duration)
        while sim[0] < limit:
            now = time.monotonic()
            if now - advanced_at[0] > 8.0:
                raise RuntimeError(
                    f"ROS /clock last advanced to {sim[0]:.3f}s over 8s ago. "
                    "Check that Gazebo is playing and the slam_clock_bridge is running."
                )
            if now >= deadline:
                raise RuntimeError("Gazebo clock is advancing too slowly to complete this benchmark step.")
            rclpy.spin_once(node, timeout_sec=0.04)
            read_estimate()

    def velocity(x, yaw):
        gz_publish("/booster_corridor/cmd_vel", "Twist", f"linear: {{x: {x}}} angular: {{z: {yaw}}}")

    with rclpy.init(args=[]):
        node = rclpy.create_node("benchmark_booster_t2_slam")
        buffer = Buffer()
        listener = TransformListener(buffer, node)
        node.create_subscription(Clock, "/clock", clock_update, qos_profile_sensor_data)
        node.create_subscription(TFMessage, "/booster_rgbd/ground_truth", truth_update, qos_profile_sensor_data)
        node.create_subscription(JointState, "/joint_states", joint_update, qos_profile_sensor_data)
        node.create_subscription(Info, "/rtabmap/info", lambda msg: updates.append(
            msg.header.stamp.sec + 1e-9 * msg.header.stamp.nanosec), qos_profile_sensor_data)
        started = False
        try:
            deadline = time.monotonic() + 25.
            while sim[0] is None and time.monotonic() < deadline:
                rclpy.spin_once(node, timeout_sec=0.2)
            if sim[0] is None:
                raise RuntimeError(
                    "No ROS /clock samples in 25s. Verify both shells use the same "
                    "ROS_DOMAIN_ID and that the Gazebo SLAM launch is running."
                )
            started = True
            step(2)
            start = true_path[-1] if true_path else None
            step(2)
            results["stationary_ground_truth_xy_drift_m"] = (
                float(np.linalg.norm(np.subtract(true_path[-1][1:3], start[1:3]))) if start else None)
            for joint, target in (("aa_head_yaw_joint", 0.40), ("head_pitch_joint", -0.20)):
                initial = buffer.lookup_transform("base_footprint", "head_booster_stereo_rgb_link", Time())
                gz_publish(f"/slam_validation/head/{joint}", "Double", f"data: {target}")
                step(2)
                moved = buffer.lookup_transform("base_footprint", "head_booster_stereo_rgb_link", Time())
                q0, q1 = initial.transform.rotation, moved.transform.rotation
                dot = q0.x*q1.x + q0.y*q1.y + q0.z*q1.z + q0.w*q1.w
                results[joint] = {"measured_rad": joints.get(joint),
                                  "camera_tf_change_rad": 2*math.acos(min(1., abs(dot)))}
                gz_publish(f"/slam_validation/head/{joint}", "Double", "data: 0")
                step(1)
            for index in range(4):
                before = true_path[-1] if true_path else None
                velocity(0.26, 0.)
                step(3)
                velocity(0., 0.)
                step(0.45)
                straight = true_path[-1] if true_path else None
                velocity(0., 0.65)
                step(math.pi / (2 * 0.65))
                velocity(0., 0.)
                step(0.45)
                turned = true_path[-1] if true_path else None
                if index == 0 and before and straight and turned:
                    results["first_straight_xy_m"] = float(np.linalg.norm(np.subtract(straight[1:3], before[1:3])))
                    results["first_turn_rad"] = float(wrap(turned[3] - straight[3]))
            step(3)
        finally:
            try:
                if started:
                    velocity(0., 0.)
            finally:
                del listener
                node.destroy_node()
    results["trajectory"] = errors(true_path, estimated_path)
    results["recorded_ground_truth_samples"] = len(true_path)
    results["recorded_estimate_samples"] = len(estimated_path)
    results["rtabmap_updates_hz"] = (len(updates)-1)/(updates[-1]-updates[0]) if len(updates)>1 else None
    if args.rtabmap_pid:
        ps = subprocess.run(["ps", "-p", str(args.rtabmap_pid), "-o", "pcpu=,rss="],
                            capture_output=True, text=True, check=True, timeout=3)
        cpu, rss = map(float, ps.stdout.split())
        results["rtabmap_cpu_percent_process_average"] = cpu
        results["rtabmap_rss_mib"] = rss / 1024
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
