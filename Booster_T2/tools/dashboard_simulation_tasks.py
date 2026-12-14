"""Accept dashboard tasks for the virtual T2 and log observed map coverage."""

from contextlib import contextmanager
import json
import math
import re
import socket
import time

import numpy as np
import yaml

from run_t2_gazebo_preview import SLAM
from run_t2_walk import STOP_COMMAND
from t2_frontier_explorer import CARRY_CLEARANCE, WalkingGrid
from scipy.spatial.transform import Rotation
from rclpy.time import Time
from tf2_ros import TransformException


@contextmanager
def dashboard_tasks(directory, explorer, database, *, pickup=None):
    directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    path = directory / "tasks.sock"
    with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver:
        receiver.bind(str(path))
        receiver.setblocking(False)
        try:
            yield SimulationTasks(receiver, explorer, database, directory, pickup=pickup)
        finally:
            path.unlink(missing_ok=True)
            (directory / "tasks.json").unlink(missing_ok=True)


class SimulationTasks:
    def __init__(self, receiver, explorer, database, directory, *, pickup=None):
        self.receiver = receiver
        self.pickup = pickup
        self.returning_with_ball = False
        self.pickup_align_until = None
        self.retreat_origin = None
        self.retreat_until = None
        self.explorer = explorer
        self.database = database
        self.directory = directory
        params = yaml.safe_load((SLAM / "config/gazebo_corridor_survey.yaml").read_text())
        params = params["gazebo_corridor_mission"]["ros__parameters"]
        points = np.asarray(params["survey_waypoints"]).reshape(-1, 2)
        self.locations = {"start": (0., 0.), **{
            name.replace("_", " "): points[index]
            for name, index in zip(params["inspection_names"], params["inspection_indices"], strict=True)
        }}
        self.locations["hardware desk"] = self.locations["hardware"]
        self.paused = False
        self.task = "Explore"
        self.message = None
        self.next_update = 0.
        self.last_map = None
        self.observations = database.with_suffix(".observations.jsonl")
        self.landmarks = database.with_suffix(".landmarks.json")
        self.object_request = None
        self.fetch_requested = False
        self.object_goal = None
        self.next_lookup = 0.
        self.explorer.on_manual_goal = self.manual_goal

    def cancel_object(self):
        if self.pickup is not None:
            self.pickup.cancel()
        self.returning_with_ball = False
        self.pickup_align_until = None
        self.retreat_origin = None
        self.retreat_until = None
        self.object_request = None

    def manual_goal(self):
        self.cancel_object()
        self.paused = False
        self.task = "Floor click"
        self.message = None

    def survey_status(self, completed, total):
        # Commands submitted during survey never become pending work.
        try:
            self.receiver.recv(512)
        except BlockingIOError:
            pass
        self.task = "Survey and recognition"
        self.message = f"Waypoint {completed}/{total}. Commands open after the T2 returns."
        self.update_status(False)

    def apply(self, text):
        task = " ".join(text.lower().strip().rstrip(".").split())
        location = task.removeprefix("go to ")
        match = re.fullmatch(
            r"(?:find|go to) (?:the )?(football|soccer ball|basketball|volleyball)(?: and (?:then )?(fetch it))?",
            task,
        )
        portrait = bool(re.fullmatch(r"find (?:the )?first person in (?:the )?demo(?: video)?", task))
        if match or portrait:
            if match and match[2] and (match[1] not in ("football", "soccer ball") or self.pickup is None):
                self.message = "Football pickup is available in the survey-first dashboard simulation."
                return
            if match and match[2] and self.pickup.held:
                self.message = "The T2 is already holding the football."
                return
            self.cancel_object()
            self.object_request = ("person-1" if portrait else
                                   "football" if match[1] == "soccer ball" else match[1])
            self.fetch_requested = bool(match and match[2])
            self.object_goal = None
            self.next_lookup = 0.
            self.explorer.requested = None
            self.explorer.clear_path()
            self.paused = True
        elif task in ("stop", "explore", "resume exploration"):
            self.cancel_object()
            self.explorer.clear_path()
            self.explorer.requested = None
            self.explorer.goal_stalled = False
            self.explorer.scan_remaining = np.pi * 2
            self.explorer.scan_yaw = None
            self.paused = task == "stop"
        elif task == "return to start" or task.startswith("go to ") and location in self.locations:
            self.cancel_object()
            x, y = self.locations["start" if task == "return to start" else location]
            self.explorer.request_goal("map", x, y, manual=False)
            self.paused = False
        else:
            self.message = "Try Find the first person in the demo, Find the football and then fetch it, or Stop."
            return
        self.task = text
        self.message = None
        self.explorer.last_state = None
        self.explorer.plan_at = 0.

    def resolve_object(self, now):
        if self.object_request is None:
            return
        if self.object_goal is not None:
            if self.explorer.last_state == "Walking goal reached. Standing.":
                self.paused = True
                if self.returning_with_ball:
                    self.message = "Returned to the start holding the football."
                    self.cancel_object()
                elif self.fetch_requested:
                    self.message = "At the football. Reaching with the Revo2 hands."
                    if self.pickup_align_until is None:
                        self.pickup_align_until = now + 15.
                else:
                    self.message = ("Reached the portrait of the first demo person." if self.object_request == "person-1"
                                    else f"Reached the {self.object_request} approach point.")
                    self.cancel_object()
            return
        if now < self.next_lookup:
            return
        self.next_lookup = now + 1.
        if not self.landmarks.is_file():
            self.message = "Start the simulator with --landmarks to locate objects."
            return
        items = json.loads(self.landmarks.read_text())["landmarks"]
        locations = [np.asarray(item["xyz_m"][:2]) for item in items
                     if item["label"] == self.object_request]
        if not locations:
            self.message = f"The {self.object_request} has not been mapped. Explore or survey the corridor first."
            return
        observation = self.explorer.observe()
        if observation is None or self.explorer.map is None:
            self.message = "Waiting for a fresh map and robot pose."
            return
        position = observation[0]
        grid = WalkingGrid(self.explorer.map, ())
        if self.fetch_requested:
            try:
                pose = self.explorer.tf.lookup_transform("map", "t2_gazebo_odom", Time()).transform
            except TransformException:
                return
            q, t = pose.rotation, pose.translation
            ball = Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(self.pickup.ball) + (t.x, t.y, t.z)
            locations = [point for point in locations if np.linalg.norm(point - ball[:2]) < 0.55]
        for landmark in sorted(locations, key=lambda point: np.linalg.norm(point - position)):
            goal = (grid.approach_goal(position, landmark, min_range=0.57, max_range=0.73)
                    if self.fetch_requested else grid.approach_goal(position, landmark))
            if goal is not None:
                if self.fetch_requested:
                    self.explorer.request_goal("map", *goal, manual=False, tolerance=0.055)
                else:
                    self.explorer.request_goal("map", *goal, manual=False)
                self.object_goal = goal
                self.paused = False
                self.message = None
                return
        self.message = f"No observed walkable approach to the {self.object_request}."

    def pickup_command(self, data, now):
        if self.pickup.lifted:
            position = np.asarray(data.qpos[:2])
            if self.retreat_origin is None:
                self.retreat_origin = position.copy()
                self.retreat_until = data.time + 6.0
                self.explorer.blockers.clear()
            if data.time < self.retreat_until and np.linalg.norm(position - self.retreat_origin) < 0.32:
                observation = self.explorer.observe()
                if observation is None:
                    return STOP_COMMAND
                map_position, yaw, _ = observation
                back = map_position - 0.07 * np.array((math.cos(yaw), math.sin(yaw)))
                if WalkingGrid(self.explorer.map, (), clearance=CARRY_CLEARANCE).visible(map_position, back):
                    return -0.13, 0., 0.
            self.pickup_align_until = None
            self.returning_with_ball = True
            self.message = "Football lifted. Returning to the start."
            self.paused = False
            self.explorer.request_goal("map", *self.locations["start"], manual=False)
            self.explorer.last_state = None
            return STOP_COMMAND
        if self.pickup.started is None:
            x, y, _, w, qx, qy, qz = data.qpos[:7]
            yaw = math.atan2(2 * (w*qz + qx*qy), 1 - 2 * (qy*qy + qz*qz))
            dx, dy = self.pickup.ball[:2] - (x, y)
            heading = math.remainder(math.atan2(dy, dx) - yaw, math.tau)
            if now > self.pickup_align_until:
                self.message = "Pickup stopped before grasping the football."
                self.cancel_object()
            elif abs(heading) > 0.10:
                return 0., 0., float(np.clip(1.6 * heading, -0.45, 0.45))
            elif self.pickup.begin():
                return STOP_COMMAND
            elif math.hypot(dx, dy) > 0.58:
                observation = self.explorer.observe()
                if observation is not None and self.explorer.map is not None:
                    position, map_yaw, _ = observation
                    floor = WalkingGrid(self.explorer.map, ())
                    ahead = position + 0.045 * np.array((math.cos(map_yaw), math.sin(map_yaw)))
                    if floor.visible(position, ahead):
                        return 0.085, 0., 0.
                self.message = "No mapped clearance to move into Revo2 reach."
                self.cancel_object()
            else:
                self.message = "The football is outside the simulated Revo2 reach from this pose."
                self.cancel_object()
        return STOP_COMMAND

    def command(self, data, contact):
        try:
            self.apply(self.receiver.recv(512).decode())
        except BlockingIOError:
            pass
        now = time.monotonic()
        if not contact:
            self.resolve_object(now)
        command = STOP_COMMAND if self.paused or contact else self.explorer.command(data)
        if not contact and self.pickup_align_until is not None:
            command = self.pickup_command(data, now)
        self.update_status(contact)
        return command

    def update_status(self, contact):
        now = time.monotonic()
        if now >= self.next_update:
            self.next_update = now + 1.
            grid = self.explorer.map
            if grid is not None and grid is not self.last_map:
                self.last_map = grid
                cells = np.asarray(grid.data)
                with self.observations.open("a", encoding="utf-8") as log:
                    log.write(json.dumps({
                        "sim_seconds": grid.header.stamp.sec + grid.header.stamp.nanosec / 1e9,
                        "observed_m2": round(float(np.count_nonzero(cells >= 0) * grid.info.resolution ** 2), 2),
                        "occupied_cells": int(np.count_nonzero(cells >= 50)),
                        "task": self.task,
                    }) + "\n")
            temp = self.directory / "tasks.tmp"
            temp.write_text(json.dumps({
                "task": self.task,
                "message": self.message or ("Standing after contact." if contact else
                                           "Standing." if self.paused else self.explorer.last_state or "Waiting for map."),
                "database": str(self.database), "observations": str(self.observations),
                "landmarks": str(self.landmarks),
                "accepting_tasks": self.explorer.goals_enabled,
            }))
            temp.replace(self.directory / "tasks.json")
