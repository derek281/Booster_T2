"""Preview CMU BVH motion on the Booster T2 MuJoCo model."""

from contextlib import nullcontext
import math
from pathlib import Path
import time

import mujoco
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import JointState

from .bvh import read_bvh
from .lower_body import LowerBodyMotion, retarget_lower_body
from .upper_body import retarget_upper_body
from .whole_body import retarget_whole_body


RETARGETERS = {"upper": retarget_upper_body, "lower": retarget_lower_body,
               "whole": retarget_whole_body}


class BvhRetargetNode(Node):
    """Publish timed poses and optionally display a MuJoCo preview."""

    def configure(self):
        """Load the BVH clip and prepare the MuJoCo playback state."""
        bvh = self.declare_parameter('bvh_path', '').value
        dataset = self.declare_parameter('dataset_dir', '').value
        library = self.declare_parameter('library_path', '').value
        model = self.declare_parameter('model_path', '').value
        self.mode = self.declare_parameter('mode', 'upper').value
        speed = self.declare_parameter('speed', 1.0).value
        self.loop = self.declare_parameter('loop', False).value
        self.show_viewer = self.declare_parameter('viewer', False).value
        if not model or sum(map(bool, (bvh, dataset, library))) != 1:
            raise ValueError('Set model_path and exactly one of bvh_path, dataset_dir or library_path.')
        if self.mode not in RETARGETERS:
            raise ValueError('Playback mode must be upper, lower, or whole.')
        if dataset and (not self.show_viewer or self.mode == 'upper'):
            raise ValueError('The action browser requires viewer:=true and mode:=lower or whole.')
        if not math.isfinite(speed) or not 0.0 < speed <= 4.0:
            raise ValueError('Playback speed must be in (0, 4].')

        self.retarget = RETARGETERS[self.mode]
        self.dataset = Path(dataset).expanduser() if dataset else None
        model_path = Path(model).expanduser().resolve()
        motion = None
        if library:
            from .batch import load_preview
            self.model, motion = load_preview(Path(library).expanduser(), model_path, self.mode)
        else:
            self.model = mujoco.MjModel.from_xml_path(str(model_path))
        self.data = mujoco.MjData(self.model)
        self.speed = speed
        self.motion = None
        self.finished = False
        self.publisher = self.create_publisher(JointState, '/booster_t2/retarget/joint_states', 10)
        if motion is not None:
            self.set_motion(motion)
        elif bvh:
            clip = read_bvh(Path(bvh).expanduser())
            self.set_motion(self.retarget(clip, self.model))
        else:
            self.reset_pose()

    def reset_pose(self):
        """Put the preview at rest before the first clip and between selections."""
        mujoco.mj_resetData(self.model, self.data)
        if self.mode == 'lower':
            for side, angle in (('left', -1.3), ('right', 1.3)):
                self.data.joint(f'{side}_shoulder_roll_joint').qpos[0] = angle
        mujoco.mj_forward(self.model, self.data)

    def set_motion(self, motion):
        """Start a prepared clip from its first pose."""
        self.motion = motion
        self.finished = False
        self.reset_pose()
        self.apply_pose(motion.positions[0], 0, 0, 0.)
        self.start_time = time.monotonic()
        self.get_logger().info(
            f'Retargeted {len(motion.positions)} frames to '
            f'{len(motion.joint_names)} T2 joints for {self.mode}-body playback.',
        )

    def apply_pose(self, angles, index, next_index, fraction):
        """Write a retargeted pose and interpolated base height into MuJoCo."""
        self.data.qpos[self.motion.qpos_indices] = angles
        if isinstance(self.motion, LowerBodyMotion):
            heights = self.motion.heights
            self.data.qpos[self.motion.height_index] = (
                heights[index] + fraction * (heights[next_index] - heights[index])
            )
            if self.motion.root_xy is not None:
                xy = self.motion.root_xy
                yaw = self.motion.root_yaw
                base = self.motion.height_index - 2
                self.data.qpos[base:base + 2] = xy[index] + fraction * (xy[next_index] - xy[index])
                angle = yaw[index] + fraction * (yaw[next_index] - yaw[index])
                self.data.qpos[base + 3:base + 7] = (
                    math.cos(angle / 2.0), 0., 0., math.sin(angle / 2.0),
                )
        mujoco.mj_forward(self.model, self.data)

    def play(self, viewer):
        """Play back retargeted poses with interpolation."""
        self.start_time = time.monotonic()
        timer = self.create_timer(1.0 / 60.0, lambda: self.advance(viewer))
        try:
            while rclpy.ok() and (viewer.is_running() if viewer else not self.finished):
                rclpy.spin_once(self, timeout_sec=0.05)
        finally:
            timer.cancel()

    def advance(self, viewer):
        """Advance the MuJoCo pose and publish the corresponding preview state."""
        if self.motion is None or self.finished:
            if viewer:
                viewer.sync()
            return
        frames = self.motion.positions
        source_index = (time.monotonic() - self.start_time) * self.speed / self.motion.frame_time
        last_index = len(frames) - 1
        if self.loop and last_index:
            source_index %= last_index
        else:
            source_index = min(source_index, last_index)
            self.finished = source_index == last_index
        index = int(source_index)
        fraction = source_index - index
        next_index = min(index + 1, last_index)
        angles = frames[index] + fraction * (frames[next_index] - frames[index])
        with viewer.lock() if viewer else nullcontext():
            self.apply_pose(angles, index, next_index, fraction)
            if viewer and self.mode == 'whole':
                viewer.cam.lookat[:2] = self.data.joint('world_joint').qpos[:2]
        if viewer:
            viewer.sync()

        message = JointState()
        message.header.stamp = self.get_clock().now().to_msg()
        message.name = list(self.motion.joint_names)
        message.position = angles.tolist()
        self.publisher.publish(message)
        if self.finished:
            self.get_logger().info('BVH playback complete.')


def main(args=None):
    """Run the retargeting node as a GUI or headless preview."""
    with rclpy.init(args=args):
        node = BvhRetargetNode('bvh_retarget_node')
        try:
            node.configure()
            if node.dataset is not None:
                from .action_browser import run_action_browser

                run_action_browser(node)
            elif node.show_viewer:
                from mujoco import viewer

                with viewer.launch_passive(node.model, node.data) as handle:
                    with handle.lock():
                        handle.cam.lookat[:] = (0.0, 0.0, 1.08 if node.mode == 'upper' else 0.73)
                        handle.cam.distance = 2.6 if node.mode == 'upper' else 2.75
                        handle.cam.azimuth = 140.0
                        handle.cam.elevation = -10.0
                    node.play(handle)
            else:
                node.play(None)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        except (ImportError, OSError, ValueError, KeyError, RuntimeError) as error:
            node.get_logger().error(f'BVH retargeting failed: {error}')
            return 1
        finally:
            node.destroy_node()
