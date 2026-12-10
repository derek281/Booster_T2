"""Show timestamp-matched camera and MuJoCo views of a live human pose."""

import json
from pathlib import Path
from threading import Event, Lock, Thread
import time
import tkinter as tk
from tkinter import ttk

from cv_bridge import CvBridge, CvBridgeError
import mujoco
from PIL import Image as PillowImage, ImageOps, ImageTk
import rclpy
from rclpy.executors import ExternalShutdownException, SingleThreadedExecutor
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import Image
from std_msgs.msg import String

from .live_pose import LivePose


WIDTH, HEIGHT = 640, 480


class PoseViewerNode(Node):
    """Pair the pose results and overlay using the original camera header."""

    def configure(self):
        """Load the simulation model and connect to the ROS pose outputs."""
        model = self.declare_parameter('model_path', '').value
        overlay = self.declare_parameter(
            'overlay_topic', '/humanoid/perception/human_pose/overlay',
        ).value
        results = self.declare_parameter('results_topic', '/humanoid/perception/human_pose').value
        self.model = mujoco.MjModel.from_xml_path(str(Path(model).expanduser().resolve()))
        self.lock = Lock()
        self.image_parts, self.pose_parts = {}, {}
        self.latest = None
        image_qos = QoSProfile(depth=4, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.create_subscription(Image, overlay, self.on_image, image_qos)
        self.create_subscription(String, results, self.on_result, 10)

    def on_image(self, image):
        """Queue an annotated image until its pose result arrives."""
        header = image.header
        key = (header.frame_id, header.stamp.sec, header.stamp.nanosec)
        self.pair(key, image, self.image_parts, self.pose_parts, image_first=True)

    def on_result(self, message):
        """Queue a pose result until its corresponding annotated image arrives."""
        try:
            data = json.loads(message.data)
            header, names = data['header'], data['landmark_names']
            stamp = header['stamp']
            key = (header['frame_id'], int(stamp['sec']), int(stamp['nanosec']))
            if len(names) != 33:
                return
        except (KeyError, TypeError, ValueError) as error:
            self.get_logger().warning(f'Ignoring invalid pose result: {error}',
                                      throttle_duration_sec=5.0)
            return
        self.pair(key, data, self.pose_parts, self.image_parts, image_first=False)

    def pair(self, key, item, mine, other, image_first):
        """Publish complete pairs and bound memory when either topic drops frames."""
        match = other.pop(key, None)
        if match is None:
            mine[key] = item
            if len(mine) > 8:
                del mine[next(iter(mine))]
            return
        with self.lock:
            self.latest = (item, match) if image_first else (match, item)


class PoseWindow:
    """Render two fixed-size views from the same camera sample."""

    def __init__(self, root, node, renderer):
        self.root, self.node, self.renderer = root, node, renderer
        self.retarget = LivePose(node.model)
        self.camera = mujoco.MjvCamera()
        self.camera.lookat[:] = (0., 0., 0.76)
        self.camera.distance, self.camera.azimuth, self.camera.elevation = 3.0, 145., -9.
        self.bridge = CvBridge()
        self.last = None
        self.last_at = time.monotonic()
        self.failure = None

        root.title('Booster T2 | Human Pose and MuJoCo')
        root.resizable(False, False)
        self.video = self.pane('Camera playback · 33-point pose', 0)
        self.robot = self.pane('MuJoCo · Booster T2', 1)
        self.photos = [None, None]
        self.video.create_text(WIDTH // 2, HEIGHT // 2, fill='#f1f5f9',
                               text='Waiting for the pose camera')
        self.status = tk.StringVar(value='Waiting for matching camera and pose frames')
        ttk.Label(root, textvariable=self.status, padding=(10, 6)).grid(
            row=2, column=0, columnspan=2, sticky='w',
        )
        root.update_idletasks()
        self.render_robot()

    def pane(self, label, column):
        """Lay out a caption above one exact 640 by 480 canvas."""
        ttk.Label(self.root, text=label, padding=(10, 7)).grid(
            row=0, column=column, sticky='w',
        )
        pane = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, background='#111923',
                         highlightthickness=0, borderwidth=0)
        pane.grid(row=1, column=column)
        return pane

    def draw(self, image, pane, column):
        """Keep image references and replace the current display frame."""
        photo = ImageTk.PhotoImage(image)
        self.photos[column] = photo
        pane.delete('all')
        pane.create_image(0, 0, anchor='nw', image=photo)

    def render_robot(self):
        """Render the latest T2 pose with MuJoCo's fixed-size framebuffer."""
        self.renderer.update_scene(self.retarget.data, camera=self.camera)
        self.renderer.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False
        self.draw(PillowImage.fromarray(self.renderer.render()), self.robot, 1)

    def display(self, pair):
        """Retarget the first person and update both views from one timestamp."""
        image, data = pair
        now = time.monotonic()
        poses = data['poses']
        tracking = bool(poses) and self.retarget.update(
            data['landmark_names'], poses[0], now - self.last_at,
        )
        self.last_at = now
        rgb = PillowImage.fromarray(self.bridge.imgmsg_to_cv2(image, desired_encoding='rgb8'))
        self.draw(ImageOps.pad(rgb, (WIDTH, HEIGHT), color='#111923'), self.video, 0)
        if tracking:
            self.render_robot()
        self.status.set('Tracking person · In-place preview' if tracking
                        else 'Pose unavailable · Holding the last robot pose')

    def tick(self):
        """Use the newest complete pair and skip stale frames if the GUI is busy."""
        if not self.node.context.ok():
            self.root.quit()
            return
        try:
            with self.node.lock:
                pair = self.node.latest
            if pair is not None and pair is not self.last:
                self.display(pair)
                self.last = pair
            elif self.last is not None and time.monotonic() - self.last_at > 1.0:
                self.status.set('Camera feed paused · Holding the last robot pose')
        except KeyboardInterrupt:
            self.root.quit()
            return
        except (CvBridgeError, KeyError, ValueError, RuntimeError) as error:
            self.failure = error
            self.root.quit()
            return
        self.root.after(15, self.tick)


