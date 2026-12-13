#!/usr/bin/env python3
"""Run Booster Robotics' T2 walking policy under MuJoCo physics."""

import argparse
from contextlib import ExitStack, contextmanager, nullcontext
import math
import threading
import time

from booster_deploy.controllers.mujoco_controller import MujocoController
from geometry_msgs.msg import Twist
import mujoco
import mujoco.viewer
from nav_msgs.msg import Odometry
import numpy as np
import rclpy
from rclpy.node import Node
from tasks.locomotion.robots.t2 import T2WalkTaskCfg
import torch


DEMO = (
    ("Stand", 3, (0.0, 0.0, 0.0)),
    ("Walk forward", 5, (0.50, 0.0, 0.0)),
    ("Stop", 3, (0.0, 0.0, 0.0)),
    ("Turn left", 4, (0.0, 0.0, 0.55)),
    ("Stand", 3, (0.0, 0.0, 0.0)),
)
COMMAND_TOPIC = "/booster_t2/mujoco/cmd_vel"
ODOMETRY_TOPIC = "/booster_t2/mujoco/odom"
WATCHDOG_SECONDS = 0.5
COMMAND_LIMITS = (0.50, 0.25, 0.65)
STOP_COMMAND = (0.0, 0.0, 0.0)


class WalkController(MujocoController):
    """Keep the upstream inference and actuator loop, with commands from this demo."""

    def update_vel_command(self):
        """Commands are already set before stepping the upstream controller."""

    def verify_model_order(self):
        model = self.mj_model
        order = list(self.robot.cfg.joint_names)
        joints = [model.joint(i).name for i in range(1, model.njnt)]
        motors = [model.joint(int(i)).name for i in model.actuator_trnid[:, 0]]
        if joints != order or motors != order:
            raise RuntimeError("The MuJoCo model's joint and motor order must match the T2 policy.")
        if not math.isclose(self.cfg.policy_dt, model.opt.timestep * self.decimation):
            raise RuntimeError("The MuJoCo timestep and decimation must match the T2 policy period.")

    def step(self, command, *, head_yaw=None):
        self.vel_command.lin_vel_x, self.vel_command.lin_vel_y, self.vel_command.ang_vel_yaw = command
        self.update_state()
        targets = self.policy_step()
        if head_yaw is not None:
            targets[self.mj_model.joint("aa_head_yaw_joint").id - 1] = head_yaw
        if self.is_running:
            self.ctrl_step(targets)
        if not self.is_running or self.mj_data.qpos[2] < 0.45:
            raise RuntimeError("The simulated T2 fell. Restart the demo to reset its pose.")


class WalkIO(Node):
    def __init__(self):
        super().__init__("booster_t2_mujoco_walk")
        self.command = STOP_COMMAND
        self.received_at = -math.inf
        self.create_subscription(Twist, COMMAND_TOPIC, self.receive_command, 1)
        self.odometry = self.create_publisher(Odometry, ODOMETRY_TOPIC, 10)

    def receive_command(self, msg):
        requested = msg.linear.x, msg.linear.y, msg.angular.z
        if all(math.isfinite(value) for value in requested):
            self.command = tuple(
                max(-limit, min(limit, value))
                for value, limit in zip(requested, COMMAND_LIMITS, strict=True)
            )
            self.received_at = time.monotonic()

    def current_command(self):
        if time.monotonic() - self.received_at > WATCHDOG_SECONDS:
            return STOP_COMMAND
        return self.command

    def publish_pose(self, data):
        msg = Odometry()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "t2_mujoco_odom"
        msg.child_frame_id = "t2_mujoco_base_link"
        position, orientation = msg.pose.pose.position, msg.pose.pose.orientation
        position.x, position.y, position.z = map(float, data.qpos[:3])
        orientation.w, orientation.x, orientation.y, orientation.z = map(float, data.qpos[3:7])
        # MuJoCo's free-joint translation velocity is in the world frame.
        trunk_rotation = data.body("trunk").xmat.reshape(3, 3)
        linear = trunk_rotation.T @ data.qvel[:3]
        msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z = map(float, linear)
        msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z = map(float, data.qvel[3:6])
        self.odometry.publish(msg)


def phase_result(label, start, end):
    def yaw(pose):
        w, x, y, z = pose[3:7]
        return math.atan2(2 * (w * z + x * y), 1 - 2 * (y*y + z*z))

    distance = np.linalg.norm(end[:2] - start[:2])
    rotation = math.degrees(math.remainder(yaw(end) - yaw(start), math.tau))
    print(f"{label} finished. Travel {distance:.2f} m, yaw change {rotation:.1f}°.", flush=True)


@contextmanager
def walking_viewer(model, data):
    before = set(threading.enumerate())
    viewer = mujoco.viewer.launch_passive(model, data, show_left_ui=False, show_right_ui=False)
    # MuJoCo's passive handle requests closure asynchronously on Linux.
    # Let the render thread finish before Python runs GLFW's exit handler.
    threads = [
        thread for thread in threading.enumerate()
        if thread not in before and thread.name.endswith("(_launch_internal)")
    ]
    try:
        yield viewer
    finally:
        viewer.close()
        for thread in threads:
            thread.join()


def run(args):
    torch.set_num_threads(1)
    controller = WalkController(T2WalkTaskCfg())
    controller.verify_model_order()
    model, data = controller.mj_model, controller.mj_data
    controller.update_state()
    controller.start()

    with ExitStack() as stack:
        stack.callback(controller.stop)
        ros = None
        if args.ros:
            stack.enter_context(rclpy.init(args=[]))
            ros = WalkIO()
            stack.callback(ros.destroy_node)
            print(f"Send simulated velocity commands on {COMMAND_TOPIC}.", flush=True)

        viewer = None
        if not args.headless:
            viewer = stack.enter_context(walking_viewer(model, data))
            with viewer.lock():
                viewer.cam.distance = 3.5
                viewer.cam.elevation = -20
                viewer.cam.azimuth = 120

        next_step = time.monotonic()
        phase_start = data.qpos[:7].copy()
        phase_index, phase_steps = 0, 0
        period = controller.cfg.policy_dt
        while ros is None or rclpy.ok():
            if viewer is not None and not viewer.is_running():
                return
            if ros is not None:
                rclpy.spin_once(ros, timeout_sec=0)
                command = ros.current_command()
            elif phase_index == len(DEMO):
                if viewer is None:
                    return
                command = STOP_COMMAND
            else:
                label, seconds, command = DEMO[phase_index]

            with viewer.lock() if viewer is not None else nullcontext():
                controller.step(command)
                if viewer is not None:
                    viewer.cam.lookat[:] = data.qpos[:3]
            if ros is not None:
                ros.publish_pose(data)
            elif phase_index < len(DEMO):
                phase_steps += 1
                if phase_steps >= round(seconds / period):
                    phase_result(label, phase_start, data.qpos)
                    phase_start = data.qpos[:7].copy()
                    phase_steps = 0
                    phase_index += 1
                    if phase_index == len(DEMO) and viewer is not None:
                        print("Demo complete. Close the MuJoCo window to exit.", flush=True)
            if viewer is not None:
                viewer.sync()
            if viewer is not None or ros is not None:
                next_step = max(next_step + period, time.monotonic())
                time.sleep(max(0.0, next_step - time.monotonic()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headless", action="store_true", help="Run without the MuJoCo window.")
    parser.add_argument("--ros", action="store_true", help="Accept ROS velocity commands and publish simulated odometry.")
    try:
        run(parser.parse_args())
    except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
