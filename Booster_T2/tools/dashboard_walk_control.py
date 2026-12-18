"""Receive short-lived manual commands for the virtual walking controller."""

from contextlib import contextmanager
import fcntl
import socket
import time


COMMANDS = {
    "forward": (0.30, 0.0, 0.0),
    "backward": (-0.20, 0.0, 0.0),
    "left": (0.0, 0.0, 0.40),
    "right": (0.0, 0.0, -0.40),
    "forward_left": (0.30, 0.0, 0.40),
    "forward_right": (0.30, 0.0, -0.40),
    "backward_left": (-0.20, 0.0, 0.40),
    "backward_right": (-0.20, 0.0, -0.40),
    "stop": (0.0, 0.0, 0.0),
}


class WalkControl:
    def __init__(self, receiver):
        self.receiver = receiver
        self.automatic = True
        self.direction = "stop"
        self.expires = 0.0

    def poll(self):
        previous = self.automatic
        for _ in range(32):
            try:
                message = self.receiver.recv(64)
            except BlockingIOError:
                break
            if message in (b"automatic", b"manual"):
                self.automatic = message == b"automatic"
                self.direction = "stop"
            elif not self.automatic:
                direction = message.decode("ascii", errors="ignore")
                if direction in COMMANDS:
                    self.direction = direction
                    self.expires = time.monotonic() + 0.45
        return self.automatic != previous

    def command(self):
        if time.monotonic() >= self.expires:
            self.direction = "stop"
        return COMMANDS[self.direction]


@contextmanager
def dashboard_walk_control(directory):
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = directory / "control.sock"
    with (directory / ".control.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        path.unlink(missing_ok=True)
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver:
            receiver.bind(str(path))
            receiver.setblocking(False)
            try:
                yield WalkControl(receiver)
            finally:
                path.unlink(missing_ok=True)
