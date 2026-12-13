"""Geometry for the optional T2 stair course in the south corridor."""

from copy import deepcopy
from xml.etree import ElementTree as ET

START = 1.40
TREAD = 0.28
STANDARD_RISE = 0.25
WALKABLE_RISE = 0.06
LEVELS = (1, 2, 3, 4, 5, 4, 3, 2, 1)
LANDING = 2.0
END = START + TREAD * 8 + LANDING
WIDTH = 0.85
MODEL_NAME = "corridor_staircase"


def treads(rise):
    x = START
    for level in LEVELS:
        depth = LANDING if level == 5 else TREAD
        yield x, depth, -level * rise
        x += depth


def staircase_model(rise):
    model = ET.Element("model", name=MODEL_NAME)
    ET.SubElement(model, "static").text = "true"
    link = ET.SubElement(model, "link", name="stairs")
    bottom = -5 * rise - 0.16
    for index, (x, depth, height) in enumerate(treads(rise)):
        for tag in ("visual", "collision"):
            part = ET.SubElement(link, tag, name=f"stair_tread_{index}_{tag}")
            ET.SubElement(part, "pose").text = f"{x + depth / 2} 0 {(height + bottom) / 2} 0 0 0"
            box = ET.SubElement(ET.SubElement(part, "geometry"), "box")
            ET.SubElement(box, "size").text = f"{depth} {WIDTH} {height - bottom}"
            if tag == "visual":
                material = ET.SubElement(part, "material")
                color = "0.74 0.49 0.20 1" if index % 2 else "0.33 0.44 0.49 1"
                ET.SubElement(material, "ambient").text = color
                ET.SubElement(material, "diffuse").text = color
    return model


def cut_floor(world):
    """Cut the same opening in both the collision floor and textured surface."""
    link = world.find("model[@name='corridor_architecture']/link")
    for part in list(link):
        name = part.get("name", "")
        if not (name.startswith("foundation") or name.startswith("floor_")):
            continue
        pose = part.find("pose")
        x, y, z, roll, pitch, yaw = map(float, pose.text.split())
        size = part.find("geometry/box/size")
        if size is None:
            size = part.find("geometry/mesh/scale")
        width, length, thickness = map(float, size.text.split())
        x0, x1 = x - width / 2, x + width / 2
        y0, y1 = y - length / 2, y + length / 2
        lo, hi = max(x0, START), min(x1, END)
        south, north = max(y0, -WIDTH / 2), min(y1, WIDTH / 2)
        if lo >= hi or south >= north:
            continue
        size_path = "geometry/box/size" if part.find("geometry/box") is not None else "geometry/mesh/scale"
        link.remove(part)
        for index, (left, right, low, high) in enumerate((
            (x0, lo, y0, y1), (hi, x1, y0, y1),
            (lo, hi, y0, south), (lo, hi, north, y1),
        )):
            if right - left < 1e-6 or high - low < 1e-6:
                continue
            piece = deepcopy(part)
            piece.set("name", f"{name}_pit_edge_{index}")
            piece.find("pose").text = f"{(left + right)/2} {(low + high)/2} {z} {roll} {pitch} {yaw}"
            piece.find(size_path).text = f"{right - left} {high - low} {thickness}"
            link.append(piece)
