# bvh_retarget_node.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Preview CMU BVH motion on the Booster T2 MuJoCo model.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from contextlib import nullcontext | Loads dependency and binds names | module |
| 4 | import math | Loads dependency and binds names | module |
| 5 | from pathlib import Path | Loads dependency and binds names | module |
| 6 | import time | Loads dependency and binds names | module |
| 7 |  | Separator | module |
| 8 | import mujoco | Loads dependency and binds names | module |
| 9 | import rclpy | Loads dependency and binds names | module |
| 10 | from rclpy.executors import ExternalShutdownException | Loads dependency and binds names | module |
| 11 | from rclpy.node import Node | Loads dependency and binds names | module |
| 12 | from sensor_msgs.msg import JointState | Loads dependency and binds names | module |
| 13 |  | Separator | module |
| 14 | from .bvh import read_bvh | Loads dependency and binds names | module |
| 15 | from .lower_body import LowerBodyMotion, retarget_lower_body | Loads dependency and binds names | module |
| 16 | from .upper_body import retarget_upper_body | Loads dependency and binds names | module |
| 17 | from .whole_body import retarget_whole_body | Loads dependency and binds names | module |
| 18 |  | Separator | module |
| 19 |  | Separator | module |
| 20 | RETARGETERS = {"upper": retarget_upper_body, "lower": retarget_lower_body, | Assigns from {'upper': retarget_upper_body, 'lower': retarget_lower_body, 'whole': retarget_whole_body} | module |
| 21 |                "whole": retarget_whole_body} | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 22 |  | Separator | module |
| 23 |  | Separator | module |
| 24 | class BvhRetargetNode(Node): | Defines class BvhRetargetNode. | BvhRetargetNode |
| 25 |     """Publish timed poses and optionally display a MuJoCo preview.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode |
| 26 |  | Separator | BvhRetargetNode |
| 27 |     def configure(self): | Defines configure(self). Load the BVH clip and prepare the MuJoCo playback state. | BvhRetargetNode.configure |
| 28 |         """Load the BVH clip and prepare the MuJoCo playback state.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.configure |
| 29 |         bvh = self.declare_parameter('bvh_path', '').value | Assigns from self.declare_parameter('bvh_path', '').value | BvhRetargetNode.configure |
| 30 |         dataset = self.declare_parameter('dataset_dir', '').value | Assigns from self.declare_parameter('dataset_dir', '').value | BvhRetargetNode.configure |
| 31 |         library = self.declare_parameter('library_path', '').value | Assigns from self.declare_parameter('library_path', '').value | BvhRetargetNode.configure |
| 32 |         model = self.declare_parameter('model_path', '').value | Assigns from self.declare_parameter('model_path', '').value | BvhRetargetNode.configure |
| 33 |         self.mode = self.declare_parameter('mode', 'upper').value | Assigns from self.declare_parameter('mode', 'upper').value | BvhRetargetNode.configure |
| 34 |         speed = self.declare_parameter('speed', 1.0).value | Assigns from self.declare_parameter('speed', 1.0).value | BvhRetargetNode.configure |
| 35 |         self.loop = self.declare_parameter('loop', False).value | Assigns from self.declare_parameter('loop', False).value | BvhRetargetNode.configure |
| 36 |         self.show_viewer = self.declare_parameter('viewer', False).value | Assigns from self.declare_parameter('viewer', False).value | BvhRetargetNode.configure |
| 37 |         if not model or sum(map(bool, (bvh, dataset, library))) != 1: | Branches when not model or sum(map(bool, (bvh, dataset, library))) != 1 | BvhRetargetNode.configure |
| 38 |             raise ValueError('Set model_path and exactly one of bvh_path, dataset_dir or library_path.') | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.configure |
| 39 |         if self.mode not in RETARGETERS: | Branches when self.mode not in RETARGETERS | BvhRetargetNode.configure |
| 40 |             raise ValueError('Playback mode must be upper, lower, or whole.') | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.configure |
| 41 |         if dataset and (not self.show_viewer or self.mode == 'upper'): | Branches when dataset and (not self.show_viewer or self.mode == 'upper') | BvhRetargetNode.configure |
| 42 |             raise ValueError('The action browser requires viewer:=true and mode:=lower or whole.') | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.configure |
| 43 |         if not math.isfinite(speed) or not 0.0 &lt; speed &lt;= 4.0: | Branches when not math.isfinite(speed) or not 0.0 &lt; speed &lt;= 4.0 | BvhRetargetNode.configure |
| 44 |             raise ValueError('Playback speed must be in (0, 4].') | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.configure |
| 45 |  | Separator | BvhRetargetNode.configure |
| 46 |         self.retarget = RETARGETERS[self.mode] | Assigns from RETARGETERS[self.mode] | BvhRetargetNode.configure |
| 47 |         self.dataset = Path(dataset).expanduser() if dataset else None | Assigns from Path(dataset).expanduser() if dataset else None | BvhRetargetNode.configure |
| 48 |         model_path = Path(model).expanduser().resolve() | Assigns from Path(model).expanduser().resolve() | BvhRetargetNode.configure |
| 49 |         motion = None | Assigns from None | BvhRetargetNode.configure |
| 50 |         if library: | Branches when library | BvhRetargetNode.configure |
| 51 |             from .batch import load_preview | Loads dependency and binds names | BvhRetargetNode.configure |
| 52 |             self.model, motion = load_preview(Path(library).expanduser(), model_path, self.mode) | Assigns from load_preview(Path(library).expanduser(), model_path, self.mode) | BvhRetargetNode.configure |
| 53 |         else: | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.configure |
| 54 |             self.model = mujoco.MjModel.from_xml_path(str(model_path)) | Assigns from mujoco.MjModel.from_xml_path(str(model_path)) | BvhRetargetNode.configure |
| 55 |         self.data = mujoco.MjData(self.model) | Assigns from mujoco.MjData(self.model) | BvhRetargetNode.configure |
| 56 |         self.speed = speed | Assigns from speed | BvhRetargetNode.configure |
| 57 |         self.motion = None | Assigns from None | BvhRetargetNode.configure |
| 58 |         self.finished = False | Assigns from False | BvhRetargetNode.configure |
| 59 |         self.publisher = self.create_publisher(JointState, '/booster_t2/retarget/joint_states', 10) | Assigns from self.create_publisher(JointState, '/booster_t2/retarget/joint_states', 10) | BvhRetargetNode.configure |
| 60 |         if motion is not None: | Branches when motion is not None | BvhRetargetNode.configure |
| 61 |             self.set_motion(motion) | Invokes self.set_motion | BvhRetargetNode.configure |
| 62 |         elif bvh: | Branches when bvh | BvhRetargetNode.configure |
| 63 |             clip = read_bvh(Path(bvh).expanduser()) | Assigns from read_bvh(Path(bvh).expanduser()) | BvhRetargetNode.configure |
| 64 |             self.set_motion(self.retarget(clip, self.model)) | Invokes self.set_motion | BvhRetargetNode.configure |
| 65 |         else: | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.configure |
| 66 |             self.reset_pose() | Invokes self.reset_pose | BvhRetargetNode.configure |
| 67 |  | Separator | BvhRetargetNode |
| 68 |     def reset_pose(self): | Defines reset_pose(self). Put the preview at rest before the first clip and between selections. | BvhRetargetNode.reset_pose |
| 69 |         """Put the preview at rest before the first clip and between selections.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.reset_pose |
| 70 |         mujoco.mj_resetData(self.model, self.data) | Invokes mujoco.mj_resetData | BvhRetargetNode.reset_pose |
| 71 |         if self.mode == 'lower': | Branches when self.mode == 'lower' | BvhRetargetNode.reset_pose |
| 72 |             for side, angle in (('left', -1.3), ('right', 1.3)): | Iterates (('left', -1.3), ('right', 1.3)) as (side, angle) | BvhRetargetNode.reset_pose |
| 73 |                 self.data.joint(f'{side}_shoulder_roll_joint').qpos[0] = angle | Assigns from angle | BvhRetargetNode.reset_pose |
| 74 |         mujoco.mj_forward(self.model, self.data) | Invokes mujoco.mj_forward | BvhRetargetNode.reset_pose |
| 75 |  | Separator | BvhRetargetNode |
| 76 |     def set_motion(self, motion): | Defines set_motion(self, motion). Start a prepared clip from its first pose. | BvhRetargetNode.set_motion |
| 77 |         """Start a prepared clip from its first pose.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.set_motion |
| 78 |         self.motion = motion | Assigns from motion | BvhRetargetNode.set_motion |
| 79 |         self.finished = False | Assigns from False | BvhRetargetNode.set_motion |
| 80 |         self.reset_pose() | Invokes self.reset_pose | BvhRetargetNode.set_motion |
| 81 |         self.apply_pose(motion.positions[0], 0, 0, 0.) | Invokes self.apply_pose | BvhRetargetNode.set_motion |
| 82 |         self.start_time = time.monotonic() | Assigns from time.monotonic() | BvhRetargetNode.set_motion |
| 83 |         self.get_logger().info( | Invokes self.get_logger().info | BvhRetargetNode.set_motion |
| 84 |             f'Retargeted {len(motion.positions)} frames to ' | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.set_motion |
| 85 |             f'{len(motion.joint_names)} T2 joints for {self.mode}-body playback.', | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.set_motion |
| 86 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.set_motion |
| 87 |  | Separator | BvhRetargetNode |
| 88 |     def apply_pose(self, angles, index, next_index, fraction): | Defines apply_pose(self, angles, index, next_index, fraction). Write a retargeted pose and interpolated base height into MuJoCo. | BvhRetargetNode.apply_pose |
| 89 |         """Write a retargeted pose and interpolated base height into MuJoCo.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.apply_pose |
| 90 |         self.data.qpos[self.motion.qpos_indices] = angles | Assigns from angles | BvhRetargetNode.apply_pose |
| 91 |         if isinstance(self.motion, LowerBodyMotion): | Branches when isinstance(self.motion, LowerBodyMotion) | BvhRetargetNode.apply_pose |
| 92 |             heights = self.motion.heights | Assigns from self.motion.heights | BvhRetargetNode.apply_pose |
| 93 |             self.data.qpos[self.motion.height_index] = ( | Assigns from heights[index] + fraction * (heights[next_index] - heights[index]) | BvhRetargetNode.apply_pose |
| 94 |                 heights[index] + fraction * (heights[next_index] - heights[index]) | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.apply_pose |
| 95 |             ) | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.apply_pose |
| 96 |             if self.motion.root_xy is not None: | Branches when self.motion.root_xy is not None | BvhRetargetNode.apply_pose |
| 97 |                 xy = self.motion.root_xy | Assigns from self.motion.root_xy | BvhRetargetNode.apply_pose |
| 98 |                 yaw = self.motion.root_yaw | Assigns from self.motion.root_yaw | BvhRetargetNode.apply_pose |
| 99 |                 base = self.motion.height_index - 2 | Assigns from self.motion.height_index - 2 | BvhRetargetNode.apply_pose |
| 100 |                 self.data.qpos[base:base + 2] = xy[index] + fraction * (xy[next_index] - xy[index]) | Assigns from xy[index] + fraction * (xy[next_index] - xy[index]) | BvhRetargetNode.apply_pose |
| 101 |                 angle = yaw[index] + fraction * (yaw[next_index] - yaw[index]) | Assigns from yaw[index] + fraction * (yaw[next_index] - yaw[index]) | BvhRetargetNode.apply_pose |
| 102 |                 self.data.qpos[base + 3:base + 7] = ( | Assigns from (math.cos(angle / 2.0), 0.0, 0.0, math.sin(angle / 2.0)) | BvhRetargetNode.apply_pose |
| 103 |                     math.cos(angle / 2.0), 0., 0., math.sin(angle / 2.0), | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.apply_pose |
| 104 |                 ) | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.apply_pose |
| 105 |         mujoco.mj_forward(self.model, self.data) | Invokes mujoco.mj_forward | BvhRetargetNode.apply_pose |
| 106 |  | Separator | BvhRetargetNode |
| 107 |     def play(self, viewer): | Defines play(self, viewer). Play back retargeted poses with interpolation. | BvhRetargetNode.play |
| 108 |         """Play back retargeted poses with interpolation.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.play |
| 109 |         self.start_time = time.monotonic() | Assigns from time.monotonic() | BvhRetargetNode.play |
| 110 |         timer = self.create_timer(1.0 / 60.0, lambda: self.advance(viewer)) | Assigns from self.create_timer(1.0 / 60.0, lambda: self.advance(viewer)) | BvhRetargetNode.play |
| 111 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.play |
| 112 |             while rclpy.ok() and (viewer.is_running() if viewer else not self.finished): | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.play |
| 113 |                 rclpy.spin_once(self, timeout_sec=0.05) | Invokes rclpy.spin_once | BvhRetargetNode.play |
| 114 |         finally: | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.play |
| 115 |             timer.cancel() | Invokes timer.cancel | BvhRetargetNode.play |
| 116 |  | Separator | BvhRetargetNode |
| 117 |     def advance(self, viewer): | Defines advance(self, viewer). Advance the MuJoCo pose and publish the corresponding preview state. | BvhRetargetNode.advance |
| 118 |         """Advance the MuJoCo pose and publish the corresponding preview state.""" | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.advance |
| 119 |         if self.motion is None or self.finished: | Branches when self.motion is None or self.finished | BvhRetargetNode.advance |
| 120 |             if viewer: | Branches when viewer | BvhRetargetNode.advance |
| 121 |                 viewer.sync() | Invokes viewer.sync | BvhRetargetNode.advance |
| 122 |             return | Returns without a value | BvhRetargetNode.advance |
| 123 |         frames = self.motion.positions | Assigns from self.motion.positions | BvhRetargetNode.advance |
| 124 |         source_index = (time.monotonic() - self.start_time) * self.speed / self.motion.frame_time | Assigns from (time.monotonic() - self.start_time) * self.speed / self.motion.frame_time | BvhRetargetNode.advance |
| 125 |         last_index = len(frames) - 1 | Assigns from len(frames) - 1 | BvhRetargetNode.advance |
| 126 |         if self.loop and last_index: | Branches when self.loop and last_index | BvhRetargetNode.advance |
| 127 |             source_index %= last_index | Assigns from last_index | BvhRetargetNode.advance |
| 128 |         else: | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.advance |
| 129 |             source_index = min(source_index, last_index) | Assigns from min(source_index, last_index) | BvhRetargetNode.advance |
| 130 |             self.finished = source_index == last_index | Assigns from source_index == last_index | BvhRetargetNode.advance |
| 131 |         index = int(source_index) | Assigns from int(source_index) | BvhRetargetNode.advance |
| 132 |         fraction = source_index - index | Assigns from source_index - index | BvhRetargetNode.advance |
| 133 |         next_index = min(index + 1, last_index) | Assigns from min(index + 1, last_index) | BvhRetargetNode.advance |
| 134 |         angles = frames[index] + fraction * (frames[next_index] - frames[index]) | Assigns from frames[index] + fraction * (frames[next_index] - frames[index]) | BvhRetargetNode.advance |
| 135 |         with viewer.lock() if viewer else nullcontext(): | Continuing expression, declaration or block. Inspect adjoining lines. | BvhRetargetNode.advance |
| 136 |             self.apply_pose(angles, index, next_index, fraction) | Invokes self.apply_pose | BvhRetargetNode.advance |
| 137 |             if viewer and self.mode == 'whole': | Branches when viewer and self.mode == 'whole' | BvhRetargetNode.advance |
| 138 |                 viewer.cam.lookat[:2] = self.data.joint('world_joint').qpos[:2] | Assigns from self.data.joint('world_joint').qpos[:2] | BvhRetargetNode.advance |
| 139 |         if viewer: | Branches when viewer | BvhRetargetNode.advance |
| 140 |             viewer.sync() | Invokes viewer.sync | BvhRetargetNode.advance |
| 141 |  | Separator | BvhRetargetNode.advance |
| 142 |         message = JointState() | Assigns from JointState() | BvhRetargetNode.advance |
| 143 |         message.header.stamp = self.get_clock().now().to_msg() | Assigns from self.get_clock().now().to_msg() | BvhRetargetNode.advance |
| 144 |         message.name = list(self.motion.joint_names) | Assigns from list(self.motion.joint_names) | BvhRetargetNode.advance |
| 145 |         message.position = angles.tolist() | Assigns from angles.tolist() | BvhRetargetNode.advance |
| 146 |         self.publisher.publish(message) | Invokes self.publisher.publish | BvhRetargetNode.advance |
| 147 |         if self.finished: | Branches when self.finished | BvhRetargetNode.advance |
| 148 |             self.get_logger().info('BVH playback complete.') | Invokes self.get_logger().info | BvhRetargetNode.advance |
| 149 |  | Separator | module |
| 150 |  | Separator | module |
| 151 | def main(args=None): | Defines main(args=None). Run the retargeting node as a GUI or headless preview. | main |
| 152 |     """Run the retargeting node as a GUI or headless preview.""" | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 153 |     with rclpy.init(args=args): | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 154 |         node = BvhRetargetNode('bvh_retarget_node') | Assigns from BvhRetargetNode('bvh_retarget_node') | main |
| 155 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 156 |             node.configure() | Invokes node.configure | main |
| 157 |             if node.dataset is not None: | Branches when node.dataset is not None | main |
| 158 |                 from .action_browser import run_action_browser | Loads dependency and binds names | main |
| 159 |  | Separator | main |
| 160 |                 run_action_browser(node) | Invokes run_action_browser | main |
| 161 |             elif node.show_viewer: | Branches when node.show_viewer | main |
| 162 |                 from mujoco import viewer | Loads dependency and binds names | main |
| 163 |  | Separator | main |
| 164 |                 with viewer.launch_passive(node.model, node.data) as handle: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 165 |                     with handle.lock(): | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 166 |                         handle.cam.lookat[:] = (0.0, 0.0, 1.08 if node.mode == 'upper' else 0.73) | Assigns from (0.0, 0.0, 1.08 if node.mode == 'upper' else 0.73) | main |
| 167 |                         handle.cam.distance = 2.6 if node.mode == 'upper' else 2.75 | Assigns from 2.6 if node.mode == 'upper' else 2.75 | main |
| 168 |                         handle.cam.azimuth = 140.0 | Assigns from 140.0 | main |
| 169 |                         handle.cam.elevation = -10.0 | Assigns from -10.0 | main |
| 170 |                     node.play(handle) | Invokes node.play | main |
| 171 |             else: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 172 |                 node.play(None) | Invokes node.play | main |
| 173 |         except (KeyboardInterrupt, ExternalShutdownException): | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 174 |             pass | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 175 |         except (ImportError, OSError, ValueError, KeyError, RuntimeError) as error: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 176 |             node.get_logger().error(f'BVH retargeting failed: {error}') | Invokes node.get_logger().error | main |
| 177 |             return 1 | Returns 1 | main |
| 178 |         finally: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 179 |             node.destroy_node() | Invokes node.destroy_node | main |
