"""Render the T2 and its local CMU action catalog in one desktop window."""

from concurrent.futures import ThreadPoolExecutor
from threading import Event
import time
import tkinter as tk
from tkinter import ttk

import mujoco
from PIL import Image, ImageTk
import rclpy
from rclpy.executors import ExternalShutdownException

from .bvh import read_bvh
from .catalog import read_catalog


class ActionBrowser:
    """Display a MuJoCo viewport and start playback when a clip is selected."""

    def __init__(self, root, renderer, node, categories):
        self.root, self.renderer, self.node = root, renderer, node
        self.categories = categories
        self.executor = ThreadPoolExecutor(max_workers=1)
        self.cancel_load = Event()
        self.pending = None
        self.paused_at = None
        self.active_action = None
        self.photo = None
        self.last_drag = None
        self.camera = mujoco.MjvCamera()
        self.camera.lookat[:] = (0., 0., 0.73)
        self.camera.distance, self.camera.azimuth, self.camera.elevation = 2.75, 135., -12.

        root.title('Booster T2 | MuJoCo CMU Actions')
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)

        self.viewport = tk.Canvas(root, background='#18222c', highlightthickness=0,
                                  width=renderer.width, height=renderer.height)
        self.viewport.grid(row=0, column=0, sticky='nsew', padx=(12, 0), pady=(12, 0))
        self.image_item = self.viewport.create_image(0, 0)
        self.viewport.bind('<Button-1>', self.begin_orbit)
        self.viewport.bind('<B1-Motion>', self.orbit)
        self.viewport.bind('<Button-4>', lambda _event: self.zoom(0.9))
        self.viewport.bind('<Button-5>', lambda _event: self.zoom(1.1))
        self.viewport.bind(
            '<MouseWheel>', lambda event: self.zoom(0.9 if event.delta > 0 else 1.1),
        )
        ttk.Label(root, text='Drag to orbit · Scroll to zoom').grid(
            row=1, column=0, sticky='w', padx=12, pady=8,
        )

        panel = ttk.Frame(root, padding=12)
        panel.grid(row=0, column=1, rowspan=2, sticky='nsew')
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(3, weight=1)
        ttk.Label(panel, text='CMU action categories', font=('TkDefaultFont', 12, 'bold')).grid(
            row=0, column=0, sticky='w', pady=(0, 8),
        )
        self.category = ttk.Combobox(panel, state='readonly', values=tuple(categories), width=32)
        self.category.grid(row=1, column=0, sticky='ew')
        self.category.set(next(iter(categories), 'No actions found'))
        self.category.bind('<<ComboboxSelected>>', self.refresh_actions)
        ttk.Label(panel, text='Actions').grid(row=2, column=0, sticky='w', pady=(12, 3))

        list_frame = ttk.Frame(panel)
        list_frame.grid(row=3, column=0, sticky='nsew')
        list_frame.rowconfigure(0, weight=1)
        list_frame.columnconfigure(0, weight=1)
        self.actions_list = tk.Listbox(list_frame, width=34, height=12, exportselection=False)
        self.actions_list.grid(row=0, column=0, sticky='nsew')
        scroll = ttk.Scrollbar(list_frame, orient='vertical', command=self.actions_list.yview)
        scroll.grid(row=0, column=1, sticky='ns')
        self.actions_list.configure(yscrollcommand=scroll.set)
        self.actions_list.bind('<<ListboxSelect>>', self.select_action)

        controls = ttk.Frame(panel)
        controls.grid(row=4, column=0, sticky='ew', pady=(12, 6))
        self.pause = ttk.Button(
            controls, text='Pause', state='disabled', command=self.toggle_pause,
        )
        self.pause.pack(side='left', padx=(0, 6))
        self.replay = ttk.Button(controls, text='Replay', state='disabled', command=self.restart)
        self.replay.pack(side='left', padx=(0, 6))
        self.loop = tk.BooleanVar(value=node.loop)
        ttk.Checkbutton(controls, text='Loop', variable=self.loop).pack(side='left')

        message = (
            'Select a clip to play.' if categories else f'No BVH files found in {node.dataset}'
        )
        self.status = tk.StringVar(value=message)
        ttk.Label(panel, textvariable=self.status, wraplength=300).grid(
            row=5, column=0, sticky='ew',
        )
        self.refresh_actions()

    def refresh_actions(self, _event=None):
        """Display the clips that belong to the selected category."""
        self.actions = self.categories.get(self.category.get(), ())
        self.actions_list.delete(0, tk.END)
        for action in self.actions:
            self.actions_list.insert(tk.END, action.label)

    def select_action(self, _event=None):
        """Cancel any superseded request and prepare the selected clip off the UI thread."""
        selection = self.actions_list.curselection()
        if not selection:
            return
        action = self.actions[selection[0]]
        self.cancel_load.set()
        if self.pending is not None:
            self.pending.cancel()
        self.cancel_load = Event()
        self.active_action = action
        self.node.motion = None
        self.node.reset_pose()
        self.paused_at = None
        self.pause.configure(text='Pause', state='disabled')
        self.replay.configure(state='disabled')
        self.status.set(f'Loading {action.label}…')
        self.pending = self.executor.submit(self.load_motion, action.path, self.cancel_load)

    def load_motion(self, path, cancelled):
        """Read and retarget one BVH with worker-local MuJoCo data."""
        return self.node.retarget(read_bvh(path), self.node.model, cancelled.is_set)

    def accept_motion(self):
        """Start playback when the current background request is ready."""
        if self.pending is None or not self.pending.done():
            return
        future, self.pending = self.pending, None
        try:
            motion = future.result()
            self.node.set_motion(motion)
        except (OSError, ValueError, KeyError, RuntimeError) as error:
            self.status.set(f'Could not play {self.active_action.label}: {error}')
            return
        self.pause.configure(state='normal')
        self.replay.configure(state='normal')
        self.status.set(f'Playing {self.active_action.label}')

    def toggle_pause(self):
        """Pause the pose without advancing the source clock."""
        now = time.monotonic()
        if self.paused_at is None:
            self.paused_at = now
            self.pause.configure(text='Resume')
            self.status.set(f'Paused · {self.active_action.label}')
        else:
            self.node.start_time += now - self.paused_at
            self.paused_at = None
            self.pause.configure(text='Pause')
            self.status.set(f'Playing {self.active_action.label}')

    def restart(self):
        """Replay the active action from its first frame."""
        self.node.start_time = time.monotonic()
        self.node.finished = False
        self.paused_at = None
        self.pause.configure(text='Pause', state='normal')
        self.status.set(f'Playing {self.active_action.label}')

    def begin_orbit(self, event):
        """Store the origin for a camera drag."""
        self.last_drag = (event.x, event.y)

    def orbit(self, event):
        """Orbit around the T2 preview."""
        x, y = self.last_drag
        self.camera.azimuth -= (event.x - x) * 0.4
        self.camera.elevation = max(-85., min(85., self.camera.elevation - (event.y - y) * 0.4))
        self.begin_orbit(event)

    def zoom(self, ratio):
        """Zoom the camera between useful preview distances."""
        self.camera.distance = max(1., min(8., self.camera.distance * ratio))

    def tick(self):
        """Advance the selected action, process ROS events and redraw the viewport."""
        if not self.node.context.ok():
            self.root.quit()
            return
        self.accept_motion()
        try:
            rclpy.spin_once(self.node, timeout_sec=0.)
            self.node.loop = self.loop.get()
            if self.paused_at is None and not self.node.finished:
                self.node.advance(None)
                if self.node.finished:
                    self.pause.configure(state='disabled')
                    self.status.set(f'Finished · {self.active_action.label}')
        except ExternalShutdownException:
            self.root.quit()
            return
        except RuntimeError:
            if self.node.context.ok():
                raise
            self.root.quit()
            return

        if self.node.mode == 'whole':
            self.camera.lookat[:2] = self.node.data.joint('world_joint').qpos[:2]
        self.renderer.update_scene(self.node.data, camera=self.camera)
        frame = Image.fromarray(self.renderer.render())
        width, height = self.viewport.winfo_width(), self.viewport.winfo_height()
        frame.thumbnail((max(1, width), max(1, height)))
        self.photo = ImageTk.PhotoImage(frame)
        self.viewport.itemconfigure(self.image_item, image=self.photo)
        self.viewport.coords(self.image_item, width / 2, height / 2)
        self.root.after(25, self.tick)

    def close(self):
        """Stop any pending retargeting before the model is released."""
        self.cancel_load.set()
        self.executor.shutdown(wait=True, cancel_futures=True)


def run_action_browser(node):
    """Open the camera view and action panel on the desktop main thread."""
    categories = read_catalog(node.dataset)
    try:
        root = tk.Tk()
    except tk.TclError as error:
        raise RuntimeError(f'Could not open the MuJoCo action window: {error}') from error
    try:
        with mujoco.Renderer(node.model, height=480, width=640) as renderer:
            browser = ActionBrowser(root, renderer, node, categories)
            try:
                root.protocol('WM_DELETE_WINDOW', root.quit)
                root.after(0, browser.tick)
                root.mainloop()
            finally:
                browser.close()
    finally:
        root.destroy()
