"""Desktop camera playback with a local face enrollment operator panel."""

from collections import Counter, deque
from queue import Empty, Queue
from threading import Event, Lock, Thread
import time
import tkinter as tk
from tkinter import ttk

import cv2
from PIL import Image as PillowImage, ImageTk
from rclpy.executors import ExternalShutdownException, SingleThreadedExecutor

from .face_enrollment import reference_files


class PlaybackWindow:
    """Draw camera detections and let the operator label a selected unknown face."""

    def __init__(self, root, camera_topic, commands, gallery, expression_available=False):
        self.root = root
        self.commands = commands
        self.camera_topic = camera_topic
        self.gallery = gallery
        self.groups = {}
        self.saved_people = {}
        self.rows = {}
        self.current_selection = None
        self.frame = None
        self.photo = None
        self.previews = []
        self.last_frame_at = None
        self.rate = 0.0
        self.identity_counts = (0, 0)
        self.waiting = False

        root.title('Booster T2 · Face recognition')
        root.geometry('1180x690')
        root.minsize(820, 500)
        root.columnconfigure(0, weight=3)
        root.columnconfigure(1, weight=2)
        root.rowconfigure(0, weight=1)
        style = ttk.Style(root)
        style.theme_use('clam')
        style.configure('TLabelframe.Label', font=('TkDefaultFont', 11, 'bold'))
        style.configure('Treeview', rowheight=28)

        camera = ttk.LabelFrame(root, text='Camera playback', padding=8)
        camera.grid(row=0, column=0, sticky='nsew', padx=(12, 6), pady=(12, 6))
        camera.columnconfigure(0, weight=1)
        camera.rowconfigure(1, weight=1)
        self.show_expression = tk.BooleanVar(value=False)
        self.expression_button = ttk.Checkbutton(
            camera, text='Expression', variable=self.show_expression, command=self.draw,
        )
        self.expression_button.grid(row=0, column=1, sticky='e', pady=(0, 6))
        if not expression_available:
            self.expression_button.state(['disabled'])
            ttk.Label(camera, text='Expression model unavailable').grid(
                row=0, column=0, sticky='w', pady=(0, 6),
            )
        self.canvas = tk.Canvas(camera, background='#111923', highlightthickness=0)
        self.canvas.grid(row=1, column=0, columnspan=2, sticky='nsew')
        self.canvas.bind('<Configure>', lambda _event: self.draw())
        self.canvas.create_text(
            24, 24, anchor='nw', text='Waiting for camera frames', fill='#e2e8f0',
        )

        status = ttk.LabelFrame(root, text='Camera status', padding=10)
        status.grid(row=1, column=0, sticky='ew', padx=(12, 6), pady=(6, 12))
        ttk.Label(status, text=camera_topic).grid(row=0, column=0, sticky='w')
        self.status_text = tk.StringVar(value='Waiting for camera frames')
        ttk.Label(status, textvariable=self.status_text).grid(
            row=1, column=0, sticky='w', pady=(5, 0),
        )

        people = ttk.LabelFrame(root, text='Name people', padding=12)
        people.grid(row=0, rowspan=2, column=1, sticky='nsew', padx=(6, 12), pady=12)
        people.columnconfigure(0, weight=1)
        people.columnconfigure(1, weight=1)
        people.rowconfigure(1, weight=1)
        ttk.Label(people, text='People').grid(row=0, column=0, columnspan=2, sticky='w')
        self.list = ttk.Treeview(
            people, columns=('person', 'photos'), show='headings', selectmode='browse', height=6,
        )
        self.list.heading('person', text='Person')
        self.list.heading('photos', text='Photos')
        self.list.column('person', width=200, minwidth=85)
        self.list.column('photos', width=80, minwidth=50, anchor='center')
        self.list.grid(row=1, column=0, columnspan=2, sticky='nsew', pady=(5, 10))
        scrollbar = ttk.Scrollbar(people, orient='vertical', command=self.list.yview)
        scrollbar.grid(row=1, column=2, sticky='ns', pady=(5, 10))
        self.list.configure(yscrollcommand=scrollbar.set)
        self.list.bind('<<TreeviewSelect>>', self.select_person)

        reference_panel = ttk.LabelFrame(people, text='Reference photos', padding=8)
        reference_panel.grid(row=2, column=0, columnspan=3, sticky='ew', pady=(0, 12))
        reference_panel.columnconfigure(0, weight=1)
        self.photo_canvas = tk.Canvas(
            reference_panel, width=300, height=170, highlightthickness=0,
            background=style.lookup('TFrame', 'background'),
        )
        self.photo_canvas.grid(row=0, column=0, sticky='ew')
        photo_scroll = ttk.Scrollbar(
            reference_panel, orient='vertical', command=self.photo_canvas.yview,
        )
        photo_scroll.grid(row=0, column=1, sticky='ns')
        self.photo_canvas.configure(yscrollcommand=photo_scroll.set)
        self.photos = ttk.Frame(self.photo_canvas)
        self.photo_canvas.create_window((0, 0), window=self.photos, anchor='nw')
        self.photos.bind(
            '<Configure>',
            lambda _event: self.photo_canvas.configure(scrollregion=self.photo_canvas.bbox('all')),
        )
        self.name = tk.StringVar()
        self.name.trace_add('write', lambda *_args: self.update_buttons())
        ttk.Label(people, text='Person’s name').grid(row=3, column=0, columnspan=2, sticky='w')
        self.name_entry = ttk.Entry(people, textvariable=self.name)
        self.name_entry.grid(row=4, column=0, columnspan=2, sticky='ew', pady=(5, 8))
        self.name_entry.bind('<Return>', lambda _event: self.request('save'))
        self.save_button = ttk.Button(
            people, text='Save name', command=lambda: self.request('save'),
        )
        self.save_button.grid(row=5, column=0, sticky='ew', padx=(0, 4))
        self.discard_button = ttk.Button(
            people, text='Discard', command=lambda: self.request('discard'),
        )
        self.discard_button.grid(row=5, column=1, sticky='ew', padx=(4, 0))
        self.feedback = tk.StringVar(value='Select a person to view photos or change their name.')
        ttk.Label(people, textvariable=self.feedback, wraplength=320, justify='left').grid(
            row=6, column=0, columnspan=2, sticky='w', pady=(10, 0),
        )
        self.show_selection()

    def selection(self):
        """Return the selected kind and person identifier, if any."""
        selected = self.list.selection()
        return self.rows.get(selected[0]) if selected else None

    def select_person(self, _event=None):
        """Prefill an enrolled person's name, preserving edits during frame updates."""
        selection = self.selection()
        if selection == self.current_selection:
            return
        self.current_selection = selection
        known = selection is not None and selection[0] == 'saved'
        self.name.set(selection[1] if known else '')
        self.show_selection()

    def update_buttons(self):
        """Offer enrollment for unknowns and renaming for saved people."""
        selection = self.selection()
        can_act = selection is not None and not self.waiting
        known = selection is not None and selection[0] == 'saved'
        entered = self.name.get().strip()
        can_save = can_act and entered and (not known or entered != selection[1])
        self.save_button.configure(
            text='Rename' if known else 'Save name', state='normal' if can_save else 'disabled',
        )
        self.discard_button.configure(state='normal' if can_act and not known else 'disabled')

    def request(self, operation):
        """Send the selected operator action to the ROS worker."""
        selected = self.selection()
        button = self.save_button if operation == 'save' else self.discard_button
        if selected is None or str(button['state']) == 'disabled':
            return
        kind, person = selected
        self.waiting = True
        self.commands.put(('rename' if kind == 'saved' else operation, person, self.name.get()))
        self.update_buttons()

    def show_selection(self):
        """Populate the photo explorer for the selected person."""
        for widget in self.photos.winfo_children():
            widget.destroy()
        self.previews.clear()
        selected = self.selection()
        message = 'Select a person to see their photos.'
        if selected and selected[0] == 'saved':
            message = 'No saved reference photos could be opened.'
            try:
                paths = reference_files(self.gallery / selected[1])
            except OSError:
                paths = []
            for path in paths:
                try:
                    with PillowImage.open(path) as image:
                        self.add_thumbnail(image)
                except (OSError, ValueError, PillowImage.DecompressionBombError):
                    continue
        elif selected:
            message = 'Captured photos appear here.'
            for photo in self.groups.get(selected[1], ()):
                self.add_thumbnail(PillowImage.fromarray(cv2.cvtColor(photo, cv2.COLOR_BGR2RGB)))
        if not self.previews:
            ttk.Label(self.photos, text=message, wraplength=260).grid(row=0, column=0)
        self.photo_canvas.yview_moveto(0)
        self.update_buttons()

    def add_thumbnail(self, image):
        """Add a scaled thumbnail and keep it alive while its widget is displayed."""
        image.thumbnail((88, 75))
        picture = ImageTk.PhotoImage(image)
        index = len(self.previews)
        self.previews.append(picture)
        ttk.Label(self.photos, image=picture).grid(
            row=index // 3, column=index % 3, padx=4, pady=4,
        )

    def update_people(self, groups, saved_people):
        """Refresh both saved identities and unknown groups without losing edits."""
        selected = self.selection()
        unknown_id = selected[1] if selected and selected[0] == 'unknown' else None
        old = self.groups.get(unknown_id, ())
        self.groups = groups
        self.saved_people = saved_people
        rows = {}
        for name, count in sorted(saved_people.items(), key=lambda item: item[0].casefold()):
            rows[f'saved:{name}'] = (('saved', name), (name, count))
        for person_id, photos in groups.items():
            rows[f'unknown:{person_id}'] = (
                ('unknown', person_id), (f'Unknown {person_id}', len(photos)),
            )
        self.rows = {key: person for key, (person, _) in rows.items()}
        for row in self.list.get_children():
            if row not in rows:
                self.list.delete(row)
        for position, (key, (_, values)) in enumerate(rows.items()):
            if self.list.exists(key):
                self.list.item(key, values=values)
                if self.list.index(key) != position:
                    self.list.move(key, '', position)
            else:
                self.list.insert('', position, iid=key, values=values)
        if self.selection() != self.current_selection:
            self.select_person()
        elif len(old) != len(groups.get(unknown_id, ())):
            self.show_selection()

    def update_frame(self, frame, arrived, fps):
        """Keep the latest frame and draw its bounding boxes."""
        self.frame, self.last_frame_at, self.rate = frame, arrived, fps
        self.draw()

    def draw(self):
        """Render a letterboxed camera frame and position labels on its face boxes."""
        if self.frame is None:
            return
        image, detections = self.frame
        height, width = image.shape[:2]
        canvas_width = max(1, self.canvas.winfo_width())
        canvas_height = max(1, self.canvas.winfo_height())
        scale = min(canvas_width / width, canvas_height / height)
        resized = cv2.resize(image, (max(1, round(width * scale)), max(1, round(height * scale))))
        x_offset = (canvas_width - resized.shape[1]) / 2
        y_offset = (canvas_height - resized.shape[0]) / 2
        display_image = PillowImage.fromarray(cv2.cvtColor(resized, cv2.COLOR_BGR2RGB))
        self.photo = ImageTk.PhotoImage(display_image)
        self.canvas.delete('all')
        self.canvas.create_image(x_offset, y_offset, anchor='nw', image=self.photo)
        overlays = []
        show_expression = self.show_expression.get()
        for face in detections:
            box = face['bbox']
            x1, x2 = (x_offset + box[key] * scale for key in ('x1', 'x2'))
            y1, y2 = (y_offset + box[key] * scale for key in ('y1', 'y2'))
            name, person_id = face['name'], face.get('unknown_id')
            if name is None:
                label = f'Unknown {person_id}' if person_id else 'Unknown'
                text = f"{label}  ·  Face {face['score']:.2f}"
                color = '#ffd166'
            else:
                text = f"{name}  ·  Match {face['similarity']:.2f}"
                color = '#75e4a5'
            if show_expression:
                expression = face.get('expression')
                text = (f"{expression['label'].capitalize()}  ·  {expression['score']:.1f}/100"
                        if expression else 'Expression unavailable')
            bounds = (x1, y1, x2, y2)
            self.canvas.create_rectangle(*bounds, outline=color, width=2, tags='face_box')
            overlays.append((bounds, text, color))

        # Draw badges after all boxes so a second face's outline cannot cross a name.
        faces = [bounds for bounds, _, _ in overlays]
        badges = []
        for bounds, text, color in overlays:
            badges.append(self.draw_badge(bounds, text, color, faces, badges))
        self.canvas.tag_raise('face_badge')

    def draw_badge(self, bounds, text, color, faces, badges):
        """Place a name beside its detection while avoiding other names and faces."""
        margin, gap = 4, 5
        width, height = self.canvas.winfo_width(), self.canvas.winfo_height()
        caption = self.canvas.create_text(
            0, 0, anchor='nw', text=text, fill='#111923',
            font=('TkDefaultFont', 11, 'bold'), width=max(1, width - 4 * margin),
            tags='face_caption',
        )
        left, top, right, bottom = self.canvas.bbox(caption)
        badge_width, badge_height = right - left + 8, bottom - top + 4
        x1, y1, x2, y2 = bounds
        nearby = [
            (x1, y1 - gap - badge_height), (x1, y2 + gap),
            (x1 - gap - badge_width, y1), (x2 + gap, y1),
        ]
        for _, other_top, _, other_bottom in badges:
            nearby.extend(((x1, other_top - badge_height - gap), (x1, other_bottom + gap)))

        def candidate(x, y):
            x = max(margin, min(x, width - badge_width - margin))
            y = max(margin, min(y, height - badge_height - margin))
            return x, y, x + badge_width, y + badge_height

        def obscured_area(label, others):
            x, y, right, bottom = label
            return sum(
                max(0, min(right, other_right) - max(x, other_left))
                * max(0, min(bottom, other_bottom) - max(y, other_top))
                for other_left, other_top, other_right, other_bottom in others
            )

        badge = min(
            (candidate(x, y) for x, y in nearby),
            key=lambda label: (obscured_area(label, badges), obscured_area(label, faces)),
        )
        x, y, right, bottom = badge
        box_x, box_y = (x1 + x2) / 2, (y1 + y2) / 2
        anchor_x = min(max(box_x, x), right)
        anchor_y = min(max(box_y, y), bottom)
        self.canvas.create_line(
            anchor_x, anchor_y, min(max(anchor_x, x1), x2), min(max(anchor_y, y1), y2),
            fill=color, width=2,
        )
        self.canvas.move(caption, x + 4 - left, y + 2 - top)
        background = self.canvas.create_rectangle(
            *badge, fill=color, outline='', tags='face_badge',
        )
        self.canvas.tag_lower(background, caption)
        self.canvas.addtag_withtag('face_badge', caption)
        return badge

    def update_status(self):
        """Show feed freshness and counts even during camera outages."""
        if self.frame is None:
            return
        image, faces = self.frame
        stale = time.monotonic() - self.last_frame_at > 2.0
        feed = 'Camera stalled' if stale else f'Live · {self.rate:.1f} processed FPS'
        height, width = image.shape[:2]
        identities, samples = self.identity_counts
        self.status_text.set(
            f'{feed} · {width} × {height}\n'
            f'{len(faces)} faces · {identities} enrolled people · {samples} saved photos',
        )


