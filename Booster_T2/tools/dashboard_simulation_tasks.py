"""Accept dashboard tasks for the virtual T2 and log observed map coverage."""

from contextlib import contextmanager
import json
import re
import socket
import time

from geometry_msgs.msg import PoseStamped
import numpy as np
import yaml

from run_t2_gazebo_preview import SLAM
from run_t2_walk import STOP_COMMAND
from t2_frontier_explorer import WalkingGrid


@contextmanager
def dashboard_tasks(directory, explorer, database):
    directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    path = directory / "tasks.sock"
    with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver:
        receiver.bind(str(path))
        receiver.setblocking(False)
        try:
            yield SimulationTasks(receiver, explorer, database, directory)
        finally:
            path.unlink(missing_ok=True)
            (directory / "tasks.json").unlink(missing_ok=True)


class SimulationTasks:
    def __init__(self, receiver, explorer, database, directory):
        self.receiver = receiver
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

    def apply(self, text):
        task = " ".join(text.lower().strip().rstrip(".").split())
        location = task.removeprefix("go to ")
        match = re.fullmatch(r"go to (?:the )?(football|soccer ball|basketball|volleyball)( and fetch it)?", task)
        if match:
            self.object_request = "football" if match[1] == "soccer ball" else match[1]
            self.fetch_requested = bool(match[2])
            self.object_goal = None
            self.next_lookup = 0.
            self.explorer.requested = None
            self.explorer.clear_path()
            self.paused = True
        elif task in ("stop", "explore", "resume exploration"):
            self.object_request = None
            self.explorer.clear_path()
            self.explorer.requested = None
            self.explorer.goal_stalled = False
            self.explorer.scan_remaining = np.pi * 2
            self.explorer.scan_yaw = None
            self.paused = task == "stop"
        elif task == "return to start" or task.startswith("go to ") and location in self.locations:
            self.object_request = None
            x, y = self.locations["start" if task == "return to start" else location]
            goal = PoseStamped()
            goal.header.frame_id = "map"
            goal.pose.position.x, goal.pose.position.y = float(x), float(y)
            self.explorer.goal(goal)
            self.paused = False
        else:
            self.message = "Unknown task. Try Explore, Stop, Return to start, or Go to hardware desk."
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
                self.message = f"Reached the {self.object_request} approach point."
                if self.fetch_requested:
                    self.message += " Pickup is blocked: this simulator has no grasp controller."
                self.object_request = None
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
        for landmark in sorted(locations, key=lambda point: np.linalg.norm(point - position)):
            goal = grid.approach_goal(position, landmark)
            if goal is not None:
                message = PoseStamped()
                message.header.frame_id = "map"
                message.pose.position.x, message.pose.position.y = map(float, goal)
                self.explorer.goal(message)
                self.object_goal = goal
                self.paused = False
                self.message = None
                return
        self.message = f"No observed walkable approach to the {self.object_request}."

    def command(self, data, contact):
        try:
            self.apply(self.receiver.recv(512).decode())
        except BlockingIOError:
            pass
        now = time.monotonic()
        if not contact:
            self.resolve_object(now)
        command = STOP_COMMAND if self.paused or contact else self.explorer.command(data)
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
            }))
            temp.replace(self.directory / "tasks.json")
        return command
