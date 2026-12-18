"""Publish JPEG previews of the Gazebo and RViz windows owned by this walk."""

import argparse
import ctypes as c
import fcntl
import os
from pathlib import Path
import re
import signal
import subprocess
import time

from PIL import Image


class XImage(c.Structure):
    _fields_ = [
        ("width", c.c_int), ("height", c.c_int), ("xoffset", c.c_int),
        ("format", c.c_int), ("data", c.c_void_p), ("byte_order", c.c_int),
        ("bitmap_unit", c.c_int), ("bitmap_bit_order", c.c_int), ("bitmap_pad", c.c_int),
        ("depth", c.c_int), ("bytes_per_line", c.c_int), ("bits_per_pixel", c.c_int),
        ("red_mask", c.c_ulong), ("green_mask", c.c_ulong), ("blue_mask", c.c_ulong),
    ]


class X11Capture:
    def __init__(self):
        self.x11 = x11 = c.CDLL("libX11.so.6")
        d, window, uint = c.c_void_p, c.c_ulong, c.c_uint
        x11.XOpenDisplay.argtypes, x11.XOpenDisplay.restype = [c.c_char_p], d
        x11.XCloseDisplay.argtypes = [d]
        x11.XGetGeometry.argtypes = [
            d, window, c.POINTER(window), c.POINTER(c.c_int), c.POINTER(c.c_int),
            c.POINTER(uint), c.POINTER(uint), c.POINTER(uint), c.POINTER(uint),
        ]
        x11.XGetImage.argtypes = [d, window, c.c_int, c.c_int, uint, uint, window, c.c_int]
        x11.XGetImage.restype = c.POINTER(XImage)
        x11.XDestroyImage.argtypes = [c.POINTER(XImage)]
        # A window can be resized or destroyed between X11 requests.
        handler = c.CFUNCTYPE(c.c_int, d, d)
        self.error_handler = handler(lambda _display, _error: 0)
        x11.XSetErrorHandler.argtypes = [handler]
        x11.XSetErrorHandler(self.error_handler)
        self.display = x11.XOpenDisplay(None)
        if not self.display:
            raise RuntimeError("Cannot open the X11 display for the dashboard views.")

    def close(self):
        self.x11.XCloseDisplay(self.display)

    def frame(self, window):
        root, x, y = c.c_ulong(), c.c_int(), c.c_int()
        width, height, border, depth = (c.c_uint() for _ in range(4))
        if not self.x11.XGetGeometry(
            self.display, window, c.byref(root), c.byref(x), c.byref(y),
            c.byref(width), c.byref(height), c.byref(border), c.byref(depth),
        ):
            return None
        image = self.x11.XGetImage(
            self.display, window, 0, 0, width.value, height.value, c.c_ulong(-1), 2,
        )
        if not image:
            return None
        try:
            pixels = image.contents
            if (pixels.bits_per_pixel, pixels.byte_order, pixels.red_mask,
                pixels.green_mask, pixels.blue_mask) != (32, 0, 0xff0000, 0x00ff00, 0x0000ff):
                return None
            data = c.string_at(pixels.data, pixels.bytes_per_line * pixels.height)
            return Image.frombytes(
                "RGB", (pixels.width, pixels.height), data, "raw", "BGRX", pixels.bytes_per_line, 1,
            )
        finally:
            self.x11.XDestroyImage(image)


def windows(groups):
    tree = subprocess.run(
        ["xwininfo", "-root", "-tree"], capture_output=True, text=True, check=True, timeout=2,
    ).stdout
    found = {}
    for window, title in re.findall(r'^\s*(0x[0-9a-f]+) "([^"]+)"', tree, flags=re.MULTILINE):
        if title == "Gazebo Sim":
            view = "gazebo"
        elif "physical_navigation.rviz" in title and title.endswith("RViz"):
            view = "physical-rviz"
        elif "gazebo_t2_walk.rviz" in title and title.endswith("RViz"):
            view = "rviz"
        else:
            continue
        if view not in groups:
            continue
        prop = subprocess.run(
            ["xprop", "-id", window, "_NET_WM_PID"], capture_output=True, text=True, timeout=2,
        ).stdout
        match = re.search(r"= (\d+)\s*$", prop)
        if match:
            try:
                if os.getpgid(int(match[1])) == groups[view]:
                    found[view] = int(window, 16)
            except ProcessLookupError:
                continue
    return found


def publish_frames(directory, groups):
    directory.mkdir(mode=0o700, exist_ok=True, parents=True)
    with (directory / (".physical-capture.lock" if "physical-rviz" in groups else ".capture.lock")).open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError("Another capture is already publishing these dashboard views.") from None
        capture = X11Capture()
        files = {view: directory / f"{view}.jpg" for view in groups}
        try:
            next_scan = 0.0
            known = {}
            while True:
                now = time.monotonic()
                if now >= next_scan:
                    try:
                        known = windows(groups)
                    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                        pass
                    next_scan = now + 1.0
                for view, window in known.items():
                    frame = capture.frame(window)
                    if frame is None:
                        continue
                    frame.thumbnail((1280, 900), Image.Resampling.LANCZOS)
                    target = files[view]
                    temporary = target.with_suffix(".tmp")
                    frame.save(temporary, format="JPEG", quality=82)
                    temporary.replace(target)
                time.sleep(max(0.0, 0.20 - (time.monotonic() - now)))
        finally:
            capture.close()
            for path in files.values():
                path.unlink(missing_ok=True)
                path.with_suffix(".tmp").unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("gazebo_group", type=int, nargs="?")
    parser.add_argument("rviz_group", type=int, nargs="?")
    parser.add_argument("--physical-rviz", type=int, metavar="PROCESS_GROUP")
    args = parser.parse_args()
    if args.physical_rviz is not None and args.gazebo_group is None:
        groups = {"physical-rviz": args.physical_rviz}
    elif args.physical_rviz is None and args.gazebo_group is not None:
        groups = {"gazebo": args.gazebo_group}
        if args.rviz_group is not None:
            groups["rviz"] = args.rviz_group
    else:
        parser.error("specify a Gazebo process group or --physical-rviz")
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    try:
        publish_frames(args.directory, groups)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
