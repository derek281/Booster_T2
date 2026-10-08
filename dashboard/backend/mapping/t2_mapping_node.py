"""The Booster T2's inputs for RTAB-Map, and the mapping status for the dashboard.

Runs inside the mapping launch (``python3 -m mapping.t2_mapping_node``), in
the namespace of the RTAB-Map nodes (``/booster_t2/mapping``). Reads only:

* inputs: publishes ``imu`` for RTAB-Map (the robot's ``/imu/data`` relayed, or
  ``/low_state``'s IMU converted when the robot has none), and the TF RTAB-Map
  needs and the robot's ``/tf`` lacks (``mapping.planning.plan_tf``): the
  ground frame, the head joints, the head camera mount, and the visual
  odometry (odom <- ground);
* status: ``status`` (std_msgs/String, JSON, 2 Hz) with the inputs, the TF
  decisions, odometry, SLAM statistics, the robot's pose in the map and the
  optimised trajectory, so the dashboard reads one small topic.

Nothing is published before the camera's clock and the robot's /tf have been
observed for ``plan_wait_s`` (RTAB-Map's odometry waits for the IMU).
``/low_state`` (up to 500 Hz on the robot) is received serialised and only the
samples published (``rate_hz``) are decoded.
"""

from __future__ import annotations

import json
import math
import sys
import time
from collections import deque
from pathlib import Path as FsPath
from typing import Any, Optional

import rclpy
import rclpy.executors
import tf2_ros
from builtin_interfaces.msg import Time as TimeMsg
from geometry_msgs.msg import TransformStamped
from nav_msgs.msg import Odometry, Path
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy, qos_profile_sensor_data
from rclpy.serialization import deserialize_message
from rclpy.time import Time
from sensor_msgs.msg import CameraInfo, Imu
from std_msgs.msg import String
from tf2_msgs.msg import TFMessage

from mapping.kinematics import (
    BODY_LINK,
    CAMERA_LINK,
    DEFAULT_URDF,
    HEAD_PITCH_LINK,
    HEAD_YAW_LINK,
    T2Kinematics,
    Transform,
    quaternion_matrix,
    rpy_matrix,
    yaw_of,
)
from mapping.planning import ClockMap, TfPlan, imu_frame_for, plan_tf

PATH_POINTS_MAX = 1500
RATE_WINDOW_S = 2.0
# Robot IMU messages needed in the planning window to use the robot's /imu/data.
ROBOT_IMU_MIN = 5
IDENTITY_COV = [0.01, 0.0, 0.0, 0.0, 0.01, 0.0, 0.0, 0.0, 0.01]
ACC_COV = [0.1, 0.0, 0.0, 0.0, 0.1, 0.0, 0.0, 0.0, 0.1]


class Rate:
    """Messages per second over the last ``RATE_WINDOW_S`` (monotonic times)."""

    def __init__(self) -> None:
        self.times: deque[float] = deque()
        self.last: Optional[float] = None

    def tick(self, now: float) -> None:
        self.last = now
        self.times.append(now)
        while self.times and now - self.times[0] > RATE_WINDOW_S:
            self.times.popleft()

    def hz(self, now: float) -> Optional[float]:
        if self.last is None:
            return None
        return round(sum(1 for t in self.times if now - t <= RATE_WINDOW_S) / RATE_WINDOW_S, 1)

    def age(self, now: float) -> Optional[float]:
        return None if self.last is None else round(now - self.last, 2)


def stamp_msg(seconds: float) -> TimeMsg:
    sec = math.floor(seconds)
    return TimeMsg(sec=int(sec), nanosec=min(999_999_999, int((seconds - sec) * 1e9)))


def stamp_s(stamp: Any) -> float:
    return stamp.sec + stamp.nanosec * 1e-9


def tf_msg(parent: str, child: str, t: Transform, stamp: TimeMsg) -> TransformStamped:
    m = TransformStamped()
    m.header.stamp = stamp
    m.header.frame_id = parent
    m.child_frame_id = child
    m.transform.translation.x, m.transform.translation.y, m.transform.translation.z = t.translation
    m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.w = t.quaternion
    return m


