"""Drive the T2's Gazebo visuals and RGB-D camera from its MuJoCo walking policy."""

import argparse
from contextlib import ExitStack
import os
from pathlib import Path
import signal
import subprocess
from tempfile import TemporaryDirectory
import time
from xml.etree import ElementTree as ET

from gz.msgs11.boolean_pb2 import Boolean
from gz.msgs11.pose_v_pb2 import Pose_V
from gz.transport14 import Node
import numpy as np
import rclpy
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image, PointCloud2
import torch
from tasks.locomotion.robots.t2 import T2WalkTaskCfg

from run_t2_gazebo_preview import SLAM, corridor_view, gazebo_model
from run_t2_walk import WalkController
from t2_corridor_course import CorridorSurvey, with_corridor_collisions


CAMERA = """
<sensor name="head_rgbd" type="rgbd_camera">
  <pose>0.08684 0.0349 0.08245 0 0.6084217732 0</pose>
  <always_on>true</always_on>
  <update_rate>12</update_rate>
  <topic>/booster_rgbd</topic>
  <frame_id>camera_optical_frame</frame_id>
  <camera>
    <horizontal_fov>1.52</horizontal_fov>
    <image><width>640</width><height>480</height><format>R8G8B8</format></image>
    <clip><near>0.12</near><far>8.0</far></clip>
  </camera>
</sensor>
"""
POSE_SERVICE = "/world/booster_rgbd/set_pose_vector"
FEEDS = {
    "/boostercamera/head/rgb": Image,
    "/boostercamera/head/depth": Image,
    "/booster_t2/gazebo/cloud": PointCloud2,
}


def corridor_world(directory, controller):
    tree = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf")
    world = tree.find("world")
    world.remove(next(item for item in world.findall("include")
                      if item.findtext("name") == "booster_rgbd_rig"))
    # MuJoCo owns contact dynamics. A batched pose command moves the matching
    # Gazebo link visuals and their head sensor together.
    source = gazebo_model(directory, standing_preview=False)
    state = controller.mj_data
    names = []
    for link in source.findall("link"):
        name = link.attrib["name"]
        visuals = link.findall("visual")
        if not visuals:
            continue
        body = state.body(name)
        q = body.xquat
        # Preserve each link's local visual offsets from the original Gazebo model.
        model = ET.SubElement(world, "model", name=f"t2_{name}")
        ET.SubElement(model, "static").text = "true"
        # SDFormat's quat_xyzw pose uses the same rotation as the pose service.
        ET.SubElement(model, "pose", rotation_format="quat_xyzw").text = " ".join(
            map(str, (*body.xpos, q[1], q[2], q[3], q[0]))
        )
        render_link = ET.SubElement(model, "link", name=name)
        render_link.extend(visuals)
        if name == "head_pitch_link":
            render_link.append(ET.fromstring(CAMERA))
        names.append(name)
    if "head_pitch_link" not in names:
        raise RuntimeError("The T2 model has no head pitch link for the RGB-D camera.")
    path = directory / "corridor_walk.sdf"
    tree.write(path, encoding="utf-8", xml_declaration=True)
    return path, names


def stop_process(process):
    if process.poll() is None:
        os.killpg(process.pid, signal.SIGINT)
        try:
            process.wait(timeout=6)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()


def start_process(stack, command):
    process = subprocess.Popen(command, start_new_session=True)
    stack.callback(stop_process, process)
    return process


def sync_poses(node, controller, names, timeout=1500):
    poses = Pose_V()
    for name in names:
        body = controller.mj_data.body(name)
        p = poses.pose.add(name=f"t2_{name}")
        p.position.x, p.position.y, p.position.z = body.xpos
        p.orientation.w, p.orientation.x, p.orientation.y, p.orientation.z = body.xquat
    okay, reply = node.request(POSE_SERVICE, poses, Pose_V, Boolean, timeout)
    return okay and reply.data


def camera_feeds(stack):
    stack.enter_context(rclpy.init(args=[]))
    node = rclpy.create_node("t2_gazebo_camera")
    stack.callback(node.destroy_node)
    pending = set(FEEDS)
    depth_view = node.create_publisher(Image, "/booster_t2/gazebo/depth_view", qos_profile_sensor_data)

    def receiver(topic):
        def on_message(msg):
            if msg.header.frame_id != "camera_optical_frame" or not msg.data:
                return
            pending.discard(topic)
            if topic.endswith("/depth") and msg.encoding == "32FC1":
                depth = np.ndarray(
                    (msg.height, msg.width), dtype=">f4" if msg.is_bigendian else "<f4",
                    buffer=msg.data, strides=(msg.step, 4),
                )
                # Out-of-range Gazebo pixels contain infinities. RViz gets a
                # bounded grayscale preview, while processing uses raw depth.
                valid = np.isfinite(depth) & (depth > 0)
                gray = np.zeros(depth.shape, dtype=np.uint8)
                gray[valid] = np.clip(255 * (1 - depth[valid] / 8.0), 1, 255)
                view = Image(header=msg.header, width=msg.width, height=msg.height,
                             encoding="mono8", step=msg.width, data=gray.tobytes())
                depth_view.publish(view)
        return on_message

    for topic, message_type in FEEDS.items():
        node.create_subscription(message_type, topic, receiver(topic), qos_profile_sensor_data)
    return node, pending


