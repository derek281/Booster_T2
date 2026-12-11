#!/usr/bin/env python3
"""Generate the corridor SDF and its matching ROS survey coordinates."""
from collections import defaultdict
from itertools import pairwise
from math import atan2, cos, pi, sin, tan
from pathlib import Path
import xml.etree.ElementTree as ET

PACKAGE = Path(__file__).resolve().parents[1] / "ros2_ws/src/booster_t2_slam"
OUTER = (-1.4, -1.4, 13.4, 9.4)
INNER = (1.4, 1.4, 10.6, 6.6)
ALLEY_HALF = 1.15
ALLEY_END = 8.4
BEND = 3.7
OUTLET = 4.1
STOP = 6.7
SPORTS_TURN_DEPTH = 7.15
SPORTS_DESK_POSITION = 7.22
SPORTS_ALLEY_END = 9.55
SPORTS_STOP_POSITION = 6.2
# Name, opening coordinates, and outward direction for each side of the loop.
ALLEYS = (
    ("hardware", (5.0, 0.0), (0, -1)),
    ("portrait_east", (12.0, 3.4), (1, 0)),
    ("portrait_north", (7.0, 8.0), (0, 1)),
    ("sports", (0.0, 4.6), (-1, 0)),
)
CORNERS = ((12.0, 0.0), (12.0, 8.0), (0.0, 8.0), (0.0, 0.0))
# Each entry gives the survey detour before and after that corner.
DETOURS = (
    (((8.2, 0.0), (9.05, 0.75), (10.7, 0.75), (11.4, 0.0)), ()),
    (((11.25, 4.35), (11.25, 6.0), (12.0, 6.6)),
     ((10.3, 7.25), (8.35, 7.25), (7.75, 8.0))),
    ((), ()),
    ((), ()),
)
WALL = (0.77, 0.74, 0.68, 1)
ACCENTS = (
    (0.15, 0.42, 0.51, 1), (0.61, 0.33, 0.15, 1),
    (0.30, 0.47, 0.33, 1), (0.47, 0.34, 0.52, 1),
)


def element(parent, tag, value=None, **attributes):
    node = ET.SubElement(parent, tag, attributes)
    if isinstance(value, (list, tuple)):
        node.text = " ".join(f"{number:.8g}" for number in value)
    elif value is not None:
        node.text = str(value)
    return node


def locate(alley, x, y):
    _, (ox, oy), (dx, dy) = alley
    return round(ox - dy * x + dx * y, 3), round(oy + dx * x + dy * y, 3)


def rotated_rectangle(alley, left, bottom, right, top):
    a, b = locate(alley, left, bottom), locate(alley, right, top)
    return min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])


def inside(rectangle, x, y):
    left, bottom, right, top = rectangle
    return left < x < right and bottom < y < top


def runs(intervals):
    start, end = intervals[0]
    for next_start, next_end in intervals[1:]:
        if next_start != end:
            yield start, end
            start = next_start
        end = next_end
    yield start, end


def shape(link, name, pose, kind, dimensions, *, color=None, texture=None, collision=True):
    for tag in ("visual", "collision") if collision else ("visual",):
        part = element(link, tag, name=name if tag == "visual" else f"{name}_collision")
        element(part, "pose", pose)
        geometry = element(element(part, "geometry"), kind)
        if kind == "box":
            element(geometry, "size", dimensions)
        elif kind == "mesh":
            element(geometry, "uri", dimensions[0])
            element(geometry, "scale", dimensions[1])
        elif kind == "sphere":
            element(geometry, "radius", dimensions)
        else:
            radius, length = dimensions
            element(geometry, "radius", radius)
            element(geometry, "length", length)
        if tag == "visual":
            material = element(part, "material")
            element(material, "ambient", color or (1, 1, 1, 1))
            element(material, "diffuse", color or (1, 1, 1, 1))
            if texture:
                metal = element(element(material, "pbr"), "metal")
                element(metal, "albedo_map", texture)
                element(metal, "roughness", "0.88")


def include(world, model, name, pose):
    node = element(world, "include")
    element(node, "uri", f"model://{model}")
    element(node, "name", name)
    element(node, "pose", pose)


def model_link(world, name):
    model = element(world, "model", name=name)
    element(model, "static", "true")
    return element(model, "link", name="structure")


