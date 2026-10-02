#!/usr/bin/env python3
"""Render the left / right arm pictures used on the Manipulation page.

Same renderer and official URDF as render_t2_image.py, limited to the arm
links. The pose is a relaxed hanging arm with a slight elbow bend; it is an
illustration and never a command.

Usage:
    python3 dashboard/scripts/render_t2_arms.py [--height 220]
"""

from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET

from PIL import Image

from render_t2_image import ASSETS, URDF, load_scene, render

ARM_LINKS = ("shoulder_pitch", "shoulder_roll", "elbow_pitch", "elbow_yaw", "wrist_pitch", "wrist_yaw", "wrist_roll")
POSE = {
    "left_shoulder_roll_joint": -1.25,
    "right_shoulder_roll_joint": 1.25,
    "left_shoulder_pitch_joint": -0.35,
    "right_shoulder_pitch_joint": -0.35,
    "left_elbow_yaw_joint": -0.5,
    "right_elbow_yaw_joint": 0.5,
}
# Camera yaw (degrees): look at each arm from its own side, slightly in front.
VIEWS = {"left": 65.0, "right": -65.0}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--height", type=int, default=220, help="output height in pixels")
    args = parser.parse_args()
    root = ET.parse(URDF).getroot()
    for side, yaw in VIEWS.items():
        links = {f"{side}_{name}_link" for name in ARM_LINKS}
        tris, colors = load_scene(root, POSE, links=links)
        img = render(tris, colors, 360, 480, yaw_deg=yaw)
        img = img.crop(img.getbbox())
        scale = args.height / img.height
        img = img.resize((round(img.width * scale), args.height), Image.LANCZOS)
        out = ASSETS / f"t2_arm_{side}.png"
        img.save(out, optimize=True)
        print(f"{side}: {img.size} -> {out.relative_to(ASSETS.parents[2])}")


if __name__ == "__main__":
    main()
