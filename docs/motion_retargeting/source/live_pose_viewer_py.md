# live_pose_viewer.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Show timestamp-matched camera and MuJoCo views of a live human pose.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | import json | Loads dependency and binds names | module |
| 4 | from pathlib import Path | Loads dependency and binds names | module |
| 5 | from threading import Event, Lock, Thread | Loads dependency and binds names | module |
| 6 | import time | Loads dependency and binds names | module |
| 7 | import tkinter as tk | Loads dependency and binds names | module |
| 8 | from tkinter import ttk | Loads dependency and binds names | module |
| 9 |  | Separator | module |
| 10 | from cv_bridge import CvBridge, CvBridgeError | Loads dependency and binds names | module |
| 11 | import mujoco | Loads dependency and binds names | module |
| 12 | from PIL import Image as PillowImage, ImageOps, ImageTk | Loads dependency and binds names | module |
| 13 | import rclpy | Loads dependency and binds names | module |
| 14 | from rclpy.executors import ExternalShutdownException, SingleThreadedExecutor | Loads dependency and binds names | module |
| 15 | from rclpy.node import Node | Loads dependency and binds names | module |
| 16 | from rclpy.qos import QoSProfile, ReliabilityPolicy | Loads dependency and binds names | module |
| 17 | from sensor_msgs.msg import Image | Loads dependency and binds names | module |
| 18 | from std_msgs.msg import String | Loads dependency and binds names | module |
| 19 |  | Separator | module |
| 20 | from .live_pose import LivePose | Loads dependency and binds names | module |
| 21 |  | Separator | module |
| 22 |  | Separator | module |
| 23 | WIDTH, HEIGHT = 640, 480 | Assigns from (640, 480) | module |
| 24 |  | Separator | module |
| 25 |  | Separator | module |
| 26 | class PoseViewerNode(Node): | Defines class PoseViewerNode. | PoseViewerNode |
| 27 |     """Pair the pose results and overlay using the original camera header.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode |
| 28 |  | Separator | PoseViewerNode |
| 29 |     def configure(self): | Defines configure(self). Load the simulation model and connect to the ROS pose outputs. | PoseViewerNode.configure |
| 30 |         """Load the simulation model and connect to the ROS pose outputs.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.configure |
| 31 |         model = self.declare_parameter('model_path', '').value | Assigns from self.declare_parameter('model_path', '').value | PoseViewerNode.configure |
| 32 |         overlay = self.declare_parameter( | Assigns from self.declare_parameter('overlay_topic', '/humanoid/perception/human_pose/overlay').value | PoseViewerNode.configure |
| 33 |             'overlay_topic', '/humanoid/perception/human_pose/overlay', | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.configure |
| 34 |         ).value | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.configure |
| 35 |         results = self.declare_parameter('results_topic', '/humanoid/perception/human_pose').value | Assigns from self.declare_parameter('results_topic', '/humanoid/perception/human_pose').value | PoseViewerNode.configure |
| 36 |         self.model = mujoco.MjModel.from_xml_path(str(Path(model).expanduser().resolve())) | Assigns from mujoco.MjModel.from_xml_path(str(Path(model).expanduser().resolve())) | PoseViewerNode.configure |
| 37 |         self.lock = Lock() | Assigns from Lock() | PoseViewerNode.configure |
| 38 |         self.image_parts, self.pose_parts = {}, {} | Assigns from ({}, {}) | PoseViewerNode.configure |
| 39 |         self.latest = None | Assigns from None | PoseViewerNode.configure |
| 40 |         image_qos = QoSProfile(depth=4, reliability=ReliabilityPolicy.BEST_EFFORT) | Assigns from QoSProfile(depth=4, reliability=ReliabilityPolicy.BEST_EFFORT) | PoseViewerNode.configure |
| 41 |         self.create_subscription(Image, overlay, self.on_image, image_qos) | Invokes self.create_subscription | PoseViewerNode.configure |
| 42 |         self.create_subscription(String, results, self.on_result, 10) | Invokes self.create_subscription | PoseViewerNode.configure |
| 43 |  | Separator | PoseViewerNode |
| 44 |     def on_image(self, image): | Defines on_image(self, image). Queue an annotated image until its pose result arrives. | PoseViewerNode.on_image |
| 45 |         """Queue an annotated image until its pose result arrives.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.on_image |
| 46 |         header = image.header | Assigns from image.header | PoseViewerNode.on_image |
| 47 |         key = (header.frame_id, header.stamp.sec, header.stamp.nanosec) | Assigns from (header.frame_id, header.stamp.sec, header.stamp.nanosec) | PoseViewerNode.on_image |
| 48 |         self.pair(key, image, self.image_parts, self.pose_parts, image_first=True) | Invokes self.pair | PoseViewerNode.on_image |
| 49 |  | Separator | PoseViewerNode |
| 50 |     def on_result(self, message): | Defines on_result(self, message). Queue a pose result until its corresponding annotated image arrives. | PoseViewerNode.on_result |
| 51 |         """Queue a pose result until its corresponding annotated image arrives.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.on_result |
| 52 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.on_result |
| 53 |             data = json.loads(message.data) | Assigns from json.loads(message.data) | PoseViewerNode.on_result |
| 54 |             header, names = data['header'], data['landmark_names'] | Assigns from (data['header'], data['landmark_names']) | PoseViewerNode.on_result |
| 55 |             stamp = header['stamp'] | Assigns from header['stamp'] | PoseViewerNode.on_result |
| 56 |             key = (header['frame_id'], int(stamp['sec']), int(stamp['nanosec'])) | Assigns from (header['frame_id'], int(stamp['sec']), int(stamp['nanosec'])) | PoseViewerNode.on_result |
| 57 |             if len(names) != 33: | Branches when len(names) != 33 | PoseViewerNode.on_result |
| 58 |                 return | Returns without a value | PoseViewerNode.on_result |
| 59 |         except (KeyError, TypeError, ValueError) as error: | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.on_result |
| 60 |             self.get_logger().warning(f'Ignoring invalid pose result: {error}', | Invokes self.get_logger().warning | PoseViewerNode.on_result |
| 61 |                                       throttle_duration_sec=5.0) | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.on_result |
| 62 |             return | Returns without a value | PoseViewerNode.on_result |
| 63 |         self.pair(key, data, self.pose_parts, self.image_parts, image_first=False) | Invokes self.pair | PoseViewerNode.on_result |
| 64 |  | Separator | PoseViewerNode |
| 65 |     def pair(self, key, item, mine, other, image_first): | Defines pair(self, key, item, mine, other, image_first). Publish complete pairs and bound memory when either topic drops frames. | PoseViewerNode.pair |
| 66 |         """Publish complete pairs and bound memory when either topic drops frames.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.pair |
| 67 |         match = other.pop(key, None) | Assigns from other.pop(key, None) | PoseViewerNode.pair |
| 68 |         if match is None: | Branches when match is None | PoseViewerNode.pair |
| 69 |             mine[key] = item | Assigns from item | PoseViewerNode.pair |
| 70 |             if len(mine) &gt; 8: | Branches when len(mine) &gt; 8 | PoseViewerNode.pair |
| 71 |                 del mine[next(iter(mine))] | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.pair |
| 72 |             return | Returns without a value | PoseViewerNode.pair |
| 73 |         with self.lock: | Continuing expression, declaration or block. Inspect adjoining lines. | PoseViewerNode.pair |
| 74 |             self.latest = (item, match) if image_first else (match, item) | Assigns from (item, match) if image_first else (match, item) | PoseViewerNode.pair |
| 75 |  | Separator | module |
| 76 |  | Separator | module |
| 77 | class PoseWindow: | Defines class PoseWindow. | PoseWindow |
| 78 |     """Render two fixed-size views from the same camera sample.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow |
| 79 |  | Separator | PoseWindow |
| 80 |     def __init__(self, root, node, renderer): | Defines __init__(self, root, node, renderer). Runs on invocation. | PoseWindow.__init__ |
| 81 |         self.root, self.node, self.renderer = root, node, renderer | Assigns from (root, node, renderer) | PoseWindow.__init__ |
| 82 |         self.retarget = LivePose(node.model) | Assigns from LivePose(node.model) | PoseWindow.__init__ |
| 83 |         self.camera = mujoco.MjvCamera() | Assigns from mujoco.MjvCamera() | PoseWindow.__init__ |
| 84 |         self.camera.lookat[:] = (0., 0., 0.76) | Assigns from (0.0, 0.0, 0.76) | PoseWindow.__init__ |
| 85 |         self.camera.distance, self.camera.azimuth, self.camera.elevation = 3.0, 145., -9. | Assigns from (3.0, 145.0, -9.0) | PoseWindow.__init__ |
| 86 |         self.bridge = CvBridge() | Assigns from CvBridge() | PoseWindow.__init__ |
| 87 |         self.last = None | Assigns from None | PoseWindow.__init__ |
| 88 |         self.last_at = time.monotonic() | Assigns from time.monotonic() | PoseWindow.__init__ |
| 89 |         self.failure = None | Assigns from None | PoseWindow.__init__ |
| 90 |  | Separator | PoseWindow.__init__ |
| 91 |         root.title('Booster T2 \| Human Pose and MuJoCo') | Invokes root.title | PoseWindow.__init__ |
| 92 |         root.resizable(False, False) | Invokes root.resizable | PoseWindow.__init__ |
| 93 |         self.video = self.pane('Camera playback · 33-point pose', 0) | Assigns from self.pane('Camera playback · 33-point pose', 0) | PoseWindow.__init__ |
| 94 |         self.robot = self.pane('MuJoCo · Booster T2', 1) | Assigns from self.pane('MuJoCo · Booster T2', 1) | PoseWindow.__init__ |
| 95 |         self.photos = [None, None] | Assigns from [None, None] | PoseWindow.__init__ |
| 96 |         self.video.create_text(WIDTH // 2, HEIGHT // 2, fill='#f1f5f9', | Invokes self.video.create_text | PoseWindow.__init__ |
| 97 |                                text='Waiting for the pose camera') | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.__init__ |
| 98 |         self.status = tk.StringVar(value='Waiting for matching camera and pose frames') | Assigns from tk.StringVar(value='Waiting for matching camera and pose frames') | PoseWindow.__init__ |
| 99 |         ttk.Label(root, textvariable=self.status, padding=(10, 6)).grid( | Invokes ttk.Label(root, textvariable=self.status, padding=(10, 6)).grid | PoseWindow.__init__ |
| 100 |             row=2, column=0, columnspan=2, sticky='w', | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.__init__ |
| 101 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.__init__ |
| 102 |         root.update_idletasks() | Invokes root.update_idletasks | PoseWindow.__init__ |
| 103 |         self.render_robot() | Invokes self.render_robot | PoseWindow.__init__ |
| 104 |  | Separator | PoseWindow |
| 105 |     def pane(self, label, column): | Defines pane(self, label, column). Lay out a caption above one exact 640 by 480 canvas. | PoseWindow.pane |
| 106 |         """Lay out a caption above one exact 640 by 480 canvas.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.pane |
| 107 |         ttk.Label(self.root, text=label, padding=(10, 7)).grid( | Invokes ttk.Label(self.root, text=label, padding=(10, 7)).grid | PoseWindow.pane |
| 108 |             row=0, column=column, sticky='w', | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.pane |
| 109 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.pane |
| 110 |         pane = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, background='#111923', | Assigns from tk.Canvas(self.root, width=WIDTH, height=HEIGHT, background='#111923', highlightthickness=0, borderwidth=0) | PoseWindow.pane |
| 111 |                          highlightthickness=0, borderwidth=0) | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.pane |
| 112 |         pane.grid(row=1, column=column) | Invokes pane.grid | PoseWindow.pane |
| 113 |         return pane | Returns pane | PoseWindow.pane |
| 114 |  | Separator | PoseWindow |
| 115 |     def draw(self, image, pane, column): | Defines draw(self, image, pane, column). Keep image references and replace the current display frame. | PoseWindow.draw |
| 116 |         """Keep image references and replace the current display frame.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.draw |
| 117 |         photo = ImageTk.PhotoImage(image) | Assigns from ImageTk.PhotoImage(image) | PoseWindow.draw |
| 118 |         self.photos[column] = photo | Assigns from photo | PoseWindow.draw |
| 119 |         pane.delete('all') | Invokes pane.delete | PoseWindow.draw |
| 120 |         pane.create_image(0, 0, anchor='nw', image=photo) | Invokes pane.create_image | PoseWindow.draw |
| 121 |  | Separator | PoseWindow |
| 122 |     def render_robot(self): | Defines render_robot(self). Render the latest T2 pose with MuJoCo's fixed-size framebuffer. | PoseWindow.render_robot |
| 123 |         """Render the latest T2 pose with MuJoCo's fixed-size framebuffer.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.render_robot |
| 124 |         self.renderer.update_scene(self.retarget.data, camera=self.camera) | Invokes self.renderer.update_scene | PoseWindow.render_robot |
| 125 |         self.renderer.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False | Assigns from False | PoseWindow.render_robot |
| 126 |         self.draw(PillowImage.fromarray(self.renderer.render()), self.robot, 1) | Invokes self.draw | PoseWindow.render_robot |
| 127 |  | Separator | PoseWindow |
| 128 |     def display(self, pair): | Defines display(self, pair). Retarget the first person and update both views from one timestamp. | PoseWindow.display |
| 129 |         """Retarget the first person and update both views from one timestamp.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.display |
| 130 |         image, data = pair | Assigns from pair | PoseWindow.display |
| 131 |         now = time.monotonic() | Assigns from time.monotonic() | PoseWindow.display |
| 132 |         poses = data['poses'] | Assigns from data['poses'] | PoseWindow.display |
| 133 |         tracking = bool(poses) and self.retarget.update( | Assigns from bool(poses) and self.retarget.update(data['landmark_names'], poses[0], now - self.last_at) | PoseWindow.display |
| 134 |             data['landmark_names'], poses[0], now - self.last_at, | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.display |
| 135 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.display |
| 136 |         self.last_at = now | Assigns from now | PoseWindow.display |
| 137 |         rgb = PillowImage.fromarray(self.bridge.imgmsg_to_cv2(image, desired_encoding='rgb8')) | Assigns from PillowImage.fromarray(self.bridge.imgmsg_to_cv2(image, desired_encoding='rgb8')) | PoseWindow.display |
| 138 |         self.draw(ImageOps.pad(rgb, (WIDTH, HEIGHT), color='#111923'), self.video, 0) | Invokes self.draw | PoseWindow.display |
| 139 |         if tracking: | Branches when tracking | PoseWindow.display |
| 140 |             self.render_robot() | Invokes self.render_robot | PoseWindow.display |
| 141 |         self.status.set('Tracking person · In-place preview' if tracking | Invokes self.status.set | PoseWindow.display |
| 142 |                         else 'Pose unavailable · Holding the last robot pose') | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.display |
| 143 |  | Separator | PoseWindow |
| 144 |     def tick(self): | Defines tick(self). Use the newest complete pair and skip stale frames if the GUI is busy. | PoseWindow.tick |
| 145 |         """Use the newest complete pair and skip stale frames if the GUI is busy.""" | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.tick |
| 146 |         if not self.node.context.ok(): | Branches when not self.node.context.ok() | PoseWindow.tick |
| 147 |             self.root.quit() | Invokes self.root.quit | PoseWindow.tick |
| 148 |             return | Returns without a value | PoseWindow.tick |
| 149 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.tick |
| 150 |             with self.node.lock: | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.tick |
| 151 |                 pair = self.node.latest | Assigns from self.node.latest | PoseWindow.tick |
| 152 |             if pair is not None and pair is not self.last: | Branches when pair is not None and pair is not self.last | PoseWindow.tick |
| 153 |                 self.display(pair) | Invokes self.display | PoseWindow.tick |
| 154 |                 self.last = pair | Assigns from pair | PoseWindow.tick |
| 155 |             elif self.last is not None and time.monotonic() - self.last_at &gt; 1.0: | Branches when self.last is not None and time.monotonic() - self.last_at &gt; 1.0 | PoseWindow.tick |
| 156 |                 self.status.set('Camera feed paused · Holding the last robot pose') | Invokes self.status.set | PoseWindow.tick |
| 157 |         except KeyboardInterrupt: | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.tick |
| 158 |             self.root.quit() | Invokes self.root.quit | PoseWindow.tick |
| 159 |             return | Returns without a value | PoseWindow.tick |
| 160 |         except (CvBridgeError, KeyError, ValueError, RuntimeError) as error: | Continuing expression, declaration or block. Inspect adjoining lines. | PoseWindow.tick |
| 161 |             self.failure = error | Assigns from error | PoseWindow.tick |
| 162 |             self.root.quit() | Invokes self.root.quit | PoseWindow.tick |
| 163 |             return | Returns without a value | PoseWindow.tick |
| 164 |         self.root.after(15, self.tick) | Invokes self.root.after | PoseWindow.tick |
| 165 |  | Separator | module |
| 166 |  | Separator | module |
| 167 | def run_window(node): | Defines run_window(node). Spin ROS in the background and keep Tk and MuJoCo rendering on the main thread. | run_window |
| 168 |     """Spin ROS in the background and keep Tk and MuJoCo rendering on the main thread.""" | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 169 |     try: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 170 |         root = tk.Tk() | Assigns from tk.Tk() | run_window |
| 171 |     except tk.TclError as error: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 172 |         raise RuntimeError(f'Could not open the dual pose window: {error}') from error | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 173 |     executor = SingleThreadedExecutor(context=node.context) | Assigns from SingleThreadedExecutor(context=node.context) | run_window |
| 174 |     executor.add_node(node) | Invokes executor.add_node | run_window |
| 175 |     stop = Event() | Assigns from Event() | run_window |
| 176 |  | Separator | run_window |
| 177 |     def receive(): | Defines receive(). Runs on invocation. | run_window.receive |
| 178 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window.receive |
| 179 |             while not stop.is_set() and node.context.ok(): | Continuing expression, declaration or block. Inspect adjoining lines. | run_window.receive |
| 180 |                 executor.spin_once(timeout_sec=0.05) | Invokes executor.spin_once | run_window.receive |
| 181 |         except ExternalShutdownException: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window.receive |
| 182 |             pass | Continuing expression, declaration or block. Inspect adjoining lines. | run_window.receive |
| 183 |  | Separator | run_window |
| 184 |     try: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 185 |         # The full T2 meshes are expensive to multisample in a software-rendered window. | Comment or directive | run_window |
| 186 |         node.model.vis.quality.offsamples = 0 | Assigns from 0 | run_window |
| 187 |         with mujoco.Renderer(node.model, height=HEIGHT, width=WIDTH) as renderer: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 188 |             window = PoseWindow(root, node, renderer) | Assigns from PoseWindow(root, node, renderer) | run_window |
| 189 |             worker = Thread(target=receive, name='pose-frame-receiver') | Assigns from Thread(target=receive, name='pose-frame-receiver') | run_window |
| 190 |             worker.start() | Invokes worker.start | run_window |
| 191 |             try: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 192 |                 root.protocol('WM_DELETE_WINDOW', root.quit) | Invokes root.protocol | run_window |
| 193 |                 root.after_idle(window.tick) | Invokes root.after_idle | run_window |
| 194 |                 root.mainloop() | Invokes root.mainloop | run_window |
| 195 |             finally: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 196 |                 stop.set() | Invokes stop.set | run_window |
| 197 |                 worker.join() | Invokes worker.join | run_window |
| 198 |             if window.failure is not None: | Branches when window.failure is not None | run_window |
| 199 |                 raise window.failure | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 200 |     finally: | Continuing expression, declaration or block. Inspect adjoining lines. | run_window |
| 201 |         executor.shutdown() | Invokes executor.shutdown | run_window |
| 202 |         root.destroy() | Invokes root.destroy | run_window |
| 203 |  | Separator | module |
| 204 |  | Separator | module |
| 205 | def main(args=None): | Defines main(args=None). Run the live pose viewer as a ROS node. | main |
| 206 |     """Run the live pose viewer as a ROS node.""" | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 207 |     with rclpy.init(args=args): | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 208 |         node = PoseViewerNode('live_pose_viewer') | Assigns from PoseViewerNode('live_pose_viewer') | main |
| 209 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 210 |             node.configure() | Invokes node.configure | main |
| 211 |             run_window(node) | Invokes run_window | main |
| 212 |         except KeyboardInterrupt: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 213 |             pass | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 214 |         except (OSError, ValueError, KeyError, RuntimeError) as error: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 215 |             node.get_logger().error(f'Could not run the dual pose viewer: {error}') | Invokes node.get_logger().error | main |
| 216 |             return 1 | Returns 1 | main |
| 217 |         finally: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 218 |             node.destroy_node() | Invokes node.destroy_node | main |
