"""Walk the T2 through the Gazebo corridor and map it with the head RGB-D camera."""

import argparse
from collections import deque
from contextlib import ExitStack
from datetime import datetime
import os
from pathlib import Path
import signal
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from xml.etree import ElementTree as ET

from builtin_interfaces.msg import Time
from geometry_msgs.msg import TransformStamped
from gz.msgs11.boolean_pb2 import Boolean
from gz.msgs11.clock_pb2 import Clock as GazeboClock
from gz.msgs11.pose_v_pb2 import Pose_V
from gz.msgs11.vector3d_pb2 import Vector3d
from gz.transport14 import Node
from nav_msgs.msg import OccupancyGrid
import numpy as np
import rclpy
from rclpy.parameter import Parameter
from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from rclpy.time import Time as RosTime
from rosgraph_msgs.msg import Clock
from scipy.spatial.transform import Rotation
from sensor_msgs.msg import Image, JointState, PointCloud2
from std_srvs.srv import Empty
from tf2_ros import TransformBroadcaster, TransformException
import torch
import yaml
from tasks.locomotion.robots.t2 import T2WalkTaskCfg

from run_t2_gazebo_preview import SLAM, corridor_view, gazebo_model
from dashboard_simulation_tasks import dashboard_tasks
from dashboard_walk_control import dashboard_walk_control
from dashboard_walk_state import DashboardWalkState
from run_t2_walk import STOP_COMMAND, WalkController
from t2_corridor_course import (
    DESK_HIDDEN, DESK_NAME, DESK_POSITION, DESK_SIZE, CorridorContacts, CorridorSurvey,
    with_corridor_collisions,
)
from t2_frontier_explorer import FrontierExplorer
from t2_corridor_stairs import STANDARD_RISE, WALKABLE_RISE, cut_floor, staircase_model
from t2_stair_traversal import StairTraversal
from t2_steep_stair_preview import SteepStairPreview
from t2_simulated_pickup import BALL_MODEL, SimulatedPickup, split_football


