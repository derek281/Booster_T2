"""Preview upper-body CMU BVH motion on the Booster T2 MuJoCo model."""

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
from .upper_body import retarget_upper_body


class BvhRetargetNode(Node):
    """Publish timed upper-body poses and optionally display a MuJoCo preview."""

    def configure(self):
        """Load the BVH clip and prepare the MuJoCo playback state."""
        bvh = self.declare_parameter('bvh_path', '').value
        model = self.declare_parameter('model_path', '').value
        speed = self.declare_parameter('speed', 1.0).value
        self.loop = self.declare_parameter('loop', False).value
        self.show_viewer = self.declare_parameter('viewer', False).value
        if not bvh or not model:
            raise ValueError('Set bvh_path and model_path.')
        if not math.isfinite(speed) or not 0.0 < speed <= 4.0:
            raise ValueError('Playback speed must be in (0, 4].')

        clip = read_bvh(Path(bvh).expanduser())
        self.model = mujoco.MjModel.from_xml_path(str(Path(model).expanduser().resolve()))
        self.motion = retarget_upper_body(clip, self.model)
        self.data = mujoco.MjData(self.model)
        self.speed = speed
        self.start_time = None
        self.finished = False
        self.publisher = self.create_publisher(JointState, '/booster_t2/retarget/joint_states', 10)
        self.data.qpos[self.motion.qpos_indices] = self.motion.positions[0]
        mujoco.mj_forward(self.model, self.data)
        self.get_logger().info(
            f'Retargeted {len(self.motion.positions)} frames to '
            f'{len(self.motion.joint_names)} T2 arm and head joints.',
        )

    def play(self, viewer):
        """Play back retargeted poses with interpolation and fixed lower body."""
        self.start_time = time.monotonic()
        timer = self.create_timer(1.0 / 60.0, lambda: self.advance(viewer))
        try:
            while rclpy.ok() and (viewer.is_running() if viewer else not self.finished):
                rclpy.spin_once(self, timeout_sec=0.05)
        finally:
            timer.cancel()

    def advance(self, viewer):
        """Advance the MuJoCo pose and publish the corresponding preview state."""
        if self.finished:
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
        angles = frames[index] + fraction * (frames[min(index + 1, last_index)] - frames[index])
        with viewer.lock() if viewer else nullcontext():
            self.data.qpos[self.motion.qpos_indices] = angles
            mujoco.mj_forward(self.model, self.data)
        if viewer:
            viewer.sync()

        message = JointState()
        message.header.stamp = self.get_clock().now().to_msg()
        message.name = list(self.motion.joint_names)
        message.position = angles.tolist()
        self.publisher.publish(message)
        if self.finished:
            self.get_logger().info('Upper-body playback complete.')


def main(args=None):
    """Run the retargeting node as a GUI or headless preview."""
    with rclpy.init(args=args):
        node = BvhRetargetNode('bvh_retarget_node')
        try:
            node.configure()
            if node.show_viewer:
                from mujoco import viewer

                with viewer.launch_passive(node.model, node.data) as handle:
                    with handle.lock():
                        handle.cam.lookat[:] = (0.0, 0.0, 1.08)
                        handle.cam.distance = 2.6
                        handle.cam.azimuth = 140.0
                        handle.cam.elevation = -10.0
                    node.play(handle)
            else:
                node.play(None)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        except (OSError, ValueError, KeyError, RuntimeError) as error:
            node.get_logger().error(f'BVH retargeting failed: {error}')
            return 1
        finally:
            node.destroy_node()
