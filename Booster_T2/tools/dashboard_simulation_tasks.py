"""Accept dashboard tasks for the virtual T2 and log observed map coverage."""

from contextlib import contextmanager
import json
import socket
import time

from geometry_msgs.msg import PoseStamped
import numpy as np
import yaml

from run_t2_gazebo_preview import SLAM
from run_t2_walk import STOP_COMMAND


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

    def apply(self, text):
        task = " ".join(text.lower().strip().rstrip(".").split())
        location = task.removeprefix("go to ")
        if task in ("stop", "explore", "resume exploration"):
            self.explorer.clear_path()
            self.explorer.requested = None
            self.explorer.goal_stalled = False
            self.explorer.scan_remaining = np.pi * 2
            self.explorer.scan_yaw = None
            self.paused = task == "stop"
        elif task == "return to start" or task.startswith("go to ") and location in self.locations:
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

    def command(self, data, contact):
        try:
            self.apply(self.receiver.recv(512).decode())
        except BlockingIOError:
            pass
        command = STOP_COMMAND if self.paused or contact else self.explorer.command(data)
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
            }))
            temp.replace(self.directory / "tasks.json")
        return command