def run_window(node):
    """Spin ROS in the background and keep Tk and MuJoCo rendering on the main thread."""
    try:
        root = tk.Tk()
    except tk.TclError as error:
        raise RuntimeError(f'Could not open the dual pose window: {error}') from error
    executor = SingleThreadedExecutor(context=node.context)
    executor.add_node(node)
    stop = Event()

    def receive():
        try:
            while not stop.is_set() and node.context.ok():
                executor.spin_once(timeout_sec=0.05)
        except ExternalShutdownException:
            pass

    try:
        # The full T2 meshes are expensive to multisample in a software-rendered window.
        node.model.vis.quality.offsamples = 0
        with mujoco.Renderer(node.model, height=HEIGHT, width=WIDTH) as renderer:
            window = PoseWindow(root, node, renderer)
            worker = Thread(target=receive, name='pose-frame-receiver')
            worker.start()
            try:
                root.protocol('WM_DELETE_WINDOW', root.quit)
                root.after_idle(window.tick)
                root.mainloop()
            finally:
                stop.set()
                worker.join()
            if window.failure is not None:
                raise window.failure
    finally:
        executor.shutdown()
        root.destroy()


def main(args=None):
    """Run the live pose viewer as a ROS node."""
    with rclpy.init(args=args):
        node = PoseViewerNode('live_pose_viewer')
        try:
            node.configure()
            run_window(node)
        except KeyboardInterrupt:
            pass
        except (OSError, ValueError, KeyError, RuntimeError) as error:
            node.get_logger().error(f'Could not run the dual pose viewer: {error}')
            return 1
        finally:
            node.destroy_node()
