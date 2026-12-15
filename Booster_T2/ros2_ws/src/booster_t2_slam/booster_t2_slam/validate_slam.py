"""Bounded, receive-only checks for the Booster T2 RTAB-Map ROS graph."""

import argparse
from collections import defaultdict
from importlib.metadata import PackageNotFoundError, version
import math
from pathlib import Path
import platform
import subprocess
import time

from ament_index_python.packages import PackageNotFoundError as RosPackageNotFound
from ament_index_python.packages import get_package_prefix
from geometry_msgs.msg import PoseWithCovarianceStamped
from nav_msgs.msg import OccupancyGrid, Odometry
import numpy as np
import rclpy
from rclpy.parameter import Parameter
from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data
from rclpy.time import Time
from rosgraph_msgs.msg import Clock
from rtabmap_msgs.msg import Info, MapData, MapGraph
from sensor_msgs.msg import CameraInfo, Image, Imu, JointState, PointCloud2
from sensor_msgs_py import point_cloud2
from tf2_msgs.msg import TFMessage
from tf2_ros import Buffer, TransformException, TransformListener


OUTPUTS = (
    ("map", OccupancyGrid), ("cloud_map", PointCloud2), ("localization_pose", PoseWithCovarianceStamped),
    ("mapGraph", MapGraph), ("mapData", MapData), ("info", Info),
)


def stamp(msg):
    return msg.header.stamp.sec + 1e-9 * msg.header.stamp.nanosec


def image_depth(msg):
    encodings = {"32FC1": ("f4", 1.), "16UC1": ("u2", 0.001), "mono16": ("u2", 0.001)}
    if msg.encoding not in encodings:
        return None
    kind, scale = encodings[msg.encoding]
    dtype = np.dtype((">" if msg.is_bigendian else "<") + kind)
    if msg.step < msg.width * dtype.itemsize or len(msg.data) < msg.step * msg.height:
        return None
    pixels = np.ndarray((msg.height, msg.width), dtype=dtype, buffer=msg.data,
                        strides=(msg.step, dtype.itemsize))
    values = pixels[np.isfinite(pixels) & (pixels > 0)]
    return (values.size, float(np.median(values) * scale)) if values.size else (0, math.nan)


class Checks:
    def __init__(self):
        self.failures = 0

    def report(self, status, message):
        print(f"[{status}] {message}", flush=True)
        self.failures += status == "FAIL"

    def verify(self, condition, message):
        self.report("PASS" if condition else "FAIL", message)


def environment(checks, simulation):
    os_info = platform.freedesktop_os_release()
    checks.report("PASS" if os_info.get("VERSION_ID") == "24.04" else "WARN",
                  f"{os_info.get('PRETTY_NAME', 'Unknown OS')}; {platform.machine()}; Python {platform.python_version()}")
    import os
    checks.verify(os.environ.get("ROS_DISTRO") == "kilted", "ROS_DISTRO=kilted")
    for package in ("booster_t2_slam", "rtabmap_slam", "rtabmap_launch",
                    *(("ros_gz_bridge", "robot_state_publisher") if simulation else ())):
        try:
            checks.report("PASS", f"{package}: {get_package_prefix(package)}")
        except RosPackageNotFound:
            checks.report("FAIL", f"{package} unavailable")
    if simulation:
        try:
            gz = subprocess.run(["gz", "sim", "--versions"], capture_output=True, text=True, timeout=8)
            checks.verify(gz.returncode == 0, f"Gazebo Sim version: {gz.stdout.strip()}")
        except (OSError, subprocess.TimeoutExpired) as exc:
            checks.report("FAIL", f"Gazebo Sim version unavailable: {exc}")
    for package in ("boosteros", "booster_robotics_sdk_python"):
        try:
            checks.report("PASS", f"{package} {version(package)}")
        except PackageNotFoundError:
            checks.report("NOT TESTED", f"{package} unavailable in this Python environment; standard ROS inputs used")