CAMERA_OFFSET = (0.08684, 0.0349, 0.08245)
CAMERA_PITCH = 0.6084217732
CAMERA = """
<sensor name="head_rgbd" type="rgbd_camera">
  <pose>{offset} 0 {pitch} 0</pose>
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
POSE_TOPIC = "/world/booster_rgbd/pose/info"
ODOM_FRAME = "t2_gazebo_odom"
BASE_FRAME = "base_footprint"
GAZEBO_GOAL_TOPIC = "/booster_t2/gazebo/walk_goal"
FEEDS = {
    "/boostercamera/head/rgb": Image,
    "/boostercamera/head/depth": Image,
    "/booster_t2/gazebo/cloud": PointCloud2,
}


def corridor_world(directory, controller, *, insert_desk=False, stair_rise=None,
                   camera_pitch=CAMERA_PITCH, football=False):
    tree = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf")
    world = tree.find("world")
    world.remove(next(item for item in world.findall("include")
                      if item.findtext("name") == "booster_rgbd_rig"))
    if stair_rise is not None:
        cut_floor(world)
        world.append(staircase_model(stair_rise))
    if insert_desk:
        desk = ET.SubElement(world, "model", name=DESK_NAME)
        ET.SubElement(desk, "static").text = "true"
        ET.SubElement(desk, "pose").text = " ".join(map(str, (*DESK_HIDDEN, 0, 0, 0)))
        link = ET.SubElement(desk, "link", name="desk")
        for tag in ("collision", "visual"):
            element = ET.SubElement(link, tag, name=tag)
            box = ET.SubElement(ET.SubElement(element, "geometry"), "box")
            ET.SubElement(box, "size").text = " ".join(map(str, DESK_SIZE))
        material = ET.SubElement(link.find("visual"), "material")
        ET.SubElement(material, "ambient").text = "0.84 0.39 0.10 1"
        ET.SubElement(material, "diffuse").text = "0.84 0.39 0.10 1"
    # MuJoCo owns contact dynamics. A batched pose command moves the matching
    # Gazebo link visuals and their head sensor together.
    pickup = SimulatedPickup(controller, split_football(world)) if football else None
    source = gazebo_model(directory, standing_preview=False, revo2=football)
    state = pickup.data if pickup is not None else controller.mj_data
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
            render_link.append(ET.fromstring(CAMERA.format(
                offset=" ".join(map(str, CAMERA_OFFSET)), pitch=camera_pitch,
            )))
        names.append(name)
    if "head_pitch_link" not in names:
        raise RuntimeError("The T2 model has no head pitch link for the RGB-D camera.")
    path = directory / "corridor_walk.sdf"
    tree.write(path, encoding="utf-8", xml_declaration=True)
    return path, names, pickup


def stop_process(process):
    try:
        if process.poll() is None:
            process.send_signal(signal.SIGINT)
            process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.wait()
    finally:
        try:
            # Ruby and ros2 run can exit before their own children.
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass


def start_process(stack, command):
    process = subprocess.Popen(command, start_new_session=True)
    stack.callback(stop_process, process)
    return process


def sync_poses(node, controller, names, timeout=1500, *, pickup=None):
    poses = Pose_V()
    if pickup is not None:
        pickup.update()
        ball = poses.pose.add(name=BALL_MODEL)
        ball.position.x, ball.position.y, ball.position.z = pickup.ball
        ball.orientation.w = 1.0
    state = pickup.data if pickup is not None else controller.mj_data
    for name in names:
        body = state.body(name)
        p = poses.pose.add(name=f"t2_{name}")
        p.position.x, p.position.y, p.position.z = body.xpos
        p.orientation.w, p.orientation.x, p.orientation.y, p.orientation.z = body.xquat
    okay, reply = node.request(POSE_SERVICE, poses, Pose_V, Boolean, timeout)
    return okay and reply.data


def publish_sim_clock(stack, transport, node):
    topic = "/world/booster_rgbd/clock"
    publisher = node.create_publisher(Clock, "/clock", qos_profile_sensor_data)
    last_stamp = None

    def receive(message):
        nonlocal last_stamp
        if not rclpy.ok() or not message.HasField("sim"):
            return
        seconds, nanoseconds = message.sim.sec, message.sim.nsec
        stamp = seconds * 1_000_000_000 + nanoseconds
        if last_stamp is not None and 0 <= stamp - last_stamp < 16_000_000:
            return
        last_stamp = stamp
        publisher.publish(Clock(clock=Time(sec=seconds, nanosec=nanoseconds)))

    if not transport.subscribe(GazeboClock, topic, receive):
        raise RuntimeError("Could not subscribe to the Gazebo simulation clock.")
    stack.callback(transport.unsubscribe, topic)


def publish_camera_transforms(stack, transport, node, camera_pitch=CAMERA_PITCH):
    broadcaster = TransformBroadcaster(node)
    mount = Rotation.from_euler("y", camera_pitch)
    last_stamp = None

    def pose(p):
        xyz = p.position
        q = p.orientation
        return np.array((xyz.x, xyz.y, xyz.z)), Rotation.from_quat((q.x, q.y, q.z, q.w))

    def transform(stamp, parent, child, xyz, rotation):
        msg = TransformStamped()
        msg.header.stamp = stamp
        msg.header.frame_id = parent
        msg.child_frame_id = child
        msg.transform.translation.x, msg.transform.translation.y, msg.transform.translation.z = xyz
        q = msg.transform.rotation
        q.x, q.y, q.z, q.w = rotation.as_quat()
        return msg

    def receive(poses):
        nonlocal last_stamp
        if not rclpy.ok() or not poses.header.HasField("stamp"):
            return
        sim_time = poses.header.stamp
        stamp_ns = sim_time.sec * 1_000_000_000 + sim_time.nsec
        if last_stamp is not None and 0 <= stamp_ns - last_stamp < 20_000_000:
            return
        links = {p.name: p for p in poses.pose if p.name in ("t2_trunk", "t2_head_pitch_link")}
        if len(links) != 2:
            return
        last_stamp = stamp_ns
        base_xyz, trunk_rotation = pose(links["t2_trunk"])
        head_xyz, head_rotation = pose(links["t2_head_pitch_link"])
        forward = trunk_rotation.apply((1, 0, 0))
        base_rotation = Rotation.from_euler("z", np.arctan2(forward[1], forward[0]))
        base_xyz[2] = 0.0
        camera_xyz = head_xyz + head_rotation.apply(CAMERA_OFFSET)
        world_to_base = base_rotation.inv()
        stamp = Time(sec=sim_time.sec, nanosec=sim_time.nsec)
        # Use Gazebo timestamps so the transforms and images share a clock.
        # Keep the footprint level while preserving the walking camera's full pose.
        broadcaster.sendTransform([
            transform(stamp, ODOM_FRAME, BASE_FRAME, base_xyz, base_rotation),
            transform(stamp, BASE_FRAME, "camera_link",
                      world_to_base.apply(camera_xyz - base_xyz),
                      world_to_base * head_rotation * mount),
        ])

    if not transport.subscribe(Pose_V, POSE_TOPIC, receive):
        raise RuntimeError(f"Could not subscribe to {POSE_TOPIC}.")
    stack.callback(transport.unsubscribe, POSE_TOPIC)


def camera_feeds(stack, navigation, *, goal_only=False):
    # Let Ctrl+C unwind the stack so RTAB-Map stops while TF is still available.
    stack.enter_context(rclpy.init(args=[], signal_handler_options=SignalHandlerOptions.SIGTERM))
    node = rclpy.create_node("t2_gazebo_camera", parameter_overrides=[Parameter("use_sim_time", value=True)])
    stack.callback(node.destroy_node)
    explorer = FrontierExplorer(node, goal_only=goal_only) if navigation else None
    map_topic = "/rtabmap/map"
    pending = {*FEEDS, map_topic}
    depth_view = node.create_publisher(Image, "/booster_t2/gazebo/depth_view", qos_profile_sensor_data)

    def receiver(topic):
        def on_message(msg):
            if msg.header.frame_id != "camera_optical_frame" or not msg.data:
                return
            pending.discard(topic)
            if explorer is not None and topic == "/booster_t2/gazebo/cloud":
                explorer.receive_cloud(msg)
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

    def map_received(msg):
        if msg.header.frame_id == "map" and msg.data:
            pending.discard(map_topic)
            if explorer is not None and not (explorer.goal_only and explorer.goals_enabled):
                explorer.map = msg

    # Wait for the initial grid before walking and keep it updating in headless mode.
    node.create_subscription(
        OccupancyGrid, map_topic, map_received,
        QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
    )
    return node, pending, explorer


def walk(node, controller, names, server, mapping, camera, pending, windows, explorer, insert_desk, tasks,
         survey_first, stairs=None, steep_preview=None, gazebo_goals=None, landmarks=None, pickup=None, dashboard_state=None, control=None):
    deadline = time.monotonic() + 25
    while not sync_poses(node, controller, names, pickup=pickup):
        if server.poll() is not None or time.monotonic() >= deadline:
            raise RuntimeError("Gazebo did not accept the T2 pose updates.")
    deadline = time.monotonic() + 55
    while pending and rclpy.ok() and time.monotonic() < deadline:
        if dashboard_state:
            dashboard_state.publish(controller.mj_data, "Waiting for RGB-D and the first map")
        if mapping.poll() is not None:
            raise RuntimeError("RTAB-Map exited before publishing the initial map.")
        rclpy.spin_once(camera, timeout_sec=0.2)
    if pending:
        raise RuntimeError(f"Camera or map feeds unavailable: {', '.join(sorted(pending))}")
    period = controller.cfg.policy_dt if steep_preview is None else 0.08
    click_to_walk = explorer is not None and explorer.goal_only
    if pickup is not None and explorer is not None:
        explorer.grasp_geometry = pickup.grasp_geometry_in_base
    localization = None
    survey = CorridorSurvey(controller.mj_model, face_start_heading=click_to_walk) if survey_first else None
    contacts = CorridorContacts(controller.mj_model) if explorer is not None else None
    obstacle = None
    desk_pending = insert_desk
    if steep_preview is None:
        controller.update_state()
        controller.start()
    if steep_preview is not None:
        print("Starting 25 cm stair kinematic preview.", flush=True)
    elif stairs is not None:
        print("Waiting for RGB-D staircase recognition.", flush=True)
    elif survey is not None:
        print(f"T2 corridor survey started with {len(survey.points)} waypoints.", flush=True)
    else:
        print("Walking exploration started with a live RGB-D map.", flush=True)
    model = controller.mj_model
    joints = [model.joint(i) for i in range(1, model.njnt) if int(model.jnt_type[i]) in (2, 3)]
    feedback = camera.create_publisher(JointState, "/booster_t2/gazebo/joint_states", qos_profile_sensor_data)
    frame = 0
    pose_interval = 1 if steep_preview is not None else 4 if pickup is not None else 2
    while True:
        if control is not None and control.poll():
            explorer.clear_path()
            explorer.plan_at = 0.0
        manual = control is not None and not control.automatic
        if manual and tasks is not None:
            tasks.manual_status()
        if steep_preview is not None and steep_preview.done:
            if not sync_poses(node, controller, names):
                raise RuntimeError("Gazebo did not accept the final stair preview pose.")
            print("25 cm stair preview complete. T2 is standing on the far floor.", flush=True)
            return
        if gazebo_goals and not manual:
            try:
                world = explorer.tf.lookup_transform("map", ODOM_FRAME, RosTime()).transform
            except TransformException:
                pass  # Retry once SLAM has published its map transform.
            else:
                q, offset = world.rotation, world.translation
                point = gazebo_goals.popleft()
                x, y, _ = (Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(point)
                           + (offset.x, offset.y, offset.z))
                explorer.request_goal("map", x, y)
        if stairs is not None and stairs.done:
            if not sync_poses(node, controller, names, pickup=pickup):
                raise RuntimeError("Gazebo did not accept the final standing pose.")
            if stairs.can_cross:
                print("Stair traversal complete. T2 is standing on the far corridor floor.", flush=True)
            return
        if survey is not None and survey.done and not manual:
            if explorer is None:
                break
            print(f"Corridor survey complete. Inspected {', '.join(survey.inspected)}. "
                  "The T2 is standing at the start.", flush=True)
            if landmarks is not None and click_to_walk:
                landmarks.finish()
            survey = None
            if tasks is not None:
                tasks.paused = not click_to_walk
                tasks.task = "Survey complete"
                tasks.message = "Waiting for a task or a floor click."
            if click_to_walk and control is None:
                names_and_types = camera.get_service_names_and_types()
                service = next((name for name, types in names_and_types
                                if name.startswith("/rtabmap/") and name.endswith("/set_mode_localization")
                                and "std_srvs/srv/Empty" in types), None)
                if service is not None:
                    localization = camera.create_client(Empty, service)
                if localization is not None and localization.wait_for_service(timeout_sec=1.0):
                    localization.call_async(Empty.Request())
                else:
                    camera.get_logger().warning("RTAB-Map localization service is unavailable. Task planning uses the completed survey grid.")
            if click_to_walk:
                explorer.goals_enabled = True
                destinations = "Gazebo or RViz2" if gazebo_goals is not None else "RViz2"
                print(f"Click-to-walk ready. Select a mapped floor point in {destinations}.", flush=True)
        if mapping.poll() is not None:
            raise RuntimeError("RTAB-Map exited before the corridor survey finished.")
        if not rclpy.ok():
            return
        for window in windows:
            if window.poll() is not None:
                print(f"Simulation window closed ({window.args[0]}, exit {window.returncode}).", flush=True)
                return
        tick = time.monotonic()
        if desk_pending and controller.mj_data.qpos[0] >= 0.9:
            poses = Pose_V()
            desk = poses.pose.add(name=DESK_NAME)
            desk.position.x, desk.position.y, desk.position.z = DESK_POSITION
            desk.orientation.w = 1.0
            okay, reply = node.request(POSE_SERVICE, poses, Pose_V, Boolean, 1500)
            if not okay or not reply.data:
                raise RuntimeError("Gazebo could not insert the demonstration desk.")
            mocap = controller.mj_model.body(DESK_NAME).mocapid[0]
            controller.mj_data.mocap_pos[mocap] = DESK_POSITION
            print("Demonstration desk inserted into the corridor.", flush=True)
            desk_pending = False
        if manual:
            controller.step(control.command())
            activity = "Manual drive" if control.direction != "stop" else "Manual mode · standing"
        elif steep_preview is not None:
            activity = "Stair motion preview"
            steep_preview.advance(period)
            controller.mj_data.time += period
        elif stairs is not None:
            activity = "RGB-D stair traversal"
            controller.step(stairs.command(controller.mj_data))
        elif survey is not None:
            activity = f"Corridor survey · waypoint {min(survey.index + 1, len(survey.points))}/{len(survey.points)}"
            before = survey.index
            head_yaw = 0.48 * np.sin(controller.mj_data.time * 1.1) if click_to_walk else None
            controller.step(survey.command(controller.mj_data), head_yaw=head_yaw)
            if tasks is not None:
                tasks.survey_status(survey.index, len(survey.points))
            if survey.index != before:
                print(f"Reached corridor waypoint {survey.index}/{len(survey.points)}.", flush=True)
        else:
            if obstacle is None:
                obstacle = contacts.obstacle(controller.mj_data)
                if obstacle:
                    explorer.clear_path()
                    print(f"Standing after simulator contact with {obstacle}.", flush=True)
            command = (tasks.command(controller.mj_data, obstacle) if tasks else
                       STOP_COMMAND if obstacle else explorer.command(controller.mj_data))
            controller.step(command)
            activity = (f"Blocked by {obstacle}" if obstacle else
                        explorer.last_state or "Waiting for a goal")
        if dashboard_state:
            dashboard_state.publish(controller.mj_data, activity, control)
        if frame % pose_interval == 0:
            if not sync_poses(node, controller, names, timeout=1800, pickup=pickup):
                print("Waiting for Gazebo pose synchronization.", flush=True)
                pose_deadline = time.monotonic() + 45.
                while not sync_poses(node, controller, names, timeout=1800, pickup=pickup):
                    if server.poll() is not None or time.monotonic() >= pose_deadline:
                        raise RuntimeError("Gazebo stopped accepting synchronized T2 poses.")
                    rclpy.spin_once(camera, timeout_sec=0)
        if frame % pose_interval == 0:
            data = controller.mj_data
            message = JointState(
                name=[joint.name for joint in joints],
                position=[float(data.qpos[int(joint.qposadr[0])]) for joint in joints],
                velocity=[float(data.qvel[int(joint.dofadr[0])]) for joint in joints],
            )
            message.header.stamp = camera.get_clock().now().to_msg()
            message.header.frame_id = BASE_FRAME
            feedback.publish(message)
        frame += 1
        for _ in range(8):
            rclpy.spin_once(camera, timeout_sec=0)
        time.sleep(max(0.0, period - (time.monotonic() - tick)))
    if not sync_poses(node, controller, names, pickup=pickup):
        raise RuntimeError("Gazebo did not accept the final standing pose.")
    print(f"Corridor survey complete. Inspected {', '.join(survey.inspected)}. "
          "The T2 is standing at the start. Press Ctrl+C to close the demo.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headless", action="store_true", help="Walk and map without GUI windows.")
    parser.add_argument("--dashboard", action="store_true", help="Stream Gazebo and RViz to the local dashboard.")
    parser.add_argument("--database-path", type=Path, help="RTAB-Map database to save during the walk.")
    parser.add_argument("--landmarks", action="store_true", help="Record visual landmarks in the map.")
    navigation_modes = parser.add_mutually_exclusive_group()
    navigation_modes.add_argument("--explore", action="store_true",
                                  help="Choose walking routes from the live map.")
    navigation_modes.add_argument("--click-to-walk", action="store_true",
                                  help="Survey the corridor, return to the start, then wait for a clicked destination.")
    parser.add_argument("--insert-desk", action="store_true", help="Introduce an obstacle during exploration.")
    stair_modes = parser.add_mutually_exclusive_group()
    stair_modes.add_argument("--stairs", dest="stair_rise", action="store_const", const=STANDARD_RISE,
                             help="Recognize the five 25 cm risers and stand at the approach.")
    stair_modes.add_argument("--shallow-stairs", dest="stair_rise", action="store_const", const=WALKABLE_RISE,
                             help="Recognize and cross the five 6 cm risers.")
    stair_modes.add_argument("--steep-stairs-preview", action="store_true",
                             help="Preview footsteps across the 25 cm staircase using kinematics.")
    args = parser.parse_args()
    if args.steep_stairs_preview:
        args.stair_rise = STANDARD_RISE
    stair_course = args.stair_rise is not None
    if stair_course and (args.explore or args.click_to_walk or args.landmarks):
        parser.error("Stair courses cannot be combined with corridor navigation or landmark survey")
    camera_pitch = CAMERA_PITCH if stair_course else 0.39 if args.click_to_walk else CAMERA_PITCH
    if args.dashboard and args.headless:
        parser.error("--dashboard requires Gazebo and RViz windows")
    if args.insert_desk and not args.explore:
        parser.error("--insert-desk requires --explore")
    database = args.database_path or Path.home() / ".ros" / (
        f"booster_t2_walk_{datetime.now():%Y%m%d_%H%M%S_%f}.db"
    )
    database = database.expanduser().resolve()
    database.parent.mkdir(parents=True, exist_ok=True)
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
            model_path, collisions = with_corridor_collisions(
                directory, insert_desk=args.insert_desk, stair_rise=args.stair_rise,
            )
            task = T2WalkTaskCfg()
            task.robot.mjcf_path = str(model_path)
            controller = WalkController(task)
            stack.callback(controller.stop)
            controller.verify_model_order()
            print(f"Loaded {collisions} corridor collision shapes into MuJoCo.", flush=True)
            steep_preview = (SteepStairPreview(controller.mj_model, controller.mj_data)
                             if args.steep_stairs_preview else None)
            world, names, pickup = corridor_world(
                directory, controller, insert_desk=args.insert_desk, stair_rise=args.stair_rise,
                camera_pitch=camera_pitch, football=args.click_to_walk and args.dashboard,
            )
            server = start_process(stack, ["gz", "sim", "-s", "-r", "--headless-rendering", str(world)])
            bridges = yaml.safe_load((config / "gazebo_rgbd_bridge.yaml").read_text())
            bridge_path = directory / "camera_bridge.yaml"
            bridge_path.write_text(yaml.safe_dump([bridge for bridge in bridges if bridge["ros_topic_name"] != "/clock"]))
            start_process(stack, [
                "ros2", "run", "ros_gz_bridge", "parameter_bridge", "--ros-args", "-p",
                f"config_file:={bridge_path}",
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
            navigation = args.explore or args.click_to_walk or (args.dashboard and not stair_course)
            camera, pending, explorer = camera_feeds(
                stack, navigation or (args.dashboard and args.landmarks), goal_only=args.click_to_walk or (args.dashboard and not args.explore),
            )
            stairs = (StairTraversal(camera, ODOM_FRAME, args.stair_rise)
                      if stair_course and steep_preview is None else None)
            transport = Node()
            publish_sim_clock(stack, transport, camera)
            publish_camera_transforms(stack, transport, camera, camera_pitch)
            start_process(stack, [
                "ros2", "run", "tf2_ros", "static_transform_publisher",
                "--roll", "-1.57079632679", "--yaw", "-1.57079632679",
                "--frame-id", "camera_link", "--child-frame-id", "camera_optical_frame",
            ])
            # Use the simulation odometry as the pose prior in the corridor's
            # repetitive geometry. RTAB-Map builds the map from the RGB-D frames.
            exploration_grid = (
                " --Grid/RayTracing true --GridGlobal/FootprintRadius 0.40 "
                "--Grid/FootprintLength 0.88 --Grid/FootprintWidth 0.72 --Grid/FootprintHeight 1.50"
                if navigation else ""
            )
            angular_update = 0.12 if args.click_to_walk else 0.14
            obstacle_height = 2.55 if args.click_to_walk else 1.65
            mapping = start_process(stack, [
                "ros2", "launch", str(SLAM / "launch/rgbd_mapping.launch.py"),
                "use_sim_time:=true", "approx_rgbd_sync:=false",
                f"frame_id:={BASE_FRAME}", f"odom_frame_id:={ODOM_FRAME}",
                "visual_odometry:=false", f"database_path:={database}",
                "slam_args:=--Reg/Force3DoF true --RGBD/CreateOccupancyGrid true "
                "--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 "
                f"--Grid/MaxGroundHeight 0.16 --Grid/MaxObstacleHeight {obstacle_height} "
                f"--RGBD/LinearUpdate 0.20 --RGBD/AngularUpdate {angular_update} --Rtabmap/DetectionRate 2.0 "
                "--Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false "
                "--RGBD/LocalRadius 0.65 --RGBD/ProximityAngle 12 "
                "--RGBD/ProximityPathFilteringRadius 0.25 --RGBD/MaxLoopClosureDistance 0.40 "
                f"--RGBD/NeighborLinkRefining false{exploration_grid}",
            ])
            print(f"RTAB-Map database: {database}", flush=True)
            windows = []
            tasks = None
            dashboard_state = None
            control = None
            gazebo_goals = None
            if not args.headless:
                gazebo_clicks = args.click_to_walk and bool(os.getenv("BOOSTER_GAZEBO_WALK_GOAL"))
                view_pose = "1.6 0 4.8 0 1.55 0" if gazebo_clicks else "1.65 -1.2 3.8 0 1.03 1.5708"
                view = corridor_view(directory, view_pose)
                if gazebo_clicks:
                    gazebo_goals = deque(maxlen=1)

                    def receive_gazebo_goal(msg):
                        point = (msg.x, msg.y, msg.z)
                        if explorer.goals_enabled and np.isfinite(point).all() and abs(msg.z) < 0.15:
                            gazebo_goals.append(point)

                    if not transport.subscribe(Vector3d, GAZEBO_GOAL_TOPIC, receive_gazebo_goal):
                        raise RuntimeError("Could not subscribe to Gazebo walking goals.")
                    stack.callback(transport.unsubscribe, GAZEBO_GOAL_TOPIC)
                    with view.open("a") as config_file:
                        config_file.write(
                            '\n<plugin filename="GazeboWalkGoal" name="Click to walk">\n'
                            '  <gz-gui><property type="string" key="state">docked</property>\n'
                            '    <property type="bool" key="showTitleBar">false</property></gz-gui>\n'
                            '</plugin>\n'
                        )
                    print("Gazebo and RViz2 goal input will open after the survey.", flush=True)
                windows.append(start_process(stack, ["gz", "sim", "-g", "--gui-config", str(view)]))
                windows.append(start_process(stack, ["rviz2", "-d", str(config / "gazebo_t2_walk.rviz"),
                                                    "--ros-args", "-p", "use_sim_time:=true"]))
                if args.dashboard:
                    script = Path(__file__).with_name("dashboard_simulation_capture.py")
                    output = Path(os.environ.get("BOOSTER_DASHBOARD_SIM_DIR") or
                                  script.resolve().parents[2] / ".booster-runtime/dashboard-simulation").expanduser().resolve()
                    dashboard_state = DashboardWalkState(output)
                    if not stair_course:
                        control = stack.enter_context(dashboard_walk_control(output))
                    if args.click_to_walk or args.explore:
                        tasks = stack.enter_context(dashboard_tasks(output, explorer, database, pickup=pickup))
                    start_process(stack, [
                        sys.executable, str(script), str(output), *(str(window.pid) for window in windows),
                    ])
            # OpenCV can set Qt plugin paths. Start native windows before importing it.
            landmarks = None
            if args.landmarks or args.click_to_walk:
                from corridor_landmarks import CorridorLandmarks
                landmarks = CorridorLandmarks(stack, camera, database)
                print(f"Landmark map: {landmarks.output}", flush=True)
            walk(transport, controller, names, server, mapping, camera, pending, windows, explorer,
                 args.insert_desk, tasks, survey_first=not (args.explore or stair_course), stairs=stairs,
                 steep_preview=steep_preview, gazebo_goals=gazebo_goals, landmarks=landmarks, pickup=pickup, dashboard_state=dashboard_state, control=control)
            if stair_course and args.headless:
                return
            while (rclpy.ok() and server.poll() is None and mapping.poll() is None
                   and all(window.poll() is None for window in windows)):
                if dashboard_state:
                    dashboard_state.publish(controller.mj_data, "Simulation motion complete")
                rclpy.spin_once(camera, timeout_sec=0.2)
    except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
