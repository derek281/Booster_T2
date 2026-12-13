"""The shared corridor survey and its MuJoCo contact geometry."""

from collections.abc import Iterator
import math
from pathlib import Path
from xml.etree import ElementTree as ET

import mujoco
import numpy as np
from scipy.spatial.transform import Rotation
import yaml

from run_t2_gazebo_preview import PROJECT, SLAM
from run_t2_walk import STOP_COMMAND
from t2_corridor_stairs import cut_floor, staircase_model


DESK_NAME = "exploration_test_desk"
DESK_SIZE = (0.48, 0.54, 0.76)
DESK_HIDDEN = (3.25, -0.32, -1.0)
DESK_POSITION = (3.25, -0.32, DESK_SIZE[2] / 2)


def pose(element):
    definition = element.find("pose")
    if definition is None:
        return np.zeros(3), Rotation.identity()
    if definition.get("relative_to"):
        raise ValueError("Corridor collision has an unsupported relative_to frame.")
    values = np.fromstring(definition.text, sep=" ")
    return values[:3], Rotation.from_euler("xyz", values[3:])


def collision_parts(*, stair_rise=None) -> Iterator:
    world = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf").find("world")
    if stair_rise is not None:
        cut_floor(world)
        world.append(staircase_model(stair_rise))
    for model in world.findall("model"):
        yield model, *pose(model)
    for include in world.findall("include"):
        uri = include.findtext("uri").removeprefix("model://")
        if uri == "corridor_cart":
            continue
        model = ET.parse(SLAM / "models" / uri / "model.sdf").find("model")
        yield model, *pose(include)


def with_corridor_collisions(directory, *, insert_desk=False, stair_rise=None):
    source = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml"
    xml = ET.parse(source)
    xml.find("compiler").set("meshdir", str(source.parent / "meshes"))
    world = xml.find("worldbody")
    if stair_rise is not None:
        world.remove(world.find("geom[@name='floor']"))
    count = 0
    for model, origin, rotation in collision_parts(stair_rise=stair_rise):
        for link in model.findall("link"):
            link_pos, link_rot = pose(link)
            for collision in link.findall("collision"):
                name = collision.get("name")
                if name == "foundation_collision":
                    continue  # The existing MJCF floor has the same walking surface at z=0.
                geometry = collision.find("geometry")[0]
                if geometry.tag == "box":
                    size = np.fromstring(geometry.findtext("size"), sep=" ") / 2
                elif geometry.tag == "cylinder":
                    size = (float(geometry.findtext("radius")), float(geometry.findtext("length")) / 2)
                elif geometry.tag == "sphere":
                    size = (float(geometry.findtext("radius")),)
                else:
                    raise ValueError(f"Unsupported corridor collision type: {geometry.tag}")
                p, r = pose(collision)
                position = origin + rotation.apply(link_pos + link_rot.apply(p))
                x, y, z, w = (rotation * link_rot * r).as_quat()
                ET.SubElement(world, "geom", {
                    "name": f"corridor_{count}_{name}", "type": geometry.tag,
                    "pos": " ".join(map(str, position)), "quat": f"{w} {x} {y} {z}",
                    "size": " ".join(map(str, size)), "friction": "0.8 0.005 0.0001",
                })
                count += 1
    if insert_desk:
        body = ET.SubElement(world, "body", {
            "name": DESK_NAME, "mocap": "true", "pos": " ".join(map(str, DESK_HIDDEN)),
        })
        ET.SubElement(body, "geom", {
            "name": f"corridor_{DESK_NAME}", "type": "box",
            "size": " ".join(str(size / 2) for size in DESK_SIZE), "friction": "0.8 0.005 0.0001",
        })
        count += 1
    path = directory / "t2_corridor.xml"
    xml.write(path, encoding="utf-8")
    return path, count


class CorridorContacts:
    def __init__(self, model):
        self.geometry = {}
        for i in range(model.ngeom):
            name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, i) or ""
            if name.startswith("corridor_") and "threshold" not in name:
                self.geometry[i] = name
        self.robot_geoms = set(np.flatnonzero(model.geom_bodyid != 0)) - self.geometry.keys()

    def obstacle(self, data):
        for contact in data.contact:
            first, second = contact.geom1, contact.geom2
            if second in self.geometry:
                first, second = second, first
            if first in self.geometry and second in self.robot_geoms:
                return self.geometry[first]
        return None


class CorridorSurvey:
    def __init__(self, model, *, face_start_heading=False):
        config = SLAM / "config/gazebo_corridor_survey.yaml"
        params = yaml.safe_load(config.read_text())["gazebo_corridor_mission"]["ros__parameters"]
        self.points = np.asarray(params["survey_waypoints"]).reshape(-1, 2)
        self.stations = dict(zip(params["inspection_indices"], params["inspection_names"], strict=True))
        self.index = 0
        self.ready_at = 3.0
        self.aligned_since = None
        self.started_at = self.ready_at
        self.inspected = []
        self.stop_at = None
        self.done = False
        self.face_start_heading = face_start_heading
        self.contacts = CorridorContacts(model)

    def command(self, data):
        obstacle = self.contacts.obstacle(data)
        if obstacle:
            raise RuntimeError(f"Route stopped at contact with {obstacle}.")
        now = data.time
        if now < self.ready_at:
            return STOP_COMMAND
        w, x, y, z = data.qpos[3:7]
        yaw = math.atan2(2 * (w*z + x*y), 1 - 2 * (y*y + z*z))
        if self.index == len(self.points):
            if self.face_start_heading and self.stop_at is None and abs(yaw) > 0.10:
                if now - self.started_at > 25:
                    raise RuntimeError("The T2 could not align at the survey start.")
                return 0.0, 0.0, float(np.clip(-1.6 * yaw, -0.5, 0.5))
            if self.stop_at is None:
                self.stop_at = now + 2.0
            self.done = now >= self.stop_at
            return STOP_COMMAND
        if now - self.started_at > 65:
            raise RuntimeError(f"The T2 could not reach corridor waypoint {self.index + 1}.")

        position = data.qpos[:2]
        delta = self.points[self.index] - position
        distance = float(np.linalg.norm(delta))
        station = self.stations.get(self.index)
        tolerance = 0.20 if station else 0.17
        if distance <= tolerance or self.aligned_since is not None:
            if station:
                if self.aligned_since is None:
                    last = self.points[self.index - 1] if self.index else np.zeros(2)
                    direction = self.points[self.index] - last
                    error = math.remainder(math.atan2(direction[1], direction[0]) - yaw, math.tau)
                    if abs(error) > 0.11:
                        return 0.0, 0.0, float(np.clip(1.6 * error, -0.5, 0.5))
                    # Once the inspection begins, let the gait settle without
                    # restarting the hold as the robot shifts its weight.
                    self.aligned_since = now
                    print(f"Inspecting {station} at ({position[0]:.2f}, {position[1]:.2f}).", flush=True)
                if now - self.aligned_since < 2.5:
                    return STOP_COMMAND
                self.inspected.append(station)
            self.index += 1
            self.started_at = now
            self.aligned_since = None
            return STOP_COMMAND

        bearing = math.atan2(delta[1], delta[0])
        error = math.remainder(bearing - yaw, math.tau)
        speed = min(0.42, max(0.09, 0.68 * (distance - 0.09)))
        forward = speed * max(0.0, 1 - abs(error) / 0.48)
        turn = float(np.clip(1.85 * error, -0.6, 0.6))
        return forward, 0.0, turn