def run_playback(node):
    """Run Tk on the main thread and serialize ROS and gallery writes on a worker."""
    try:
        root = tk.Tk()
    except tk.TclError as error:
        raise RuntimeError(f'Could not open the camera playback window: {error}') from error

    commands, notices = Queue(), Queue()
    window = PlaybackWindow(
        root, node.camera_topic, commands, node.enrollment.gallery, node.expression is not None,
    )
    quit_requested, lock = Event(), Lock()
    latest = None
    group_state = (node.enrollment.snapshot(), Counter(node.names))
    executor = SingleThreadedExecutor(context=node.context)
    executor.add_node(node)

    def run_ros():
        nonlocal latest, group_state
        last_frame = None
        frame_times = deque(maxlen=20)
        try:
            while not quit_requested.is_set() and node.context.ok():
                executor.spin_once(timeout_sec=0.05)
                if not commands.empty():
                    operation, selected, name = commands.get_nowait()
                    try:
                        if operation == 'save':
                            name, count = node.enroll(selected, name)
                            notices.put(f'Saved {count} reference photo(s) for {name}.')
                        elif operation == 'rename':
                            name = node.rename_identity(selected, name)
                            notices.put(f'Renamed {selected} to {name}.')
                        else:
                            node.enrollment.pending.pop(selected, None)
                            notices.put('Discarded captured photos.')
                    except (OSError, ValueError, cv2.error) as error:
                        notices.put(str(error))
                    with lock:
                        group_state = (node.enrollment.snapshot(), Counter(node.names))
                frame = node.preview_frame
                if frame is not None and frame is not last_frame:
                    last_frame = frame
                    now = time.monotonic()
                    frame_times.append(now)
                    fps = (len(frame_times) - 1) / max(0.001, now - frame_times[0])
                    groups = node.enrollment.snapshot()
                    with lock:
                        latest = (frame, now, fps)
                        previous = group_state[0]
                        if groups.keys() != previous.keys() or any(
                            len(photos) != len(previous[key]) for key, photos in groups.items()
                        ):
                            group_state = (groups, group_state[1])
        except ExternalShutdownException:
            pass
        finally:
            quit_requested.set()

    displayed = None
    displayed_people = None

    def update():
        nonlocal displayed, displayed_people
        if quit_requested.is_set():
            root.quit()
            return
        with lock:
            frame = latest
            people = group_state
        if frame is not None and frame is not displayed:
            window.update_frame(*frame)
            displayed = frame
        if people is not displayed_people:
            groups, saved_people = people
            window.identity_counts = (len(saved_people), sum(saved_people.values()))
            window.update_people(groups, saved_people)
            displayed_people = people
        try:
            message = notices.get_nowait()
        except Empty:
            pass
        else:
            window.waiting = False
            window.feedback.set(message)
            window.update_buttons()
        window.update_status()
        root.after(40, update)

    worker = Thread(target=run_ros, name='face-recognition-ros')
    worker.start()
    root.protocol('WM_DELETE_WINDOW', root.quit)
    root.after(0, update)
    try:
        root.mainloop()
    finally:
        quit_requested.set()
        worker.join()
        executor.shutdown()
        root.destroy()