def alley_rectangles(alley):
    end = SPORTS_TURN_DEPTH + ALLEY_HALF if alley[0] == "sports" else ALLEY_END
    rectangles = [
        (-ALLEY_HALF, 0.0, ALLEY_HALF, OUTLET + ALLEY_HALF),
        (-ALLEY_HALF, OUTLET - ALLEY_HALF, BEND + ALLEY_HALF, OUTLET + ALLEY_HALF),
        (BEND - ALLEY_HALF, OUTLET, BEND + ALLEY_HALF, end),
    ]
    if alley[0] == "sports":
        rectangles.append((
            BEND, SPORTS_TURN_DEPTH - ALLEY_HALF,
            SPORTS_ALLEY_END, SPORTS_TURN_DEPTH + ALLEY_HALF,
        ))
    return [rotated_rectangle(alley, *rectangle) for rectangle in rectangles]


def floor_and_walls(world):
    branches = [rectangle for alley in ALLEYS for rectangle in alley_rectangles(alley)]
    xs = sorted({x for rect in (OUTER, INNER, *branches) for x in rect[::2]})
    ys = sorted({y for rect in (OUTER, INNER, *branches) for y in rect[1::2]})
    occupied = set()
    for i, (x1, x2) in enumerate(pairwise(xs)):
        for j, (y1, y2) in enumerate(pairwise(ys)):
            x, y = (x1 + x2) / 2, (y1 + y2) / 2
            if (inside(OUTER, x, y) and not inside(INNER, x, y)) or any(
                inside(branch, x, y) for branch in branches
            ):
                occupied.add((i, j))

    architecture = model_link(world, "corridor_architecture")
    x1, y1, x2, y2 = xs[0], ys[0], xs[-1], ys[-1]
    # A continuous physical ground plane also supports the exterior view.
    floor = ((x1 + x2) / 2, (y1 + y2) / 2, -0.08, 0, 0, 0)
    shape(architecture, "foundation", floor, "box", (x2 - x1 + 2, y2 - y1 + 2, 0.16),
          color=(0.26, 0.29, 0.32, 1))
    for i, (left, right) in enumerate(pairwise(xs)):
        strips = [(ys[j], ys[j + 1]) for j in range(len(ys) - 1) if (i, j) in occupied]
        if strips:
            for j, (bottom, top) in enumerate(runs(strips)):
                shape(architecture, f"floor_{i}_{j}",
                      ((left + right) / 2, (bottom + top) / 2, 0.002, 0, 0, 0),
                      "mesh", ("model://corridor_textures/quad.obj", (right - left, top - bottom, 1)),
                      texture="model://corridor_textures/floor-tiles.png", collision=False)

    walls = defaultdict(list)
    for i, j in sorted(occupied):
        for normal in (-1, 1):
            if (i + normal, j) not in occupied:
                walls["x", xs[i + (normal > 0)], normal].append((ys[j], ys[j + 1]))
            if (i, j + normal) not in occupied:
                walls["y", ys[j + (normal > 0)], normal].append((xs[i], xs[i + 1]))
    for index, ((axis, position, normal), intervals) in enumerate(sorted(walls.items())):
        for part, (start, end) in enumerate(runs(sorted(intervals))):
            center = (start + end) / 2
            length = end - start
            x, y, yaw = (position, center, pi / 2) if axis == "x" else (center, position, 0)
            name = f"wall_{index}_{part}"
            shape(architecture, name, (x, y, 1.25, 0, 0, yaw),
                  "box", (length + 0.18, 0.18, 2.5), color=WALL)
            offset = 0.086 * normal
            stripe_x, stripe_y = (x - offset, y) if axis == "x" else (x, y - offset)
            shape(architecture, name + "_stripe", (stripe_x, stripe_y, 0.61, 0, 0, yaw),
                  "box", (length, 0.025, 0.14), color=ACCENTS[index % len(ACCENTS)],
                  collision=False)


def sign(link, name, position, yaw, width, height, filename):
    x, y, z = position
    nx, ny = cos(yaw), sin(yaw)
    shape(link, name + "_frame", (x, y, z, 0, 0, yaw),
          "box", (0.045, width + 0.075, height + 0.075), color=(0.13, 0.17, 0.21, 1))
    shape(link, name, (x + nx * 0.025, y + ny * 0.025, z, pi / 2, 0, yaw + pi / 2),
          "mesh", ("model://corridor_textures/quad.obj", (width, height, 1)), texture=filename,
          collision=False)


