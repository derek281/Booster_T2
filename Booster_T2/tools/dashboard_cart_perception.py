"""Project dashboard detector boxes through their matching RGB-D frame."""

from collections import OrderedDict, deque
import json
from pathlib import Path
import socket
import sys

from cv_bridge import CvBridge
from message_filters import ApproximateTimeSynchronizer, Subscriber, TimeSynchronizer
import numpy as np
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from scipy.spatial.transform import Rotation
from sensor_msgs.msg import CameraInfo, Image
from tf2_ros import Buffer, TransformException, TransformListener


class CartPerception(Node):
    def __init__(self, receiver, output, archive):
        super().__init__("dashboard_cart_perception")
        self.receiver, self.output, self.archive = receiver, output, archive
        self.frames = OrderedDict()
        self.pending = deque(maxlen=60)
        self.landmarks = []
        self.bridge = CvBridge()
        self.tf = Buffer(node=self)
        self.listener = TransformListener(self.tf, self)
        topics = (("rgb_topic", "rgb"), ("depth_topic", "depth"), ("camera_info_topic", "rgb/camera_info"))
        self.inputs = [
            Subscriber(self, kind, self.declare_parameter(name, f"/boostercamera/head/{suffix}").value,
                       qos_profile=qos_profile_sensor_data)
            for kind, (name, suffix) in zip((Image, Image, CameraInfo), topics)
        ]
        slop = self.declare_parameter("sync_slop", 0.).value
        self.sync = ApproximateTimeSynchronizer(self.inputs, 8, slop) if slop > 0 else TimeSynchronizer(self.inputs, 8)
        self.sync.registerCallback(self.receive)
        self.create_timer(0.1, self.update)
        self.create_timer(1., lambda: self.write(self.output))

    def receive(self, rgb, depth, info):
        key = Time.from_msg(rgb.header.stamp).nanoseconds
        stamp = Time.from_msg(depth.header.stamp)
        if (not key or not stamp.nanoseconds or not depth.header.frame_id
                or rgb.header.frame_id != info.header.frame_id
                or (rgb.width, rgb.height) != (depth.width, depth.height)
                or (rgb.width, rgb.height) != (info.width, info.height)):
            return
        self.frames[key] = (stamp, rgb.header.frame_id, depth, info)
        if len(self.frames) > 60:
            self.frames.popitem(last=False)

    def update(self):
        for _ in range(24):
            try:
                self.pending.append(json.loads(self.receiver.recv(32768)))
            except BlockingIOError:
                break
            except ValueError:
                continue
        for _ in range(len(self.pending)):
            packet = self.pending.popleft()
            stamp = packet["stamp_ns"]
            frame = self.frames.get(stamp)
            if frame is None:
                if not self.frames or stamp > next(iter(self.frames)):
                    self.pending.append(packet)
                continue
            try:
                mapped = self.tf.lookup_transform("map", frame[1], frame[0]).transform
            except TransformException:
                self.pending.append(packet)
                continue
            if self.project(frame, mapped, packet["boxes"]):
                self.write(self.archive)
                self.write(self.output)

    def project(self, frame, transform, boxes):
        stamp, _, depth, info = frame
        if depth.encoding not in ("16UC1", "32FC1"):
            return False
        image = self.bridge.imgmsg_to_cv2(depth)
        if image.ndim != 2:
            return False
        fx, fy, cx, cy = info.k[0], info.k[4], info.k[2], info.k[5]
        if fx <= 0 or fy <= 0:
            return False
        q, t = transform.rotation, transform.translation
        rotation = Rotation.from_quat([q.x, q.y, q.z, q.w])
        scale = .001 if depth.encoding == "16UC1" else 1.
        changed = False
        for item in boxes:
            box = item["box"]
            u, v = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
            if not (2 <= u < image.shape[1] - 2 and 2 <= v < image.shape[0] - 2):
                continue
            x, y = int(u), int(v)
            patch = image[y-2:y+3, x-2:x+3]
            valid = patch[np.isfinite(patch) & (patch > 0)]
            if not valid.size:
                continue
            z = float(np.median(valid)) * scale
            if not .1 <= z <= 8.:
                continue
            xyz = rotation.apply([(u-cx)*z/fx, (v-cy)*z/fy, z]) + [t.x, t.y, t.z]
            label, kind = item["label"], item["kind"]
            if any(old["label"] == label and old["kind"] == kind
                   and np.linalg.norm(xyz - old["xyz_m"]) < .45 for old in self.landmarks):
                continue
            self.landmarks.append({"label": label, "kind": kind, "xyz_m": xyz.round(3).tolist(),
                                   "sim_seconds": stamp.nanoseconds / 1e9})
            changed = True
        return changed

    def write(self, path):
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps({"frame": "map", "landmarks": self.landmarks}))
        temporary.replace(path)


def main():
    directory, database = map(Path, sys.argv[1:3])
    directory.mkdir(parents=True, exist_ok=True)
    output = directory / "cart-perception.json"
    output.unlink(missing_ok=True)
    database = database.expanduser() if sys.argv[2] else directory / "cart-map.db"
    database.parent.mkdir(parents=True, exist_ok=True)
    address = directory / "perception.sock"
    address.unlink(missing_ok=True)
    with rclpy.init(args=sys.argv[4:]), socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver:
        receiver.bind(str(address))
        receiver.setblocking(False)
        node = CartPerception(receiver, output, database.with_suffix(".landmarks.json"))
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
            address.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
