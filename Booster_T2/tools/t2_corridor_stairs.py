"""Geometry for the optional T2 stair course in the south corridor."""

from xml.etree import ElementTree as ET

START = 1.40
TREAD = 0.28
STANDARD_RISE = 0.25
WALKABLE_RISE = 0.06
LEVELS = (1, 2, 3, 4, 5, 4, 3, 2, 1)
LANDING = 0.64
END = START + TREAD * 8 + LANDING
WIDTH = 0.85
MODEL_NAME = "corridor_staircase"


def treads(rise):
    x = START
    for level in LEVELS:
        depth = LANDING if level == 5 else TREAD
        yield x, depth, level * rise
        x += depth


def staircase_model(rise):
    model = ET.Element("model", name=MODEL_NAME)
    ET.SubElement(model, "static").text = "true"
    link = ET.SubElement(model, "link", name="stairs")
    for index, (x, depth, height) in enumerate(treads(rise)):
        for tag in ("visual", "collision"):
            part = ET.SubElement(link, tag, name=f"stair_tread_{index}_{tag}")
            ET.SubElement(part, "pose").text = f"{x + depth / 2} 0 {height / 2} 0 0 0"
            box = ET.SubElement(ET.SubElement(part, "geometry"), "box")
            ET.SubElement(box, "size").text = f"{depth} {WIDTH} {height}"
            if tag == "visual":
                material = ET.SubElement(part, "material")
                color = "0.74 0.49 0.20 1" if index % 2 else "0.33 0.44 0.49 1"
                ET.SubElement(material, "ambient").text = color
                ET.SubElement(material, "diffuse").text = color
    return model