def alley_exhibits(world):
    for index, alley in enumerate(ALLEYS):
        name, _, (dx, dy) = alley
        if name == "sports":
            sports_exhibits(world, alley, index)
            continue
        yaw = atan2(-dy, -dx)
        terminal = model_link(world, name + "_display")
        end = ALLEY_END - 0.12
        sign(terminal, "tag", (*locate(alley, BEND - 0.69, end), 1.28), yaw, 0.38, 0.38,
             f"model://corridor_textures/tag36h11-{index:02d}.png")
        if name.startswith("portrait"):
            portrait = 1 if name == "portrait_east" else 2
            sign(terminal, "portrait", (*locate(alley, BEND + 0.11, end), 1.19), yaw, 0.67, 0.87,
                 f"model://corridor_demo_portraits/person-{portrait}.png")
        elif name == "hardware":
            desk_y = ALLEY_END - 0.47
            for desk in (-0.53, 0.53):
                suffix = "left" if desk < 0 else "right"
                shape(terminal, f"workbench_{suffix}",
                      (*locate(alley, BEND + desk, desk_y), 0.76, 0, 0, yaw + pi / 2),
                      "box", (1.02, 0.48, 0.09), color=(0.53, 0.36, 0.22, 1))
                for leg, (side, depth) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
                    shape(terminal, f"leg_{suffix}_{leg}",
                          (*locate(alley, BEND + desk + side * 0.39, desk_y + depth * 0.16),
                           0.36, 0, 0, 0), "box", (0.075, 0.075, 0.72),
                          color=(0.28, 0.30, 0.32, 1))
            for row, depth in enumerate((desk_y - 0.17, desk_y + 0.02)):
                for item, lateral in enumerate((-0.78, -0.45, -0.18, 0.20, 0.47, 0.77)):
                    x, y = locate(alley, BEND + lateral, depth)
                    size = (0.78, 1.0, 1.19)[(item // 3 + row) % 3]
                    kind = ("bolt", "nut", "washer")[item % 3]
                    fastener(terminal, kind, f"{kind}_{row}_{item}", x, y, size,
                             yaw + (row + item) * 0.41)


def sports_exhibits(world, alley, tag_id):
    display = model_link(world, "sports_balls")
    display_depth = OUTLET + 0.83
    top = 0.63
    shape(display, "plinth", (*locate(alley, 1.95, display_depth), top / 2, 0, 0, pi / 2),
          "box", (1.87, 0.43, top), color=(0.22, 0.29, 0.33, 1))
    for name, x, radius, yaw in (
        ("football", 1.28, 0.11, 0.4), ("volleyball", 1.95, 0.105, 1.5),
        ("basketball", 2.62, 0.12, -0.5),
    ):
        location = locate(alley, x, display_depth)
        shape(display, name, (*location, top + radius, 0.35, 0.2, yaw), "sphere", radius,
              texture=f"model://corridor_textures/{name}.png")

    desk = model_link(world, "sports_blocking_desk")
    wood = (0.64, 0.43, 0.26, 1)
    base = (0.25, 0.18, 0.13, 1)
    location = locate(alley, SPORTS_DESK_POSITION, SPORTS_TURN_DEPTH)
    shape(desk, "desktop", (*location, 0.775, 0, 0, 0), "box", (2.24, 0.68, 0.09), color=wood)
    for side in (-1, 1):
        pedestal = locate(alley, SPORTS_DESK_POSITION, SPORTS_TURN_DEPTH + side * 0.88)
        shape(desk, f"drawer_pedestal_{side}", (*pedestal, 0.37, 0, 0, 0),
              "box", (0.43, 0.59, 0.74), color=wood)
        front = locate(alley, SPORTS_DESK_POSITION - 0.302, SPORTS_TURN_DEPTH + side * 0.88)
        for z in (0.27, 0.50, 0.65):
            shape(desk, f"drawer_pull_{side}_{z}", (*front, z, 0, 0, 0),
                  "box", (0.15, 0.035, 0.026), color=base, collision=False)
    # The cabinet backs and center panel leave no drive-through opening below the top.
    panel = SPORTS_DESK_POSITION + 0.17
    shape(desk, "full_modesty_panel", (*locate(alley, panel, SPORTS_TURN_DEPTH), 0.385, 0, 0, 0),
          "box", (2.16, 0.065, 0.71), color=base)
    landmark = model_link(world, "sports_far_wall_landmark")
    sign(landmark, "tag", (*locate(alley, SPORTS_ALLEY_END - 0.13, SPORTS_TURN_DEPTH),
                           1.17), pi / 2, 0.50, 0.50,
         f"model://corridor_textures/tag36h11-{tag_id:02d}.png")


def fastener(link, kind, name, x, y, scale, angle):
    steel = (0.63, 0.66, 0.69, 1)
    tabletop = 0.805
    if kind == "bolt":
        shaft = 0.082 * scale
        radius = 0.013 * scale
        shape(link, name + "_shaft", (x, y, tabletop + radius, 0, pi / 2, angle),
              "cylinder", (radius, shaft), color=steel)
        head = shaft / 2
        shape(link, name + "_head",
              (x - cos(angle) * head, y - sin(angle) * head, tabletop + 0.024 * scale, 0, 0, angle),
              "box", (0.025 * scale, 0.048 * scale, 0.047 * scale), color=steel)
        return

    sides, radius, width, height = ((6, 0.023, 0.012, 0.024) if kind == "nut" else
                                    (12, 0.028, 0.010, 0.004))
    radius, width, height = radius * scale, width * scale, height * scale
    chord = 2 * (radius + width / 3) * tan(pi / sides)
    for i in range(sides):
        bearing = angle + i * 2 * pi / sides
        shape(link, f"{name}_{i}",
              (x + radius * cos(bearing), y + radius * sin(bearing),
               tabletop + height / 2, 0, 0, bearing),
              "box", (width, chord, height), color=steel)



def loop_fixtures(world):
    furniture = (
        ("desk", 1.9, -1.02, 0), ("desk", 8.7, -1.02, 0),
        ("desk", 13.02, 6.25, pi / 2), ("desk", 9.92, 9.02, pi),
        ("desk", 3.6, 9.02, pi), ("desk", -1.02, 6.95, -pi / 2),
        ("bench", -1.02, 2.05, -pi / 2), ("bench", 13.02, 1.3, pi / 2),
        ("bench", 5.2, 7.06, 0),
    )
    for i, (name, x, y, yaw) in enumerate(furniture):
        include(world, f"corridor_{name}", f"{name}_{i}", (x, y, 0, 0, 0, yaw))
    stands = ((10.98, 2.45), (2.15, 6.95), (1.05, 1.98), (7.96, 1.02))
    link = model_link(world, "corridor_obstacles")
    for i, (x, y) in enumerate(stands):
        shape(link, f"storage_crate_{i}", (x, y, 0.29, 0, 0, 0),
              "box", (0.45, 0.43, 0.58), color=(0.27, 0.40, 0.46, 1))
        shape(link, f"crate_lid_{i}", (x, y, 0.59, 0, 0, 0),
              "box", (0.49, 0.47, 0.035), color=(0.15, 0.24, 0.28, 1))

    for i, (x, y, yaw) in enumerate(((9.8, 0.0, 0), (12.0, 5.2, pi / 2), (9.3, 8.0, 0))):
        shape(link, f"route_barrier_{i}", (x, y, 0.34, 0, 0, yaw),
              "box", (0.56, 0.38, 0.68), color=(0.92, 0.52, 0.10, 1))
        shape(link, f"barrier_band_{i}", (x, y, 0.54, 0, 0, yaw),
              "box", (0.57, 0.39, 0.10), color=(0.16, 0.20, 0.22, 1), collision=False)

    wall_art = (
        (4.1, 1.275, -pi / 2, "portrait-cheerful.png"),
        (10.725, 6.35, 0, "portrait-sad.png"),
        (1.275, 5.5, pi, "portrait-surprised.png"),
        (7.8, 1.275, -pi / 2, "tag36h11-04.png"),
        (8.4, 6.725, pi / 2, "tag36h11-05.png"),
    )
    for i, (x, y, yaw, texture) in enumerate(wall_art):
        height = 0.66 if i < 3 else 0.46
        sign(link, f"loop_sign_{i}", (x, y, 1.24), yaw, 0.48, height,
             f"model://corridor_textures/{texture}")


def sports_gateway(world):
    alley = ALLEYS[3]
    link = model_link(world, "sports_gateway")
    depth = 2.35
    paint = (0.12, 0.49, 0.45, 1)
    for side in (-1, 1):
        shape(link, f"post_{side}", (*locate(alley, side * 0.84, depth), 1.03, 0, 0, 0),
              "box", (0.22, 0.18, 2.06), color=paint)
    shape(link, "lintel", (*locate(alley, 0, depth), 2.05, 0, 0, 0),
          "box", (0.22, 1.86, 0.20), color=paint)
    rise, length, thickness = 0.055, 0.56, 0.04
    ramp_pitch = atan2(rise, length)
    for side in (-1, 1):
        location = locate(alley, 0, depth + side * (0.16 + length / 2))
        shape(link, f"threshold_ramp_{side}", (*location, rise / 2 - thickness / 2,
                                              0, side * ramp_pitch, pi),
              "box", (length / cos(ramp_pitch), 1.48, thickness), color=paint)
    shape(link, "threshold_top", (*locate(alley, 0, depth), rise / 2, 0, 0, 0),
          "box", (0.32, 1.48, rise), color=paint)


def main():
    world_file = PACKAGE / "worlds/booster_rgbd_corridor.sdf"
    root = ET.Element("sdf", version="1.12")
    root.append(ET.Comment(" Generated by Booster_T2/tools/generate_gazebo_corridor.py. "))
    world = element(root, "world", name="booster_rgbd")
    physics = element(world, "physics", name="mobile_cart", type="ignored")
    element(physics, "max_step_size", "0.004")
    element(physics, "real_time_factor", "1.0")
    for filename, system in (
        ("physics", "Physics"), ("user-commands", "UserCommands"),
        ("scene-broadcaster", "SceneBroadcaster"), ("imu", "Imu"),
    ):
        element(world, "plugin", filename=f"gz-sim-{filename}-system",
                name=f"gz::sim::systems::{system}")
    sensors = element(world, "plugin", filename="gz-sim-sensors-system",
                      name="gz::sim::systems::Sensors")
    element(sensors, "render_engine", "ogre2")
    scene = element(world, "scene")
    element(scene, "ambient", (0.69, 0.69, 0.69, 1))
    element(scene, "background", (0.77, 0.82, 0.85, 1))
    light = element(world, "light", name="ceiling_light", type="directional")
    element(light, "direction", (-0.3, 0.18, -1))
    element(light, "diffuse", (0.74, 0.75, 0.76, 1))
    element(light, "cast_shadows", "false")
    include(world, "corridor_cart", "booster_rgbd_rig", (0, 0, 0, 0, 0, 0))
    floor_and_walls(world)
    loop_fixtures(world)
    alley_exhibits(world)
    sports_gateway(world)
    ET.indent(root, space="  ")
    world_file.write_text(
        '<?xml version="1.0"?>\n' + ET.tostring(root, encoding="unicode") + "\n",
        encoding="utf-8",
    )

    points = []
    checkpoints = []
    names = []
    for alley, corner, (before, after) in zip(ALLEYS, CORNERS, DETOURS, strict=True):
        legs = [(0, 0), (0, OUTLET), (BEND, OUTLET), (BEND, STOP)]
        stations = [(len(legs) - 1, alley[0])]
        if alley[0] == "sports":
            legs = [
                (0, 0), (0, OUTLET), (0.35, OUTLET), (BEND, OUTLET),
                (BEND, SPORTS_TURN_DEPTH), (SPORTS_STOP_POSITION, SPORTS_TURN_DEPTH),
            ]
            stations = [(2, "sports_balls"), (5, "blocking_desk")]
        for index, name in stations:
            checkpoints.append(len(points) + index)
            names.append(name)
        route = [locate(alley, *point) for point in legs]
        points.extend(route)
        points.extend(reversed(route[:-1]))
        points.extend(before)
        points.append(corner)
        points.extend(after)
    config = PACKAGE / "config/gazebo_corridor_survey.yaml"
    with config.open("w") as stream:
        stream.write("# Generated by Booster_T2/tools/generate_gazebo_corridor.py.\n"
                     "gazebo_corridor_mission:\n  ros__parameters:\n"
                     "    survey_waypoints: [")
        stream.write(", ".join(f"{coordinate:.2f}" for point in points for coordinate in point))
        stream.write(f"]\n    inspection_indices: {checkpoints}\n")
        stream.write(f"    inspection_names: {names}\n")
        stream.write(f"    navigation_goal_index: {points.index(CORNERS[1])}\n")


if __name__ == "__main__":
    main()
