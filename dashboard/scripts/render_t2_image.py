#!/usr/bin/env python3
"""Render the Booster T2 picture used on the Overview page.

Builds the image from the official BSD-licensed T2 model in
assets/booster_assets (URDF + STL meshes) so the dashboard shows the real
robot geometry, not a stock photo. Pure numpy + Pillow (no 3D libraries):

1. parse the URDF and compute link poses for a relaxed standing pose;
2. load the visual STL meshes and transform them to the world frame;
3. project with a perspective camera and splat area-proportional samples
   of every triangle into a z-buffer (2x supersampled);
4. shade with key/fill/rim lights and downsample for antialiasing.

Usage:
    python3 dashboard/scripts/render_t2_image.py [--out PATH] [--size 600x800]
"""

from __future__ import annotations

import argparse
import math
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "assets/booster_assets/robots/T2/T2_31dof"
URDF = MODEL_DIR / "T2_31dof.urdf"
ASSETS = ROOT / "dashboard/frontend/src/assets"
DEFAULT_OUT = ASSETS / "booster_t2.png"

# Camera yaw (degrees) around the robot for each named view.
VIEWS = {"front": -28.0, "side": -90.0, "back": 160.0}
VIEW_FILES = {"front": "booster_t2.png", "side": "booster_t2_side.png", "back": "booster_t2_back.png"}

# Relaxed standing pose (radians). The zero configuration is a T-pose; lower
# the arms with shoulder roll (axis x, within the +/-1.518 rad limits).
POSE = {
    "left_shoulder_roll_joint": -1.32,
    "right_shoulder_roll_joint": 1.32,
}

STL_DTYPE = np.dtype([("normal", "<f4", 3), ("v", "<f4", (3, 3)), ("attr", "<u2")])


# -- kinematics ---------------------------------------------------------------