def inspect_samples(checks, latest, counts, timestamps, topics, outputs, args):
    for label, topic, _, required in (*topics, *outputs):
        count = counts[label]
        samples = timestamps[label]
        period = samples[-1] - samples[0] if len(samples) > 1 else 0.
        hz = f", {(len(samples)-1)/period:.2f} Hz by stamp" if period > 0 else ""
        if count:
            checks.report("PASS", f"{label}: {count} samples on {topic}{hz}")
            if any(b < a for a, b in zip(samples, samples[1:])):
                checks.report("FAIL", f"{label}: timestamps moved backwards")
        else:
            checks.report("FAIL" if required else "NOT TESTED", f"{label}: no samples from {topic}")

    rgb, depth, info = (latest.get(name) for name in ("RGB", "depth", "camera_info"))
    if all(msg is not None for msg in (rgb, depth, info)):
        checks.verify(rgb.width > 0 and rgb.height > 0 and rgb.encoding in ("rgb8", "bgr8", "mono8", "rgba8", "bgra8"),
                      f"RGB encoding {rgb.encoding}, {rgb.width} × {rgb.height}")
        checks.verify((rgb.width, rgb.height) == (depth.width, depth.height) == (info.width, info.height),
                      f"Image and calibration dimensions agree ({rgb.width} × {rgb.height})")
        checks.verify(all(math.isfinite(x) for x in info.k) and min(info.k[0], info.k[4]) > 0
                      and 0 <= info.k[2] < info.width and 0 <= info.k[5] < info.height,
                      f"Calibration intrinsics fx={info.k[0]:.2f}, fy={info.k[4]:.2f}, frame={info.header.frame_id}")
        valid = image_depth(depth)
        checks.verify(valid is not None and valid[0] > 0,
                      f"Depth encoding {depth.encoding}, valid pixels and median meters: {valid}")
        if args.simulation:
            checks.verify({rgb.header.frame_id, depth.header.frame_id, info.header.frame_id} == {args.camera_frame},
                          f"Gazebo uses the configured optical frame {args.camera_frame} for all camera data")
        skews = [min(abs(t - other) for other in timestamps["depth"]) for t in timestamps["RGB"]]
        calib_skews = [min(abs(t - other) for other in timestamps["camera_info"]) for t in timestamps["RGB"]]
        p90 = max(float(np.percentile(skews, 90)), float(np.percentile(calib_skews, 90)))
        checks.verify(p90 <= args.max_skew, f"RGB/depth/calibration stamp skew p90 ≤ {args.max_skew}s ({p90:.6f}s)")

    if "odom" in latest:
        pose = latest["odom"]
        xyz = pose.pose.pose.position
        checks.verify(all(map(math.isfinite, (xyz.x, xyz.y, xyz.z))) and
                      pose.header.frame_id == args.odom_frame and pose.child_frame_id == args.base_frame,
                      f"Finite odometry with frames {pose.header.frame_id} → {pose.child_frame_id}")
    if "map" in latest:
        data = np.asarray(latest["map"].data)
        checks.verify(np.count_nonzero(data == 0) > 0 and np.count_nonzero(data >= 50) > 0,
                      f"Occupancy has {np.count_nonzero(data == 0)} free and {np.count_nonzero(data >= 50)} occupied cells")
    if "cloud_map" in latest:
        cloud = latest["cloud_map"]
        points = point_cloud2.read_points_numpy(cloud, field_names=("x", "y", "z"), skip_nans=True)
        valid_points = int(np.count_nonzero(np.isfinite(points).all(axis=1)))
        checks.verify(valid_points > 0 and cloud.header.frame_id == args.map_frame,
                      f"3D map has {valid_points} finite points in {cloud.header.frame_id}")
    if "info" in latest:
        checks.verify(counts["info"] >= 2, "RTAB-Map processed multiple synchronized observations")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--simulation", action="store_true")
    parser.add_argument("--seconds", type=float, default=12)
    parser.add_argument("--max-skew", type=float, default=0.05)
    for flag, value in (
        ("rgb-topic", "/boostercamera/head/rgb"), ("depth-topic", "/boostercamera/head/depth"),
        ("camera-info-topic", "/boostercamera/head/rgb/camera_info"), ("odom-topic", "/odom"),
        ("imu-topic", "/imu/data"), ("joint-states-topic", "/joint_states"),
        ("map-frame", "map"), ("base-frame", "base_footprint"),
        ("camera-frame", "head_booster_stereo_rgb_link"), ("namespace", "/rtabmap"),
    ):
        parser.add_argument(f"--{flag}", default=value)
    parser.add_argument("--odom-frame", help="Parent frame in the odometry message")
    parser.add_argument("--tf-odom-frame", help="Parent of the base in the mapping TF tree")
    parser.add_argument("--database", type=Path, help="Check a saved database file after orderly shutdown")
    args = parser.parse_args()
    if not math.isfinite(args.seconds) or args.seconds <= 0 or args.max_skew < 0:
        parser.error("Provide a positive sample duration and nonnegative maximum skew")
    args.tf_odom_frame = args.tf_odom_frame or args.odom_frame or ("gazebo_cart_odom" if args.simulation else "odom")
    args.odom_frame = args.odom_frame or ("wheel_odom" if args.simulation else "odom")
    checks = Checks()
    environment(checks, args.simulation)
    topics = (
        ("RGB", args.rgb_topic, Image, True), ("depth", args.depth_topic, Image, True),
        ("camera_info", args.camera_info_topic, CameraInfo, True), ("odom", args.odom_topic, Odometry, True),
        ("IMU", args.imu_topic, Imu, args.simulation),
        ("joint_states", args.joint_states_topic, JointState, args.simulation),
        *((("clock", "/clock", Clock, True),) if args.simulation else ()),
    )
    outputs = tuple((label, f"{args.namespace.rstrip('/')}/{label}", cls,
                     label in ("map", "cloud_map", "info")) for label, cls in OUTPUTS)
    latest = {}
    counts = defaultdict(int)
    timestamps = defaultdict(list)
    owners = defaultdict(set)

    def receive(label):
        def callback(msg):
            latest[label] = msg
            counts[label] += 1
            if hasattr(msg, "header"):
                timestamps[label].append(stamp(msg))
            elif label == "clock":
                timestamps[label].append(msg.clock.sec + 1e-9 * msg.clock.nanosec)
        return callback

    def tf_receiver(topic):
        def callback(msg, info):
            for transform in msg.transforms:
                owners[(transform.header.frame_id, transform.child_frame_id)].add(
                    (topic, repr(info["publisher_gid"])))
        return callback

    with rclpy.init(args=[]):
        node = rclpy.create_node("validate_booster_slam", parameter_overrides=[Parameter("use_sim_time", value=args.simulation)])
        tf = Buffer()
        listener = TransformListener(tf, node)
        durable = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        for label, topic, cls, _ in (*topics, *outputs):
            node.create_subscription(cls, topic, receive(label), durable if label in ("map", "cloud_map", "mapGraph") else qos_profile_sensor_data)
        node.create_subscription(TFMessage, "/tf", tf_receiver("/tf"), QoSProfile(depth=100))
        node.create_subscription(TFMessage, "/tf_static", tf_receiver("/tf_static"), durable)

        try:
            deadline = time.monotonic() + args.seconds
            while time.monotonic() < deadline:
                rclpy.spin_once(node, timeout_sec=min(0.2, max(0., deadline - time.monotonic())))
            for label, topic, cls, required in (*topics, *outputs):
                publishers = node.get_publishers_info_by_topic(topic)
                expected_type = f"{cls.__module__.split('.')[0]}/msg/{cls.__name__}"
                if publishers:
                    listed = ", ".join(f"{item.topic_type} ({item.qos_profile.reliability.name}, "
                                       f"{item.qos_profile.durability.name})" for item in publishers)
                    checks.verify(any(item.topic_type == expected_type for item in publishers),
                                  f"{topic}: {len(publishers)} publishers, {listed}")
                else:
                    checks.report("FAIL" if required else "NOT TESTED", f"{topic}: no publisher discovered")
            inspect_samples(checks, latest, counts, timestamps, topics, outputs, args)
            for parent, child in ((args.base_frame, args.camera_frame), (args.tf_odom_frame, args.base_frame),
                                  (args.map_frame, args.tf_odom_frame)):
                try:
                    transform = tf.lookup_transform(parent, child, Time()).transform
                    q = transform.rotation
                    checks.verify(abs(math.sqrt(q.x*q.x + q.y*q.y + q.z*q.z + q.w*q.w) - 1.) < 1e-3,
                                  f"Valid TF {parent} → {child}")
                except TransformException as exc:
                    checks.report("FAIL", f"Missing TF {parent} → {child}: {exc}")
            for edge in ((args.tf_odom_frame, args.base_frame), (args.map_frame, args.tf_odom_frame)):
                checks.verify(len(owners[edge]) == 1, f"{edge[0]} → {edge[1]} has {len(owners[edge])} observed TF writers")
            graph = node.get_node_names_and_namespaces()
            checks.verify(graph.count(("rtabmap", args.namespace)) == 1,
                          f"Exactly one RTAB-Map SLAM node in {args.namespace}")
            scans = [topic for topic, _ in node.get_subscriber_names_and_types_by_node("rtabmap", args.namespace)
                     if topic.endswith(("/scan", "/scan_cloud"))]
            checks.verify(not scans, f"No RTAB-Map LiDAR subscriptions ({scans})")
        finally:
            del listener
            node.destroy_node()
    if args.database:
        from sqlite3 import connect
        try:
            with connect(f"{args.database.resolve().as_uri()}?mode=ro", uri=True) as db:
                checks.verify(db.execute("PRAGMA quick_check").fetchone()[0] == "ok" and
                              db.execute("SELECT count(*) FROM Node").fetchone()[0] > 0,
                              f"Readable saved database with graph nodes: {args.database}")
        except Exception as exc:
            checks.report("FAIL", f"Could not check saved database: {exc}")
    return 1 if checks.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
