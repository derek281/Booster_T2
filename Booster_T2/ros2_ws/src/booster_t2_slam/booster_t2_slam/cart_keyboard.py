"""Hold-to-drive controls for the Gazebo SLAM cart."""

import signal
import tkinter as tk

import rclpy
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist


VELOCITY_TOPIC = "/slam_validation/cart/cmd_vel"
KEYS = {
    "up": "forward", "w": "forward",
    "down": "backward", "s": "backward",
    "left": "left", "a": "left",
    "right": "right", "d": "right",
}


class CartKeyboard:
    def __init__(self, window, publisher):
        self.window = window
        self.publisher = publisher
        self.held = set()
        self.releases = {}
        self.command = (0.0, 0.0)
        window.title("Gazebo SLAM Cart Controls")
        window.resizable(False, False)
        tk.Label(
            window, justify="left", padx=20, pady=16,
            text="Hold an arrow key or WASD to drive.\nRelease to stop. Space stops immediately.",
        ).pack()
        self.status = tk.StringVar(value="Stopped")
        tk.Label(window, textvariable=self.status, pady=8).pack()
        window.bind("<KeyPress>", self.press)
        window.bind("<KeyRelease>", self.release)
        window.bind("<FocusOut>", lambda _: self.stop())
        window.protocol("WM_DELETE_WINDOW", self.close)
        window.after(50, self.refresh)

    def press(self, event):
        key = event.keysym.lower()
        if key == "space":
            self.stop()
        elif key in KEYS:
            job = self.releases.pop(key, None)
            if job is not None:
                self.window.after_cancel(job)
            self.held.add(key)
            self.update_command()

    def release(self, event):
        key = event.keysym.lower()
        if key in self.held and key not in self.releases:
            # X11 auto-repeat can queue a release immediately before another press.
            self.releases[key] = self.window.after_idle(self.finish_release, key)

    def finish_release(self, key):
        self.releases.pop(key)
        self.held.discard(key)
        self.update_command()

    def update_command(self):
        directions = {KEYS[key] for key in self.held}
        command = (
            0.35 * (("forward" in directions) - ("backward" in directions)),
            0.65 * (("left" in directions) - ("right" in directions)),
        )
        if command != self.command:
            self.command = command
            self.publish()
        self.status.set("Driving" if any(command) else "Stopped")

    def publish(self):
        message = Twist()
        message.linear.x, message.angular.z = self.command
        self.publisher.publish(message)

    def refresh(self):
        if any(self.command):
            self.publish()
        self.window.after(50, self.refresh)

    def stop(self):
        for job in self.releases.values():
            self.window.after_cancel(job)
        self.releases.clear()
        self.held.clear()
        self.update_command()

    def close(self):
        self.stop()
        self.window.quit()


def main():
    with rclpy.init(signal_handler_options=SignalHandlerOptions.NO):
        node = rclpy.create_node("slam_cart_keyboard")
        try:
            window = tk.Tk()
            controls = CartKeyboard(window, node.create_publisher(Twist, VELOCITY_TOPIC, 10))
            for sig in (signal.SIGINT, signal.SIGTERM):
                signal.signal(sig, lambda *_: window.after_idle(controls.close))
            try:
                window.mainloop()
            finally:
                controls.stop()
                window.destroy()
        finally:
            node.destroy_node()