def rpy_matrix(r: float, p: float, y: float) -> np.ndarray:
    cr, sr, cp, sp, cy, sy = math.cos(r), math.sin(r), math.cos(p), math.sin(p), math.cos(y), math.sin(y)
    return np.array(
        [
            [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
            [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
            [-sp, cp * sr, cp * cr],
        ]
    )


def origin_transform(elem: ET.Element | None) -> np.ndarray:
    t = np.eye(4)
    if elem is None:
        return t
    xyz = [float(v) for v in elem.get("xyz", "0 0 0").split()]
    rpy = [float(v) for v in elem.get("rpy", "0 0 0").split()]
    t[:3, :3] = rpy_matrix(*rpy)
    t[:3, 3] = xyz
    return t


def axis_rotation(axis: np.ndarray, angle: float) -> np.ndarray:
    """4x4 rotation about a unit axis (Rodrigues)."""
    a = axis / np.linalg.norm(axis)
    k = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    t = np.eye(4)
    t[:3, :3] = np.eye(3) + math.sin(angle) * k + (1 - math.cos(angle)) * (k @ k)
    return t


def link_poses(root: ET.Element, pose: dict[str, float], base_tf: np.ndarray | None = None) -> dict[str, np.ndarray]:
    children: dict[str, list[ET.Element]] = {}
    child_links = set()
    for joint in root.findall("joint"):
        children.setdefault(joint.find("parent").get("link"), []).append(joint)
        child_links.add(joint.find("child").get("link"))
    base = next(l.get("name") for l in root.findall("link") if l.get("name") not in child_links)
    poses = {base: np.eye(4) if base_tf is None else base_tf}
    stack = [base]
    while stack:
        parent = stack.pop()
        for joint in children.get(parent, []):
            child = joint.find("child").get("link")
            t = poses[parent] @ origin_transform(joint.find("origin"))
            angle = pose.get(joint.get("name"), 0.0)
            axis = joint.find("axis")
            if angle and axis is not None:
                t = t @ axis_rotation(np.array([float(v) for v in axis.get("xyz").split()]), angle)
            poses[child] = t
            stack.append(child)
    return poses


def load_scene(
    root: ET.Element,
    pose: dict[str, float] | None = None,
    base_tf: np.ndarray | None = None,
    links: set[str] | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Returns world-space triangles (N,3,3) and per-triangle base colour (N,3).

    ``links`` limits the scene to those link names (all links when None).
    """
    poses = link_poses(root, POSE if pose is None else pose, base_tf)
    tris, colors = [], []
    for link in root.findall("link"):
        if links is not None and link.get("name") not in links:
            continue
        pose = poses.get(link.get("name"))
        for visual in link.findall("visual"):
            mesh = visual.find("geometry/mesh")
            if mesh is None or pose is None:
                continue
            data = np.fromfile(MODEL_DIR / mesh.get("filename"), dtype=STL_DTYPE, offset=84)
            v = data["v"].astype(np.float64)
            t = pose @ origin_transform(visual.find("origin"))
            v = v @ t[:3, :3].T + t[:3, 3]
            rgba = visual.find("material/color")
            rgb = [float(c) for c in rgba.get("rgba").split()[:3]] if rgba is not None else [0.6] * 3
            tris.append(v)
            colors.append(np.broadcast_to(np.array(rgb), (len(v), 3)))
    return np.concatenate(tris), np.concatenate(colors)


# -- rendering ----------------------------------------------------------------


def look_at(eye: np.ndarray, target: np.ndarray, up=np.array([0.0, 0.0, 1.0])) -> np.ndarray:
    f = target - eye
    f /= np.linalg.norm(f)
    r = np.cross(f, up)
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    return np.stack([r, u, f])  # rows: camera x (right), y (up), z (forward)


def render(
    tris: np.ndarray, base: np.ndarray, width: int, height: int, ss: int = 2, yaw_deg: float = -28.0, pitch_deg: float = 6.0
) -> Image.Image:
    W, H = width * ss, height * ss

    lo, hi = tris.reshape(-1, 3).min(0), tris.reshape(-1, 3).max(0)
    center = (lo + hi) / 2
    tall = (hi - lo).max()  # the height for a standing robot
    # Three-quarter front view from the robot's left, slightly above the waist.
    yaw, pitch, dist = math.radians(yaw_deg), math.radians(pitch_deg), tall * 3.2
    eye = center + dist * np.array(
        [math.cos(pitch) * math.cos(yaw), math.cos(pitch) * math.sin(yaw), math.sin(pitch)]
    )
    R = look_at(eye, center)

    cam = (tris - eye) @ R.T  # (N,3,3) camera space; z = depth
    focal = 0.93 * H / (tall / dist)  # robot fills ~93% of the height
    px = cam[..., 0] / cam[..., 2] * focal + W / 2
    py = -cam[..., 1] / cam[..., 2] * focal + H / 2

    # Normals in camera space, two-sided (meshes are not all consistently wound).
    e1, e2 = cam[:, 1] - cam[:, 0], cam[:, 2] - cam[:, 0]
    n = np.cross(e1, e2)
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    view = -cam.mean(1)
    view /= np.linalg.norm(view, axis=1, keepdims=True)
    n[(n * view).sum(1) < 0] *= -1

    # Lighting (camera space: x right, y up, z forward/away).
    def unit(v):
        v = np.asarray(v, float)
        return v / np.linalg.norm(v)

    key, fill, rim = unit([-0.5, 0.7, -0.6]), unit([0.7, 0.1, -0.5]), unit([0.6, 0.3, 0.9])
    diffuse = 0.18 + 0.75 * np.clip(n @ key, 0, 1) + 0.22 * np.clip(n @ fill, 0, 1)
    half = unit(key + unit([0, 0, -1]))
    spec = np.clip(n @ half, 0, 1) ** 40
    rim_term = np.clip(n @ rim, 0, 1) ** 2  # back light catching edges
    color = base * diffuse[:, None] + 0.55 * spec[:, None] + rim_term[:, None] * np.array([0.25, 0.45, 0.85])
    color = np.clip(color, 0, 1)

    # Area-proportional sampling so large triangles leave no holes.
    area = 0.5 * np.abs((px[:, 1] - px[:, 0]) * (py[:, 2] - py[:, 0]) - (px[:, 2] - px[:, 0]) * (py[:, 1] - py[:, 0]))
    count = np.clip(np.ceil(area * 2.5).astype(np.int64), 1, 4000)
    tri_idx = np.repeat(np.arange(len(tris)), count)
    rng = np.random.default_rng(7)
    a, b = rng.random(len(tri_idx)), rng.random(len(tri_idx))
    flip = a + b > 1
    a[flip], b[flip] = 1 - a[flip], 1 - b[flip]
    c = 1 - a - b

    def interp(arr):
        return arr[tri_idx, 0] * c + arr[tri_idx, 1] * a + arr[tri_idx, 2] * b

    sx, sy, sz = interp(px), interp(py), interp(cam[..., 2])
    ix, iy = sx.astype(np.int64), sy.astype(np.int64)
    ok = (ix >= 0) & (ix < W) & (iy >= 0) & (iy < H)
    pix = iy[ok] * W + ix[ok]
    depth = sz[ok]
    col = color[tri_idx[ok]]

    zbuf = np.full(W * H, np.inf)
    np.minimum.at(zbuf, pix, depth)
    front = depth <= zbuf[pix] + 1e-9
    rgb = np.zeros((W * H, 3))
    alpha = np.zeros(W * H)
    rgb[pix[front]] = col[front]
    alpha[pix[front]] = 1.0
    rgb, alpha = rgb.reshape(H, W, 3), alpha.reshape(H, W)

    # Fill isolated pinholes from their neighbours.
    pad_a = np.pad(alpha, 1)
    pad_c = np.pad(rgb, ((1, 1), (1, 1), (0, 0)))
    neigh = sum(np.roll(np.roll(pad_a, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1))[1:-1, 1:-1]
    neigh_c = sum(
        np.roll(np.roll(pad_c, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1)
    )[1:-1, 1:-1]
    holes = (alpha == 0) & (neigh >= 6)
    rgb[holes] = neigh_c[holes] / neigh[holes][:, None]
    alpha[holes] = 1.0

    # Soft contact shadow under the feet.
    feet_y = py.max()
    yy, xx = np.mgrid[0:H, 0:W]
    shadow = np.exp(-(((xx - W / 2) / (W * 0.24)) ** 2 + ((yy - feet_y) / (H * 0.012)) ** 2)) * 0.55
    shadow_a = np.where(alpha > 0, 0, shadow)

    out = np.zeros((H, W, 4))
    out[..., :3] = rgb
    out[..., 3] = np.maximum(alpha, shadow_a)
    img = Image.fromarray((out * 255).astype(np.uint8), "RGBA")
    return img.resize((width, height), Image.LANCZOS)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=None, help="output PNG (single view only)")
    parser.add_argument("--size", default="480x640", help="WIDTHxHEIGHT of the output PNG")
    parser.add_argument("--view", choices=[*VIEWS, "all"], default="front")
    args = parser.parse_args()
    width, height = (int(v) for v in args.size.lower().split("x"))

    root = ET.parse(URDF).getroot()
    tris, colors = load_scene(root)
    views = list(VIEWS) if args.view == "all" else [args.view]
    for view in views:
        img = render(tris, colors, width, height, yaw_deg=VIEWS[view])
        img = img.crop(img.getbbox())  # trim transparent margins
        out = args.out if (args.out and len(views) == 1) else ASSETS / VIEW_FILES[view]
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, optimize=True)
        print(f"{view}: {len(tris):,} triangles -> {out} {img.size}")


if __name__ == "__main__":
    main()
