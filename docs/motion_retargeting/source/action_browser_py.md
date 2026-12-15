# action_browser.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/action_browser.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Render the T2 and its local CMU action catalog in one desktop window.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from concurrent.futures import ThreadPoolExecutor | Loads dependency and binds names | module |
| 4 | from threading import Event | Loads dependency and binds names | module |
| 5 | import time | Loads dependency and binds names | module |
| 6 | import tkinter as tk | Loads dependency and binds names | module |
| 7 | from tkinter import ttk | Loads dependency and binds names | module |
| 8 |  | Separator | module |
| 9 | import mujoco | Loads dependency and binds names | module |
| 10 | from PIL import Image, ImageTk | Loads dependency and binds names | module |
| 11 | import rclpy | Loads dependency and binds names | module |
| 12 | from rclpy.executors import ExternalShutdownException | Loads dependency and binds names | module |
| 13 |  | Separator | module |
| 14 | from .bvh import read_bvh | Loads dependency and binds names | module |
| 15 | from .catalog import read_catalog | Loads dependency and binds names | module |
| 16 |  | Separator | module |
| 17 |  | Separator | module |
| 18 | class ActionBrowser: | Defines class ActionBrowser. | ActionBrowser |
| 19 |     """Display a MuJoCo viewport and start playback when a clip is selected.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser |
| 20 |  | Separator | ActionBrowser |
| 21 |     def __init__(self, root, renderer, node, categories): | Defines __init__(self, root, renderer, node, categories). Runs on invocation. | ActionBrowser.__init__ |
| 22 |         self.root, self.renderer, self.node = root, renderer, node | Assigns from (root, renderer, node) | ActionBrowser.__init__ |
| 23 |         self.categories = categories | Assigns from categories | ActionBrowser.__init__ |
| 24 |         self.executor = ThreadPoolExecutor(max_workers=1) | Assigns from ThreadPoolExecutor(max_workers=1) | ActionBrowser.__init__ |
| 25 |         self.cancel_load = Event() | Assigns from Event() | ActionBrowser.__init__ |
| 26 |         self.pending = None | Assigns from None | ActionBrowser.__init__ |
| 27 |         self.paused_at = None | Assigns from None | ActionBrowser.__init__ |
| 28 |         self.active_action = None | Assigns from None | ActionBrowser.__init__ |
| 29 |         self.photo = None | Assigns from None | ActionBrowser.__init__ |
| 30 |         self.last_drag = None | Assigns from None | ActionBrowser.__init__ |
| 31 |         self.camera = mujoco.MjvCamera() | Assigns from mujoco.MjvCamera() | ActionBrowser.__init__ |
| 32 |         self.camera.lookat[:] = (0., 0., 0.73) | Assigns from (0.0, 0.0, 0.73) | ActionBrowser.__init__ |
| 33 |         self.camera.distance, self.camera.azimuth, self.camera.elevation = 2.75, 135., -12. | Assigns from (2.75, 135.0, -12.0) | ActionBrowser.__init__ |
| 34 |  | Separator | ActionBrowser.__init__ |
| 35 |         root.title('Booster T2 \| MuJoCo CMU Actions') | Invokes root.title | ActionBrowser.__init__ |
| 36 |         root.columnconfigure(0, weight=1) | Invokes root.columnconfigure | ActionBrowser.__init__ |
| 37 |         root.rowconfigure(0, weight=1) | Invokes root.rowconfigure | ActionBrowser.__init__ |
| 38 |  | Separator | ActionBrowser.__init__ |
| 39 |         self.viewport = tk.Canvas(root, background='#18222c', highlightthickness=0, | Assigns from tk.Canvas(root, background='#18222c', highlightthickness=0, width=renderer.width, height=renderer.height) | ActionBrowser.__init__ |
| 40 |                                   width=renderer.width, height=renderer.height) | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 41 |         self.viewport.grid(row=0, column=0, sticky='nsew', padx=(12, 0), pady=(12, 0)) | Invokes self.viewport.grid | ActionBrowser.__init__ |
| 42 |         self.image_item = self.viewport.create_image(0, 0) | Assigns from self.viewport.create_image(0, 0) | ActionBrowser.__init__ |
| 43 |         self.viewport.bind('&lt;Button-1&gt;', self.begin_orbit) | Invokes self.viewport.bind | ActionBrowser.__init__ |
| 44 |         self.viewport.bind('&lt;B1-Motion&gt;', self.orbit) | Invokes self.viewport.bind | ActionBrowser.__init__ |
| 45 |         self.viewport.bind('&lt;Button-4&gt;', lambda _event: self.zoom(0.9)) | Invokes self.viewport.bind | ActionBrowser.__init__ |
| 46 |         self.viewport.bind('&lt;Button-5&gt;', lambda _event: self.zoom(1.1)) | Invokes self.viewport.bind | ActionBrowser.__init__ |
| 47 |         self.viewport.bind( | Invokes self.viewport.bind | ActionBrowser.__init__ |
| 48 |             '&lt;MouseWheel&gt;', lambda event: self.zoom(0.9 if event.delta &gt; 0 else 1.1), | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 49 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 50 |         ttk.Label(root, text='Drag to orbit · Scroll to zoom').grid( | Invokes ttk.Label(root, text='Drag to orbit · Scroll to zoom').grid | ActionBrowser.__init__ |
| 51 |             row=1, column=0, sticky='w', padx=12, pady=8, | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 52 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 53 |  | Separator | ActionBrowser.__init__ |
| 54 |         panel = ttk.Frame(root, padding=12) | Assigns from ttk.Frame(root, padding=12) | ActionBrowser.__init__ |
| 55 |         panel.grid(row=0, column=1, rowspan=2, sticky='nsew') | Invokes panel.grid | ActionBrowser.__init__ |
| 56 |         panel.columnconfigure(0, weight=1) | Invokes panel.columnconfigure | ActionBrowser.__init__ |
| 57 |         panel.rowconfigure(3, weight=1) | Invokes panel.rowconfigure | ActionBrowser.__init__ |
| 58 |         ttk.Label(panel, text='CMU action categories', font=('TkDefaultFont', 12, 'bold')).grid( | Invokes ttk.Label(panel, text='CMU action categories', font=('TkDefaultFont', 12, 'bold')).grid | ActionBrowser.__init__ |
| 59 |             row=0, column=0, sticky='w', pady=(0, 8), | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 60 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 61 |         self.category = ttk.Combobox(panel, state='readonly', values=tuple(categories), width=32) | Assigns from ttk.Combobox(panel, state='readonly', values=tuple(categories), width=32) | ActionBrowser.__init__ |
| 62 |         self.category.grid(row=1, column=0, sticky='ew') | Invokes self.category.grid | ActionBrowser.__init__ |
| 63 |         self.category.set(next(iter(categories), 'No actions found')) | Invokes self.category.set | ActionBrowser.__init__ |
| 64 |         self.category.bind('&lt;&lt;ComboboxSelected&gt;&gt;', self.refresh_actions) | Invokes self.category.bind | ActionBrowser.__init__ |
| 65 |         ttk.Label(panel, text='Actions').grid(row=2, column=0, sticky='w', pady=(12, 3)) | Invokes ttk.Label(panel, text='Actions').grid | ActionBrowser.__init__ |
| 66 |  | Separator | ActionBrowser.__init__ |
| 67 |         list_frame = ttk.Frame(panel) | Assigns from ttk.Frame(panel) | ActionBrowser.__init__ |
| 68 |         list_frame.grid(row=3, column=0, sticky='nsew') | Invokes list_frame.grid | ActionBrowser.__init__ |
| 69 |         list_frame.rowconfigure(0, weight=1) | Invokes list_frame.rowconfigure | ActionBrowser.__init__ |
| 70 |         list_frame.columnconfigure(0, weight=1) | Invokes list_frame.columnconfigure | ActionBrowser.__init__ |
| 71 |         self.actions_list = tk.Listbox(list_frame, width=34, height=12, exportselection=False) | Assigns from tk.Listbox(list_frame, width=34, height=12, exportselection=False) | ActionBrowser.__init__ |
| 72 |         self.actions_list.grid(row=0, column=0, sticky='nsew') | Invokes self.actions_list.grid | ActionBrowser.__init__ |
| 73 |         scroll = ttk.Scrollbar(list_frame, orient='vertical', command=self.actions_list.yview) | Assigns from ttk.Scrollbar(list_frame, orient='vertical', command=self.actions_list.yview) | ActionBrowser.__init__ |
| 74 |         scroll.grid(row=0, column=1, sticky='ns') | Invokes scroll.grid | ActionBrowser.__init__ |
| 75 |         self.actions_list.configure(yscrollcommand=scroll.set) | Invokes self.actions_list.configure | ActionBrowser.__init__ |
| 76 |         self.actions_list.bind('&lt;&lt;ListboxSelect&gt;&gt;', self.select_action) | Invokes self.actions_list.bind | ActionBrowser.__init__ |
| 77 |  | Separator | ActionBrowser.__init__ |
| 78 |         controls = ttk.Frame(panel) | Assigns from ttk.Frame(panel) | ActionBrowser.__init__ |
| 79 |         controls.grid(row=4, column=0, sticky='ew', pady=(12, 6)) | Invokes controls.grid | ActionBrowser.__init__ |
| 80 |         self.pause = ttk.Button( | Assigns from ttk.Button(controls, text='Pause', state='disabled', command=self.toggle_pause) | ActionBrowser.__init__ |
| 81 |             controls, text='Pause', state='disabled', command=self.toggle_pause, | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 82 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 83 |         self.pause.pack(side='left', padx=(0, 6)) | Invokes self.pause.pack | ActionBrowser.__init__ |
| 84 |         self.replay = ttk.Button(controls, text='Replay', state='disabled', command=self.restart) | Assigns from ttk.Button(controls, text='Replay', state='disabled', command=self.restart) | ActionBrowser.__init__ |
| 85 |         self.replay.pack(side='left', padx=(0, 6)) | Invokes self.replay.pack | ActionBrowser.__init__ |
| 86 |         self.loop = tk.BooleanVar(value=node.loop) | Assigns from tk.BooleanVar(value=node.loop) | ActionBrowser.__init__ |
| 87 |         ttk.Checkbutton(controls, text='Loop', variable=self.loop).pack(side='left') | Invokes ttk.Checkbutton(controls, text='Loop', variable=self.loop).pack | ActionBrowser.__init__ |
| 88 |  | Separator | ActionBrowser.__init__ |
| 89 |         message = ( | Assigns from 'Select a clip to play.' if categories else f'No BVH files found in {node.dataset}' | ActionBrowser.__init__ |
| 90 |             'Select a clip to play.' if categories else f'No BVH files found in {node.dataset}' | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 91 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 92 |         self.status = tk.StringVar(value=message) | Assigns from tk.StringVar(value=message) | ActionBrowser.__init__ |
| 93 |         ttk.Label(panel, textvariable=self.status, wraplength=300).grid( | Invokes ttk.Label(panel, textvariable=self.status, wraplength=300).grid | ActionBrowser.__init__ |
| 94 |             row=5, column=0, sticky='ew', | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 95 |         ) | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.__init__ |
| 96 |         self.refresh_actions() | Invokes self.refresh_actions | ActionBrowser.__init__ |
| 97 |  | Separator | ActionBrowser |
| 98 |     def refresh_actions(self, _event=None): | Defines refresh_actions(self, _event=None). Display the clips that belong to the selected category. | ActionBrowser.refresh_actions |
| 99 |         """Display the clips that belong to the selected category.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.refresh_actions |
| 100 |         self.actions = self.categories.get(self.category.get(), ()) | Assigns from self.categories.get(self.category.get(), ()) | ActionBrowser.refresh_actions |
| 101 |         self.actions_list.delete(0, tk.END) | Invokes self.actions_list.delete | ActionBrowser.refresh_actions |
| 102 |         for action in self.actions: | Iterates self.actions as action | ActionBrowser.refresh_actions |
| 103 |             self.actions_list.insert(tk.END, action.label) | Invokes self.actions_list.insert | ActionBrowser.refresh_actions |
| 104 |  | Separator | ActionBrowser |
| 105 |     def select_action(self, _event=None): | Defines select_action(self, _event=None). Cancel any superseded request and prepare the selected clip off the UI thread. | ActionBrowser.select_action |
| 106 |         """Cancel any superseded request and prepare the selected clip off the UI thread.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.select_action |
| 107 |         selection = self.actions_list.curselection() | Assigns from self.actions_list.curselection() | ActionBrowser.select_action |
| 108 |         if not selection: | Branches when not selection | ActionBrowser.select_action |
| 109 |             return | Returns without a value | ActionBrowser.select_action |
| 110 |         action = self.actions[selection[0]] | Assigns from self.actions[selection[0]] | ActionBrowser.select_action |
| 111 |         self.cancel_load.set() | Invokes self.cancel_load.set | ActionBrowser.select_action |
| 112 |         if self.pending is not None: | Branches when self.pending is not None | ActionBrowser.select_action |
| 113 |             self.pending.cancel() | Invokes self.pending.cancel | ActionBrowser.select_action |
| 114 |         self.cancel_load = Event() | Assigns from Event() | ActionBrowser.select_action |
| 115 |         self.active_action = action | Assigns from action | ActionBrowser.select_action |
| 116 |         self.node.motion = None | Assigns from None | ActionBrowser.select_action |
| 117 |         self.node.reset_pose() | Invokes self.node.reset_pose | ActionBrowser.select_action |
| 118 |         self.paused_at = None | Assigns from None | ActionBrowser.select_action |
| 119 |         self.pause.configure(text='Pause', state='disabled') | Invokes self.pause.configure | ActionBrowser.select_action |
| 120 |         self.replay.configure(state='disabled') | Invokes self.replay.configure | ActionBrowser.select_action |
| 121 |         self.status.set(f'Loading {action.label}…') | Invokes self.status.set | ActionBrowser.select_action |
| 122 |         self.pending = self.executor.submit(self.load_motion, action.path, self.cancel_load) | Assigns from self.executor.submit(self.load_motion, action.path, self.cancel_load) | ActionBrowser.select_action |
| 123 |  | Separator | ActionBrowser |
| 124 |     def load_motion(self, path, cancelled): | Defines load_motion(self, path, cancelled). Read and retarget one BVH with worker-local MuJoCo data. | ActionBrowser.load_motion |
| 125 |         """Read and retarget one BVH with worker-local MuJoCo data.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.load_motion |
| 126 |         return self.node.retarget(read_bvh(path), self.node.model, cancelled.is_set) | Returns self.node.retarget(read_bvh(path), self.node.model, cancelled.is_set) | ActionBrowser.load_motion |
| 127 |  | Separator | ActionBrowser |
| 128 |     def accept_motion(self): | Defines accept_motion(self). Start playback when the current background request is ready. | ActionBrowser.accept_motion |
| 129 |         """Start playback when the current background request is ready.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.accept_motion |
| 130 |         if self.pending is None or not self.pending.done(): | Branches when self.pending is None or not self.pending.done() | ActionBrowser.accept_motion |
| 131 |             return | Returns without a value | ActionBrowser.accept_motion |
| 132 |         future, self.pending = self.pending, None | Assigns from (self.pending, None) | ActionBrowser.accept_motion |
| 133 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.accept_motion |
| 134 |             motion = future.result() | Assigns from future.result() | ActionBrowser.accept_motion |
| 135 |             self.node.set_motion(motion) | Invokes self.node.set_motion | ActionBrowser.accept_motion |
| 136 |         except (OSError, ValueError, KeyError, RuntimeError) as error: | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.accept_motion |
| 137 |             self.status.set(f'Could not play {self.active_action.label}: {error}') | Invokes self.status.set | ActionBrowser.accept_motion |
| 138 |             return | Returns without a value | ActionBrowser.accept_motion |
| 139 |         self.pause.configure(state='normal') | Invokes self.pause.configure | ActionBrowser.accept_motion |
| 140 |         self.replay.configure(state='normal') | Invokes self.replay.configure | ActionBrowser.accept_motion |
| 141 |         self.status.set(f'Playing {self.active_action.label}') | Invokes self.status.set | ActionBrowser.accept_motion |
| 142 |  | Separator | ActionBrowser |
| 143 |     def toggle_pause(self): | Defines toggle_pause(self). Pause the pose without advancing the source clock. | ActionBrowser.toggle_pause |
| 144 |         """Pause the pose without advancing the source clock.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.toggle_pause |
| 145 |         now = time.monotonic() | Assigns from time.monotonic() | ActionBrowser.toggle_pause |
| 146 |         if self.paused_at is None: | Branches when self.paused_at is None | ActionBrowser.toggle_pause |
| 147 |             self.paused_at = now | Assigns from now | ActionBrowser.toggle_pause |
| 148 |             self.pause.configure(text='Resume') | Invokes self.pause.configure | ActionBrowser.toggle_pause |
| 149 |             self.status.set(f'Paused · {self.active_action.label}') | Invokes self.status.set | ActionBrowser.toggle_pause |
| 150 |         else: | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.toggle_pause |
| 151 |             self.node.start_time += now - self.paused_at | Assigns from now - self.paused_at | ActionBrowser.toggle_pause |
| 152 |             self.paused_at = None | Assigns from None | ActionBrowser.toggle_pause |
| 153 |             self.pause.configure(text='Pause') | Invokes self.pause.configure | ActionBrowser.toggle_pause |
| 154 |             self.status.set(f'Playing {self.active_action.label}') | Invokes self.status.set | ActionBrowser.toggle_pause |
| 155 |  | Separator | ActionBrowser |
| 156 |     def restart(self): | Defines restart(self). Replay the active action from its first frame. | ActionBrowser.restart |
| 157 |         """Replay the active action from its first frame.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.restart |
| 158 |         self.node.start_time = time.monotonic() | Assigns from time.monotonic() | ActionBrowser.restart |
| 159 |         self.node.finished = False | Assigns from False | ActionBrowser.restart |
| 160 |         self.paused_at = None | Assigns from None | ActionBrowser.restart |
| 161 |         self.pause.configure(text='Pause', state='normal') | Invokes self.pause.configure | ActionBrowser.restart |
| 162 |         self.status.set(f'Playing {self.active_action.label}') | Invokes self.status.set | ActionBrowser.restart |
| 163 |  | Separator | ActionBrowser |
| 164 |     def begin_orbit(self, event): | Defines begin_orbit(self, event). Store the origin for a camera drag. | ActionBrowser.begin_orbit |
| 165 |         """Store the origin for a camera drag.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.begin_orbit |
| 166 |         self.last_drag = (event.x, event.y) | Assigns from (event.x, event.y) | ActionBrowser.begin_orbit |
| 167 |  | Separator | ActionBrowser |
| 168 |     def orbit(self, event): | Defines orbit(self, event). Orbit around the T2 preview. | ActionBrowser.orbit |
| 169 |         """Orbit around the T2 preview.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.orbit |
| 170 |         x, y = self.last_drag | Assigns from self.last_drag | ActionBrowser.orbit |
| 171 |         self.camera.azimuth -= (event.x - x) * 0.4 | Assigns from (event.x - x) * 0.4 | ActionBrowser.orbit |
| 172 |         self.camera.elevation = max(-85., min(85., self.camera.elevation - (event.y - y) * 0.4)) | Assigns from max(-85.0, min(85.0, self.camera.elevation - (event.y - y) * 0.4)) | ActionBrowser.orbit |
| 173 |         self.begin_orbit(event) | Invokes self.begin_orbit | ActionBrowser.orbit |
| 174 |  | Separator | ActionBrowser |
| 175 |     def zoom(self, ratio): | Defines zoom(self, ratio). Zoom the camera between useful preview distances. | ActionBrowser.zoom |
| 176 |         """Zoom the camera between useful preview distances.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.zoom |
| 177 |         self.camera.distance = max(1., min(8., self.camera.distance * ratio)) | Assigns from max(1.0, min(8.0, self.camera.distance * ratio)) | ActionBrowser.zoom |
| 178 |  | Separator | ActionBrowser |
| 179 |     def tick(self): | Defines tick(self). Advance the selected action, process ROS events and redraw the viewport. | ActionBrowser.tick |
| 180 |         """Advance the selected action, process ROS events and redraw the viewport.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.tick |
| 181 |         if not self.node.context.ok(): | Branches when not self.node.context.ok() | ActionBrowser.tick |
| 182 |             self.root.quit() | Invokes self.root.quit | ActionBrowser.tick |
| 183 |             return | Returns without a value | ActionBrowser.tick |
| 184 |         self.accept_motion() | Invokes self.accept_motion | ActionBrowser.tick |
| 185 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.tick |
| 186 |             rclpy.spin_once(self.node, timeout_sec=0.) | Invokes rclpy.spin_once | ActionBrowser.tick |
| 187 |             self.node.loop = self.loop.get() | Assigns from self.loop.get() | ActionBrowser.tick |
| 188 |             if self.paused_at is None and not self.node.finished: | Branches when self.paused_at is None and (not self.node.finished) | ActionBrowser.tick |
| 189 |                 self.node.advance(None) | Invokes self.node.advance | ActionBrowser.tick |
| 190 |                 if self.node.finished: | Branches when self.node.finished | ActionBrowser.tick |
| 191 |                     self.pause.configure(state='disabled') | Invokes self.pause.configure | ActionBrowser.tick |
| 192 |                     self.status.set(f'Finished · {self.active_action.label}') | Invokes self.status.set | ActionBrowser.tick |
| 193 |         except ExternalShutdownException: | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.tick |
| 194 |             self.root.quit() | Invokes self.root.quit | ActionBrowser.tick |
| 195 |             return | Returns without a value | ActionBrowser.tick |
| 196 |         except RuntimeError: | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.tick |
| 197 |             if self.node.context.ok(): | Branches when self.node.context.ok() | ActionBrowser.tick |
| 198 |                 raise | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.tick |
| 199 |             self.root.quit() | Invokes self.root.quit | ActionBrowser.tick |
| 200 |             return | Returns without a value | ActionBrowser.tick |
| 201 |  | Separator | ActionBrowser.tick |
| 202 |         if self.node.mode == 'whole': | Branches when self.node.mode == 'whole' | ActionBrowser.tick |
| 203 |             self.camera.lookat[:2] = self.node.data.joint('world_joint').qpos[:2] | Assigns from self.node.data.joint('world_joint').qpos[:2] | ActionBrowser.tick |
| 204 |         self.renderer.update_scene(self.node.data, camera=self.camera) | Invokes self.renderer.update_scene | ActionBrowser.tick |
| 205 |         frame = Image.fromarray(self.renderer.render()) | Assigns from Image.fromarray(self.renderer.render()) | ActionBrowser.tick |
| 206 |         width, height = self.viewport.winfo_width(), self.viewport.winfo_height() | Assigns from (self.viewport.winfo_width(), self.viewport.winfo_height()) | ActionBrowser.tick |
| 207 |         frame.thumbnail((max(1, width), max(1, height))) | Invokes frame.thumbnail | ActionBrowser.tick |
| 208 |         self.photo = ImageTk.PhotoImage(frame) | Assigns from ImageTk.PhotoImage(frame) | ActionBrowser.tick |
| 209 |         self.viewport.itemconfigure(self.image_item, image=self.photo) | Invokes self.viewport.itemconfigure | ActionBrowser.tick |
| 210 |         self.viewport.coords(self.image_item, width / 2, height / 2) | Invokes self.viewport.coords | ActionBrowser.tick |
| 211 |         self.root.after(25, self.tick) | Invokes self.root.after | ActionBrowser.tick |
| 212 |  | Separator | ActionBrowser |
| 213 |     def close(self): | Defines close(self). Stop any pending retargeting before the model is released. | ActionBrowser.close |
| 214 |         """Stop any pending retargeting before the model is released.""" | Continuing expression, declaration or block. Inspect adjoining lines. | ActionBrowser.close |
| 215 |         self.cancel_load.set() | Invokes self.cancel_load.set | ActionBrowser.close |
| 216 |         self.executor.shutdown(wait=True, cancel_futures=True) | Invokes self.executor.shutdown | ActionBrowser.close |
| 217 |  | Separator | module |
| 218 |  | Separator | module |
| 219 | def run_action_browser(node): | Defines run_action_browser(node). Open the camera view and action panel on the desktop main thread. | run_action_browser |
| 220 |     """Open the camera view and action panel on the desktop main thread.""" | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 221 |     categories = read_catalog(node.dataset) | Assigns from read_catalog(node.dataset) | run_action_browser |
| 222 |     try: | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 223 |         root = tk.Tk() | Assigns from tk.Tk() | run_action_browser |
| 224 |     except tk.TclError as error: | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 225 |         raise RuntimeError(f'Could not open the MuJoCo action window: {error}') from error | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 226 |     try: | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 227 |         with mujoco.Renderer(node.model, height=480, width=640) as renderer: | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 228 |             browser = ActionBrowser(root, renderer, node, categories) | Assigns from ActionBrowser(root, renderer, node, categories) | run_action_browser |
| 229 |             try: | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 230 |                 root.protocol('WM_DELETE_WINDOW', root.quit) | Invokes root.protocol | run_action_browser |
| 231 |                 root.after(0, browser.tick) | Invokes root.after | run_action_browser |
| 232 |                 root.mainloop() | Invokes root.mainloop | run_action_browser |
| 233 |             finally: | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 234 |                 browser.close() | Invokes browser.close | run_action_browser |
| 235 |     finally: | Continuing expression, declaration or block. Inspect adjoining lines. | run_action_browser |
| 236 |         root.destroy() | Invokes root.destroy | run_action_browser |
