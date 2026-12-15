"""Derive a Gazebo-only, articulated sensor carrier from the legacy cart."""

from copy import deepcopy
from xml.etree import ElementTree as ET


CAMERA_FRAME = "head_booster_stereo_rgb_link"
HEAD_COMMAND_PREFIX = "/slam_validation/head"


def field(parent, tag, text):
    ET.SubElement(parent, tag).text = str(text)


def plugin(model, name, class_name):
    return ET.SubElement(model, "plugin", filename=f"gz-sim-{name}-system",
                         name=f"gz::sim::systems::{class_name}")


def create_world(share, destination, rate):
    world_tree = ET.parse(share / "worlds/booster_rgbd_corridor.sdf")
    world = world_tree.find("world")
    existing = world.find("include")
    world.remove(existing)
    model = ET.parse(share / "models/corridor_cart/model.sdf").find("model")
    pose = existing.find("pose")
    if pose is not None:
        model.append(deepcopy(pose))
    world.append(model)

    base = model.find("link[@name='base_link']")
    sensor = base.find("sensor[@name='head_rgbd']")
    base.remove(sensor)
    urdf = ET.parse(share / "config/gazebo_head.urdf")
    joints = urdf.findall("joint[@type='revolute']")
    for joint in joints:
        name = joint.get("name")
        parent = joint.find("parent").get("link")
        child = joint.find("child").get("link")
        xyz = joint.find("origin").get("xyz")
        if parent == "trunk":
            parent = "base_link"
            x, y, z = map(float, xyz.split())
            trunk_z = float(urdf.find("joint[@name='sim_trunk_mount']/origin").get("xyz").split()[2])
            xyz = f"{x} {y} {z + trunk_z}"
        link = ET.SubElement(model, "link", name=child)
        relative_pose = ET.SubElement(link, "pose", relative_to=parent)
        relative_pose.text = f"{xyz} 0 0 0"
        inertial = ET.SubElement(link, "inertial")
        field(inertial, "mass", 0.15)
        inertia = ET.SubElement(inertial, "inertia")
        for tag in ("ixx", "iyy", "izz"):
            field(inertia, tag, 0.0005)
        sdf_joint = ET.SubElement(model, "joint", name=name, type="revolute")
        field(sdf_joint, "parent", parent)
        field(sdf_joint, "child", child)
        axis = ET.SubElement(sdf_joint, "axis")
        field(axis, "xyz", joint.find("axis").get("xyz"))
        limit = ET.SubElement(axis, "limit")
        for key, value in joint.find("limit").attrib.items():
            field(limit, key, value)

        control = plugin(model, "joint-position-controller", "JointPositionController")
        field(control, "joint_name", name)
        field(control, "topic", f"{HEAD_COMMAND_PREFIX}/{name}")
        field(control, "use_velocity_commands", "true")
        field(control, "cmd_max", 1.2)

    camera_joint = urdf.find("joint[@name='head_booster_stereo_rgb_joint']/origin")
    model.find("link[@name='head_pitch_link']").append(sensor)
    # Gazebo's camera uses X-forward. The URDF includes the optical rotation.
    sensor.find("pose").text = f"{camera_joint.get('xyz')} 0 0.6084217732 0"
    sensor.find("frame_id").text = CAMERA_FRAME
    sensor.find("update_rate").text = str(rate)
    sensor.find("camera/horizontal_fov").text = "1.553343"
    sensor.find("camera/image/width").text = "544"
    sensor.find("camera/image/height").text = "448"
    sensor.find("camera/clip/far").text = "6.0"
    # Match the camera TF sample rate to motion instead of the 20 Hz wheel
    # stream so RGB-D callbacks can interpolate accurately through turns.
    model.find("plugin[@name='gz::sim::systems::PosePublisher']/update_frequency").text = "60"
    states = plugin(model, "joint-state-publisher", "JointStatePublisher")
    field(states, "topic", "/slam_validation/joints")
    for joint in joints:
        field(states, "joint_name", joint.get("name"))
    world_tree.write(destination, encoding="utf-8", xml_declaration=True)