def from_tf(m: Any) -> Transform:
    q, p = m.rotation, m.translation
    return Transform(quaternion_matrix(q.x, q.y, q.z, q.w), (p.x, p.y, p.z))


def finite(*values: float) -> bool:
    return all(math.isfinite(v) for v in values)


def r(value: Optional[float], digits: int = 3) -> Optional[float]:
    return None if value is None or not math.isfinite(value) else round(value, digits)


def _int(value: Optional[float]) -> Optional[int]:
    return None if value is None or not math.isfinite(value) else int(value)


class T2MappingNode(Node):
    def __init__(self) -> None:
        super().__init__("t2_mapping")
        p = self.declare_parameter
        self.camera_info_topic = p("camera_info_topic", "").value
        self.low_state_topic = p("low_state_topic", "/low_state").value
        self.robot_imu_topic = p("robot_imu_topic", "/imu/data").value
        self.imu_source_param = p("imu_source", "auto").value  # auto | robot | low_state
        self.body = p("body_frame", BODY_LINK).value
        self.ground = p("ground_frame", "t2_ground").value
        self.odom_frame = p("odom_frame", "t2_vo_odom").value
        self.map_frame = p("map_frame", "map").value
        self.rate_hz = float(p("rate_hz", 50.0).value)
        self.plan_wait_s = float(p("plan_wait_s", 3.0).value)
        self.kin = T2Kinematics(FsPath(p("urdf_path", str(DEFAULT_URDF)).value))

        # Arrival times are monotonic (the wall clock can step); ROS stamps are robot time.
        self.clock = ClockMap()
        self.started = time.monotonic()
        self.errors: list[str] = []
        # child -> parent of every transform other nodes (the robot, RTAB-Map) publish.
        self.others: dict[str, str] = {}
        self.own: set[str] = set()
        self.plan: Optional[TfPlan] = None
        self.imu_source: Optional[str] = None  # "robot" | "low_state" once decided
        self.imu_frame = self.body
        self.imu_warning: Optional[str] = None
        self.camera: dict[str, Any] = {}
        self.first_camera: Optional[float] = None
        self.rates = {k: Rate() for k in ("camera_info", "low_state", "robot_imu", "imu_out", "odom", "odom_info", "info")}
        self.robot_imu_valid = 0
        self.robot_imu_frame = ""
        self.last_pub = 0.0
        self.body_state: dict[str, Any] = {}
        self.odom: Optional[tuple[str, Transform, bool]] = None
        self.map_to_odom: Optional[Transform] = None
        self.odom_info: dict[str, Any] = {}
        self.lost_events = 0
        self.was_lost = False
        self.slam: dict[str, Any] = {}
        self.loop_closures = 0
        self.proximity = 0
        self.path: list[list[float]] = []

        # Fed from the /tf subscriptions until the plan is made (no Python TransformListener at run time).
        self.tf_buffer: Optional[tf2_ros.Buffer] = tf2_ros.Buffer()
        self.tf_pub = tf2_ros.TransformBroadcaster(self)
        self.static_pub = tf2_ros.StaticTransformBroadcaster(self)

        sensor = qos_profile_sensor_data
        latched = QoSProfile(depth=100, history=HistoryPolicy.KEEP_LAST, reliability=ReliabilityPolicy.RELIABLE,
                             durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.create_subscription(TFMessage, "/tf", lambda m: self.on_tf(m, False), QoSProfile(depth=100))
        self.create_subscription(TFMessage, "/tf_static", lambda m: self.on_tf(m, True), latched)
        if self.camera_info_topic:
            self.create_subscription(CameraInfo, self.camera_info_topic, self.on_camera_info, sensor)
        else:
            self.errors.append("No camera_info topic was given")
        self.create_subscription(Imu, self.robot_imu_topic, self.on_robot_imu, sensor)
        self.low_state_type: Any = None
        try:
            from booster_interface.msg import LowState  # the robot's state (ros2_ws/install must be sourced)

            self.low_state_type = LowState
            self.create_subscription(LowState, self.low_state_topic, self.on_low_state, sensor, raw=True)
        except ImportError as exc:
            self.errors.append(f"booster_interface not importable ({exc}): no IMU or joints from {self.low_state_topic}")

        from rtabmap_msgs.msg import Info, OdomInfo

        self.create_subscription(Odometry, "odom", self.on_odom, 10)
        self.create_subscription(OdomInfo, "odom_info_lite", self.on_odom_info, 10)
        self.create_subscription(Info, "info", self.on_info, 10)
        self.create_subscription(Path, "mapPath", self.on_path, QoSProfile(depth=1, reliability=ReliabilityPolicy.RELIABLE))

        self.imu_pub = self.create_publisher(Imu, "imu", 50)
        self.status_pub = self.create_publisher(String, "status", 1)
        self.create_timer(0.1, self.tick)
        self.create_timer(1.0 / max(0.5, float(p("status_hz", 2.0).value)), self.publish_status)

    # ---- inputs ----------------------------------------------------------------------------

    def on_tf(self, msg: TFMessage, static: bool) -> None:
        for t in msg.transforms:
            child, parent = t.child_frame_id.lstrip("/"), t.header.frame_id.lstrip("/")
            if child == self.odom_frame and parent == self.map_frame:
                self.map_to_odom = from_tf(t.transform)
            if not child or child in self.own:
                continue
            self.others[child] = parent
            if self.tf_buffer is not None:
                if static:
                    self.tf_buffer.set_transform_static(t, "robot")
                else:
                    self.tf_buffer.set_transform(t, "robot")

    def on_camera_info(self, msg: CameraInfo) -> None:
        now = time.monotonic()
        self.clock.observe(stamp_s(msg.header.stamp), now)
        self.rates["camera_info"].tick(now)
        self.camera = {"frame": msg.header.frame_id.lstrip("/"), "width": int(msg.width), "height": int(msg.height)}
        if self.first_camera is None:
            self.first_camera = now

    def on_robot_imu(self, msg: Imu) -> None:
        now = time.monotonic()
        self.rates["robot_imu"].tick(now)
        self.robot_imu_frame = msg.header.frame_id.lstrip("/")
        q = msg.orientation
        if msg.orientation_covariance[0] >= 0.0 and finite(q.x, q.y, q.z, q.w) and (q.x or q.y or q.z or q.w):
            self.robot_imu_valid += 1
        if self.imu_source == "robot":
            msg.header.frame_id = self.imu_frame
            self.imu_pub.publish(msg)
            self.rates["imu_out"].tick(now)

    def on_low_state(self, data: bytes) -> None:
        now = time.monotonic()
        self.rates["low_state"].tick(now)
        if now - self.last_pub < 0.9 / self.rate_hz:  # a little early is fine: the robot's rate jitters
            return
        self.last_pub = now
        msg = deserialize_message(data, self.low_state_type)
        imu = msg.imu_state
        rpy, gyro, acc = [float(v) for v in imu.rpy], [float(v) for v in imu.gyro], [float(v) for v in imu.acc]
        if not finite(*rpy):
            return
        motors = list(msg.motor_state_serial) or list(msg.motor_state_parallel)
        angles = self.kin.angles([float(m.q) for m in motors])
        roll, pitch = rpy[0], rpy[1]
        self.body_state = {"roll": roll, "pitch": pitch, "angles": angles, "joints": len(motors),
                           "height": self.kin.height(angles, roll, pitch)}
        stamp = self.clock.robot_time(now)
        if self.plan is None or stamp is None:
            return
        st = stamp_msg(stamp)
        ground = self.kin.ground(angles, roll, pitch)
        links = [tf_msg(self.ground, self.body, ground.inverse(), st) if self.plan.ground_parent
                 else tf_msg(self.body, self.ground, ground, st)]
        if self.plan.head_joints:
            links += [tf_msg(link.parent, link.child, link.transform, st) for link in self.kin.head_links(angles)]
        self.tf_pub.sendTransform(links)
        if self.imu_source == "low_state" and finite(*gyro, *acc):
            out = Imu()
            out.header.stamp = st
            out.header.frame_id = self.body
            q = Transform(rpy_matrix(roll, pitch, rpy[2])).quaternion
            out.orientation.x, out.orientation.y, out.orientation.z, out.orientation.w = q
            out.angular_velocity.x, out.angular_velocity.y, out.angular_velocity.z = gyro
            out.linear_acceleration.x, out.linear_acceleration.y, out.linear_acceleration.z = acc
            out.orientation_covariance = IDENTITY_COV
            out.angular_velocity_covariance = IDENTITY_COV
            out.linear_acceleration_covariance = ACC_COV
            self.imu_pub.publish(out)
            self.rates["imu_out"].tick(now)

    # ---- the TF plan -------------------------------------------------------------------------

    def tick(self) -> None:
        if self.plan is not None or self.first_camera is None or time.monotonic() - self.first_camera < self.plan_wait_s:
            return
        plan = plan_tf(self.others, self.camera.get("frame") or CAMERA_LINK, self.body)
        statics: list[TransformStamped] = []
        zero = stamp_msg(0.0)
        if plan.camera_mount:
            mount = self.kin.camera_link()
            statics.append(tf_msg(mount.parent, mount.child, mount.transform, zero))
        if plan.bridge == "identity":
            statics.append(tf_msg(CAMERA_LINK, plan.bridge_child, Transform(), zero))
        elif plan.bridge == "invert":
            try:
                t = self.tf_buffer.lookup_transform(plan.bridge_child, plan.camera_frame, Time())  # type: ignore[union-attr]
            except tf2_ros.TransformException:
                return  # the robot's camera transforms are not in the buffer yet: try again
            statics.append(tf_msg(CAMERA_LINK, plan.bridge_child, from_tf(t.transform).inverse(), zero))
        source = self.imu_source_param
        if source == "auto":
            source = "robot" if self.robot_imu_valid >= ROBOT_IMU_MIN else "low_state"
        if source == "robot":
            self.imu_frame, self.imu_warning = imu_frame_for(self.others, self.robot_imu_frame, self.body)
        self.own = {self.ground} | {m.child_frame_id for m in statics}
        if plan.ground_parent:
            self.own.add(self.body)
        if plan.head_joints:
            self.own |= {HEAD_YAW_LINK, HEAD_PITCH_LINK}
        for child in self.own:
            self.others.pop(child, None)
        if statics:
            self.static_pub.sendTransform(statics)
        self.imu_source = source
        self.plan = plan
        self.tf_buffer = None
        self.get_logger().info(f"TF plan: {plan.detail}; IMU from {source} ({self.imu_frame})")
        for warning in plan.warnings + ([self.imu_warning] if self.imu_warning else []):
            self.get_logger().warning(warning)

    # ---- monitor ---------------------------------------------------------------------------

    def on_odom(self, msg: Odometry) -> None:
        self.rates["odom"].tick(time.monotonic())
        lost = msg.pose.covariance[0] >= 9999.0
        o, q = msg.pose.pose.position, msg.pose.pose.orientation
        pose = Transform(quaternion_matrix(q.x, q.y, q.z, q.w), (o.x, o.y, o.z))
        self.odom = (msg.header.frame_id or self.odom_frame, pose, lost)
        if not lost and self.plan is not None and self.plan.ground_parent:
            # The visual odometry as TF (odom <- ground): rgbd_odometry does not publish it, the robot may own the frames.
            self.tf_pub.sendTransform([tf_msg(msg.header.frame_id or self.odom_frame, self.ground, pose, msg.header.stamp)])

    def on_odom_info(self, msg: Any) -> None:
        self.rates["odom_info"].tick(time.monotonic())
        lost = bool(msg.lost)
        if lost and not self.was_lost:
            self.lost_events += 1
        self.was_lost = lost
        self.odom_info = {"lost": lost, "inliers": int(msg.inliers), "matches": int(msg.matches), "features": int(msg.features),
                          "time_ms": r(float(msg.time_estimation) * 1000.0, 1)}

    def on_info(self, msg: Any) -> None:
        self.rates["info"].tick(time.monotonic())
        stats = dict(zip(msg.stats_keys, msg.stats_values))
        if msg.loop_closure_id > 0:
            self.loop_closures += 1
        if msg.proximity_detection_id > 0:
            self.proximity += 1
        self.slam = {
            "node_id": int(msg.ref_id),
            "last_loop_id": int(msg.loop_closure_id) if msg.loop_closure_id > 0 else self.slam.get("last_loop_id"),
            "working_memory": _int(stats.get("Memory/Working_memory_size/")),
            "local_graph": _int(stats.get("Memory/Local_graph_size/")),
            "time_ms": r(stats.get("RtabmapROS/TimeTotal/ms", stats.get("Timing/Total/ms")), 1),
        }

    def on_path(self, msg: Path) -> None:
        points = [[round(ps.pose.position.x, 3), round(ps.pose.position.y, 3)] for ps in msg.poses]
        if len(points) > PATH_POINTS_MAX:
            step = math.ceil(len(points) / PATH_POINTS_MAX)
            points = points[::step] + [points[-1]]
        self.path = points

    def pose(self) -> Optional[dict[str, Any]]:
        if self.odom is None or self.odom[2]:
            return None
        frame, odom_pose, _ = self.odom
        if self.map_to_odom is not None:
            pose, in_frame = self.map_to_odom * odom_pose, self.map_frame
        else:
            pose, in_frame = odom_pose, frame
        x, y, z = pose.translation
        return {"frame": in_frame, "x": r(x), "y": r(y), "z": r(z), "yaw": r(yaw_of(pose.rotation), 4)}

    def publish_status(self) -> None:
        now = time.monotonic()
        wall_minus_mono = time.time() - now
        rates = self.rates
        cam = self.camera
        plan = self.plan
        state = self.body_state
        angles = state.get("angles", {})
        status = {
            "stamp": now + wall_minus_mono,
            "uptime_s": round(now - self.started, 1),
            "errors": self.errors,
            "camera_info": {"topic": self.camera_info_topic, "frame": cam.get("frame"), "width": cam.get("width"), "height": cam.get("height"),
                            "rate_hz": rates["camera_info"].hz(now), "age_s": rates["camera_info"].age(now)},
            "low_state": {"topic": self.low_state_topic, "rate_hz": rates["low_state"].hz(now), "age_s": rates["low_state"].age(now),
                          "joints": state.get("joints")},
            "imu": {"source": self.imu_source, "robot_topic": self.robot_imu_topic, "frame": self.imu_frame if self.imu_source else None,
                    "robot_rate_hz": rates["robot_imu"].hz(now), "rate_hz": rates["imu_out"].hz(now), "age_s": rates["imu_out"].age(now),
                    "warning": self.imu_warning},
            "clock": {"mode": self.clock.mode(wall_minus_mono), "offset_s": r(self.clock.wall_offset_s(wall_minus_mono), 3)},
            "tf": None if plan is None else {"camera_frame": plan.camera_frame, "ground_parent": plan.ground_parent,
                                             "head_joints": plan.head_joints, "camera_mount": plan.camera_mount,
                                             "bridge": plan.bridge, "detail": plan.detail, "warnings": plan.warnings},
            "body": {"height_m": r(state.get("height")), "roll": r(state.get("roll")), "pitch": r(state.get("pitch")),
                     "head_yaw": r(angles.get(self.kin.head_yaw.name)), "head_pitch": r(angles.get(self.kin.head_pitch.name))},
            "odometry": {**self.odom_info, "rate_hz": rates["odom_info"].hz(now), "age_s": rates["odom_info"].age(now),
                         "lost_events": self.lost_events},
            "slam": {**self.slam, "rate_hz": rates["info"].hz(now), "age_s": rates["info"].age(now), "loop_closures": self.loop_closures,
                     "proximity_links": self.proximity},
            "pose": self.pose(),
            "path": self.path,
        }
        self.status_pub.publish(String(data=json.dumps(status, separators=(",", ":"))))


def main(argv: Optional[list[str]] = None) -> int:
    rclpy.init(args=argv if argv is not None else sys.argv)
    node = T2MappingNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
    return 0


if __name__ == "__main__":
    sys.exit(main())