def walk(node, controller, names, server, camera, pending, windows):
    deadline = time.monotonic() + 25
    while not sync_poses(node, controller, names):
        if server.poll() is not None or time.monotonic() >= deadline:
            raise RuntimeError("Gazebo did not accept the T2 pose updates.")
    deadline = time.monotonic() + 35
    while pending and rclpy.ok() and time.monotonic() < deadline:
        rclpy.spin_once(camera, timeout_sec=0.2)
    if pending:
        raise RuntimeError(f"Camera feeds unavailable: {', '.join(sorted(pending))}")
    period = controller.cfg.policy_dt
    survey = CorridorSurvey(controller.mj_model)
    controller.update_state()
    controller.start()
    print(f"T2 corridor survey started with {len(survey.points)} waypoints.", flush=True)
    frame = 0
    while not survey.done:
        if not rclpy.ok() or any(window.poll() is not None for window in windows):
            return
        tick = time.monotonic()
        before = survey.index
        controller.step(survey.command(controller.mj_data))
        if survey.index != before:
            print(f"Reached corridor waypoint {survey.index}/{len(survey.points)}.", flush=True)
        if frame % 2 == 0 and not sync_poses(node, controller, names):
            raise RuntimeError("Gazebo stopped accepting synchronized T2 poses.")
        frame += 1
        rclpy.spin_once(camera, timeout_sec=0)
        time.sleep(max(0.0, period - (time.monotonic() - tick)))
    if not sync_poses(node, controller, names):
        raise RuntimeError("Gazebo did not accept the final standing pose.")
    print(f"Corridor survey complete. Inspected {', '.join(survey.inspected)}. "
          "The T2 is standing at the start. Press Ctrl+C to close the demo.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headless", action="store_true", help="Launch the simulated feeds without GUI windows.")
    args = parser.parse_args()
    models = SLAM / "models"
    portraits = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets"
    os.environ.setdefault("GZ_PARTITION", "booster_t2_gazebo_walk")
    os.environ["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(filter(None, (
        str(models), str(portraits), os.environ.get("GZ_SIM_RESOURCE_PATH"),
    )))
    config = SLAM / "config"
    torch.set_num_threads(1)
    try:
        with ExitStack() as stack:
            directory = Path(stack.enter_context(TemporaryDirectory(prefix="t2-gazebo-walk-")))
            model_path, collisions = with_corridor_collisions(directory)
            task = T2WalkTaskCfg()
            task.robot.mjcf_path = str(model_path)
            controller = WalkController(task)
            stack.callback(controller.stop)
            controller.verify_model_order()
            print(f"Loaded {collisions} corridor collision shapes into MuJoCo.", flush=True)
            world, names = corridor_world(directory, controller)
            server = start_process(stack, ["gz", "sim", "-s", "-r", "--headless-rendering", str(world)])
            start_process(stack, [
                "ros2", "run", "ros_gz_bridge", "parameter_bridge", "--ros-args", "-p",
                f"config_file:={config / 'gazebo_rgbd_bridge.yaml'}",
            ])
            start_process(stack, [
                "ros2", "run", "rtabmap_util", "point_cloud_xyzrgb", "--ros-args",
                "-p", "use_sim_time:=true", "-p", "approx_sync:=false",
                "-p", "decimation:=4", "-p", "qos:=2", "-p", "qos_camera_info:=2",
                "-r", "rgb/image:=/boostercamera/head/rgb",
                "-r", "depth/image:=/boostercamera/head/depth",
                "-r", "rgb/camera_info:=/boostercamera/head/rgb/camera_info",
                "-r", "cloud:=/booster_t2/gazebo/cloud",
            ])
            camera, pending = camera_feeds(stack)
            windows = []
            if not args.headless:
                start_process(stack, [
                    "ros2", "run", "tf2_ros", "static_transform_publisher",
                    "--roll", "-1.57079632679", "--yaw", "-1.57079632679",
                    "--frame-id", "camera_link", "--child-frame-id", "camera_optical_frame",
                ])
                view = corridor_view(directory, "1.65 -1.2 3.8 0 1.03 1.5708")
                windows.append(start_process(stack, ["gz", "sim", "-g", "--gui-config", str(view)]))
                windows.append(start_process(stack, ["rviz2", "-d", str(config / "gazebo_t2_walk.rviz"),
                                                    "--ros-args", "-p", "use_sim_time:=true"]))
            walk(Node(), controller, names, server, camera, pending, windows)
            while (rclpy.ok() and server.poll() is None
                   and all(window.poll() is None for window in windows)):
                rclpy.spin_once(camera, timeout_sec=0.2)
    except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
