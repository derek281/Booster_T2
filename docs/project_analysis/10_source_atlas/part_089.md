# Source atlas · Part 89

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_088.md) · [Next part](part_090.md)

<a id="f-c86544f7409dc3"></a>

#### 10.1233 Booster_T2/tools/generate_gazebo_corridor.py

- Package and format — · python · simulation. 418 lines.
- Role Generate the corridor SDF and its matching ROS survey coordinates..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions element L44, locate L53, rotated_rectangle L58, inside L63, runs L68, shape L78, include L104, model_link L111, alley_rectangles L117, floor_and_walls L132, sign L182, alley_exhibits L192, sports_exhibits L228, fastener L265, loop_fixtures L292, sports_gateway L329, main L350.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  """Generate the corridor SDF and its matching ROS survey coordinates."""
    3  from collections import defaultdict
    4  from itertools import pairwise
    5  from math import atan2, cos, pi, sin, tan
    6  from pathlib import Path
    7  import xml.etree.ElementTree as ET
    8  
    9  PACKAGE = Path(__file__).resolve().parents[1] / "ros2_ws/src/booster_t2_slam"
   10  OUTER = (-1.4, -1.4, 13.4, 9.4)
   11  INNER = (1.4, 1.4, 10.6, 6.6)
   12  ALLEY_HALF = 1.15
   13  ALLEY_END = 8.4
   14  BEND = 3.7
   15  OUTLET = 4.1
   16  STOP = 6.7
   17  SPORTS_TURN_DEPTH = 7.15
   18  SPORTS_DESK_POSITION = 7.22
   19  SPORTS_ALLEY_END = 9.55
   20  SPORTS_STOP_POSITION = 6.2
   21  # Name, opening coordinates, and outward direction for each side of the loop.
   22  ALLEYS = (
   23      ("hardware", (5.0, 0.0), (0, -1)),
   24      ("portrait_east", (12.0, 3.4), (1, 0)),
   25      ("portrait_north", (7.0, 8.0), (0, 1)),
   26      ("sports", (0.0, 4.6), (-1, 0)),
   27  )
   28  CORNERS = ((12.0, 0.0), (12.0, 8.0), (0.0, 8.0), (0.0, 0.0))
   29  # Each entry gives the survey detour before and after that corner.
   30  DETOURS = (
   31      (((8.2, 0.0), (9.05, 0.75), (10.7, 0.75), (11.4, 0.0)), ()),
   32      (((11.25, 4.35), (11.25, 6.0), (12.0, 6.6)),
   33       ((10.3, 7.25), (8.35, 7.25), (7.75, 8.0))),
   34      ((), ()),
   35      ((), ()),
   36  )
   37  WALL = (0.77, 0.74, 0.68, 1)
   38  ACCENTS = (
   39      (0.15, 0.42, 0.51, 1), (0.61, 0.33, 0.15, 1),
   40      (0.30, 0.47, 0.33, 1), (0.47, 0.34, 0.52, 1),
   41  )
   42  
   43  
   44  def element(parent, tag, value=None, **attributes):
   45      node = ET.SubElement(parent, tag, attributes)
   46      if isinstance(value, (list, tuple)):
   47          node.text = " ".join(f"{number:.8g}" for number in value)
   48      elif value is not None:
   49          node.text = str(value)
   50      return node
   51  
   52  
   53  def locate(alley, x, y):
   54      _, (ox, oy), (dx, dy) = alley
   55      return round(ox - dy * x + dx * y, 3), round(oy + dx * x + dy * y, 3)
   56  
   57  
   58  def rotated_rectangle(alley, left, bottom, right, top):
   59      a, b = locate(alley, left, bottom), locate(alley, right, top)
   60      return min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])
   61  
   62  
   63  def inside(rectangle, x, y):
   64      left, bottom, right, top = rectangle
   65      return left < x < right and bottom < y < top
   66  
   67  
   68  def runs(intervals):
   69      start, end = intervals[0]
   70      for next_start, next_end in intervals[1:]:
   71          if next_start != end:
   72              yield start, end
   73              start = next_start
   74          end = next_end
   75      yield start, end
   76  
   77  
   78  def shape(link, name, pose, kind, dimensions, *, color=None, texture=None, collision=True):
   79      for tag in ("visual", "collision") if collision else ("visual",):
   80          part = element(link, tag, name=name if tag == "visual" else f"{name}_collision")
   81          element(part, "pose", pose)
   82          geometry = element(element(part, "geometry"), kind)
   83          if kind == "box":
   84              element(geometry, "size", dimensions)
   85          elif kind == "mesh":
   86              element(geometry, "uri", dimensions[0])
   87              element(geometry, "scale", dimensions[1])
   88          elif kind == "sphere":
   89              element(geometry, "radius", dimensions)
   90          else:
   91              radius, length = dimensions
   92              element(geometry, "radius", radius)
   93              element(geometry, "length", length)
   94          if tag == "visual":
   95              material = element(part, "material")
   96              element(material, "ambient", color or (1, 1, 1, 1))
   97              element(material, "diffuse", color or (1, 1, 1, 1))
   98              if texture:
   99                  metal = element(element(material, "pbr"), "metal")
  100                  element(metal, "albedo_map", texture)
  101                  element(metal, "roughness", "0.88")
  102  
  103  
  104  def include(world, model, name, pose):
  105      node = element(world, "include")
  106      element(node, "uri", f"model://{model}")
  107      element(node, "name", name)
  108      element(node, "pose", pose)
  109  
  110  
  111  def model_link(world, name):
  112      model = element(world, "model", name=name)
  113      element(model, "static", "true")
  114      return element(model, "link", name="structure")
  115  
  116  
  117  def alley_rectangles(alley):
  118      end = SPORTS_TURN_DEPTH + ALLEY_HALF if alley[0] == "sports" else ALLEY_END
  119      rectangles = [
  120          (-ALLEY_HALF, 0.0, ALLEY_HALF, OUTLET + ALLEY_HALF),
  121          (-ALLEY_HALF, OUTLET - ALLEY_HALF, BEND + ALLEY_HALF, OUTLET + ALLEY_HALF),
  122          (BEND - ALLEY_HALF, OUTLET, BEND + ALLEY_HALF, end),
  123      ]
  124      if alley[0] == "sports":
  125          rectangles.append((
  126              BEND, SPORTS_TURN_DEPTH - ALLEY_HALF,
  127              SPORTS_ALLEY_END, SPORTS_TURN_DEPTH + ALLEY_HALF,
  128          ))
  129      return [rotated_rectangle(alley, *rectangle) for rectangle in rectangles]
  130  
  131  
  132  def floor_and_walls(world):
  133      branches = [rectangle for alley in ALLEYS for rectangle in alley_rectangles(alley)]
  134      xs = sorted({x for rect in (OUTER, INNER, *branches) for x in rect[::2]})
  135      ys = sorted({y for rect in (OUTER, INNER, *branches) for y in rect[1::2]})
  136      occupied = set()
  137      for i, (x1, x2) in enumerate(pairwise(xs)):
  138          for j, (y1, y2) in enumerate(pairwise(ys)):
  139              x, y = (x1 + x2) / 2, (y1 + y2) / 2
  140              if (inside(OUTER, x, y) and not inside(INNER, x, y)) or any(
  141                  inside(branch, x, y) for branch in branches
  142              ):
  143                  occupied.add((i, j))
  144  
  145      architecture = model_link(world, "corridor_architecture")
  146      x1, y1, x2, y2 = xs[0], ys[0], xs[-1], ys[-1]
  147      # A continuous physical ground plane also supports the exterior view.
  148      floor = ((x1 + x2) / 2, (y1 + y2) / 2, -0.08, 0, 0, 0)
  149      shape(architecture, "foundation", floor, "box", (x2 - x1 + 2, y2 - y1 + 2, 0.16),
  150            color=(0.26, 0.29, 0.32, 1))
  151      for i, (left, right) in enumerate(pairwise(xs)):
  152          strips = [(ys[j], ys[j + 1]) for j in range(len(ys) - 1) if (i, j) in occupied]
  153          if strips:
  154              for j, (bottom, top) in enumerate(runs(strips)):
  155                  shape(architecture, f"floor_{i}_{j}",
  156                        ((left + right) / 2, (bottom + top) / 2, 0.002, 0, 0, 0),
  157                        "mesh", ("model://corridor_textures/quad.obj", (right - left, top - bottom, 1)),
  158                        texture="model://corridor_textures/floor-tiles.png", collision=False)
  159  
  160      walls = defaultdict(list)
  161      for i, j in sorted(occupied):
  162          for normal in (-1, 1):
  163              if (i + normal, j) not in occupied:
  164                  walls["x", xs[i + (normal > 0)], normal].append((ys[j], ys[j + 1]))
  165              if (i, j + normal) not in occupied:
  166                  walls["y", ys[j + (normal > 0)], normal].append((xs[i], xs[i + 1]))
  167      for index, ((axis, position, normal), intervals) in enumerate(sorted(walls.items())):
  168          for part, (start, end) in enumerate(runs(sorted(intervals))):
  169              center = (start + end) / 2
  170              length = end - start
  171              x, y, yaw = (position, center, pi / 2) if axis == "x" else (center, position, 0)
  172              name = f"wall_{index}_{part}"
  173              shape(architecture, name, (x, y, 1.25, 0, 0, yaw),
  174                    "box", (length + 0.18, 0.18, 2.5), color=WALL)
  175              offset = 0.086 * normal
  176              stripe_x, stripe_y = (x - offset, y) if axis == "x" else (x, y - offset)
  177              shape(architecture, name + "_stripe", (stripe_x, stripe_y, 0.61, 0, 0, yaw),
  178                    "box", (length, 0.025, 0.14), color=ACCENTS[index % len(ACCENTS)],
  179                    collision=False)
  180  
  181  
  182  def sign(link, name, position, yaw, width, height, filename):
  183      x, y, z = position
  184      nx, ny = cos(yaw), sin(yaw)
  185      shape(link, name + "_frame", (x, y, z, 0, 0, yaw),
  186            "box", (0.045, width + 0.075, height + 0.075), color=(0.13, 0.17, 0.21, 1))
  187      shape(link, name, (x + nx * 0.025, y + ny * 0.025, z, pi / 2, 0, yaw + pi / 2),
  188            "mesh", ("model://corridor_textures/quad.obj", (width, height, 1)), texture=filename,
  189            collision=False)
  190  
  191  
  192  def alley_exhibits(world):
  193      for index, alley in enumerate(ALLEYS):
  194          name, _, (dx, dy) = alley
  195          if name == "sports":
  196              sports_exhibits(world, alley, index)
  197              continue
  198          yaw = atan2(-dy, -dx)
  199          terminal = model_link(world, name + "_display")
  200          end = ALLEY_END - 0.12
  201          sign(terminal, "tag", (*locate(alley, BEND - 0.69, end), 1.28), yaw, 0.38, 0.38,
  202               f"model://corridor_textures/tag36h11-{index:02d}.png")
  203          if name.startswith("portrait"):
  204              portrait = 1 if name == "portrait_east" else 2
  205              sign(terminal, "portrait", (*locate(alley, BEND + 0.11, end), 1.19), yaw, 0.67, 0.87,
  206                   f"model://corridor_demo_portraits/person-{portrait}.png")
  207          elif name == "hardware":
  208              desk_y = ALLEY_END - 0.47
  209              for desk in (-0.53, 0.53):
  210                  suffix = "left" if desk < 0 else "right"
  211                  shape(terminal, f"workbench_{suffix}",
  212                        (*locate(alley, BEND + desk, desk_y), 0.76, 0, 0, yaw + pi / 2),
  213                        "box", (1.02, 0.48, 0.09), color=(0.53, 0.36, 0.22, 1))
  214                  for leg, (side, depth) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
  215                      shape(terminal, f"leg_{suffix}_{leg}",
  216                            (*locate(alley, BEND + desk + side * 0.39, desk_y + depth * 0.16),
  217                             0.36, 0, 0, 0), "box", (0.075, 0.075, 0.72),
  218                            color=(0.28, 0.30, 0.32, 1))
  219              for row, depth in enumerate((desk_y - 0.17, desk_y + 0.02)):
  220                  for item, lateral in enumerate((-0.78, -0.45, -0.18, 0.20, 0.47, 0.77)):
  221                      x, y = locate(alley, BEND + lateral, depth)
  222                      size = (0.78, 1.0, 1.19)[(item // 3 + row) % 3]
  223                      kind = ("bolt", "nut", "washer")[item % 3]
  224                      fastener(terminal, kind, f"{kind}_{row}_{item}", x, y, size,
  225                               yaw + (row + item) * 0.41)
  226  
  227  
  228  def sports_exhibits(world, alley, tag_id):
  229      display = model_link(world, "sports_balls")
  230      display_depth = OUTLET + 0.83
  231      top = 0.63
  232      shape(display, "plinth", (*locate(alley, 1.95, display_depth), top / 2, 0, 0, pi / 2),
  233            "box", (1.87, 0.43, top), color=(0.22, 0.29, 0.33, 1))
  234      for name, x, radius, yaw in (
  235          ("football", 1.28, 0.11, 0.4), ("volleyball", 1.95, 0.105, 1.5),
  236          ("basketball", 2.62, 0.12, -0.5),
  237      ):
  238          location = locate(alley, x, display_depth)
  239          shape(display, name, (*location, top + radius, 0.35, 0.2, yaw), "sphere", radius,
  240                texture=f"model://corridor_textures/{name}.png")
  241  
  242      desk = model_link(world, "sports_blocking_desk")
  243      wood = (0.64, 0.43, 0.26, 1)
  244      base = (0.25, 0.18, 0.13, 1)
  245      location = locate(alley, SPORTS_DESK_POSITION, SPORTS_TURN_DEPTH)
  246      shape(desk, "desktop", (*location, 0.775, 0, 0, 0), "box", (2.24, 0.68, 0.09), color=wood)
  247      for side in (-1, 1):
  248          pedestal = locate(alley, SPORTS_DESK_POSITION, SPORTS_TURN_DEPTH + side * 0.88)
  249          shape(desk, f"drawer_pedestal_{side}", (*pedestal, 0.37, 0, 0, 0),
  250                "box", (0.43, 0.59, 0.74), color=wood)
  251          front = locate(alley, SPORTS_DESK_POSITION - 0.302, SPORTS_TURN_DEPTH + side * 0.88)
  252          for z in (0.27, 0.50, 0.65):
  253              shape(desk, f"drawer_pull_{side}_{z}", (*front, z, 0, 0, 0),
  254                    "box", (0.15, 0.035, 0.026), color=base, collision=False)
  255      # The cabinet backs and center panel leave no drive-through opening below the top.
  256      panel = SPORTS_DESK_POSITION + 0.17
  257      shape(desk, "full_modesty_panel", (*locate(alley, panel, SPORTS_TURN_DEPTH), 0.385, 0, 0, 0),
  258            "box", (2.16, 0.065, 0.71), color=base)
  259      landmark = model_link(world, "sports_far_wall_landmark")
  260      sign(landmark, "tag", (*locate(alley, SPORTS_ALLEY_END - 0.13, SPORTS_TURN_DEPTH),
  261                             1.17), pi / 2, 0.50, 0.50,
  262           f"model://corridor_textures/tag36h11-{tag_id:02d}.png")
  263  
  264  
  265  def fastener(link, kind, name, x, y, scale, angle):
  266      steel = (0.63, 0.66, 0.69, 1)
  267      tabletop = 0.805
  268      if kind == "bolt":
  269          shaft = 0.082 * scale
  270          radius = 0.013 * scale
  271          shape(link, name + "_shaft", (x, y, tabletop + radius, 0, pi / 2, angle),
  272                "cylinder", (radius, shaft), color=steel)
  273          head = shaft / 2
  274          shape(link, name + "_head",
  275                (x - cos(angle) * head, y - sin(angle) * head, tabletop + 0.024 * scale, 0, 0, angle),
  276                "box", (0.025 * scale, 0.048 * scale, 0.047 * scale), color=steel)
  277          return
  278  
  279      sides, radius, width, height = ((6, 0.023, 0.012, 0.024) if kind == "nut" else
  280                                      (12, 0.028, 0.010, 0.004))
  281      radius, width, height = radius * scale, width * scale, height * scale
  282      chord = 2 * (radius + width / 3) * tan(pi / sides)
  283      for i in range(sides):
  284          bearing = angle + i * 2 * pi / sides
  285          shape(link, f"{name}_{i}",
  286                (x + radius * cos(bearing), y + radius * sin(bearing),
  287                 tabletop + height / 2, 0, 0, bearing),
  288                "box", (width, chord, height), color=steel)
  289  
  290  
  291  
  292  def loop_fixtures(world):
  293      furniture = (
  294          ("desk", 1.9, -1.02, 0), ("desk", 8.7, -1.02, 0),
  295          ("desk", 13.02, 6.25, pi / 2), ("desk", 9.92, 9.02, pi),
  296          ("desk", 3.6, 9.02, pi), ("desk", -1.02, 6.95, -pi / 2),
  297          ("bench", -1.02, 2.05, -pi / 2), ("bench", 13.02, 1.3, pi / 2),
  298          ("bench", 5.2, 7.06, 0),
  299      )
  300      for i, (name, x, y, yaw) in enumerate(furniture):
  301          include(world, f"corridor_{name}", f"{name}_{i}", (x, y, 0, 0, 0, yaw))
  302      stands = ((10.98, 2.45), (2.15, 6.95), (1.05, 1.98), (7.96, 1.02))
  303      link = model_link(world, "corridor_obstacles")
  304      for i, (x, y) in enumerate(stands):
  305          shape(link, f"storage_crate_{i}", (x, y, 0.29, 0, 0, 0),
  306                "box", (0.45, 0.43, 0.58), color=(0.27, 0.40, 0.46, 1))
  307          shape(link, f"crate_lid_{i}", (x, y, 0.59, 0, 0, 0),
  308                "box", (0.49, 0.47, 0.035), color=(0.15, 0.24, 0.28, 1))
  309  
  310      for i, (x, y, yaw) in enumerate(((9.8, 0.0, 0), (12.0, 5.2, pi / 2), (9.3, 8.0, 0))):
  311          shape(link, f"route_barrier_{i}", (x, y, 0.34, 0, 0, yaw),
  312                "box", (0.56, 0.38, 0.68), color=(0.92, 0.52, 0.10, 1))
  313          shape(link, f"barrier_band_{i}", (x, y, 0.54, 0, 0, yaw),
  314                "box", (0.57, 0.39, 0.10), color=(0.16, 0.20, 0.22, 1), collision=False)
  315  
  316      wall_art = (
  317          (4.1, 1.275, -pi / 2, "portrait-cheerful.png"),
  318          (10.725, 6.35, 0, "portrait-sad.png"),
  319          (1.275, 5.5, pi, "portrait-surprised.png"),
  320          (7.8, 1.275, -pi / 2, "tag36h11-04.png"),
  321          (8.4, 6.725, pi / 2, "tag36h11-05.png"),
  322      )
  323      for i, (x, y, yaw, texture) in enumerate(wall_art):
  324          height = 0.66 if i < 3 else 0.46
  325          sign(link, f"loop_sign_{i}", (x, y, 1.24), yaw, 0.48, height,
  326               f"model://corridor_textures/{texture}")
  327  
  328  
  329  def sports_gateway(world):
  330      alley = ALLEYS[3]
  331      link = model_link(world, "sports_gateway")
  332      depth = 2.35
  333      paint = (0.12, 0.49, 0.45, 1)
  334      for side in (-1, 1):
  335          shape(link, f"post_{side}", (*locate(alley, side * 0.84, depth), 1.03, 0, 0, 0),
  336                "box", (0.22, 0.18, 2.06), color=paint)
  337      shape(link, "lintel", (*locate(alley, 0, depth), 2.05, 0, 0, 0),
  338            "box", (0.22, 1.86, 0.20), color=paint)
  339      rise, length, thickness = 0.055, 0.56, 0.04
  340      ramp_pitch = atan2(rise, length)
  341      for side in (-1, 1):
  342          location = locate(alley, 0, depth + side * (0.16 + length / 2))
  343          shape(link, f"threshold_ramp_{side}", (*location, rise / 2 - thickness / 2,
  344                                                0, side * ramp_pitch, pi),
  345                "box", (length / cos(ramp_pitch), 1.48, thickness), color=paint)
  346      shape(link, "threshold_top", (*locate(alley, 0, depth), rise / 2, 0, 0, 0),
  347            "box", (0.32, 1.48, rise), color=paint)
  348  
  349  
  350  def main():
  351      world_file = PACKAGE / "worlds/booster_rgbd_corridor.sdf"
  352      root = ET.Element("sdf", version="1.12")
  353      root.append(ET.Comment(" Generated by Booster_T2/tools/generate_gazebo_corridor.py. "))
  354      world = element(root, "world", name="booster_rgbd")
  355      physics = element(world, "physics", name="mobile_cart", type="ignored")
  356      element(physics, "max_step_size", "0.004")
  357      element(physics, "real_time_factor", "1.0")
  358      for filename, system in (
  359          ("physics", "Physics"), ("user-commands", "UserCommands"),
  360          ("scene-broadcaster", "SceneBroadcaster"), ("imu", "Imu"),
  361      ):
  362          element(world, "plugin", filename=f"gz-sim-{filename}-system",
  363                  name=f"gz::sim::systems::{system}")
  364      sensors = element(world, "plugin", filename="gz-sim-sensors-system",
  365                        name="gz::sim::systems::Sensors")
  366      element(sensors, "render_engine", "ogre2")
  367      scene = element(world, "scene")
  368      element(scene, "ambient", (0.69, 0.69, 0.69, 1))
  369      element(scene, "background", (0.77, 0.82, 0.85, 1))
  370      light = element(world, "light", name="ceiling_light", type="directional")
  371      element(light, "direction", (-0.3, 0.18, -1))
  372      element(light, "diffuse", (0.74, 0.75, 0.76, 1))
  373      element(light, "cast_shadows", "false")
  374      include(world, "corridor_cart", "booster_rgbd_rig", (0, 0, 0, 0, 0, 0))
  375      floor_and_walls(world)
  376      loop_fixtures(world)
  377      alley_exhibits(world)
  378      sports_gateway(world)
  379      ET.indent(root, space="  ")
  380      world_file.write_text(
  381          '<?xml version="1.0"?>\n' + ET.tostring(root, encoding="unicode") + "\n",
  382          encoding="utf-8",
  383      )
  384  
  385      points = []
  386      checkpoints = []
  387      names = []
  388      for alley, corner, (before, after) in zip(ALLEYS, CORNERS, DETOURS, strict=True):
  389          legs = [(0, 0), (0, OUTLET), (BEND, OUTLET), (BEND, STOP)]
  390          stations = [(len(legs) - 1, alley[0])]
  391          if alley[0] == "sports":
  392              legs = [
  393                  (0, 0), (0, OUTLET), (0.35, OUTLET), (BEND, OUTLET),
  394                  (BEND, SPORTS_TURN_DEPTH), (SPORTS_STOP_POSITION, SPORTS_TURN_DEPTH),
  395              ]
  396              stations = [(2, "sports_balls"), (5, "blocking_desk")]
  397          for index, name in stations:
  398              checkpoints.append(len(points) + index)
  399              names.append(name)
  400          route = [locate(alley, *point) for point in legs]
  401          points.extend(route)
  402          points.extend(reversed(route[:-1]))
  403          points.extend(before)
  404          points.append(corner)
  405          points.extend(after)
  406      config = PACKAGE / "config/gazebo_corridor_survey.yaml"
  407      with config.open("w") as stream:
  408          stream.write("# Generated by Booster_T2/tools/generate_gazebo_corridor.py.\n"
  409                       "gazebo_corridor_mission:\n  ros__parameters:\n"
  410                       "    survey_waypoints: [")
  411          stream.write(", ".join(f"{coordinate:.2f}" for point in points for coordinate in point))
  412          stream.write(f"]\n    inspection_indices: {checkpoints}\n")
  413          stream.write(f"    inspection_names: {names}\n")
  414          stream.write(f"    navigation_goal_index: {points.index(CORNERS[1])}\n")
  415  
  416  
  417  if __name__ == "__main__":
  418      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | """Generate the corridor SDF and its matching ROS survey coordinates.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 3 | from collections import defaultdict | Python import | from collections import defaultdict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from itertools import pairwise | Python import | from itertools import pairwise | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from math import atan2, cos, pi, sin, tan | Python import | from math import atan2, cos, pi, sin, tan | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import xml.etree.ElementTree as ET | Python import | import xml.etree.ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | PACKAGE = Path(__file__).resolve().parents[1] / "ros2_ws/src/booster_t2_slam" | Assignment / annotation | Updates PACKAGE from Path(__file__).resolve().parents[1] / 'ros2_ws/src/booster_t2_slam'. | Evaluated in module / file scope; state changes may affect later calls. | PACKAGE |
| 10 | OUTER = (-1.4, -1.4, 13.4, 9.4) | Assignment / annotation | Updates OUTER from (-1.4, -1.4, 13.4, 9.4). | Evaluated in module / file scope; state changes may affect later calls. | OUTER |
| 11 | INNER = (1.4, 1.4, 10.6, 6.6) | Assignment / annotation | Updates INNER from (1.4, 1.4, 10.6, 6.6). | Evaluated in module / file scope; state changes may affect later calls. | INNER |
| 12 | ALLEY_HALF = 1.15 | Assignment / annotation | Updates ALLEY_HALF from 1.15. | Evaluated in module / file scope; state changes may affect later calls. | ALLEY_HALF |
| 13 | ALLEY_END = 8.4 | Assignment / annotation | Updates ALLEY_END from 8.4. | Evaluated in module / file scope; state changes may affect later calls. | ALLEY_END |
| 14 | BEND = 3.7 | Assignment / annotation | Updates BEND from 3.7. | Evaluated in module / file scope; state changes may affect later calls. | BEND |
| 15 | OUTLET = 4.1 | Assignment / annotation | Updates OUTLET from 4.1. | Evaluated in module / file scope; state changes may affect later calls. | OUTLET |
| 16 | STOP = 6.7 | Assignment / annotation | Updates STOP from 6.7. | Evaluated in module / file scope; state changes may affect later calls. | STOP |
| 17 | SPORTS_TURN_DEPTH = 7.15 | Assignment / annotation | Updates SPORTS_TURN_DEPTH from 7.15. | Evaluated in module / file scope; state changes may affect later calls. | SPORTS_TURN_DEPTH |
| 18 | SPORTS_DESK_POSITION = 7.22 | Assignment / annotation | Updates SPORTS_DESK_POSITION from 7.22. | Evaluated in module / file scope; state changes may affect later calls. | SPORTS_DESK_POSITION |
| 19 | SPORTS_ALLEY_END = 9.55 | Assignment / annotation | Updates SPORTS_ALLEY_END from 9.55. | Evaluated in module / file scope; state changes may affect later calls. | SPORTS_ALLEY_END |
| 20 | SPORTS_STOP_POSITION = 6.2 | Assignment / annotation | Updates SPORTS_STOP_POSITION from 6.2. | Evaluated in module / file scope; state changes may affect later calls. | SPORTS_STOP_POSITION |
| 21 | # Name, opening coordinates, and outward direction for each side of the loop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | ALLEYS = ( | Assignment / annotation | Updates ALLEYS from (('hardware', (5.0, 0.0), (0, -1)), ('portrait_east', (12.0, 3.4), (1, 0)), ('portrait_north', (7.0, 8.0), (0, 1)), ('sports', (0.0, 4.6), (-1, 0))). | Evaluated in module / file scope; state changes may affect later calls. | ALLEYS |
| 23 | ("hardware", (5.0, 0.0), (0, -1)), | Statement / continuation | Contributes ("hardware", (5.0, 0.0), (0, -1)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ("portrait_east", (12.0, 3.4), (1, 0)), | Statement / continuation | Contributes ("portrait_east", (12.0, 3.4), (1, 0)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ("portrait_north", (7.0, 8.0), (0, 1)), | Statement / continuation | Contributes ("portrait_north", (7.0, 8.0), (0, 1)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ("sports", (0.0, 4.6), (-1, 0)), | Statement / continuation | Contributes ("sports", (0.0, 4.6), (-1, 0)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | CORNERS = ((12.0, 0.0), (12.0, 8.0), (0.0, 8.0), (0.0, 0.0)) | Assignment / annotation | Updates CORNERS from ((12.0, 0.0), (12.0, 8.0), (0.0, 8.0), (0.0, 0.0)). | Evaluated in module / file scope; state changes may affect later calls. | CORNERS |
| 29 | # Each entry gives the survey detour before and after that corner. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | DETOURS = ( | Assignment / annotation | Updates DETOURS from ((((8.2, 0.0), (9.05, 0.75), (10.7, 0.75), (11.4, 0.0)), ()), (((11.25, 4.35), (11.25, 6.0), (12.0, 6.6)), ((10.3, 7.25), (8.35, 7.25), (7.75, 8.0))), ((), ())…. | Evaluated in module / file scope; state changes may affect later calls. | DETOURS |
| 31 | (((8.2, 0.0), (9.05, 0.75), (10.7, 0.75), (11.4, 0.0)), ()), | Statement / continuation | Contributes (((8.2, 0.0), (9.05, 0.75), (10.7, 0.75), (11.4, 0.0)), ()), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | (((11.25, 4.35), (11.25, 6.0), (12.0, 6.6)), | Statement / continuation | Contributes (((11.25, 4.35), (11.25, 6.0), (12.0, 6.6)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ((10.3, 7.25), (8.35, 7.25), (7.75, 8.0))), | Statement / continuation | Contributes ((10.3, 7.25), (8.35, 7.25), (7.75, 8.0))), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ((), ()), | Statement / continuation | Contributes ((), ()), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ((), ()), | Statement / continuation | Contributes ((), ()), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | WALL = (0.77, 0.74, 0.68, 1) | Assignment / annotation | Updates WALL from (0.77, 0.74, 0.68, 1). | Evaluated in module / file scope; state changes may affect later calls. | WALL |
| 38 | ACCENTS = ( | Assignment / annotation | Updates ACCENTS from ((0.15, 0.42, 0.51, 1), (0.61, 0.33, 0.15, 1), (0.3, 0.47, 0.33, 1), (0.47, 0.34, 0.52, 1)). | Evaluated in module / file scope; state changes may affect later calls. | ACCENTS |
| 39 | (0.15, 0.42, 0.51, 1), (0.61, 0.33, 0.15, 1), | Statement / continuation | Contributes (0.15, 0.42, 0.51, 1), (0.61, 0.33, 0.15, 1), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | (0.30, 0.47, 0.33, 1), (0.47, 0.34, 0.52, 1), | Statement / continuation | Contributes (0.30, 0.47, 0.33, 1), (0.47, 0.34, 0.52, 1), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def element(parent, tag, value=None, **attributes): | Function definition | Binds element with arguments parent, tag, value=None, **attributes . | Defines the callable during module or class initialization; body runs on invocation. | element |
| 45 | node = ET.SubElement(parent, tag, attributes) | Assignment / annotation | Updates node from ET.SubElement(parent, tag, attributes). | Evaluated in element; state changes may affect later calls. | node |
| 46 | if isinstance(value, (list, tuple)): | Conditional | Checks isinstance(value, (list, tuple)). | Only the matching branch executes in element. | Branch body |
| 47 | node.text = " ".join(f"{number:.8g}" for number in value) | Assignment / annotation | Updates node.text from ' '.join((f'{number:.8g}' for number in value)). | Evaluated in element; state changes may affect later calls. | node.text |
| 48 | elif value is not None: | Conditional | Checks value is not None. | Only the matching branch executes in element. | Branch body |
| 49 | node.text = str(value) | Assignment / annotation | Updates node.text from str(value). | Evaluated in element; state changes may affect later calls. | node.text |
| 50 | return node | Return | Exits with node. | Control and any result return to the caller. | Caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def locate(alley, x, y): | Function definition | Binds locate with arguments alley, x, y . | Defines the callable during module or class initialization; body runs on invocation. | locate |
| 54 | _, (ox, oy), (dx, dy) = alley | Assignment / annotation | Updates (_, (ox, oy), (dx, dy)) from alley. | Evaluated in locate; state changes may affect later calls. | (_, (ox, oy), (dx, dy)) |
| 55 | return round(ox - dy * x + dx * y, 3), round(oy + dx * x + dy * y, 3) | Return | Exits with (round(ox - dy * x + dx * y, 3), round(oy + dx * x + dy * y, 3)). | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def rotated_rectangle(alley, left, bottom, right, top): | Function definition | Binds rotated_rectangle with arguments alley, left, bottom, right, top . | Defines the callable during module or class initialization; body runs on invocation. | rotated_rectangle |
| 59 | a, b = locate(alley, left, bottom), locate(alley, right, top) | Assignment / annotation | Updates (a, b) from (locate(alley, left, bottom), locate(alley, right, top)). | Evaluated in rotated_rectangle; state changes may affect later calls. | (a, b) |
| 60 | return min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]) | Return | Exits with (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])). | Control and any result return to the caller. | Caller |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def inside(rectangle, x, y): | Function definition | Binds inside with arguments rectangle, x, y . | Defines the callable during module or class initialization; body runs on invocation. | inside |
| 64 | left, bottom, right, top = rectangle | Assignment / annotation | Updates (left, bottom, right, top) from rectangle. | Evaluated in inside; state changes may affect later calls. | (left, bottom, right, top) |
| 65 | return left &lt; x &lt; right and bottom &lt; y &lt; top | Return | Exits with left &lt; x &lt; right and bottom &lt; y &lt; top. | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def runs(intervals): | Function definition | Binds runs with arguments intervals . | Defines the callable during module or class initialization; body runs on invocation. | runs |
| 69 | start, end = intervals[0] | Assignment / annotation | Updates (start, end) from intervals[0]. | Evaluated in runs; state changes may affect later calls. | (start, end) |
| 70 | for next_start, next_end in intervals[1:]: | Iteration | Binds (next_start, next_end) for members of intervals[1:]. | Repeats the enclosed operations in runs. | Loop body |
| 71 | if next_start != end: | Conditional | Checks next_start != end. | Only the matching branch executes in runs. | Branch body |
| 72 | yield start, end | Statement / continuation | Contributes yield start, end to the surrounding expression, declaration or configuration. | Interpreted in runs; effects depend on adjacent lines. | Enclosing construct |
| 73 | start = next_start | Assignment / annotation | Updates start from next_start. | Evaluated in runs; state changes may affect later calls. | start |
| 74 | end = next_end | Assignment / annotation | Updates end from next_end. | Evaluated in runs; state changes may affect later calls. | end |
| 75 | yield start, end | Statement / continuation | Contributes yield start, end to the surrounding expression, declaration or configuration. | Interpreted in runs; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def shape(link, name, pose, kind, dimensions, *, color=None, texture=None, collision=True): | Function definition | Binds shape with arguments link, name, pose, kind, dimensions, *, color=None, texture=None, collision=True . | Defines the callable during module or class initialization; body runs on invocation. | shape |
| 79 | for tag in ("visual", "collision") if collision else ("visual",): | Iteration | Binds tag for members of ('visual', 'collision') if collision else ('visual',). | Repeats the enclosed operations in shape. | Loop body |
| 80 | part = element(link, tag, name=name if tag == "visual" else f"{name}_collision") | Assignment / annotation | Updates part from element(link, tag, name=name if tag == 'visual' else f'{name}_collision'). | Evaluated in shape; state changes may affect later calls. | part |
| 81 | element(part, "pose", pose) | Function or method call | Applies element to part, 'pose', pose. | Runs when shape reaches the expression. | element |
| 82 | geometry = element(element(part, "geometry"), kind) | Assignment / annotation | Updates geometry from element(element(part, 'geometry'), kind). | Evaluated in shape; state changes may affect later calls. | geometry |
| 83 | if kind == "box": | Conditional | Checks kind == 'box'. | Only the matching branch executes in shape. | Branch body |
| 84 | element(geometry, "size", dimensions) | Function or method call | Applies element to geometry, 'size', dimensions. | Runs when shape reaches the expression. | element |
| 85 | elif kind == "mesh": | Conditional | Checks kind == 'mesh'. | Only the matching branch executes in shape. | Branch body |
| 86 | element(geometry, "uri", dimensions[0]) | Function or method call | Applies element to geometry, 'uri', dimensions[0]. | Runs when shape reaches the expression. | element |
| 87 | element(geometry, "scale", dimensions[1]) | Function or method call | Applies element to geometry, 'scale', dimensions[1]. | Runs when shape reaches the expression. | element |
| 88 | elif kind == "sphere": | Conditional | Checks kind == 'sphere'. | Only the matching branch executes in shape. | Branch body |
| 89 | element(geometry, "radius", dimensions) | Function or method call | Applies element to geometry, 'radius', dimensions. | Runs when shape reaches the expression. | element |
| 90 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in shape; effects depend on adjacent lines. | Enclosing construct |
| 91 | radius, length = dimensions | Assignment / annotation | Updates (radius, length) from dimensions. | Evaluated in shape; state changes may affect later calls. | (radius, length) |
| 92 | element(geometry, "radius", radius) | Function or method call | Applies element to geometry, 'radius', radius. | Runs when shape reaches the expression. | element |
| 93 | element(geometry, "length", length) | Function or method call | Applies element to geometry, 'length', length. | Runs when shape reaches the expression. | element |
| 94 | if tag == "visual": | Conditional | Checks tag == 'visual'. | Only the matching branch executes in shape. | Branch body |
| 95 | material = element(part, "material") | Assignment / annotation | Updates material from element(part, 'material'). | Evaluated in shape; state changes may affect later calls. | material |
| 96 | element(material, "ambient", color or (1, 1, 1, 1)) | Function or method call | Applies element to material, 'ambient', color or (1, 1, 1, 1). | Runs when shape reaches the expression. | element |
| 97 | element(material, "diffuse", color or (1, 1, 1, 1)) | Function or method call | Applies element to material, 'diffuse', color or (1, 1, 1, 1). | Runs when shape reaches the expression. | element |
| 98 | if texture: | Conditional | Checks texture. | Only the matching branch executes in shape. | Branch body |
| 99 | metal = element(element(material, "pbr"), "metal") | Assignment / annotation | Updates metal from element(element(material, 'pbr'), 'metal'). | Evaluated in shape; state changes may affect later calls. | metal |
| 100 | element(metal, "albedo_map", texture) | Function or method call | Applies element to metal, 'albedo_map', texture. | Runs when shape reaches the expression. | element |
| 101 | element(metal, "roughness", "0.88") | Function or method call | Applies element to metal, 'roughness', '0.88'. | Runs when shape reaches the expression. | element |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def include(world, model, name, pose): | Function definition | Binds include with arguments world, model, name, pose . | Defines the callable during module or class initialization; body runs on invocation. | include |
| 105 | node = element(world, "include") | Assignment / annotation | Updates node from element(world, 'include'). | Evaluated in include; state changes may affect later calls. | node |
| 106 | element(node, "uri", f"model://{model}") | Function or method call | Applies element to node, 'uri', f'model://{model}'. | Runs when include reaches the expression. | element |
| 107 | element(node, "name", name) | Function or method call | Applies element to node, 'name', name. | Runs when include reaches the expression. | element |
| 108 | element(node, "pose", pose) | Function or method call | Applies element to node, 'pose', pose. | Runs when include reaches the expression. | element |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def model_link(world, name): | Function definition | Binds model_link with arguments world, name . | Defines the callable during module or class initialization; body runs on invocation. | model_link |
| 112 | model = element(world, "model", name=name) | Assignment / annotation | Updates model from element(world, 'model', name=name). | Evaluated in model_link; state changes may affect later calls. | model |
| 113 | element(model, "static", "true") | Function or method call | Applies element to model, 'static', 'true'. | Runs when model_link reaches the expression. | element |
| 114 | return element(model, "link", name="structure") | Return | Exits with element(model, 'link', name='structure'). | Control and any result return to the caller. | Caller |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | def alley_rectangles(alley): | Function definition | Binds alley_rectangles with arguments alley . | Defines the callable during module or class initialization; body runs on invocation. | alley_rectangles |
| 118 | end = SPORTS_TURN_DEPTH + ALLEY_HALF if alley[0] == "sports" else ALLEY_END | Assignment / annotation | Updates end from SPORTS_TURN_DEPTH + ALLEY_HALF if alley[0] == 'sports' else ALLEY_END. | Evaluated in alley_rectangles; state changes may affect later calls. | end |
| 119 | rectangles = [ | Assignment / annotation | Updates rectangles from [(-ALLEY_HALF, 0.0, ALLEY_HALF, OUTLET + ALLEY_HALF), (-ALLEY_HALF, OUTLET - ALLEY_HALF, BEND + ALLEY_HALF, OUTLET + ALLEY_HALF), (BEND - ALLEY_HALF, OUTLET, B…. | Evaluated in alley_rectangles; state changes may affect later calls. | rectangles |
| 120 | (-ALLEY_HALF, 0.0, ALLEY_HALF, OUTLET + ALLEY_HALF), | Statement / continuation | Contributes (-ALLEY_HALF, 0.0, ALLEY_HALF, OUTLET + ALLEY_HALF), to the surrounding expression, declaration or configuration. | Interpreted in alley_rectangles; effects depend on adjacent lines. | Enclosing construct |
| 121 | (-ALLEY_HALF, OUTLET - ALLEY_HALF, BEND + ALLEY_HALF, OUTLET + ALLEY_HALF), | Statement / continuation | Contributes (-ALLEY_HALF, OUTLET - ALLEY_HALF, BEND + ALLEY_HALF, OUTLET + ALLEY_HALF), to the surrounding expression, declaration or configuration. | Interpreted in alley_rectangles; effects depend on adjacent lines. | Enclosing construct |
| 122 | (BEND - ALLEY_HALF, OUTLET, BEND + ALLEY_HALF, end), | Statement / continuation | Contributes (BEND - ALLEY_HALF, OUTLET, BEND + ALLEY_HALF, end), to the surrounding expression, declaration or configuration. | Interpreted in alley_rectangles; effects depend on adjacent lines. | Enclosing construct |
| 123 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | if alley[0] == "sports": | Conditional | Checks alley[0] == 'sports'. | Only the matching branch executes in alley_rectangles. | Branch body |
| 125 | rectangles.append(( | Function or method call | Applies rectangles.append to (BEND, SPORTS_TURN_DEPTH - ALLEY_HALF, SPORTS_ALLEY_END, SPORTS_TURN_DEPTH + ALLEY_HALF). | Runs when alley_rectangles reaches the expression. | rectangles.append |
| 126 | BEND, SPORTS_TURN_DEPTH - ALLEY_HALF, | Statement / continuation | Contributes BEND, SPORTS_TURN_DEPTH - ALLEY_HALF, to the surrounding expression, declaration or configuration. | Interpreted in alley_rectangles; effects depend on adjacent lines. | Enclosing construct |
| 127 | SPORTS_ALLEY_END, SPORTS_TURN_DEPTH + ALLEY_HALF, | Statement / continuation | Contributes SPORTS_ALLEY_END, SPORTS_TURN_DEPTH + ALLEY_HALF, to the surrounding expression, declaration or configuration. | Interpreted in alley_rectangles; effects depend on adjacent lines. | Enclosing construct |
| 128 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in alley_rectangles; effects depend on adjacent lines. | Enclosing construct |
| 129 | return [rotated_rectangle(alley, *rectangle) for rectangle in rectangles] | Return | Exits with [rotated_rectangle(alley, *rectangle) for rectangle in rectangles]. | Control and any result return to the caller. | Caller |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | def floor_and_walls(world): | Function definition | Binds floor_and_walls with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | floor_and_walls |
| 133 | branches = [rectangle for alley in ALLEYS for rectangle in alley_rectangles(alley)] | Assignment / annotation | Updates branches from [rectangle for alley in ALLEYS for rectangle in alley_rectangles(alley)]. | Evaluated in floor_and_walls; state changes may affect later calls. | branches |
| 134 | xs = sorted({x for rect in (OUTER, INNER, *branches) for x in rect[::2]}) | Assignment / annotation | Updates xs from sorted({x for rect in (OUTER, INNER, *branches) for x in rect[::2]}). | Evaluated in floor_and_walls; state changes may affect later calls. | xs |
| 135 | ys = sorted({y for rect in (OUTER, INNER, *branches) for y in rect[1::2]}) | Assignment / annotation | Updates ys from sorted({y for rect in (OUTER, INNER, *branches) for y in rect[1::2]}). | Evaluated in floor_and_walls; state changes may affect later calls. | ys |
| 136 | occupied = set() | Assignment / annotation | Updates occupied from set(). | Evaluated in floor_and_walls; state changes may affect later calls. | occupied |
| 137 | for i, (x1, x2) in enumerate(pairwise(xs)): | Iteration | Binds (i, (x1, x2)) for members of enumerate(pairwise(xs)). | Repeats the enclosed operations in floor_and_walls. | Loop body |
| 138 | for j, (y1, y2) in enumerate(pairwise(ys)): | Iteration | Binds (j, (y1, y2)) for members of enumerate(pairwise(ys)). | Repeats the enclosed operations in floor_and_walls. | Loop body |
| 139 | x, y = (x1 + x2) / 2, (y1 + y2) / 2 | Assignment / annotation | Updates (x, y) from ((x1 + x2) / 2, (y1 + y2) / 2). | Evaluated in floor_and_walls; state changes may affect later calls. | (x, y) |
| 140 | if (inside(OUTER, x, y) and not inside(INNER, x, y)) or any( | Conditional | Checks inside(OUTER, x, y) and (not inside(INNER, x, y)) or any((inside(branch, x, y) for branch in branches)). | Only the matching branch executes in floor_and_walls. | Branch body |
| 141 | inside(branch, x, y) for branch in branches | Function or method call | Applies inside to branch, x, y. | Runs when floor_and_walls reaches the expression. | inside |
| 142 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in floor_and_walls; effects depend on adjacent lines. | Enclosing construct |
| 143 | occupied.add((i, j)) | Function or method call | Applies occupied.add to (i, j). | Runs when floor_and_walls reaches the expression. | occupied.add |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | architecture = model_link(world, "corridor_architecture") | Assignment / annotation | Updates architecture from model_link(world, 'corridor_architecture'). | Evaluated in floor_and_walls; state changes may affect later calls. | architecture |
| 146 | x1, y1, x2, y2 = xs[0], ys[0], xs[-1], ys[-1] | Assignment / annotation | Updates (x1, y1, x2, y2) from (xs[0], ys[0], xs[-1], ys[-1]). | Evaluated in floor_and_walls; state changes may affect later calls. | (x1, y1, x2, y2) |
| 147 | # A continuous physical ground plane also supports the exterior view. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | floor = ((x1 + x2) / 2, (y1 + y2) / 2, -0.08, 0, 0, 0) | Assignment / annotation | Updates floor from ((x1 + x2) / 2, (y1 + y2) / 2, -0.08, 0, 0, 0). | Evaluated in floor_and_walls; state changes may affect later calls. | floor |
| 149 | shape(architecture, "foundation", floor, "box", (x2 - x1 + 2, y2 - y1 + 2, 0.16), | Function or method call | Applies shape to architecture, 'foundation', floor, 'box', (x2 - x1 + 2, y2 - y1 + 2, 0.16). | Runs when floor_and_walls reaches the expression. | shape |
| 150 | color=(0.26, 0.29, 0.32, 1)) | Statement / continuation | Contributes color=(0.26, 0.29, 0.32, 1)) to the surrounding expression, declaration or configuration. | Interpreted in floor_and_walls; effects depend on adjacent lines. | Enclosing construct |
| 151 | for i, (left, right) in enumerate(pairwise(xs)): | Iteration | Binds (i, (left, right)) for members of enumerate(pairwise(xs)). | Repeats the enclosed operations in floor_and_walls. | Loop body |
| 152 | strips = [(ys[j], ys[j + 1]) for j in range(len(ys) - 1) if (i, j) in occupied] | Assignment / annotation | Updates strips from [(ys[j], ys[j + 1]) for j in range(len(ys) - 1) if (i, j) in occupied]. | Evaluated in floor_and_walls; state changes may affect later calls. | strips |
| 153 | if strips: | Conditional | Checks strips. | Only the matching branch executes in floor_and_walls. | Branch body |
| 154 | for j, (bottom, top) in enumerate(runs(strips)): | Iteration | Binds (j, (bottom, top)) for members of enumerate(runs(strips)). | Repeats the enclosed operations in floor_and_walls. | Loop body |
| 155 | shape(architecture, f"floor_{i}_{j}", | Function or method call | Applies shape to architecture, f'floor_{i}_{j}', ((left + right) / 2, (bottom + top) / 2, 0.002, 0, 0, 0), 'mesh', ('model://corridor_textures/quad.obj', (right …. | Runs when floor_and_walls reaches the expression. | shape |
| 156 | ((left + right) / 2, (bottom + top) / 2, 0.002, 0, 0, 0), | Statement / continuation | Contributes ((left + right) / 2, (bottom + top) / 2, 0.002, 0, 0, 0), to the surrounding expression, declaration or configuration. | Interpreted in floor_and_walls; effects depend on adjacent lines. | Enclosing construct |
| 157 | "mesh", ("model://corridor_textures/quad.obj", (right - left, top - bottom, 1)), | Statement / continuation | Contributes "mesh", ("model://corridor_textures/quad.obj", (right - left, top - bottom, 1)), to the surrounding expression, declaration or configuration. | Interpreted in floor_and_walls; effects depend on adjacent lines. | Enclosing construct |
| 158 | texture="model://corridor_textures/floor-tiles.png", collision=False) | Statement / continuation | Contributes texture="model://corridor_textures/floor-tiles.png", collision=False) to the surrounding expression, declaration or configuration. | Interpreted in floor_and_walls; effects depend on adjacent lines. | Enclosing construct |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | walls = defaultdict(list) | Assignment / annotation | Updates walls from defaultdict(list). | Evaluated in floor_and_walls; state changes may affect later calls. | walls |
| 161 | for i, j in sorted(occupied): | Iteration | Binds (i, j) for members of sorted(occupied). | Repeats the enclosed operations in floor_and_walls. | Loop body |
| 162 | for normal in (-1, 1): | Iteration | Binds normal for members of (-1, 1). | Repeats the enclosed operations in floor_and_walls. | Loop body |
| 163 | if (i + normal, j) not in occupied: | Conditional | Checks (i + normal, j) not in occupied. | Only the matching branch executes in floor_and_walls. | Branch body |
| 164 | walls["x", xs[i + (normal &gt; 0)], normal].append((ys[j], ys[j + 1])) | Function or method call | Applies walls['x', xs[i + (normal &gt; 0)], normal].append to (ys[j], ys[j + 1]). | Runs when floor_and_walls reaches the expression. | walls['x', xs[i + (normal &gt; 0)], normal].append |
| 165 | if (i, j + normal) not in occupied: | Conditional | Checks (i, j + normal) not in occupied. | Only the matching branch executes in floor_and_walls. | Branch body |
| 166 | walls["y", ys[j + (normal &gt; 0)], normal].append((xs[i], xs[i + 1])) | Function or method call | Applies walls['y', ys[j + (normal &gt; 0)], normal].append to (xs[i], xs[i + 1]). | Runs when floor_and_walls reaches the expression. | walls['y', ys[j + (normal &gt; 0)], normal].append |
| 167 | for index, ((axis, position, normal), intervals) in enumerate(sorted(walls.items())): | Iteration | Binds (index, ((axis, position, normal), intervals)) for members of enumerate(sorted(walls.items())). | Repeats the enclosed operations in floor_and_walls. | Loop body |
| 168 | for part, (start, end) in enumerate(runs(sorted(intervals))): | Iteration | Binds (part, (start, end)) for members of enumerate(runs(sorted(intervals))). | Repeats the enclosed operations in floor_and_walls. | Loop body |
| 169 | center = (start + end) / 2 | Assignment / annotation | Updates center from (start + end) / 2. | Evaluated in floor_and_walls; state changes may affect later calls. | center |
| 170 | length = end - start | Assignment / annotation | Updates length from end - start. | Evaluated in floor_and_walls; state changes may affect later calls. | length |
| 171 | x, y, yaw = (position, center, pi / 2) if axis == "x" else (center, position, 0) | Assignment / annotation | Updates (x, y, yaw) from (position, center, pi / 2) if axis == 'x' else (center, position, 0). | Evaluated in floor_and_walls; state changes may affect later calls. | (x, y, yaw) |
| 172 | name = f"wall_{index}_{part}" | Assignment / annotation | Updates name from f'wall_{index}_{part}'. | Evaluated in floor_and_walls; state changes may affect later calls. | name |
| 173 | shape(architecture, name, (x, y, 1.25, 0, 0, yaw), | Function or method call | Applies shape to architecture, name, (x, y, 1.25, 0, 0, yaw), 'box', (length + 0.18, 0.18, 2.5). | Runs when floor_and_walls reaches the expression. | shape |
| 174 | "box", (length + 0.18, 0.18, 2.5), color=WALL) | Statement / continuation | Contributes "box", (length + 0.18, 0.18, 2.5), color=WALL) to the surrounding expression, declaration or configuration. | Interpreted in floor_and_walls; effects depend on adjacent lines. | Enclosing construct |
| 175 | offset = 0.086 * normal | Assignment / annotation | Updates offset from 0.086 * normal. | Evaluated in floor_and_walls; state changes may affect later calls. | offset |
| 176 | stripe_x, stripe_y = (x - offset, y) if axis == "x" else (x, y - offset) | Assignment / annotation | Updates (stripe_x, stripe_y) from (x - offset, y) if axis == 'x' else (x, y - offset). | Evaluated in floor_and_walls; state changes may affect later calls. | (stripe_x, stripe_y) |
| 177 | shape(architecture, name + "_stripe", (stripe_x, stripe_y, 0.61, 0, 0, yaw), | Function or method call | Applies shape to architecture, name + '_stripe', (stripe_x, stripe_y, 0.61, 0, 0, yaw), 'box', (length, 0.025, 0.14). | Runs when floor_and_walls reaches the expression. | shape |
| 178 | "box", (length, 0.025, 0.14), color=ACCENTS[index % len(ACCENTS)], | Function or method call | Applies len to ACCENTS. | Runs when floor_and_walls reaches the expression. | len |
| 179 | collision=False) | Statement / continuation | Contributes collision=False) to the surrounding expression, declaration or configuration. | Interpreted in floor_and_walls; effects depend on adjacent lines. | Enclosing construct |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | def sign(link, name, position, yaw, width, height, filename): | Function definition | Binds sign with arguments link, name, position, yaw, width, height, filename . | Defines the callable during module or class initialization; body runs on invocation. | sign |
| 183 | x, y, z = position | Assignment / annotation | Updates (x, y, z) from position. | Evaluated in sign; state changes may affect later calls. | (x, y, z) |
| 184 | nx, ny = cos(yaw), sin(yaw) | Assignment / annotation | Updates (nx, ny) from (cos(yaw), sin(yaw)). | Evaluated in sign; state changes may affect later calls. | (nx, ny) |
| 185 | shape(link, name + "_frame", (x, y, z, 0, 0, yaw), | Function or method call | Applies shape to link, name + '_frame', (x, y, z, 0, 0, yaw), 'box', (0.045, width + 0.075, height + 0.075). | Runs when sign reaches the expression. | shape |
| 186 | "box", (0.045, width + 0.075, height + 0.075), color=(0.13, 0.17, 0.21, 1)) | Statement / continuation | Contributes "box", (0.045, width + 0.075, height + 0.075), color=(0.13, 0.17, 0.21, 1)) to the surrounding expression, declaration or configuration. | Interpreted in sign; effects depend on adjacent lines. | Enclosing construct |
| 187 | shape(link, name, (x + nx * 0.025, y + ny * 0.025, z, pi / 2, 0, yaw + pi / 2), | Function or method call | Applies shape to link, name, (x + nx * 0.025, y + ny * 0.025, z, pi / 2, 0, yaw + pi / 2), 'mesh', ('model://corridor_textures/quad.obj', (width, height, 1)). | Runs when sign reaches the expression. | shape |
| 188 | "mesh", ("model://corridor_textures/quad.obj", (width, height, 1)), texture=filename, | Statement / continuation | Contributes "mesh", ("model://corridor_textures/quad.obj", (width, height, 1)), texture=filename, to the surrounding expression, declaration or configuration. | Interpreted in sign; effects depend on adjacent lines. | Enclosing construct |
| 189 | collision=False) | Statement / continuation | Contributes collision=False) to the surrounding expression, declaration or configuration. | Interpreted in sign; effects depend on adjacent lines. | Enclosing construct |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | def alley_exhibits(world): | Function definition | Binds alley_exhibits with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | alley_exhibits |
| 193 | for index, alley in enumerate(ALLEYS): | Iteration | Binds (index, alley) for members of enumerate(ALLEYS). | Repeats the enclosed operations in alley_exhibits. | Loop body |
| 194 | name, _, (dx, dy) = alley | Assignment / annotation | Updates (name, _, (dx, dy)) from alley. | Evaluated in alley_exhibits; state changes may affect later calls. | (name, _, (dx, dy)) |
| 195 | if name == "sports": | Conditional | Checks name == 'sports'. | Only the matching branch executes in alley_exhibits. | Branch body |
| 196 | sports_exhibits(world, alley, index) | Function or method call | Applies sports_exhibits to world, alley, index. | Runs when alley_exhibits reaches the expression. | sports_exhibits |
| 197 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in alley_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 198 | yaw = atan2(-dy, -dx) | Assignment / annotation | Updates yaw from atan2(-dy, -dx). | Evaluated in alley_exhibits; state changes may affect later calls. | yaw |
| 199 | terminal = model_link(world, name + "_display") | Assignment / annotation | Updates terminal from model_link(world, name + '_display'). | Evaluated in alley_exhibits; state changes may affect later calls. | terminal |
| 200 | end = ALLEY_END - 0.12 | Assignment / annotation | Updates end from ALLEY_END - 0.12. | Evaluated in alley_exhibits; state changes may affect later calls. | end |
| 201 | sign(terminal, "tag", (*locate(alley, BEND - 0.69, end), 1.28), yaw, 0.38, 0.38, | Function or method call | Applies sign to terminal, 'tag', (*locate(alley, BEND - 0.69, end), 1.28), yaw, 0.38, 0.38, f'model://corridor_textures/tag36h11-{index:02d}.png'. | Runs when alley_exhibits reaches the expression. | sign |
| 202 | f"model://corridor_textures/tag36h11-{index:02d}.png") | Statement / continuation | Contributes f"model://corridor_textures/tag36h11-{index:02d}.png") to the surrounding expression, declaration or configuration. | Interpreted in alley_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 203 | if name.startswith("portrait"): | Conditional | Checks name.startswith('portrait'). | Only the matching branch executes in alley_exhibits. | Branch body |
| 204 | portrait = 1 if name == "portrait_east" else 2 | Assignment / annotation | Updates portrait from 1 if name == 'portrait_east' else 2. | Evaluated in alley_exhibits; state changes may affect later calls. | portrait |
| 205 | sign(terminal, "portrait", (*locate(alley, BEND + 0.11, end), 1.19), yaw, 0.67, 0.87, | Function or method call | Applies sign to terminal, 'portrait', (*locate(alley, BEND + 0.11, end), 1.19), yaw, 0.67, 0.87, f'model://corridor_demo_portraits/person-{portrait}.png'. | Runs when alley_exhibits reaches the expression. | sign |
| 206 | f"model://corridor_demo_portraits/person-{portrait}.png") | Statement / continuation | Contributes f"model://corridor_demo_portraits/person-{portrait}.png") to the surrounding expression, declaration or configuration. | Interpreted in alley_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 207 | elif name == "hardware": | Conditional | Checks name == 'hardware'. | Only the matching branch executes in alley_exhibits. | Branch body |
| 208 | desk_y = ALLEY_END - 0.47 | Assignment / annotation | Updates desk_y from ALLEY_END - 0.47. | Evaluated in alley_exhibits; state changes may affect later calls. | desk_y |
| 209 | for desk in (-0.53, 0.53): | Iteration | Binds desk for members of (-0.53, 0.53). | Repeats the enclosed operations in alley_exhibits. | Loop body |
| 210 | suffix = "left" if desk &lt; 0 else "right" | Assignment / annotation | Updates suffix from 'left' if desk &lt; 0 else 'right'. | Evaluated in alley_exhibits; state changes may affect later calls. | suffix |
| 211 | shape(terminal, f"workbench_{suffix}", | Function or method call | Applies shape to terminal, f'workbench_{suffix}', (*locate(alley, BEND + desk, desk_y), 0.76, 0, 0, yaw + pi / 2), 'box', (1.02, 0.48, 0.09). | Runs when alley_exhibits reaches the expression. | shape |
| 212 | (*locate(alley, BEND + desk, desk_y), 0.76, 0, 0, yaw + pi / 2), | Function or method call | Applies locate to alley, BEND + desk, desk_y. | Runs when alley_exhibits reaches the expression. | locate |
| 213 | "box", (1.02, 0.48, 0.09), color=(0.53, 0.36, 0.22, 1)) | Statement / continuation | Contributes "box", (1.02, 0.48, 0.09), color=(0.53, 0.36, 0.22, 1)) to the surrounding expression, declaration or configuration. | Interpreted in alley_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 214 | for leg, (side, depth) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))): | Iteration | Binds (leg, (side, depth)) for members of enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))). | Repeats the enclosed operations in alley_exhibits. | Loop body |
| 215 | shape(terminal, f"leg_{suffix}_{leg}", | Function or method call | Applies shape to terminal, f'leg_{suffix}_{leg}', (*locate(alley, BEND + desk + side * 0.39, desk_y + depth * 0.16), 0.36, 0, 0, 0), 'box', (0.075, 0.075, 0.72). | Runs when alley_exhibits reaches the expression. | shape |
| 216 | (*locate(alley, BEND + desk + side * 0.39, desk_y + depth * 0.16), | Function or method call | Applies locate to alley, BEND + desk + side * 0.39, desk_y + depth * 0.16. | Runs when alley_exhibits reaches the expression. | locate |
| 217 | 0.36, 0, 0, 0), "box", (0.075, 0.075, 0.72), | Statement / continuation | Contributes 0.36, 0, 0, 0), "box", (0.075, 0.075, 0.72), to the surrounding expression, declaration or configuration. | Interpreted in alley_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 218 | color=(0.28, 0.30, 0.32, 1)) | Statement / continuation | Contributes color=(0.28, 0.30, 0.32, 1)) to the surrounding expression, declaration or configuration. | Interpreted in alley_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 219 | for row, depth in enumerate((desk_y - 0.17, desk_y + 0.02)): | Iteration | Binds (row, depth) for members of enumerate((desk_y - 0.17, desk_y + 0.02)). | Repeats the enclosed operations in alley_exhibits. | Loop body |
| 220 | for item, lateral in enumerate((-0.78, -0.45, -0.18, 0.20, 0.47, 0.77)): | Iteration | Binds (item, lateral) for members of enumerate((-0.78, -0.45, -0.18, 0.2, 0.47, 0.77)). | Repeats the enclosed operations in alley_exhibits. | Loop body |
| 221 | x, y = locate(alley, BEND + lateral, depth) | Assignment / annotation | Updates (x, y) from locate(alley, BEND + lateral, depth). | Evaluated in alley_exhibits; state changes may affect later calls. | (x, y) |
| 222 | size = (0.78, 1.0, 1.19)[(item // 3 + row) % 3] | Assignment / annotation | Updates size from (0.78, 1.0, 1.19)[(item // 3 + row) % 3]. | Evaluated in alley_exhibits; state changes may affect later calls. | size |
| 223 | kind = ("bolt", "nut", "washer")[item % 3] | Assignment / annotation | Updates kind from ('bolt', 'nut', 'washer')[item % 3]. | Evaluated in alley_exhibits; state changes may affect later calls. | kind |
| 224 | fastener(terminal, kind, f"{kind}_{row}_{item}", x, y, size, | Function or method call | Applies fastener to terminal, kind, f'{kind}_{row}_{item}', x, y, size, yaw + (row + item) * 0.41. | Runs when alley_exhibits reaches the expression. | fastener |
| 225 | yaw + (row + item) * 0.41) | Statement / continuation | Contributes yaw + (row + item) * 0.41) to the surrounding expression, declaration or configuration. | Interpreted in alley_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | def sports_exhibits(world, alley, tag_id): | Function definition | Binds sports_exhibits with arguments world, alley, tag_id . | Defines the callable during module or class initialization; body runs on invocation. | sports_exhibits |
| 229 | display = model_link(world, "sports_balls") | Assignment / annotation | Updates display from model_link(world, 'sports_balls'). | Evaluated in sports_exhibits; state changes may affect later calls. | display |
| 230 | display_depth = OUTLET + 0.83 | Assignment / annotation | Updates display_depth from OUTLET + 0.83. | Evaluated in sports_exhibits; state changes may affect later calls. | display_depth |
| 231 | top = 0.63 | Assignment / annotation | Updates top from 0.63. | Evaluated in sports_exhibits; state changes may affect later calls. | top |
| 232 | shape(display, "plinth", (*locate(alley, 1.95, display_depth), top / 2, 0, 0, pi / 2), | Function or method call | Applies shape to display, 'plinth', (*locate(alley, 1.95, display_depth), top / 2, 0, 0, pi / 2), 'box', (1.87, 0.43, top). | Runs when sports_exhibits reaches the expression. | shape |
| 233 | "box", (1.87, 0.43, top), color=(0.22, 0.29, 0.33, 1)) | Statement / continuation | Contributes "box", (1.87, 0.43, top), color=(0.22, 0.29, 0.33, 1)) to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 234 | for name, x, radius, yaw in ( | Iteration | Binds (name, x, radius, yaw) for members of (('football', 1.28, 0.11, 0.4), ('volleyball', 1.95, 0.105, 1.5), ('basketball', 2.62, 0.12, -0.5)). | Repeats the enclosed operations in sports_exhibits. | Loop body |
| 235 | ("football", 1.28, 0.11, 0.4), ("volleyball", 1.95, 0.105, 1.5), | Statement / continuation | Contributes ("football", 1.28, 0.11, 0.4), ("volleyball", 1.95, 0.105, 1.5), to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 236 | ("basketball", 2.62, 0.12, -0.5), | Statement / continuation | Contributes ("basketball", 2.62, 0.12, -0.5), to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 237 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 238 | location = locate(alley, x, display_depth) | Assignment / annotation | Updates location from locate(alley, x, display_depth). | Evaluated in sports_exhibits; state changes may affect later calls. | location |
| 239 | shape(display, name, (*location, top + radius, 0.35, 0.2, yaw), "sphere", radius, | Function or method call | Applies shape to display, name, (*location, top + radius, 0.35, 0.2, yaw), 'sphere', radius. | Runs when sports_exhibits reaches the expression. | shape |
| 240 | texture=f"model://corridor_textures/{name}.png") | Statement / continuation | Contributes texture=f"model://corridor_textures/{name}.png") to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | desk = model_link(world, "sports_blocking_desk") | Assignment / annotation | Updates desk from model_link(world, 'sports_blocking_desk'). | Evaluated in sports_exhibits; state changes may affect later calls. | desk |
| 243 | wood = (0.64, 0.43, 0.26, 1) | Assignment / annotation | Updates wood from (0.64, 0.43, 0.26, 1). | Evaluated in sports_exhibits; state changes may affect later calls. | wood |
| 244 | base = (0.25, 0.18, 0.13, 1) | Assignment / annotation | Updates base from (0.25, 0.18, 0.13, 1). | Evaluated in sports_exhibits; state changes may affect later calls. | base |
| 245 | location = locate(alley, SPORTS_DESK_POSITION, SPORTS_TURN_DEPTH) | Assignment / annotation | Updates location from locate(alley, SPORTS_DESK_POSITION, SPORTS_TURN_DEPTH). | Evaluated in sports_exhibits; state changes may affect later calls. | location |
| 246 | shape(desk, "desktop", (*location, 0.775, 0, 0, 0), "box", (2.24, 0.68, 0.09), color=wood) | Function or method call | Applies shape to desk, 'desktop', (*location, 0.775, 0, 0, 0), 'box', (2.24, 0.68, 0.09). | Runs when sports_exhibits reaches the expression. | shape |
| 247 | for side in (-1, 1): | Iteration | Binds side for members of (-1, 1). | Repeats the enclosed operations in sports_exhibits. | Loop body |
| 248 | pedestal = locate(alley, SPORTS_DESK_POSITION, SPORTS_TURN_DEPTH + side * 0.88) | Assignment / annotation | Updates pedestal from locate(alley, SPORTS_DESK_POSITION, SPORTS_TURN_DEPTH + side * 0.88). | Evaluated in sports_exhibits; state changes may affect later calls. | pedestal |
| 249 | shape(desk, f"drawer_pedestal_{side}", (*pedestal, 0.37, 0, 0, 0), | Function or method call | Applies shape to desk, f'drawer_pedestal_{side}', (*pedestal, 0.37, 0, 0, 0), 'box', (0.43, 0.59, 0.74). | Runs when sports_exhibits reaches the expression. | shape |
| 250 | "box", (0.43, 0.59, 0.74), color=wood) | Statement / continuation | Contributes "box", (0.43, 0.59, 0.74), color=wood) to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 251 | front = locate(alley, SPORTS_DESK_POSITION - 0.302, SPORTS_TURN_DEPTH + side * 0.88) | Assignment / annotation | Updates front from locate(alley, SPORTS_DESK_POSITION - 0.302, SPORTS_TURN_DEPTH + side * 0.88). | Evaluated in sports_exhibits; state changes may affect later calls. | front |
| 252 | for z in (0.27, 0.50, 0.65): | Iteration | Binds z for members of (0.27, 0.5, 0.65). | Repeats the enclosed operations in sports_exhibits. | Loop body |
| 253 | shape(desk, f"drawer_pull_{side}_{z}", (*front, z, 0, 0, 0), | Function or method call | Applies shape to desk, f'drawer_pull_{side}_{z}', (*front, z, 0, 0, 0), 'box', (0.15, 0.035, 0.026). | Runs when sports_exhibits reaches the expression. | shape |
| 254 | "box", (0.15, 0.035, 0.026), color=base, collision=False) | Statement / continuation | Contributes "box", (0.15, 0.035, 0.026), color=base, collision=False) to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 255 | # The cabinet backs and center panel leave no drive-through opening below the top. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 256 | panel = SPORTS_DESK_POSITION + 0.17 | Assignment / annotation | Updates panel from SPORTS_DESK_POSITION + 0.17. | Evaluated in sports_exhibits; state changes may affect later calls. | panel |
| 257 | shape(desk, "full_modesty_panel", (*locate(alley, panel, SPORTS_TURN_DEPTH), 0.385, 0, 0, 0), | Function or method call | Applies shape to desk, 'full_modesty_panel', (*locate(alley, panel, SPORTS_TURN_DEPTH), 0.385, 0, 0, 0), 'box', (2.16, 0.065, 0.71). | Runs when sports_exhibits reaches the expression. | shape |
| 258 | "box", (2.16, 0.065, 0.71), color=base) | Statement / continuation | Contributes "box", (2.16, 0.065, 0.71), color=base) to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 259 | landmark = model_link(world, "sports_far_wall_landmark") | Assignment / annotation | Updates landmark from model_link(world, 'sports_far_wall_landmark'). | Evaluated in sports_exhibits; state changes may affect later calls. | landmark |
| 260 | sign(landmark, "tag", (*locate(alley, SPORTS_ALLEY_END - 0.13, SPORTS_TURN_DEPTH), | Function or method call | Applies sign to landmark, 'tag', (*locate(alley, SPORTS_ALLEY_END - 0.13, SPORTS_TURN_DEPTH), 1.17), pi / 2, 0.5, 0.5, f'model://corridor_textures/tag36h11-{tag…. | Runs when sports_exhibits reaches the expression. | sign |
| 261 | 1.17), pi / 2, 0.50, 0.50, | Statement / continuation | Contributes 1.17), pi / 2, 0.50, 0.50, to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 262 | f"model://corridor_textures/tag36h11-{tag_id:02d}.png") | Statement / continuation | Contributes f"model://corridor_textures/tag36h11-{tag_id:02d}.png") to the surrounding expression, declaration or configuration. | Interpreted in sports_exhibits; effects depend on adjacent lines. | Enclosing construct |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | def fastener(link, kind, name, x, y, scale, angle): | Function definition | Binds fastener with arguments link, kind, name, x, y, scale, angle . | Defines the callable during module or class initialization; body runs on invocation. | fastener |
| 266 | steel = (0.63, 0.66, 0.69, 1) | Assignment / annotation | Updates steel from (0.63, 0.66, 0.69, 1). | Evaluated in fastener; state changes may affect later calls. | steel |
| 267 | tabletop = 0.805 | Assignment / annotation | Updates tabletop from 0.805. | Evaluated in fastener; state changes may affect later calls. | tabletop |
| 268 | if kind == "bolt": | Conditional | Checks kind == 'bolt'. | Only the matching branch executes in fastener. | Branch body |
| 269 | shaft = 0.082 * scale | Assignment / annotation | Updates shaft from 0.082 * scale. | Evaluated in fastener; state changes may affect later calls. | shaft |
| 270 | radius = 0.013 * scale | Assignment / annotation | Updates radius from 0.013 * scale. | Evaluated in fastener; state changes may affect later calls. | radius |
| 271 | shape(link, name + "_shaft", (x, y, tabletop + radius, 0, pi / 2, angle), | Function or method call | Applies shape to link, name + '_shaft', (x, y, tabletop + radius, 0, pi / 2, angle), 'cylinder', (radius, shaft). | Runs when fastener reaches the expression. | shape |
| 272 | "cylinder", (radius, shaft), color=steel) | Statement / continuation | Contributes "cylinder", (radius, shaft), color=steel) to the surrounding expression, declaration or configuration. | Interpreted in fastener; effects depend on adjacent lines. | Enclosing construct |
| 273 | head = shaft / 2 | Assignment / annotation | Updates head from shaft / 2. | Evaluated in fastener; state changes may affect later calls. | head |
| 274 | shape(link, name + "_head", | Function or method call | Applies shape to link, name + '_head', (x - cos(angle) * head, y - sin(angle) * head, tabletop + 0.024 * scale, 0, 0, angle), 'box', (0.025 * scale, 0.048 * scal…. | Runs when fastener reaches the expression. | shape |
| 275 | (x - cos(angle) * head, y - sin(angle) * head, tabletop + 0.024 * scale, 0, 0, angle), | Function or method call | Applies cos to angle. | Runs when fastener reaches the expression. | cos |
| 276 | "box", (0.025 * scale, 0.048 * scale, 0.047 * scale), color=steel) | Statement / continuation | Contributes "box", (0.025 * scale, 0.048 * scale, 0.047 * scale), color=steel) to the surrounding expression, declaration or configuration. | Interpreted in fastener; effects depend on adjacent lines. | Enclosing construct |
| 277 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | sides, radius, width, height = ((6, 0.023, 0.012, 0.024) if kind == "nut" else | Assignment / annotation | Updates (sides, radius, width, height) from (6, 0.023, 0.012, 0.024) if kind == 'nut' else (12, 0.028, 0.01, 0.004). | Evaluated in fastener; state changes may affect later calls. | (sides, radius, width, height) |
| 280 | (12, 0.028, 0.010, 0.004)) | Statement / continuation | Contributes (12, 0.028, 0.010, 0.004)) to the surrounding expression, declaration or configuration. | Interpreted in fastener; effects depend on adjacent lines. | Enclosing construct |
| 281 | radius, width, height = radius * scale, width * scale, height * scale | Assignment / annotation | Updates (radius, width, height) from (radius * scale, width * scale, height * scale). | Evaluated in fastener; state changes may affect later calls. | (radius, width, height) |
| 282 | chord = 2 * (radius + width / 3) * tan(pi / sides) | Assignment / annotation | Updates chord from 2 * (radius + width / 3) * tan(pi / sides). | Evaluated in fastener; state changes may affect later calls. | chord |
| 283 | for i in range(sides): | Iteration | Binds i for members of range(sides). | Repeats the enclosed operations in fastener. | Loop body |
| 284 | bearing = angle + i * 2 * pi / sides | Assignment / annotation | Updates bearing from angle + i * 2 * pi / sides. | Evaluated in fastener; state changes may affect later calls. | bearing |
| 285 | shape(link, f"{name}_{i}", | Function or method call | Applies shape to link, f'{name}_{i}', (x + radius * cos(bearing), y + radius * sin(bearing), tabletop + height / 2, 0, 0, bearing), 'box', (width, chord, height). | Runs when fastener reaches the expression. | shape |
| 286 | (x + radius * cos(bearing), y + radius * sin(bearing), | Function or method call | Applies cos to bearing. | Runs when fastener reaches the expression. | cos |
| 287 | tabletop + height / 2, 0, 0, bearing), | Statement / continuation | Contributes tabletop + height / 2, 0, 0, bearing), to the surrounding expression, declaration or configuration. | Interpreted in fastener; effects depend on adjacent lines. | Enclosing construct |
| 288 | "box", (width, chord, height), color=steel) | Statement / continuation | Contributes "box", (width, chord, height), color=steel) to the surrounding expression, declaration or configuration. | Interpreted in fastener; effects depend on adjacent lines. | Enclosing construct |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | def loop_fixtures(world): | Function definition | Binds loop_fixtures with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | loop_fixtures |
| 293 | furniture = ( | Assignment / annotation | Updates furniture from (('desk', 1.9, -1.02, 0), ('desk', 8.7, -1.02, 0), ('desk', 13.02, 6.25, pi / 2), ('desk', 9.92, 9.02, pi), ('desk', 3.6, 9.02, pi), ('desk', -1.02, 6.95, -pi …. | Evaluated in loop_fixtures; state changes may affect later calls. | furniture |
| 294 | ("desk", 1.9, -1.02, 0), ("desk", 8.7, -1.02, 0), | Statement / continuation | Contributes ("desk", 1.9, -1.02, 0), ("desk", 8.7, -1.02, 0), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 295 | ("desk", 13.02, 6.25, pi / 2), ("desk", 9.92, 9.02, pi), | Statement / continuation | Contributes ("desk", 13.02, 6.25, pi / 2), ("desk", 9.92, 9.02, pi), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 296 | ("desk", 3.6, 9.02, pi), ("desk", -1.02, 6.95, -pi / 2), | Statement / continuation | Contributes ("desk", 3.6, 9.02, pi), ("desk", -1.02, 6.95, -pi / 2), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 297 | ("bench", -1.02, 2.05, -pi / 2), ("bench", 13.02, 1.3, pi / 2), | Statement / continuation | Contributes ("bench", -1.02, 2.05, -pi / 2), ("bench", 13.02, 1.3, pi / 2), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 298 | ("bench", 5.2, 7.06, 0), | Statement / continuation | Contributes ("bench", 5.2, 7.06, 0), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 299 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | for i, (name, x, y, yaw) in enumerate(furniture): | Iteration | Binds (i, (name, x, y, yaw)) for members of enumerate(furniture). | Repeats the enclosed operations in loop_fixtures. | Loop body |
| 301 | include(world, f"corridor_{name}", f"{name}_{i}", (x, y, 0, 0, 0, yaw)) | Function or method call | Applies include to world, f'corridor_{name}', f'{name}_{i}', (x, y, 0, 0, 0, yaw). | Runs when loop_fixtures reaches the expression. | include |
| 302 | stands = ((10.98, 2.45), (2.15, 6.95), (1.05, 1.98), (7.96, 1.02)) | Assignment / annotation | Updates stands from ((10.98, 2.45), (2.15, 6.95), (1.05, 1.98), (7.96, 1.02)). | Evaluated in loop_fixtures; state changes may affect later calls. | stands |
| 303 | link = model_link(world, "corridor_obstacles") | Assignment / annotation | Updates link from model_link(world, 'corridor_obstacles'). | Evaluated in loop_fixtures; state changes may affect later calls. | link |
| 304 | for i, (x, y) in enumerate(stands): | Iteration | Binds (i, (x, y)) for members of enumerate(stands). | Repeats the enclosed operations in loop_fixtures. | Loop body |
| 305 | shape(link, f"storage_crate_{i}", (x, y, 0.29, 0, 0, 0), | Function or method call | Applies shape to link, f'storage_crate_{i}', (x, y, 0.29, 0, 0, 0), 'box', (0.45, 0.43, 0.58). | Runs when loop_fixtures reaches the expression. | shape |
| 306 | "box", (0.45, 0.43, 0.58), color=(0.27, 0.40, 0.46, 1)) | Statement / continuation | Contributes "box", (0.45, 0.43, 0.58), color=(0.27, 0.40, 0.46, 1)) to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 307 | shape(link, f"crate_lid_{i}", (x, y, 0.59, 0, 0, 0), | Function or method call | Applies shape to link, f'crate_lid_{i}', (x, y, 0.59, 0, 0, 0), 'box', (0.49, 0.47, 0.035). | Runs when loop_fixtures reaches the expression. | shape |
| 308 | "box", (0.49, 0.47, 0.035), color=(0.15, 0.24, 0.28, 1)) | Statement / continuation | Contributes "box", (0.49, 0.47, 0.035), color=(0.15, 0.24, 0.28, 1)) to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | for i, (x, y, yaw) in enumerate(((9.8, 0.0, 0), (12.0, 5.2, pi / 2), (9.3, 8.0, 0))): | Iteration | Binds (i, (x, y, yaw)) for members of enumerate(((9.8, 0.0, 0), (12.0, 5.2, pi / 2), (9.3, 8.0, 0))). | Repeats the enclosed operations in loop_fixtures. | Loop body |
| 311 | shape(link, f"route_barrier_{i}", (x, y, 0.34, 0, 0, yaw), | Function or method call | Applies shape to link, f'route_barrier_{i}', (x, y, 0.34, 0, 0, yaw), 'box', (0.56, 0.38, 0.68). | Runs when loop_fixtures reaches the expression. | shape |
| 312 | "box", (0.56, 0.38, 0.68), color=(0.92, 0.52, 0.10, 1)) | Statement / continuation | Contributes "box", (0.56, 0.38, 0.68), color=(0.92, 0.52, 0.10, 1)) to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 313 | shape(link, f"barrier_band_{i}", (x, y, 0.54, 0, 0, yaw), | Function or method call | Applies shape to link, f'barrier_band_{i}', (x, y, 0.54, 0, 0, yaw), 'box', (0.57, 0.39, 0.1). | Runs when loop_fixtures reaches the expression. | shape |
| 314 | "box", (0.57, 0.39, 0.10), color=(0.16, 0.20, 0.22, 1), collision=False) | Statement / continuation | Contributes "box", (0.57, 0.39, 0.10), color=(0.16, 0.20, 0.22, 1), collision=False) to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | wall_art = ( | Assignment / annotation | Updates wall_art from ((4.1, 1.275, -pi / 2, 'portrait-cheerful.png'), (10.725, 6.35, 0, 'portrait-sad.png'), (1.275, 5.5, pi, 'portrait-surprised.png'), (7.8, 1.275, -pi / 2, 'tag3…. | Evaluated in loop_fixtures; state changes may affect later calls. | wall_art |
| 317 | (4.1, 1.275, -pi / 2, "portrait-cheerful.png"), | Statement / continuation | Contributes (4.1, 1.275, -pi / 2, "portrait-cheerful.png"), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 318 | (10.725, 6.35, 0, "portrait-sad.png"), | Statement / continuation | Contributes (10.725, 6.35, 0, "portrait-sad.png"), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 319 | (1.275, 5.5, pi, "portrait-surprised.png"), | Statement / continuation | Contributes (1.275, 5.5, pi, "portrait-surprised.png"), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 320 | (7.8, 1.275, -pi / 2, "tag36h11-04.png"), | Statement / continuation | Contributes (7.8, 1.275, -pi / 2, "tag36h11-04.png"), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 321 | (8.4, 6.725, pi / 2, "tag36h11-05.png"), | Statement / continuation | Contributes (8.4, 6.725, pi / 2, "tag36h11-05.png"), to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 322 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | for i, (x, y, yaw, texture) in enumerate(wall_art): | Iteration | Binds (i, (x, y, yaw, texture)) for members of enumerate(wall_art). | Repeats the enclosed operations in loop_fixtures. | Loop body |
| 324 | height = 0.66 if i &lt; 3 else 0.46 | Assignment / annotation | Updates height from 0.66 if i &lt; 3 else 0.46. | Evaluated in loop_fixtures; state changes may affect later calls. | height |
| 325 | sign(link, f"loop_sign_{i}", (x, y, 1.24), yaw, 0.48, height, | Function or method call | Applies sign to link, f'loop_sign_{i}', (x, y, 1.24), yaw, 0.48, height, f'model://corridor_textures/{texture}'. | Runs when loop_fixtures reaches the expression. | sign |
| 326 | f"model://corridor_textures/{texture}") | Statement / continuation | Contributes f"model://corridor_textures/{texture}") to the surrounding expression, declaration or configuration. | Interpreted in loop_fixtures; effects depend on adjacent lines. | Enclosing construct |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | def sports_gateway(world): | Function definition | Binds sports_gateway with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | sports_gateway |
| 330 | alley = ALLEYS[3] | Assignment / annotation | Updates alley from ALLEYS[3]. | Evaluated in sports_gateway; state changes may affect later calls. | alley |
| 331 | link = model_link(world, "sports_gateway") | Assignment / annotation | Updates link from model_link(world, 'sports_gateway'). | Evaluated in sports_gateway; state changes may affect later calls. | link |
| 332 | depth = 2.35 | Assignment / annotation | Updates depth from 2.35. | Evaluated in sports_gateway; state changes may affect later calls. | depth |
| 333 | paint = (0.12, 0.49, 0.45, 1) | Assignment / annotation | Updates paint from (0.12, 0.49, 0.45, 1). | Evaluated in sports_gateway; state changes may affect later calls. | paint |
| 334 | for side in (-1, 1): | Iteration | Binds side for members of (-1, 1). | Repeats the enclosed operations in sports_gateway. | Loop body |
| 335 | shape(link, f"post_{side}", (*locate(alley, side * 0.84, depth), 1.03, 0, 0, 0), | Function or method call | Applies shape to link, f'post_{side}', (*locate(alley, side * 0.84, depth), 1.03, 0, 0, 0), 'box', (0.22, 0.18, 2.06). | Runs when sports_gateway reaches the expression. | shape |
| 336 | "box", (0.22, 0.18, 2.06), color=paint) | Statement / continuation | Contributes "box", (0.22, 0.18, 2.06), color=paint) to the surrounding expression, declaration or configuration. | Interpreted in sports_gateway; effects depend on adjacent lines. | Enclosing construct |
| 337 | shape(link, "lintel", (*locate(alley, 0, depth), 2.05, 0, 0, 0), | Function or method call | Applies shape to link, 'lintel', (*locate(alley, 0, depth), 2.05, 0, 0, 0), 'box', (0.22, 1.86, 0.2). | Runs when sports_gateway reaches the expression. | shape |
| 338 | "box", (0.22, 1.86, 0.20), color=paint) | Statement / continuation | Contributes "box", (0.22, 1.86, 0.20), color=paint) to the surrounding expression, declaration or configuration. | Interpreted in sports_gateway; effects depend on adjacent lines. | Enclosing construct |
| 339 | rise, length, thickness = 0.055, 0.56, 0.04 | Assignment / annotation | Updates (rise, length, thickness) from (0.055, 0.56, 0.04). | Evaluated in sports_gateway; state changes may affect later calls. | (rise, length, thickness) |
| 340 | ramp_pitch = atan2(rise, length) | Assignment / annotation | Updates ramp_pitch from atan2(rise, length). | Evaluated in sports_gateway; state changes may affect later calls. | ramp_pitch |
| 341 | for side in (-1, 1): | Iteration | Binds side for members of (-1, 1). | Repeats the enclosed operations in sports_gateway. | Loop body |
| 342 | location = locate(alley, 0, depth + side * (0.16 + length / 2)) | Assignment / annotation | Updates location from locate(alley, 0, depth + side * (0.16 + length / 2)). | Evaluated in sports_gateway; state changes may affect later calls. | location |
| 343 | shape(link, f"threshold_ramp_{side}", (*location, rise / 2 - thickness / 2, | Function or method call | Applies shape to link, f'threshold_ramp_{side}', (*location, rise / 2 - thickness / 2, 0, side * ramp_pitch, pi), 'box', (length / cos(ramp_pitch), 1.48, thickne…. | Runs when sports_gateway reaches the expression. | shape |
| 344 | 0, side * ramp_pitch, pi), | Statement / continuation | Contributes 0, side * ramp_pitch, pi), to the surrounding expression, declaration or configuration. | Interpreted in sports_gateway; effects depend on adjacent lines. | Enclosing construct |
| 345 | "box", (length / cos(ramp_pitch), 1.48, thickness), color=paint) | Function or method call | Applies cos to ramp_pitch. | Runs when sports_gateway reaches the expression. | cos |
| 346 | shape(link, "threshold_top", (*locate(alley, 0, depth), rise / 2, 0, 0, 0), | Function or method call | Applies shape to link, 'threshold_top', (*locate(alley, 0, depth), rise / 2, 0, 0, 0), 'box', (0.32, 1.48, rise). | Runs when sports_gateway reaches the expression. | shape |
| 347 | "box", (0.32, 1.48, rise), color=paint) | Statement / continuation | Contributes "box", (0.32, 1.48, rise), color=paint) to the surrounding expression, declaration or configuration. | Interpreted in sports_gateway; effects depend on adjacent lines. | Enclosing construct |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 351 | world_file = PACKAGE / "worlds/booster_rgbd_corridor.sdf" | Assignment / annotation | Updates world_file from PACKAGE / 'worlds/booster_rgbd_corridor.sdf'. | Evaluated in main; state changes may affect later calls. | world_file |
| 352 | root = ET.Element("sdf", version="1.12") | Assignment / annotation | Updates root from ET.Element('sdf', version='1.12'). | Evaluated in main; state changes may affect later calls. | root |
| 353 | root.append(ET.Comment(" Generated by Booster_T2/tools/generate_gazebo_corridor.py. ")) | Function or method call | Applies root.append to ET.Comment(' Generated by Booster_T2/tools/generate_gazebo_corridor.py. '). | Runs when main reaches the expression. | root.append |
| 354 | world = element(root, "world", name="booster_rgbd") | Assignment / annotation | Updates world from element(root, 'world', name='booster_rgbd'). | Evaluated in main; state changes may affect later calls. | world |
| 355 | physics = element(world, "physics", name="mobile_cart", type="ignored") | Assignment / annotation | Updates physics from element(world, 'physics', name='mobile_cart', type='ignored'). | Evaluated in main; state changes may affect later calls. | physics |
| 356 | element(physics, "max_step_size", "0.004") | Function or method call | Applies element to physics, 'max_step_size', '0.004'. | Runs when main reaches the expression. | element |
| 357 | element(physics, "real_time_factor", "1.0") | Function or method call | Applies element to physics, 'real_time_factor', '1.0'. | Runs when main reaches the expression. | element |
| 358 | for filename, system in ( | Iteration | Binds (filename, system) for members of (('physics', 'Physics'), ('user-commands', 'UserCommands'), ('scene-broadcaster', 'SceneBroadcaster'), ('imu', 'Imu')). | Repeats the enclosed operations in main. | Loop body |
| 359 | ("physics", "Physics"), ("user-commands", "UserCommands"), | Statement / continuation | Contributes ("physics", "Physics"), ("user-commands", "UserCommands"), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 360 | ("scene-broadcaster", "SceneBroadcaster"), ("imu", "Imu"), | Statement / continuation | Contributes ("scene-broadcaster", "SceneBroadcaster"), ("imu", "Imu"), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 361 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 362 | element(world, "plugin", filename=f"gz-sim-{filename}-system", | Function or method call | Applies element to world, 'plugin'. | Runs when main reaches the expression. | element |
| 363 | name=f"gz::sim::systems::{system}") | Statement / continuation | Contributes name=f"gz::sim::systems::{system}") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 364 | sensors = element(world, "plugin", filename="gz-sim-sensors-system", | Assignment / annotation | Updates sensors from element(world, 'plugin', filename='gz-sim-sensors-system', name='gz::sim::systems::Sensors'). | Evaluated in main; state changes may affect later calls. | sensors |
| 365 | name="gz::sim::systems::Sensors") | Statement / continuation | Contributes name="gz::sim::systems::Sensors") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 366 | element(sensors, "render_engine", "ogre2") | Function or method call | Applies element to sensors, 'render_engine', 'ogre2'. | Runs when main reaches the expression. | element |
| 367 | scene = element(world, "scene") | Assignment / annotation | Updates scene from element(world, 'scene'). | Evaluated in main; state changes may affect later calls. | scene |
| 368 | element(scene, "ambient", (0.69, 0.69, 0.69, 1)) | Function or method call | Applies element to scene, 'ambient', (0.69, 0.69, 0.69, 1). | Runs when main reaches the expression. | element |
| 369 | element(scene, "background", (0.77, 0.82, 0.85, 1)) | Function or method call | Applies element to scene, 'background', (0.77, 0.82, 0.85, 1). | Runs when main reaches the expression. | element |
| 370 | light = element(world, "light", name="ceiling_light", type="directional") | Assignment / annotation | Updates light from element(world, 'light', name='ceiling_light', type='directional'). | Evaluated in main; state changes may affect later calls. | light |
| 371 | element(light, "direction", (-0.3, 0.18, -1)) | Function or method call | Applies element to light, 'direction', (-0.3, 0.18, -1). | Runs when main reaches the expression. | element |
| 372 | element(light, "diffuse", (0.74, 0.75, 0.76, 1)) | Function or method call | Applies element to light, 'diffuse', (0.74, 0.75, 0.76, 1). | Runs when main reaches the expression. | element |
| 373 | element(light, "cast_shadows", "false") | Function or method call | Applies element to light, 'cast_shadows', 'false'. | Runs when main reaches the expression. | element |
| 374 | include(world, "corridor_cart", "booster_rgbd_rig", (0, 0, 0, 0, 0, 0)) | Function or method call | Applies include to world, 'corridor_cart', 'booster_rgbd_rig', (0, 0, 0, 0, 0, 0). | Runs when main reaches the expression. | include |
| 375 | floor_and_walls(world) | Function or method call | Applies floor_and_walls to world. | Runs when main reaches the expression. | floor_and_walls |
| 376 | loop_fixtures(world) | Function or method call | Applies loop_fixtures to world. | Runs when main reaches the expression. | loop_fixtures |
| 377 | alley_exhibits(world) | Function or method call | Applies alley_exhibits to world. | Runs when main reaches the expression. | alley_exhibits |
| 378 | sports_gateway(world) | Function or method call | Applies sports_gateway to world. | Runs when main reaches the expression. | sports_gateway |
| 379 | ET.indent(root, space="  ") | Function or method call | Applies ET.indent to root. | Runs when main reaches the expression. | ET.indent |
| 380 | world_file.write_text( | Function or method call | Applies world_file.write_text to '&lt;?xml version="1.0"?&gt;\\n' + ET.tostring(root, encoding='unicode') + '\\n'. | Runs when main reaches the expression. | world_file.write_text |
| 381 | '&lt;?xml version="1.0"?&gt;\\n' + ET.tostring(root, encoding="unicode") + "\\n", | Function or method call | Applies ET.tostring to root. | Runs when main reaches the expression. | ET.tostring |
| 382 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 383 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | points = [] | Assignment / annotation | Updates points from []. | Evaluated in main; state changes may affect later calls. | points |
| 386 | checkpoints = [] | Assignment / annotation | Updates checkpoints from []. | Evaluated in main; state changes may affect later calls. | checkpoints |
| 387 | names = [] | Assignment / annotation | Updates names from []. | Evaluated in main; state changes may affect later calls. | names |
| 388 | for alley, corner, (before, after) in zip(ALLEYS, CORNERS, DETOURS, strict=True): | Iteration | Binds (alley, corner, (before, after)) for members of zip(ALLEYS, CORNERS, DETOURS, strict=True). | Repeats the enclosed operations in main. | Loop body |
| 389 | legs = [(0, 0), (0, OUTLET), (BEND, OUTLET), (BEND, STOP)] | Assignment / annotation | Updates legs from [(0, 0), (0, OUTLET), (BEND, OUTLET), (BEND, STOP)]. | Evaluated in main; state changes may affect later calls. | legs |
| 390 | stations = [(len(legs) - 1, alley[0])] | Assignment / annotation | Updates stations from [(len(legs) - 1, alley[0])]. | Evaluated in main; state changes may affect later calls. | stations |
| 391 | if alley[0] == "sports": | Conditional | Checks alley[0] == 'sports'. | Only the matching branch executes in main. | Branch body |
| 392 | legs = [ | Assignment / annotation | Updates legs from [(0, 0), (0, OUTLET), (0.35, OUTLET), (BEND, OUTLET), (BEND, SPORTS_TURN_DEPTH), (SPORTS_STOP_POSITION, SPORTS_TURN_DEPTH)]. | Evaluated in main; state changes may affect later calls. | legs |
| 393 | (0, 0), (0, OUTLET), (0.35, OUTLET), (BEND, OUTLET), | Statement / continuation | Contributes (0, 0), (0, OUTLET), (0.35, OUTLET), (BEND, OUTLET), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 394 | (BEND, SPORTS_TURN_DEPTH), (SPORTS_STOP_POSITION, SPORTS_TURN_DEPTH), | Statement / continuation | Contributes (BEND, SPORTS_TURN_DEPTH), (SPORTS_STOP_POSITION, SPORTS_TURN_DEPTH), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 395 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 396 | stations = [(2, "sports_balls"), (5, "blocking_desk")] | Assignment / annotation | Updates stations from [(2, 'sports_balls'), (5, 'blocking_desk')]. | Evaluated in main; state changes may affect later calls. | stations |
| 397 | for index, name in stations: | Iteration | Binds (index, name) for members of stations. | Repeats the enclosed operations in main. | Loop body |
| 398 | checkpoints.append(len(points) + index) | Function or method call | Applies checkpoints.append to len(points) + index. | Runs when main reaches the expression. | checkpoints.append |
| 399 | names.append(name) | Function or method call | Applies names.append to name. | Runs when main reaches the expression. | names.append |
| 400 | route = [locate(alley, *point) for point in legs] | Assignment / annotation | Updates route from [locate(alley, *point) for point in legs]. | Evaluated in main; state changes may affect later calls. | route |
| 401 | points.extend(route) | Function or method call | Applies points.extend to route. | Runs when main reaches the expression. | points.extend |
| 402 | points.extend(reversed(route[:-1])) | Function or method call | Applies points.extend to reversed(route[:-1]). | Runs when main reaches the expression. | points.extend |
| 403 | points.extend(before) | Function or method call | Applies points.extend to before. | Runs when main reaches the expression. | points.extend |
| 404 | points.append(corner) | Function or method call | Applies points.append to corner. | Runs when main reaches the expression. | points.append |
| 405 | points.extend(after) | Function or method call | Applies points.extend to after. | Runs when main reaches the expression. | points.extend |
| 406 | config = PACKAGE / "config/gazebo_corridor_survey.yaml" | Assignment / annotation | Updates config from PACKAGE / 'config/gazebo_corridor_survey.yaml'. | Evaluated in main; state changes may affect later calls. | config |
| 407 | with config.open("w") as stream: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 408 | stream.write("# Generated by Booster_T2/tools/generate_gazebo_corridor.py.\\n" | Function or method call | Applies stream.write to '# Generated by Booster_T2/tools/generate_gazebo_corridor.py.\\ngazebo_corridor_mission:\\n ros__parameters:\\n survey_waypoints: ['. | Runs when main reaches the expression. | stream.write |
| 409 | "gazebo_corridor_mission:\\n  ros__parameters:\\n" | Statement / continuation | Contributes "gazebo_corridor_mission:\\n ros__parameters:\\n" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 410 | "    survey_waypoints: [") | Statement / continuation | Contributes " survey_waypoints: [") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 411 | stream.write(", ".join(f"{coordinate:.2f}" for point in points for coordinate in point)) | Function or method call | Applies stream.write to ', '.join((f'{coordinate:.2f}' for point in points for coordinate in point)). | Runs when main reaches the expression. | stream.write |
| 412 | stream.write(f"]\\n    inspection_indices: {checkpoints}\\n") | Function or method call | Applies stream.write to f']\\n inspection_indices: {checkpoints}\\n'. | Runs when main reaches the expression. | stream.write |
| 413 | stream.write(f"    inspection_names: {names}\\n") | Function or method call | Applies stream.write to f' inspection_names: {names}\\n'. | Runs when main reaches the expression. | stream.write |
| 414 | stream.write(f"    navigation_goal_index: {points.index(CORNERS[1])}\\n") | Function or method call | Applies stream.write to f' navigation_goal_index: {points.index(CORNERS[1])}\\n'. | Runs when main reaches the expression. | stream.write |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 418 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-241356ce732bcd"></a>

#### 10.1234 Booster_T2/tools/inspect_booster_t2_interfaces.sh

- Package and format — · bash · mode depends on caller. 24 lines.
- Role inspect booster t2 interfaces — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry Bash script or sourced environment.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```bash
    1  #!/usr/bin/env bash
    2  # Read-only discovery. Pass topic names to sample their measured rates.
    3  set -euo pipefail
    4  root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
    5  printf 'ROS_DISTRO=%s ROS_DOMAIN_ID=%s RMW_IMPLEMENTATION=%s SDK_DOMAIN=%s\n' \
    6      "${ROS_DISTRO:-unset}" "${ROS_DOMAIN_ID:-0}" "${RMW_IMPLEMENTATION:-default}" "${BOOSTER_SDK_DOMAIN:-unset}"
    7  ip -brief address
    8  ip route
    9  if [[ -n "${CYCLONEDDS_URI:-}" ]]; then
   10      printf 'CycloneDDS configuration is set. Inspect its interface and peers locally.\n'
   11  fi
   12  if [[ -d "$root/sdk/booster_robotics_sdk" ]]; then
   13      printf "Bundled SDK CMake version declaration:\n"
   14      rg -n "SKBUILD_PROJECT_VERSION" "$root/sdk/booster_robotics_sdk/CMakeLists.txt"
   15      rg -n 'rt/(low_state|battery_state|odometer_state)' "$root/sdk/booster_robotics_sdk/example" "$root/tools/booster_real_readonly_probe.cpp" || true
   16  fi
   17  timeout 12s ros2 topic list -t
   18  for topic in "$@"; do
   19      timeout 10s ros2 topic info -v "$topic" || true
   20      timeout 6s ros2 topic hz "$topic" || true
   21  done
   22  if [[ -n "${T2_BASE_FRAME:-}" && -n "${T2_CAMERA_FRAME:-}" ]]; then
   23      timeout 6s ros2 run tf2_ros tf2_echo "$T2_BASE_FRAME" "$T2_CAMERA_FRAME" || true
   24  fi
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env bash | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | # Read-only discovery. Pass topic names to sample their measured rates. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | set -euo pipefail | Shell command / continuation | Assembles or runs set -euo pipefail. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 4 | root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)" | Shell variable assignment | Sets root after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 5 | printf 'ROS_DISTRO=%s ROS_DOMAIN_ID=%s RMW_IMPLEMENTATION=%s SDK_DOMAIN=%s\\n' \\ | Shell command / continuation | Assembles or runs printf 'ROS_DISTRO=%s ROS_DOMAIN_ID=%s RMW_IMPLEMENTATION=%s SDK_DOMAIN=%s\\n' \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 6 | "${ROS_DISTRO:-unset}" "${ROS_DOMAIN_ID:-0}" "${RMW_IMPLEMENTATION:-default}" "${BOOSTER_SDK_DOMAIN:-unset}" | Shell command / continuation | Assembles or runs "${ROS_DISTRO:-unset}" "${ROS_DOMAIN_ID:-0}" "${RMW_IMPLEMENTATION:-default}" "${BOOSTER_SDK_DOMAIN:-unset}". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 7 | ip -brief address | Shell command / continuation | Assembles or runs ip -brief address. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 8 | ip route | Shell command / continuation | Assembles or runs ip route. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 9 | if [[ -n "${CYCLONEDDS_URI:-}" ]]; then | Shell control flow | Controls execution with if [[ -n "${CYCLONEDDS_URI:-}" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 10 | printf 'CycloneDDS configuration is set. Inspect its interface and peers locally.\\n' | Shell command / continuation | Assembles or runs printf 'CycloneDDS configuration is set. Inspect its interface and peers locally.\\n'. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 11 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 12 | if [[ -d "$root/sdk/booster_robotics_sdk" ]]; then | Shell control flow | Controls execution with if [[ -d "$root/sdk/booster_robotics_sdk" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 13 | printf "Bundled SDK CMake version declaration:\\n" | Shell command / continuation | Assembles or runs printf "Bundled SDK CMake version declaration:\\n". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 14 | rg -n "SKBUILD_PROJECT_VERSION" "$root/sdk/booster_robotics_sdk/CMakeLists.txt" | Shell command / continuation | Assembles or runs rg -n "SKBUILD_PROJECT_VERSION" "$root/sdk/booster_robotics_sdk/CMakeLists.txt". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 15 | rg -n 'rt/(low_state\|battery_state\|odometer_state)' "$root/sdk/booster_robotics_sdk/example" "$root/tools/booster_real_readonly_probe.cpp" \|\| true | Shell command / continuation | Assembles or runs rg -n 'rt/(low_state\|battery_state\|odometer_state)' "$root/sdk/booster_robotics_sdk/example" "$root/tools/booster_real_readonly_probe.cpp" \|\| tr…. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 16 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 17 | timeout 12s ros2 topic list -t | Shell command / continuation | Assembles or runs timeout 12s ros2 topic list -t. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 18 | for topic in "$@"; do | Shell control flow | Controls execution with for topic in "$@"; do. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 19 | timeout 10s ros2 topic info -v "$topic" \|\| true | Shell command / continuation | Assembles or runs timeout 10s ros2 topic info -v "$topic" \|\| true. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 20 | timeout 6s ros2 topic hz "$topic" \|\| true | Shell command / continuation | Assembles or runs timeout 6s ros2 topic hz "$topic" \|\| true. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 21 | done | Shell control flow | Controls execution with done. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 22 | if [[ -n "${T2_BASE_FRAME:-}" && -n "${T2_CAMERA_FRAME:-}" ]]; then | Shell control flow | Controls execution with if [[ -n "${T2_BASE_FRAME:-}" && -n "${T2_CAMERA_FRAME:-}" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 23 | timeout 6s ros2 run tf2_ros tf2_echo "$T2_BASE_FRAME" "$T2_CAMERA_FRAME" \|\| true | Shell command / continuation | Assembles or runs timeout 6s ros2 run tf2_ros tf2_echo "$T2_BASE_FRAME" "$T2_CAMERA_FRAME" \|\| true. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 24 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |

<a id="f-f2b0467fcd54dd"></a>

#### 10.1235 Booster_T2/tools/inspect_section20_signatures.sh

- Package and format — · bash · mode depends on caller. 36 lines.
- Role inspect section20 signatures — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry Bash script or sourced environment.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```bash
    1  #!/usr/bin/env bash
    2  
    3  SDK="$HOME/robot_project/booster_t2/sdk/booster_robotics_sdk"
    4  
    5  FILE="$SDK/include/booster/robot/b1/b1_loco_client.hpp"
    6  
    7  echo "============================================================"
    8  echo " SECTION 20 EXACT WRAPPER SIGNATURES"
    9  echo "============================================================"
   10  
   11  grep -nE \
   12  'int32_t[[:space:]]+(WaveHand|Handshake|HandOnChestGreeting|WholeBodyDance)' \
   13  "$FILE" \
   14  || true
   15  
   16  echo
   17  echo "Context:"
   18  
   19  grep -nE \
   20  'HandOnChestGreeting|WholeBodyDance' \
   21  "$FILE" \
   22  | cut -d: -f1 \
   23  | sort -nu \
   24  | while read -r LINE
   25  do
   26      START=$((LINE - 12))
   27      END=$((LINE + 25))
   28  
   29      if [ "$START" -lt 1 ]; then
   30          START=1
   31      fi
   32  
   33      echo
   34      echo "------------------------------------------------------------"
   35      sed -n "${START},${END}p" "$FILE"
   36  done
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env bash | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | SDK="$HOME/robot_project/booster_t2/sdk/booster_robotics_sdk" | Shell variable assignment | Sets SDK after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | FILE="$SDK/include/booster/robot/b1/b1_loco_client.hpp" | Shell variable assignment | Sets FILE after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | echo "============================================================" | Shell command / continuation | Assembles or runs echo "============================================================". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 8 | echo " SECTION 20 EXACT WRAPPER SIGNATURES" | Shell command / continuation | Assembles or runs echo " SECTION 20 EXACT WRAPPER SIGNATURES". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 9 | echo "============================================================" | Shell command / continuation | Assembles or runs echo "============================================================". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | grep -nE \\ | Shell command / continuation | Assembles or runs grep -nE \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 12 | 'int32_t[[:space:]]+(WaveHand\|Handshake\|HandOnChestGreeting\|WholeBodyDance)' \\ | Shell command / continuation | Assembles or runs 'int32_t[[:space:]]+(WaveHand\|Handshake\|HandOnChestGreeting\|WholeBodyDance)' \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 13 | "$FILE" \\ | Shell command / continuation | Assembles or runs "$FILE" \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 14 | \|\| true | Shell command / continuation | Assembles or runs \|\| true. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | echo | Shell command / continuation | Assembles or runs echo. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 17 | echo "Context:" | Shell command / continuation | Assembles or runs echo "Context:". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | grep -nE \\ | Shell command / continuation | Assembles or runs grep -nE \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 20 | 'HandOnChestGreeting\|WholeBodyDance' \\ | Shell command / continuation | Assembles or runs 'HandOnChestGreeting\|WholeBodyDance' \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 21 | "$FILE" \\ | Shell command / continuation | Assembles or runs "$FILE" \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 22 | \| cut -d: -f1 \\ | Shell command / continuation | Assembles or runs \| cut -d: -f1 \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 23 | \| sort -nu \\ | Shell command / continuation | Assembles or runs \| sort -nu \\. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 24 | \| while read -r LINE | Shell command / continuation | Assembles or runs \| while read -r LINE. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 25 | do | Shell command / continuation | Assembles or runs do. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 26 | START=$((LINE - 12)) | Shell variable assignment | Sets START after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 27 | END=$((LINE + 25)) | Shell variable assignment | Sets END after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | if [ "$START" -lt 1 ]; then | Shell control flow | Controls execution with if [ "$START" -lt 1 ]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 30 | START=1 | Shell variable assignment | Sets START after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 31 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | echo | Shell command / continuation | Assembles or runs echo. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 34 | echo "------------------------------------------------------------" | Shell command / continuation | Assembles or runs echo "------------------------------------------------------------". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 35 | sed -n "${START},${END}p" "$FILE" | Shell command / continuation | Assembles or runs sed -n "${START},${END}p" "$FILE". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 36 | done | Shell control flow | Controls execution with done. | Expansion and branch selection occur when the script runs. | Enclosing command block |

<a id="f-a9d7f871f101a8"></a>

#### 10.1236 Booster_T2/tools/onboard_arm64_preflight.sh

- Package and format — · bash · mode depends on caller. 45 lines.
- Role onboard arm64 preflight — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry Bash script or sourced environment.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```bash
    1  #!/usr/bin/env bash
    2  # Read-only inventory for the native Kilted onboard mapping deployment.
    3  set -eo pipefail
    4  
    5  os_id="$(. /etc/os-release && printf '%s' "$ID")"
    6  os_release="$(. /etc/os-release && printf '%s' "$VERSION_ID")"
    7  arch="$(dpkg --print-architecture)"
    8  printf 'OS: %s %s\nDebian architecture: %s\n' "$os_id" "$os_release" "$arch"
    9  uname -m
   10  python3 --version
   11  printf 'Installed ROS distributions:\n'
   12  if [[ -d /opt/ros ]]; then
   13      ls -1 /opt/ros
   14  fi
   15  df -h "$HOME"
   16  
   17  if [[ "$arch" != arm64 || "$os_id" != ubuntu || "$os_release" != 24.04 ]]; then
   18      printf 'Target differs from the Ubuntu 24.04 ARM64 Kilted bundle.\n' >&2
   19      exit 1
   20  fi
   21  if [[ ! -r /opt/ros/kilted/setup.bash ]]; then
   22      printf 'ROS 2 Kilted setup is missing. Inspect the offline dependencies first.\n' >&2
   23      exit 1
   24  fi
   25  if [[ -n "${ROS_DISTRO:-}" && "$ROS_DISTRO" != kilted ]]; then
   26      printf 'Start from a terminal without a different ROS distribution sourced.\n' >&2
   27      exit 1
   28  fi
   29  
   30  source /opt/ros/kilted/setup.bash
   31  status=0
   32  if ! command -v colcon; then
   33      printf 'MISSING build tool: colcon\n' >&2
   34      status=1
   35  fi
   36  for pkg in rclpy launch_ros cv_bridge tf2_ros robot_state_publisher \
   37             rtabmap_launch rtabmap_slam rtabmap_sync rtabmap_odom rtabmap_util; do
   38      if prefix="$(ros2 pkg prefix "$pkg" 2>/dev/null)"; then
   39          printf 'FOUND %s %s\n' "$pkg" "$prefix"
   40      else
   41          printf 'MISSING ROS package: %s\n' "$pkg" >&2
   42          status=1
   43      fi
   44  done
   45  exit "$status"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env bash | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | # Read-only inventory for the native Kilted onboard mapping deployment. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | set -eo pipefail | Shell command / continuation | Assembles or runs set -eo pipefail. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | os_id="$(. /etc/os-release && printf '%s' "$ID")" | Shell variable assignment | Sets os_id after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 6 | os_release="$(. /etc/os-release && printf '%s' "$VERSION_ID")" | Shell variable assignment | Sets os_release after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 7 | arch="$(dpkg --print-architecture)" | Shell variable assignment | Sets arch after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 8 | printf 'OS: %s %s\\nDebian architecture: %s\\n' "$os_id" "$os_release" "$arch" | Shell command / continuation | Assembles or runs printf 'OS: %s %s\\nDebian architecture: %s\\n' "$os_id" "$os_release" "$arch". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 9 | uname -m | Shell command / continuation | Assembles or runs uname -m. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 10 | python3 --version | Shell command / continuation | Assembles or runs python3 --version. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 11 | printf 'Installed ROS distributions:\\n' | Shell command / continuation | Assembles or runs printf 'Installed ROS distributions:\\n'. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 12 | if [[ -d /opt/ros ]]; then | Shell control flow | Controls execution with if [[ -d /opt/ros ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 13 | ls -1 /opt/ros | Shell command / continuation | Assembles or runs ls -1 /opt/ros. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 14 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 15 | df -h "$HOME" | Shell command / continuation | Assembles or runs df -h "$HOME". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | if [[ "$arch" != arm64 \|\| "$os_id" != ubuntu \|\| "$os_release" != 24.04 ]]; then | Shell control flow | Controls execution with if [[ "$arch" != arm64 \|\| "$os_id" != ubuntu \|\| "$os_release" != 24.04 ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 18 | printf 'Target differs from the Ubuntu 24.04 ARM64 Kilted bundle.\\n' &gt;&2 | Shell command / continuation | Assembles or runs printf 'Target differs from the Ubuntu 24.04 ARM64 Kilted bundle.\\n' &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 19 | exit 1 | Shell command / continuation | Assembles or runs exit 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 20 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 21 | if [[ ! -r /opt/ros/kilted/setup.bash ]]; then | Shell control flow | Controls execution with if [[ ! -r /opt/ros/kilted/setup.bash ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 22 | printf 'ROS 2 Kilted setup is missing. Inspect the offline dependencies first.\\n' &gt;&2 | Shell command / continuation | Assembles or runs printf 'ROS 2 Kilted setup is missing. Inspect the offline dependencies first.\\n' &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 23 | exit 1 | Shell command / continuation | Assembles or runs exit 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 24 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 25 | if [[ -n "${ROS_DISTRO:-}" && "$ROS_DISTRO" != kilted ]]; then | Shell control flow | Controls execution with if [[ -n "${ROS_DISTRO:-}" && "$ROS_DISTRO" != kilted ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 26 | printf 'Start from a terminal without a different ROS distribution sourced.\\n' &gt;&2 | Shell command / continuation | Assembles or runs printf 'Start from a terminal without a different ROS distribution sourced.\\n' &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 27 | exit 1 | Shell command / continuation | Assembles or runs exit 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 28 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | source /opt/ros/kilted/setup.bash | Shell command / continuation | Assembles or runs source /opt/ros/kilted/setup.bash. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 31 | status=0 | Shell variable assignment | Sets status after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 32 | if ! command -v colcon; then | Shell control flow | Controls execution with if ! command -v colcon; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 33 | printf 'MISSING build tool: colcon\\n' &gt;&2 | Shell command / continuation | Assembles or runs printf 'MISSING build tool: colcon\\n' &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 34 | status=1 | Shell variable assignment | Sets status after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 35 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 36 | for pkg in rclpy launch_ros cv_bridge tf2_ros robot_state_publisher \\ | Shell control flow | Controls execution with for pkg in rclpy launch_ros cv_bridge tf2_ros robot_state_publisher \\. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 37 | rtabmap_launch rtabmap_slam rtabmap_sync rtabmap_odom rtabmap_util; do | Shell command / continuation | Assembles or runs rtabmap_launch rtabmap_slam rtabmap_sync rtabmap_odom rtabmap_util; do. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 38 | if prefix="$(ros2 pkg prefix "$pkg" 2&gt;/dev/null)"; then | Shell control flow | Controls execution with if prefix="$(ros2 pkg prefix "$pkg" 2&gt;/dev/null)"; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 39 | printf 'FOUND %s %s\\n' "$pkg" "$prefix" | Shell command / continuation | Assembles or runs printf 'FOUND %s %s\\n' "$pkg" "$prefix". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 40 | else | Shell control flow | Controls execution with else. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 41 | printf 'MISSING ROS package: %s\\n' "$pkg" &gt;&2 | Shell command / continuation | Assembles or runs printf 'MISSING ROS package: %s\\n' "$pkg" &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 42 | status=1 | Shell variable assignment | Sets status after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 43 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 44 | done | Shell control flow | Controls execution with done. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 45 | exit "$status" | Shell command / continuation | Assembles or runs exit "$status". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |

<a id="f-a7e562bf497cb0"></a>

#### 10.1237 Booster_T2/tools/run_t2_dashboard_rviz.sh

- Package and format — · bash · mode depends on caller. 31 lines.
- Role run t2 dashboard rviz — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry Bash script or sourced environment.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```bash
    1  #!/usr/bin/env bash
    2  set -euo pipefail
    3  
    4  tools_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
    5  project="$(dirname -- "$tools_dir")"
    6  output="$(dirname -- "$project")/.booster-runtime/dashboard-simulation"
    7  config="$project/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz"
    8  python="${BOOSTER_T2_CAPTURE_PYTHON:-/usr/bin/python3}"
    9  
   10  if ! command -v rviz2 >/dev/null || [[ -z "${DISPLAY:-}" ]]; then
   11      echo "Source the physical ROS overlay and run this script in the dashboard PC's graphical session." >&2
   12      exit 1
   13  fi
   14  "$python" -c 'import PIL'
   15  setsid rviz2 -d "$config" --ros-args -p use_sim_time:=false &
   16  rviz_pid=$!
   17  capture_pid=
   18  cleanup() {
   19      if [[ -n "$capture_pid" ]]; then
   20          kill "$capture_pid" 2>/dev/null || true
   21          wait "$capture_pid" 2>/dev/null || true
   22      fi
   23      kill -- "-$rviz_pid" 2>/dev/null || true
   24      wait "$rviz_pid" 2>/dev/null || true
   25  }
   26  trap cleanup EXIT
   27  trap 'exit 130' INT
   28  trap 'exit 143' TERM
   29  "$python" "$tools_dir/dashboard_simulation_capture.py" "$output" --physical-rviz "$rviz_pid" &
   30  capture_pid=$!
   31  wait -n "$rviz_pid" "$capture_pid"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env bash | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | set -euo pipefail | Shell command / continuation | Assembles or runs set -euo pipefail. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | tools_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" | Shell variable assignment | Sets tools_dir after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 5 | project="$(dirname -- "$tools_dir")" | Shell variable assignment | Sets project after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 6 | output="$(dirname -- "$project")/.booster-runtime/dashboard-simulation" | Shell variable assignment | Sets output after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 7 | config="$project/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz" | Shell variable assignment | Sets config after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 8 | python="${BOOSTER_T2_CAPTURE_PYTHON:-/usr/bin/python3}" | Shell variable assignment | Sets python after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | if ! command -v rviz2 &gt;/dev/null \|\| [[ -z "${DISPLAY:-}" ]]; then | Shell control flow | Controls execution with if ! command -v rviz2 &gt;/dev/null \|\| [[ -z "${DISPLAY:-}" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 11 | echo "Source the physical ROS overlay and run this script in the dashboard PC's graphical session." &gt;&2 | Shell command / continuation | Assembles or runs echo "Source the physical ROS overlay and run this script in the dashboard PC's graphical session." &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 12 | exit 1 | Shell command / continuation | Assembles or runs exit 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 13 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 14 | "$python" -c 'import PIL' | Shell command / continuation | Assembles or runs "$python" -c 'import PIL'. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 15 | setsid rviz2 -d "$config" --ros-args -p use_sim_time:=false & | Shell command / continuation | Assembles or runs setsid rviz2 -d "$config" --ros-args -p use_sim_time:=false &. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 16 | rviz_pid=$! | Shell variable assignment | Sets rviz_pid after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 17 | capture_pid= | Shell variable assignment | Sets capture_pid after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 18 | cleanup() { | Shell command / continuation | Assembles or runs cleanup() {. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 19 | if [[ -n "$capture_pid" ]]; then | Shell control flow | Controls execution with if [[ -n "$capture_pid" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 20 | kill "$capture_pid" 2&gt;/dev/null \|\| true | Shell command / continuation | Assembles or runs kill "$capture_pid" 2&gt;/dev/null \|\| true. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 21 | wait "$capture_pid" 2&gt;/dev/null \|\| true | Shell command / continuation | Assembles or runs wait "$capture_pid" 2&gt;/dev/null \|\| true. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 22 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 23 | kill -- "-$rviz_pid" 2&gt;/dev/null \|\| true | Shell command / continuation | Assembles or runs kill -- "-$rviz_pid" 2&gt;/dev/null \|\| true. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 24 | wait "$rviz_pid" 2&gt;/dev/null \|\| true | Shell command / continuation | Assembles or runs wait "$rviz_pid" 2&gt;/dev/null \|\| true. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | trap cleanup EXIT | Shell command / continuation | Assembles or runs trap cleanup EXIT. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 27 | trap 'exit 130' INT | Shell command / continuation | Assembles or runs trap 'exit 130' INT. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 28 | trap 'exit 143' TERM | Shell command / continuation | Assembles or runs trap 'exit 143' TERM. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 29 | "$python" "$tools_dir/dashboard_simulation_capture.py" "$output" --physical-rviz "$rviz_pid" & | Shell command / continuation | Assembles or runs "$python" "$tools_dir/dashboard_simulation_capture.py" "$output" --physical-rviz "$rviz_pid" &. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 30 | capture_pid=$! | Shell variable assignment | Sets capture_pid after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 31 | wait -n "$rviz_pid" "$capture_pid" | Shell command / continuation | Assembles or runs wait -n "$rviz_pid" "$capture_pid". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |

<a id="f-7666ab75992e13"></a>

#### 10.1238 Booster_T2/tools/run_t2_gazebo_preview.py

- Package and format — · python · simulation. 108 lines.
- Role Preview the articulated Booster T2 model inside the Gazebo corridor..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.config](part_015.md#f-506ad7939b0c27), [Booster_T2/tools/t2_revo2_model.py](#f-6a17120865fa8e).
- Referenced by [Booster_T2/tools/corridor_landmarks.py](part_088.md#f-46d175fca9bd76), [Booster_T2/tools/dashboard_simulation_tasks.py](part_088.md#f-8f6643e63b0b0c), [Booster_T2/tools/run_t2_gazebo_walk.py](#f-b5896f9323314c), [Booster_T2/tools/t2_corridor_course.py](#f-f62d6c87446e24).
- Definitions gazebo_model L20, corridor_view L52, main L61.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  """Preview the articulated Booster T2 model inside the Gazebo corridor."""
    3  
    4  import argparse
    5  import os
    6  from pathlib import Path
    7  import re
    8  import shutil
    9  import signal
   10  import subprocess
   11  from tempfile import TemporaryDirectory
   12  from xml.etree import ElementTree as ET
   13  
   14  
   15  PROJECT = Path(__file__).resolve().parents[1]
   16  SLAM = PROJECT / "ros2_ws/src/booster_t2_slam"
   17  URDF = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf"
   18  
   19  
   20  def gazebo_model(directory, *, standing_preview=True, revo2=False):
   21      description = ET.parse(URDF)
   22      # SDFormat shares one namespace for link and joint names.
   23      description.find("joint[@name='logo']").set("name", "logo_fixed_joint")
   24      for mesh in description.findall(".//mesh"):
   25          path = (URDF.parent / mesh.attrib["filename"]).resolve()
   26          if not path.is_file():
   27              raise FileNotFoundError(f"T2 mesh is missing: {path}")
   28          mesh.set("filename", path.as_uri())
   29  
   30      if revo2:
   31          from t2_revo2_model import add_hands
   32  
   33          add_hands(description.getroot())
   34          for mesh in description.findall(".//mesh"):
   35              filename = mesh.get("filename")
   36              if not filename.startswith("file:"):
   37                  mesh.set("filename", Path(filename).as_uri())
   38      expected = len(description.findall("joint[@type='revolute']"))
   39      source = directory / "T2.urdf"
   40      description.write(source, encoding="utf-8", xml_declaration=True)
   41      result = subprocess.check_output(["gz", "sdf", "-p", str(source)], text=True)
   42      model = ET.fromstring(result).find("model")
   43      if model is None or len(model.findall("joint[@type='revolute']")) != expected:
   44          raise RuntimeError(f"Gazebo conversion did not preserve all {expected} revolute joints.")
   45      if standing_preview:
   46          ET.SubElement(model, "static").text = "true"
   47          # Nominal zero-joint trunk height in the matching T2 MuJoCo model.
   48          ET.SubElement(model, "pose").text = "0 0 0.979 0 0 0"
   49      return model
   50  
   51  
   52  def corridor_view(directory, pose):
   53      config = (SLAM / "config/gazebo_corridor.config").read_text()
   54      config = re.sub(r"<camera_pose>[^<]+</camera_pose>",
   55                      f"<camera_pose>{pose}</camera_pose>", config, count=1)
   56      path = directory / "corridor_view.config"
   57      path.write_text(config)
   58      return path
   59  
   60  
   61  def main():
   62      parser = argparse.ArgumentParser(description=__doc__)
   63      parser.add_argument("--server-only", action="store_true", help="Run without the Gazebo window.")
   64      parser.add_argument("--revo2", action="store_true", help="Preview the T2 with both BrainCo Revo2 hands.")
   65      options = parser.parse_args()
   66      if not shutil.which("gz"):
   67          parser.error("Gazebo is unavailable. Source the workspace's .gazebo-runtime/setup.bash.")
   68  
   69      portrait_assets = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets"
   70      env = os.environ.copy()
   71      env.setdefault("GZ_PARTITION", "booster_t2_gazebo_preview")
   72      env["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(filter(None, (
   73          str(SLAM / "models"), str(portrait_assets), env.get("GZ_SIM_RESOURCE_PATH"),
   74      )))
   75  
   76      with TemporaryDirectory(prefix="booster-t2-gazebo-") as temporary:
   77          directory = Path(temporary)
   78          tree = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf")
   79          world = tree.find("world")
   80          cart = next(include for include in world.findall("include")
   81                      if include.findtext("name") == "booster_rgbd_rig")
   82          world.remove(cart)
   83          world.append(gazebo_model(directory, revo2=options.revo2))
   84          world_path = directory / "corridor_t2_preview.sdf"
   85          tree.write(world_path, encoding="utf-8", xml_declaration=True)
   86  
   87          command = ["gz", "sim", "-r"]
   88          if options.server_only:
   89              command.append("-s")
   90          else:
   91              command.extend(("--gui-config", str(corridor_view(
   92                  directory, "3 -0.74 1.85 0 0.28 2.90",
   93              ))))
   94          with subprocess.Popen([*command, str(world_path)], env=env, start_new_session=True) as process:
   95              try:
   96                  return process.wait()
   97              except KeyboardInterrupt:
   98                  if process.poll() is None:
   99                      os.killpg(process.pid, signal.SIGINT)
  100                      try:
  101                          process.wait(timeout=5)
  102                      except subprocess.TimeoutExpired:
  103                          os.killpg(process.pid, signal.SIGKILL)
  104                  return 130
  105  
  106  
  107  if __name__ == "__main__":
  108      raise SystemExit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | """Preview the articulated Booster T2 model inside the Gazebo corridor.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import shutil | Python import | import shutil | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import signal | Python import | import signal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from tempfile import TemporaryDirectory | Python import | from tempfile import TemporaryDirectory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from xml.etree import ElementTree as ET | Python import | from xml.etree import ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | PROJECT = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates PROJECT from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | PROJECT |
| 16 | SLAM = PROJECT / "ros2_ws/src/booster_t2_slam" | Assignment / annotation | Updates SLAM from PROJECT / 'ros2_ws/src/booster_t2_slam'. | Evaluated in module / file scope; state changes may affect later calls. | SLAM |
| 17 | URDF = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf" | Assignment / annotation | Updates URDF from PROJECT / 'assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf'. | Evaluated in module / file scope; state changes may affect later calls. | URDF |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | def gazebo_model(directory, *, standing_preview=True, revo2=False): | Function definition | Binds gazebo_model with arguments directory, *, standing_preview=True, revo2=False . | Defines the callable during module or class initialization; body runs on invocation. | gazebo_model |
| 21 | description = ET.parse(URDF) | Assignment / annotation | Updates description from ET.parse(URDF). | Evaluated in gazebo_model; state changes may affect later calls. | description |
| 22 | # SDFormat shares one namespace for link and joint names. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | description.find("joint[@name='logo']").set("name", "logo_fixed_joint") | Function or method call | Applies description.find("joint[@name='logo']").set to 'name', 'logo_fixed_joint'. | Runs when gazebo_model reaches the expression. | description.find("joint[@name='logo']").set |
| 24 | for mesh in description.findall(".//mesh"): | Iteration | Binds mesh for members of description.findall('.//mesh'). | Repeats the enclosed operations in gazebo_model. | Loop body |
| 25 | path = (URDF.parent / mesh.attrib["filename"]).resolve() | Assignment / annotation | Updates path from (URDF.parent / mesh.attrib['filename']).resolve(). | Evaluated in gazebo_model; state changes may affect later calls. | path |
| 26 | if not path.is_file(): | Conditional | Checks not path.is_file(). | Only the matching branch executes in gazebo_model. | Branch body |
| 27 | raise FileNotFoundError(f"T2 mesh is missing: {path}") | Exception | Raises FileNotFoundError(f'T2 mesh is missing: {path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 28 | mesh.set("filename", path.as_uri()) | Function or method call | Applies mesh.set to 'filename', path.as_uri(). | Runs when gazebo_model reaches the expression. | mesh.set |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | if revo2: | Conditional | Checks revo2. | Only the matching branch executes in gazebo_model. | Branch body |
| 31 | from t2_revo2_model import add_hands | Python import | from t2_revo2_model import add_hands | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | add_hands(description.getroot()) | Function or method call | Applies add_hands to description.getroot(). | Runs when gazebo_model reaches the expression. | add_hands |
| 34 | for mesh in description.findall(".//mesh"): | Iteration | Binds mesh for members of description.findall('.//mesh'). | Repeats the enclosed operations in gazebo_model. | Loop body |
| 35 | filename = mesh.get("filename") | Assignment / annotation | Updates filename from mesh.get('filename'). | Evaluated in gazebo_model; state changes may affect later calls. | filename |
| 36 | if not filename.startswith("file:"): | Conditional | Checks not filename.startswith('file:'). | Only the matching branch executes in gazebo_model. | Branch body |
| 37 | mesh.set("filename", Path(filename).as_uri()) | Function or method call | Applies mesh.set to 'filename', Path(filename).as_uri(). | Runs when gazebo_model reaches the expression. | mesh.set |
| 38 | expected = len(description.findall("joint[@type='revolute']")) | Assignment / annotation | Updates expected from len(description.findall("joint[@type='revolute']")). | Evaluated in gazebo_model; state changes may affect later calls. | expected |
| 39 | source = directory / "T2.urdf" | Assignment / annotation | Updates source from directory / 'T2.urdf'. | Evaluated in gazebo_model; state changes may affect later calls. | source |
| 40 | description.write(source, encoding="utf-8", xml_declaration=True) | Function or method call | Applies description.write to source. | Runs when gazebo_model reaches the expression. | description.write |
| 41 | result = subprocess.check_output(["gz", "sdf", "-p", str(source)], text=True) | Assignment / annotation | Updates result from subprocess.check_output(['gz', 'sdf', '-p', str(source)], text=True). | Evaluated in gazebo_model; state changes may affect later calls. | result |
| 42 | model = ET.fromstring(result).find("model") | Assignment / annotation | Updates model from ET.fromstring(result).find('model'). | Evaluated in gazebo_model; state changes may affect later calls. | model |
| 43 | if model is None or len(model.findall("joint[@type='revolute']")) != expected: | Conditional | Checks model is None or len(model.findall("joint[@type='revolute']")) != expected. | Only the matching branch executes in gazebo_model. | Branch body |
| 44 | raise RuntimeError(f"Gazebo conversion did not preserve all {expected} revolute joints.") | Exception | Raises RuntimeError(f'Gazebo conversion did not preserve all {expected} revolute joints.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 45 | if standing_preview: | Conditional | Checks standing_preview. | Only the matching branch executes in gazebo_model. | Branch body |
| 46 | ET.SubElement(model, "static").text = "true" | Assignment / annotation | Updates ET.SubElement(model, 'static').text from 'true'. | Evaluated in gazebo_model; state changes may affect later calls. | ET.SubElement(model, 'static').text |
| 47 | # Nominal zero-joint trunk height in the matching T2 MuJoCo model. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | ET.SubElement(model, "pose").text = "0 0 0.979 0 0 0" | Assignment / annotation | Updates ET.SubElement(model, 'pose').text from '0 0 0.979 0 0 0'. | Evaluated in gazebo_model; state changes may affect later calls. | ET.SubElement(model, 'pose').text |
| 49 | return model | Return | Exits with model. | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def corridor_view(directory, pose): | Function definition | Binds corridor_view with arguments directory, pose . | Defines the callable during module or class initialization; body runs on invocation. | corridor_view |
| 53 | config = (SLAM / "config/gazebo_corridor.config").read_text() | API call | Invokes (SLAM / 'config/gazebo_corridor.config').read_text with the resolved arguments. | (SLAM / 'config/gazebo_corridor.config').read_text. Runs in corridor_view. | (SLAM / 'config/gazebo_corridor.config').read_text |
| 54 | config = re.sub(r"&lt;camera_pose&gt;[^&lt;]+&lt;/camera_pose&gt;", | Assignment / annotation | Updates config from re.sub('&lt;camera_pose&gt;[^&lt;]+&lt;/camera_pose&gt;', f'&lt;camera_pose&gt;{pose}&lt;/camera_pose&gt;', config, count=1). | Evaluated in corridor_view; state changes may affect later calls. | config |
| 55 | f"&lt;camera_pose&gt;{pose}&lt;/camera_pose&gt;", config, count=1) | Statement / continuation | Contributes f"&lt;camera_pose&gt;{pose}&lt;/camera_pose&gt;", config, count=1) to the surrounding expression, declaration or configuration. | Interpreted in corridor_view; effects depend on adjacent lines. | Enclosing construct |
| 56 | path = directory / "corridor_view.config" | Assignment / annotation | Updates path from directory / 'corridor_view.config'. | Evaluated in corridor_view; state changes may affect later calls. | path |
| 57 | path.write_text(config) | Function or method call | Applies path.write_text to config. | Runs when corridor_view reaches the expression. | path.write_text |
| 58 | return path | Return | Exits with path. | Control and any result return to the caller. | Caller |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 62 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 63 | parser.add_argument("--server-only", action="store_true", help="Run without the Gazebo window.") | Function or method call | Applies parser.add_argument to '--server-only'. | Runs when main reaches the expression. | parser.add_argument |
| 64 | parser.add_argument("--revo2", action="store_true", help="Preview the T2 with both BrainCo Revo2 hands.") | Function or method call | Applies parser.add_argument to '--revo2'. | Runs when main reaches the expression. | parser.add_argument |
| 65 | options = parser.parse_args() | Assignment / annotation | Updates options from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | options |
| 66 | if not shutil.which("gz"): | Conditional | Checks not shutil.which('gz'). | Only the matching branch executes in main. | Branch body |
| 67 | parser.error("Gazebo is unavailable. Source the workspace's .gazebo-runtime/setup.bash.") | Function or method call | Applies parser.error to "Gazebo is unavailable. Source the workspace's .gazebo-runtime/setup.bash.". | Runs when main reaches the expression. | parser.error |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | portrait_assets = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets" | Assignment / annotation | Updates portrait_assets from Path.home() / '.local/share/booster_t2/face_video_demo/corridor_assets'. | Evaluated in main; state changes may affect later calls. | portrait_assets |
| 70 | env = os.environ.copy() | Assignment / annotation | Updates env from os.environ.copy(). | Evaluated in main; state changes may affect later calls. | env |
| 71 | env.setdefault("GZ_PARTITION", "booster_t2_gazebo_preview") | Function or method call | Applies env.setdefault to 'GZ_PARTITION', 'booster_t2_gazebo_preview'. | Runs when main reaches the expression. | env.setdefault |
| 72 | env["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(filter(None, ( | Assignment / annotation | Updates env['GZ_SIM_RESOURCE_PATH'] from os.pathsep.join(filter(None, (str(SLAM / 'models'), str(portrait_assets), env.get('GZ_SIM_RESOURCE_PATH')))). | Evaluated in main; state changes may affect later calls. | env['GZ_SIM_RESOURCE_PATH'] |
| 73 | str(SLAM / "models"), str(portrait_assets), env.get("GZ_SIM_RESOURCE_PATH"), | Function or method call | Applies str to SLAM / 'models'. | Runs when main reaches the expression. | str |
| 74 | ))) | Statement / continuation | Contributes ))) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | with TemporaryDirectory(prefix="booster-t2-gazebo-") as temporary: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 77 | directory = Path(temporary) | Assignment / annotation | Updates directory from Path(temporary). | Evaluated in main; state changes may affect later calls. | directory |
| 78 | tree = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf") | Assignment / annotation | Updates tree from ET.parse(SLAM / 'worlds/booster_rgbd_corridor.sdf'). | Evaluated in main; state changes may affect later calls. | tree |
| 79 | world = tree.find("world") | Assignment / annotation | Updates world from tree.find('world'). | Evaluated in main; state changes may affect later calls. | world |
| 80 | cart = next(include for include in world.findall("include") | Assignment / annotation | Updates cart from next((include for include in world.findall('include') if include.findtext('name') == 'booster_rgbd_rig')). | Evaluated in main; state changes may affect later calls. | cart |
| 81 | if include.findtext("name") == "booster_rgbd_rig") | Function or method call | Applies include.findtext to 'name'. | Runs when main reaches the expression. | include.findtext |
| 82 | world.remove(cart) | Function or method call | Applies world.remove to cart. | Runs when main reaches the expression. | world.remove |
| 83 | world.append(gazebo_model(directory, revo2=options.revo2)) | Function or method call | Applies world.append to gazebo_model(directory, revo2=options.revo2). | Runs when main reaches the expression. | world.append |
| 84 | world_path = directory / "corridor_t2_preview.sdf" | Assignment / annotation | Updates world_path from directory / 'corridor_t2_preview.sdf'. | Evaluated in main; state changes may affect later calls. | world_path |
| 85 | tree.write(world_path, encoding="utf-8", xml_declaration=True) | Function or method call | Applies tree.write to world_path. | Runs when main reaches the expression. | tree.write |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | command = ["gz", "sim", "-r"] | Assignment / annotation | Updates command from ['gz', 'sim', '-r']. | Evaluated in main; state changes may affect later calls. | command |
| 88 | if options.server_only: | Conditional | Checks options.server_only. | Only the matching branch executes in main. | Branch body |
| 89 | command.append("-s") | Function or method call | Applies command.append to '-s'. | Runs when main reaches the expression. | command.append |
| 90 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 91 | command.extend(("--gui-config", str(corridor_view( | Function or method call | Applies command.extend to ('--gui-config', str(corridor_view(directory, '3 -0.74 1.85 0 0.28 2.90'))). | Runs when main reaches the expression. | command.extend |
| 92 | directory, "3 -0.74 1.85 0 0.28 2.90", | Statement / continuation | Contributes directory, "3 -0.74 1.85 0 0.28 2.90", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 93 | )))) | Statement / continuation | Contributes )))) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 94 | with subprocess.Popen([*command, str(world_path)], env=env, start_new_session=True) as process: | API call | Invokes subprocess.Popen with the resolved arguments. | [*command, str(world_path)], env=env, start_new_session=True. Runs in main. | subprocess.Popen |
| 95 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 96 | return process.wait() | Return | Exits with process.wait(). | Control and any result return to the caller. | Caller |
| 97 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 98 | if process.poll() is None: | Conditional | Checks process.poll() is None. | Only the matching branch executes in main. | Branch body |
| 99 | os.killpg(process.pid, signal.SIGINT) | Function or method call | Applies os.killpg to process.pid, signal.SIGINT. | Runs when main reaches the expression. | os.killpg |
| 100 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 101 | process.wait(timeout=5) | Function or method call | Applies process.wait to the configured arguments. | Runs when main reaches the expression. | process.wait |
| 102 | except subprocess.TimeoutExpired: | Statement / continuation | Contributes except subprocess.TimeoutExpired: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 103 | os.killpg(process.pid, signal.SIGKILL) | Function or method call | Applies os.killpg to process.pid, signal.SIGKILL. | Runs when main reaches the expression. | os.killpg |
| 104 | return 130 | Return | Exits with 130. | Control and any result return to the caller. | Caller |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 108 | raise SystemExit(main()) | Exception | Raises SystemExit(main()). | Unwinds until a compatible handler catches it. | Exception handlers |

<a id="f-b5896f9323314c"></a>

#### 10.1239 Booster_T2/tools/run_t2_gazebo_walk.py

- Package and format — · python · simulation. 657 lines.
- Role Walk the T2 through the Gazebo corridor and map it with the head RGB-D camera..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd_bridge.yaml](part_015.md#f-671a77059e065b), [Booster_T2/tools/corridor_landmarks.py](part_088.md#f-46d175fca9bd76), [Booster_T2/tools/dashboard_simulation_tasks.py](part_088.md#f-8f6643e63b0b0c), [Booster_T2/tools/dashboard_walk_control.py](part_088.md#f-989f134a1b9467), [Booster_T2/tools/dashboard_walk_state.py](part_088.md#f-09c020de137428), [Booster_T2/tools/run_t2_gazebo_preview.py](#f-7666ab75992e13), [Booster_T2/tools/run_t2_walk.py](#f-18a2351b1eaaa4), [Booster_T2/tools/t2_corridor_course.py](#f-f62d6c87446e24), [Booster_T2/tools/t2_corridor_stairs.py](#f-ac08116b3c3592), [Booster_T2/tools/t2_frontier_explorer.py](#f-5cef4fb98a4a62), [Booster_T2/tools/t2_simulated_pickup.py](part_090.md#f-05ab2894ab1352), [Booster_T2/tools/t2_stair_traversal.py](part_090.md#f-055d715a7aead9), [Booster_T2/tools/t2_steep_stair_preview.py](part_090.md#f-0fb94c426aef2c).
- Referenced by [Booster_T2/tools/run_t2_walk.sh](#f-42d88aa5ee82da).
- Definitions corridor_world L83, stop_process L138, start_process L154, sync_poses L160, publish_sim_clock L177, publish_camera_transforms L198, camera_feeds L252, walk L301, main L478, receive L182, pose L203, transform L208, receive L218, receiver L262, map_received L287, on_message L263, receive_gazebo_goal L606.

**Original source with line numbers**

```python
    1  """Walk the T2 through the Gazebo corridor and map it with the head RGB-D camera."""
    2  
    3  import argparse
    4  from collections import deque
    5  from contextlib import ExitStack
    6  from datetime import datetime
    7  import os
    8  from pathlib import Path
    9  import signal
   10  import subprocess
   11  import sys
   12  from tempfile import TemporaryDirectory
   13  import time
   14  from xml.etree import ElementTree as ET
   15  
   16  from builtin_interfaces.msg import Time
   17  from geometry_msgs.msg import TransformStamped
   18  from gz.msgs11.boolean_pb2 import Boolean
   19  from gz.msgs11.clock_pb2 import Clock as GazeboClock
   20  from gz.msgs11.pose_v_pb2 import Pose_V
   21  from gz.msgs11.vector3d_pb2 import Vector3d
   22  from gz.transport14 import Node
   23  from nav_msgs.msg import OccupancyGrid
   24  import numpy as np
   25  import rclpy
   26  from rclpy.parameter import Parameter
   27  from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data
   28  from rclpy.signals import SignalHandlerOptions
   29  from rclpy.time import Time as RosTime
   30  from rosgraph_msgs.msg import Clock
   31  from scipy.spatial.transform import Rotation
   32  from sensor_msgs.msg import Image, JointState, PointCloud2
   33  from std_srvs.srv import Empty
   34  from tf2_ros import TransformBroadcaster, TransformException
   35  import torch
   36  import yaml
   37  from tasks.locomotion.robots.t2 import T2WalkTaskCfg
   38  
   39  from run_t2_gazebo_preview import SLAM, corridor_view, gazebo_model
   40  from dashboard_simulation_tasks import dashboard_tasks
   41  from dashboard_walk_control import dashboard_walk_control
   42  from dashboard_walk_state import DashboardWalkState
   43  from run_t2_walk import STOP_COMMAND, WalkController
   44  from t2_corridor_course import (
   45      DESK_HIDDEN, DESK_NAME, DESK_POSITION, DESK_SIZE, CorridorContacts, CorridorSurvey,
   46      with_corridor_collisions,
   47  )
   48  from t2_frontier_explorer import FrontierExplorer
   49  from t2_corridor_stairs import STANDARD_RISE, WALKABLE_RISE, cut_floor, staircase_model
   50  from t2_stair_traversal import StairTraversal
   51  from t2_steep_stair_preview import SteepStairPreview
   52  from t2_simulated_pickup import BALL_MODEL, SimulatedPickup, split_football
   53  
   54  
   55  CAMERA_OFFSET = (0.08684, 0.0349, 0.08245)
   56  CAMERA_PITCH = 0.6084217732
   57  CAMERA = """
   58  <sensor name="head_rgbd" type="rgbd_camera">
   59    <pose>{offset} 0 {pitch} 0</pose>
   60    <always_on>true</always_on>
   61    <update_rate>12</update_rate>
   62    <topic>/booster_rgbd</topic>
   63    <frame_id>camera_optical_frame</frame_id>
   64    <camera>
   65      <horizontal_fov>1.52</horizontal_fov>
   66      <image><width>640</width><height>480</height><format>R8G8B8</format></image>
   67      <clip><near>0.12</near><far>8.0</far></clip>
   68    </camera>
   69  </sensor>
   70  """
   71  POSE_SERVICE = "/world/booster_rgbd/set_pose_vector"
   72  POSE_TOPIC = "/world/booster_rgbd/pose/info"
   73  ODOM_FRAME = "t2_gazebo_odom"
   74  BASE_FRAME = "base_footprint"
   75  GAZEBO_GOAL_TOPIC = "/booster_t2/gazebo/walk_goal"
   76  FEEDS = {
   77      "/boostercamera/head/rgb": Image,
   78      "/boostercamera/head/depth": Image,
   79      "/booster_t2/gazebo/cloud": PointCloud2,
   80  }
   81  
   82  
   83  def corridor_world(directory, controller, *, insert_desk=False, stair_rise=None,
   84                     camera_pitch=CAMERA_PITCH, football=False):
   85      tree = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf")
   86      world = tree.find("world")
   87      world.remove(next(item for item in world.findall("include")
   88                        if item.findtext("name") == "booster_rgbd_rig"))
   89      if stair_rise is not None:
   90          cut_floor(world)
   91          world.append(staircase_model(stair_rise))
   92      if insert_desk:
   93          desk = ET.SubElement(world, "model", name=DESK_NAME)
   94          ET.SubElement(desk, "static").text = "true"
   95          ET.SubElement(desk, "pose").text = " ".join(map(str, (*DESK_HIDDEN, 0, 0, 0)))
   96          link = ET.SubElement(desk, "link", name="desk")
   97          for tag in ("collision", "visual"):
   98              element = ET.SubElement(link, tag, name=tag)
   99              box = ET.SubElement(ET.SubElement(element, "geometry"), "box")
  100              ET.SubElement(box, "size").text = " ".join(map(str, DESK_SIZE))
  101          material = ET.SubElement(link.find("visual"), "material")
  102          ET.SubElement(material, "ambient").text = "0.84 0.39 0.10 1"
  103          ET.SubElement(material, "diffuse").text = "0.84 0.39 0.10 1"
  104      # MuJoCo owns contact dynamics. A batched pose command moves the matching
  105      # Gazebo link visuals and their head sensor together.
  106      pickup = SimulatedPickup(controller, split_football(world)) if football else None
  107      source = gazebo_model(directory, standing_preview=False, revo2=football)
  108      state = pickup.data if pickup is not None else controller.mj_data
  109      names = []
  110      for link in source.findall("link"):
  111          name = link.attrib["name"]
  112          visuals = link.findall("visual")
  113          if not visuals:
  114              continue
  115          body = state.body(name)
  116          q = body.xquat
  117          # Preserve each link's local visual offsets from the original Gazebo model.
  118          model = ET.SubElement(world, "model", name=f"t2_{name}")
  119          ET.SubElement(model, "static").text = "true"
  120          # SDFormat's quat_xyzw pose uses the same rotation as the pose service.
  121          ET.SubElement(model, "pose", rotation_format="quat_xyzw").text = " ".join(
  122              map(str, (*body.xpos, q[1], q[2], q[3], q[0]))
  123          )
  124          render_link = ET.SubElement(model, "link", name=name)
  125          render_link.extend(visuals)
  126          if name == "head_pitch_link":
  127              render_link.append(ET.fromstring(CAMERA.format(
  128                  offset=" ".join(map(str, CAMERA_OFFSET)), pitch=camera_pitch,
  129              )))
  130          names.append(name)
  131      if "head_pitch_link" not in names:
  132          raise RuntimeError("The T2 model has no head pitch link for the RGB-D camera.")
  133      path = directory / "corridor_walk.sdf"
  134      tree.write(path, encoding="utf-8", xml_declaration=True)
  135      return path, names, pickup
  136  
  137  
  138  def stop_process(process):
  139      try:
  140          if process.poll() is None:
  141              process.send_signal(signal.SIGINT)
  142              process.wait(timeout=10)
  143      except subprocess.TimeoutExpired:
  144          os.killpg(process.pid, signal.SIGKILL)
  145          process.wait()
  146      finally:
  147          try:
  148              # Ruby and ros2 run can exit before their own children.
  149              os.killpg(process.pid, signal.SIGTERM)
  150          except ProcessLookupError:
  151              pass
  152  
  153  
  154  def start_process(stack, command):
  155      process = subprocess.Popen(command, start_new_session=True)
  156      stack.callback(stop_process, process)
  157      return process
  158  
  159  
  160  def sync_poses(node, controller, names, timeout=1500, *, pickup=None):
  161      poses = Pose_V()
  162      if pickup is not None:
  163          pickup.update()
  164          ball = poses.pose.add(name=BALL_MODEL)
  165          ball.position.x, ball.position.y, ball.position.z = pickup.ball
  166          ball.orientation.w = 1.0
  167      state = pickup.data if pickup is not None else controller.mj_data
  168      for name in names:
  169          body = state.body(name)
  170          p = poses.pose.add(name=f"t2_{name}")
  171          p.position.x, p.position.y, p.position.z = body.xpos
  172          p.orientation.w, p.orientation.x, p.orientation.y, p.orientation.z = body.xquat
  173      okay, reply = node.request(POSE_SERVICE, poses, Pose_V, Boolean, timeout)
  174      return okay and reply.data
  175  
  176  
  177  def publish_sim_clock(stack, transport, node):
  178      topic = "/world/booster_rgbd/clock"
  179      publisher = node.create_publisher(Clock, "/clock", qos_profile_sensor_data)
  180      last_stamp = None
  181  
  182      def receive(message):
  183          nonlocal last_stamp
  184          if not rclpy.ok() or not message.HasField("sim"):
  185              return
  186          seconds, nanoseconds = message.sim.sec, message.sim.nsec
  187          stamp = seconds * 1_000_000_000 + nanoseconds
  188          if last_stamp is not None and 0 <= stamp - last_stamp < 16_000_000:
  189              return
  190          last_stamp = stamp
  191          publisher.publish(Clock(clock=Time(sec=seconds, nanosec=nanoseconds)))
  192  
  193      if not transport.subscribe(GazeboClock, topic, receive):
  194          raise RuntimeError("Could not subscribe to the Gazebo simulation clock.")
  195      stack.callback(transport.unsubscribe, topic)
  196  
  197  
  198  def publish_camera_transforms(stack, transport, node, camera_pitch=CAMERA_PITCH):
  199      broadcaster = TransformBroadcaster(node)
  200      mount = Rotation.from_euler("y", camera_pitch)
  201      last_stamp = None
  202  
  203      def pose(p):
  204          xyz = p.position
  205          q = p.orientation
  206          return np.array((xyz.x, xyz.y, xyz.z)), Rotation.from_quat((q.x, q.y, q.z, q.w))
  207  
  208      def transform(stamp, parent, child, xyz, rotation):
  209          msg = TransformStamped()
  210          msg.header.stamp = stamp
  211          msg.header.frame_id = parent
  212          msg.child_frame_id = child
  213          msg.transform.translation.x, msg.transform.translation.y, msg.transform.translation.z = xyz
  214          q = msg.transform.rotation
  215          q.x, q.y, q.z, q.w = rotation.as_quat()
  216          return msg
  217  
  218      def receive(poses):
  219          nonlocal last_stamp
  220          if not rclpy.ok() or not poses.header.HasField("stamp"):
  221              return
  222          sim_time = poses.header.stamp
  223          stamp_ns = sim_time.sec * 1_000_000_000 + sim_time.nsec
  224          if last_stamp is not None and 0 <= stamp_ns - last_stamp < 20_000_000:
  225              return
  226          links = {p.name: p for p in poses.pose if p.name in ("t2_trunk", "t2_head_pitch_link")}
  227          if len(links) != 2:
  228              return
  229          last_stamp = stamp_ns
  230          base_xyz, trunk_rotation = pose(links["t2_trunk"])
  231          head_xyz, head_rotation = pose(links["t2_head_pitch_link"])
  232          forward = trunk_rotation.apply((1, 0, 0))
  233          base_rotation = Rotation.from_euler("z", np.arctan2(forward[1], forward[0]))
  234          base_xyz[2] = 0.0
  235          camera_xyz = head_xyz + head_rotation.apply(CAMERA_OFFSET)
  236          world_to_base = base_rotation.inv()
  237          stamp = Time(sec=sim_time.sec, nanosec=sim_time.nsec)
  238          # Use Gazebo timestamps so the transforms and images share a clock.
  239          # Keep the footprint level while preserving the walking camera's full pose.
  240          broadcaster.sendTransform([
  241              transform(stamp, ODOM_FRAME, BASE_FRAME, base_xyz, base_rotation),
  242              transform(stamp, BASE_FRAME, "camera_link",
  243                        world_to_base.apply(camera_xyz - base_xyz),
  244                        world_to_base * head_rotation * mount),
  245          ])
  246  
  247      if not transport.subscribe(Pose_V, POSE_TOPIC, receive):
  248          raise RuntimeError(f"Could not subscribe to {POSE_TOPIC}.")
  249      stack.callback(transport.unsubscribe, POSE_TOPIC)
  250  
  251  
  252  def camera_feeds(stack, navigation, *, goal_only=False):
  253      # Let Ctrl+C unwind the stack so RTAB-Map stops while TF is still available.
  254      stack.enter_context(rclpy.init(args=[], signal_handler_options=SignalHandlerOptions.SIGTERM))
  255      node = rclpy.create_node("t2_gazebo_camera", parameter_overrides=[Parameter("use_sim_time", value=True)])
  256      stack.callback(node.destroy_node)
  257      explorer = FrontierExplorer(node, goal_only=goal_only) if navigation else None
  258      map_topic = "/rtabmap/map"
  259      pending = {*FEEDS, map_topic}
  260      depth_view = node.create_publisher(Image, "/booster_t2/gazebo/depth_view", qos_profile_sensor_data)
  261  
  262      def receiver(topic):
  263          def on_message(msg):
  264              if msg.header.frame_id != "camera_optical_frame" or not msg.data:
  265                  return
  266              pending.discard(topic)
  267              if explorer is not None and topic == "/booster_t2/gazebo/cloud":
  268                  explorer.receive_cloud(msg)
  269              if topic.endswith("/depth") and msg.encoding == "32FC1":
  270                  depth = np.ndarray(
  271                      (msg.height, msg.width), dtype=">f4" if msg.is_bigendian else "<f4",
  272                      buffer=msg.data, strides=(msg.step, 4),
  273                  )
  274                  # Out-of-range Gazebo pixels contain infinities. RViz gets a
  275                  # bounded grayscale preview, while processing uses raw depth.
  276                  valid = np.isfinite(depth) & (depth > 0)
  277                  gray = np.zeros(depth.shape, dtype=np.uint8)
  278                  gray[valid] = np.clip(255 * (1 - depth[valid] / 8.0), 1, 255)
  279                  view = Image(header=msg.header, width=msg.width, height=msg.height,
  280                               encoding="mono8", step=msg.width, data=gray.tobytes())
  281                  depth_view.publish(view)
  282          return on_message
  283  
  284      for topic, message_type in FEEDS.items():
  285          node.create_subscription(message_type, topic, receiver(topic), qos_profile_sensor_data)
  286  
  287      def map_received(msg):
  288          if msg.header.frame_id == "map" and msg.data:
  289              pending.discard(map_topic)
  290              if explorer is not None and not (explorer.goal_only and explorer.goals_enabled):
  291                  explorer.map = msg
  292  
  293      # Wait for the initial grid before walking and keep it updating in headless mode.
  294      node.create_subscription(
  295          OccupancyGrid, map_topic, map_received,
  296          QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
  297      )
  298      return node, pending, explorer
  299  
  300  
  301  def walk(node, controller, names, server, mapping, camera, pending, windows, explorer, insert_desk, tasks,
  302           survey_first, stairs=None, steep_preview=None, gazebo_goals=None, landmarks=None, pickup=None, dashboard_state=None, control=None):
  303      deadline = time.monotonic() + 25
  304      while not sync_poses(node, controller, names, pickup=pickup):
  305          if server.poll() is not None or time.monotonic() >= deadline:
  306              raise RuntimeError("Gazebo did not accept the T2 pose updates.")
  307      deadline = time.monotonic() + 55
  308      while pending and rclpy.ok() and time.monotonic() < deadline:
  309          if dashboard_state:
  310              dashboard_state.publish(controller.mj_data, "Waiting for RGB-D and the first map")
  311          if mapping.poll() is not None:
  312              raise RuntimeError("RTAB-Map exited before publishing the initial map.")
  313          rclpy.spin_once(camera, timeout_sec=0.2)
  314      if pending:
  315          raise RuntimeError(f"Camera or map feeds unavailable: {', '.join(sorted(pending))}")
  316      period = controller.cfg.policy_dt if steep_preview is None else 0.08
  317      click_to_walk = explorer is not None and explorer.goal_only
  318      if pickup is not None and explorer is not None:
  319          explorer.grasp_geometry = pickup.grasp_geometry_in_base
  320      localization = None
  321      survey = CorridorSurvey(controller.mj_model, face_start_heading=click_to_walk) if survey_first else None
  322      contacts = CorridorContacts(controller.mj_model) if explorer is not None else None
  323      obstacle = None
  324      desk_pending = insert_desk
  325      if steep_preview is None:
  326          controller.update_state()
  327          controller.start()
  328      if steep_preview is not None:
  329          print("Starting 25 cm stair kinematic preview.", flush=True)
  330      elif stairs is not None:
  331          print("Waiting for RGB-D staircase recognition.", flush=True)
  332      elif survey is not None:
  333          print(f"T2 corridor survey started with {len(survey.points)} waypoints.", flush=True)
  334      else:
  335          print("Walking exploration started with a live RGB-D map.", flush=True)
  336      model = controller.mj_model
  337      joints = [model.joint(i) for i in range(1, model.njnt) if int(model.jnt_type[i]) in (2, 3)]
  338      feedback = camera.create_publisher(JointState, "/booster_t2/gazebo/joint_states", qos_profile_sensor_data)
  339      frame = 0
  340      pose_interval = 1 if steep_preview is not None else 4 if pickup is not None else 2
  341      while True:
  342          if control is not None and control.poll():
  343              explorer.clear_path()
  344              explorer.plan_at = 0.0
  345          manual = control is not None and not control.automatic
  346          if manual and tasks is not None:
  347              tasks.manual_status()
  348          if steep_preview is not None and steep_preview.done:
  349              if not sync_poses(node, controller, names):
  350                  raise RuntimeError("Gazebo did not accept the final stair preview pose.")
  351              print("25 cm stair preview complete. T2 is standing on the far floor.", flush=True)
  352              return
  353          if gazebo_goals and not manual:
  354              try:
  355                  world = explorer.tf.lookup_transform("map", ODOM_FRAME, RosTime()).transform
  356              except TransformException:
  357                  pass  # Retry once SLAM has published its map transform.
  358              else:
  359                  q, offset = world.rotation, world.translation
  360                  point = gazebo_goals.popleft()
  361                  x, y, _ = (Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(point)
  362                             + (offset.x, offset.y, offset.z))
  363                  explorer.request_goal("map", x, y)
  364          if stairs is not None and stairs.done:
  365              if not sync_poses(node, controller, names, pickup=pickup):
  366                  raise RuntimeError("Gazebo did not accept the final standing pose.")
  367              if stairs.can_cross:
  368                  print("Stair traversal complete. T2 is standing on the far corridor floor.", flush=True)
  369              return
  370          if survey is not None and survey.done and not manual:
  371              if explorer is None:
  372                  break
  373              print(f"Corridor survey complete. Inspected {', '.join(survey.inspected)}. "
  374                    "The T2 is standing at the start.", flush=True)
  375              if landmarks is not None and click_to_walk:
  376                  landmarks.finish()
  377              survey = None
  378              if tasks is not None:
  379                  tasks.paused = not click_to_walk
  380                  tasks.task = "Survey complete"
  381                  tasks.message = "Waiting for a task or a floor click."
  382              if click_to_walk and control is None:
  383                  names_and_types = camera.get_service_names_and_types()
  384                  service = next((name for name, types in names_and_types
  385                                  if name.startswith("/rtabmap/") and name.endswith("/set_mode_localization")
  386                                  and "std_srvs/srv/Empty" in types), None)
  387                  if service is not None:
  388                      localization = camera.create_client(Empty, service)
  389                  if localization is not None and localization.wait_for_service(timeout_sec=1.0):
  390                      localization.call_async(Empty.Request())
  391                  else:
  392                      camera.get_logger().warning("RTAB-Map localization service is unavailable. Task planning uses the completed survey grid.")
  393              if click_to_walk:
  394                  explorer.goals_enabled = True
  395                  destinations = "Gazebo or RViz2" if gazebo_goals is not None else "RViz2"
  396                  print(f"Click-to-walk ready. Select a mapped floor point in {destinations}.", flush=True)
  397          if mapping.poll() is not None:
  398              raise RuntimeError("RTAB-Map exited before the corridor survey finished.")
  399          if not rclpy.ok():
  400              return
  401          for window in windows:
  402              if window.poll() is not None:
  403                  print(f"Simulation window closed ({window.args[0]}, exit {window.returncode}).", flush=True)
  404                  return
  405          tick = time.monotonic()
  406          if desk_pending and controller.mj_data.qpos[0] >= 0.9:
  407              poses = Pose_V()
  408              desk = poses.pose.add(name=DESK_NAME)
  409              desk.position.x, desk.position.y, desk.position.z = DESK_POSITION
  410              desk.orientation.w = 1.0
  411              okay, reply = node.request(POSE_SERVICE, poses, Pose_V, Boolean, 1500)
  412              if not okay or not reply.data:
  413                  raise RuntimeError("Gazebo could not insert the demonstration desk.")
  414              mocap = controller.mj_model.body(DESK_NAME).mocapid[0]
  415              controller.mj_data.mocap_pos[mocap] = DESK_POSITION
  416              print("Demonstration desk inserted into the corridor.", flush=True)
  417              desk_pending = False
  418          if manual:
  419              controller.step(control.command())
  420              activity = "Manual drive" if control.direction != "stop" else "Manual mode · standing"
  421          elif steep_preview is not None:
  422              activity = "Stair motion preview"
  423              steep_preview.advance(period)
  424              controller.mj_data.time += period
  425          elif stairs is not None:
  426              activity = "RGB-D stair traversal"
  427              controller.step(stairs.command(controller.mj_data))
  428          elif survey is not None:
  429              activity = f"Corridor survey · waypoint {min(survey.index + 1, len(survey.points))}/{len(survey.points)}"
  430              before = survey.index
  431              head_yaw = 0.48 * np.sin(controller.mj_data.time * 1.1) if click_to_walk else None
  432              controller.step(survey.command(controller.mj_data), head_yaw=head_yaw)
  433              if tasks is not None:
  434                  tasks.survey_status(survey.index, len(survey.points))
  435              if survey.index != before:
  436                  print(f"Reached corridor waypoint {survey.index}/{len(survey.points)}.", flush=True)
  437          else:
  438              if obstacle is None:
  439                  obstacle = contacts.obstacle(controller.mj_data)
  440                  if obstacle:
  441                      explorer.clear_path()
  442                      print(f"Standing after simulator contact with {obstacle}.", flush=True)
  443              command = (tasks.command(controller.mj_data, obstacle) if tasks else
  444                         STOP_COMMAND if obstacle else explorer.command(controller.mj_data))
  445              controller.step(command)
  446              activity = (f"Blocked by {obstacle}" if obstacle else
  447                          explorer.last_state or "Waiting for a goal")
  448          if dashboard_state:
  449              dashboard_state.publish(controller.mj_data, activity, control)
  450          if frame % pose_interval == 0:
  451              if not sync_poses(node, controller, names, timeout=1800, pickup=pickup):
  452                  print("Waiting for Gazebo pose synchronization.", flush=True)
  453                  pose_deadline = time.monotonic() + 45.
  454                  while not sync_poses(node, controller, names, timeout=1800, pickup=pickup):
  455                      if server.poll() is not None or time.monotonic() >= pose_deadline:
  456                          raise RuntimeError("Gazebo stopped accepting synchronized T2 poses.")
  457                      rclpy.spin_once(camera, timeout_sec=0)
  458          if frame % pose_interval == 0:
  459              data = controller.mj_data
  460              message = JointState(
  461                  name=[joint.name for joint in joints],
  462                  position=[float(data.qpos[int(joint.qposadr[0])]) for joint in joints],
  463                  velocity=[float(data.qvel[int(joint.dofadr[0])]) for joint in joints],
  464              )
  465              message.header.stamp = camera.get_clock().now().to_msg()
  466              message.header.frame_id = BASE_FRAME
  467              feedback.publish(message)
  468          frame += 1
  469          for _ in range(8):
  470              rclpy.spin_once(camera, timeout_sec=0)
  471          time.sleep(max(0.0, period - (time.monotonic() - tick)))
  472      if not sync_poses(node, controller, names, pickup=pickup):
  473          raise RuntimeError("Gazebo did not accept the final standing pose.")
  474      print(f"Corridor survey complete. Inspected {', '.join(survey.inspected)}. "
  475            "The T2 is standing at the start. Press Ctrl+C to close the demo.", flush=True)
  476  
  477  
  478  def main():
  479      parser = argparse.ArgumentParser(description=__doc__)
  480      parser.add_argument("--headless", action="store_true", help="Walk and map without GUI windows.")
  481      parser.add_argument("--dashboard", action="store_true", help="Stream Gazebo and RViz to the local dashboard.")
  482      parser.add_argument("--database-path", type=Path, help="RTAB-Map database to save during the walk.")
  483      parser.add_argument("--landmarks", action="store_true", help="Record visual landmarks in the map.")
  484      navigation_modes = parser.add_mutually_exclusive_group()
  485      navigation_modes.add_argument("--explore", action="store_true",
  486                                    help="Choose walking routes from the live map.")
  487      navigation_modes.add_argument("--click-to-walk", action="store_true",
  488                                    help="Survey the corridor, return to the start, then wait for a clicked destination.")
  489      parser.add_argument("--insert-desk", action="store_true", help="Introduce an obstacle during exploration.")
  490      stair_modes = parser.add_mutually_exclusive_group()
  491      stair_modes.add_argument("--stairs", dest="stair_rise", action="store_const", const=STANDARD_RISE,
  492                               help="Recognize the five 25 cm risers and stand at the approach.")
  493      stair_modes.add_argument("--shallow-stairs", dest="stair_rise", action="store_const", const=WALKABLE_RISE,
  494                               help="Recognize and cross the five 6 cm risers.")
  495      stair_modes.add_argument("--steep-stairs-preview", action="store_true",
  496                               help="Preview footsteps across the 25 cm staircase using kinematics.")
  497      args = parser.parse_args()
  498      if args.steep_stairs_preview:
  499          args.stair_rise = STANDARD_RISE
  500      stair_course = args.stair_rise is not None
  501      if stair_course and (args.explore or args.click_to_walk or args.landmarks):
  502          parser.error("Stair courses cannot be combined with corridor navigation or landmark survey")
  503      camera_pitch = CAMERA_PITCH if stair_course else 0.39 if args.click_to_walk else CAMERA_PITCH
  504      if args.dashboard and args.headless:
  505          parser.error("--dashboard requires Gazebo and RViz windows")
  506      if args.insert_desk and not args.explore:
  507          parser.error("--insert-desk requires --explore")
  508      database = args.database_path or Path.home() / ".ros" / (
  509          f"booster_t2_walk_{datetime.now():%Y%m%d_%H%M%S_%f}.db"
  510      )
  511      database = database.expanduser().resolve()
  512      database.parent.mkdir(parents=True, exist_ok=True)
  513      models = SLAM / "models"
  514      portraits = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets"
  515      os.environ.setdefault("GZ_PARTITION", "booster_t2_gazebo_walk")
  516      os.environ["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(filter(None, (
  517          str(models), str(portraits), os.environ.get("GZ_SIM_RESOURCE_PATH"),
  518      )))
  519      config = SLAM / "config"
  520      torch.set_num_threads(1)
  521      try:
  522          with ExitStack() as stack:
  523              directory = Path(stack.enter_context(TemporaryDirectory(prefix="t2-gazebo-walk-")))
  524              model_path, collisions = with_corridor_collisions(
  525                  directory, insert_desk=args.insert_desk, stair_rise=args.stair_rise,
  526              )
  527              task = T2WalkTaskCfg()
  528              task.robot.mjcf_path = str(model_path)
  529              controller = WalkController(task)
  530              stack.callback(controller.stop)
  531              controller.verify_model_order()
  532              print(f"Loaded {collisions} corridor collision shapes into MuJoCo.", flush=True)
  533              steep_preview = (SteepStairPreview(controller.mj_model, controller.mj_data)
  534                               if args.steep_stairs_preview else None)
  535              world, names, pickup = corridor_world(
  536                  directory, controller, insert_desk=args.insert_desk, stair_rise=args.stair_rise,
  537                  camera_pitch=camera_pitch, football=args.click_to_walk and args.dashboard,
  538              )
  539              server = start_process(stack, ["gz", "sim", "-s", "-r", "--headless-rendering", str(world)])
  540              bridges = yaml.safe_load((config / "gazebo_rgbd_bridge.yaml").read_text())
  541              bridge_path = directory / "camera_bridge.yaml"
  542              bridge_path.write_text(yaml.safe_dump([bridge for bridge in bridges if bridge["ros_topic_name"] != "/clock"]))
  543              start_process(stack, [
  544                  "ros2", "run", "ros_gz_bridge", "parameter_bridge", "--ros-args", "-p",
  545                  f"config_file:={bridge_path}",
  546              ])
  547              start_process(stack, [
  548                  "ros2", "run", "rtabmap_util", "point_cloud_xyzrgb", "--ros-args",
  549                  "-p", "use_sim_time:=true", "-p", "approx_sync:=false",
  550                  "-p", "decimation:=4", "-p", "qos:=2", "-p", "qos_camera_info:=2",
  551                  "-r", "rgb/image:=/boostercamera/head/rgb",
  552                  "-r", "depth/image:=/boostercamera/head/depth",
  553                  "-r", "rgb/camera_info:=/boostercamera/head/rgb/camera_info",
  554                  "-r", "cloud:=/booster_t2/gazebo/cloud",
  555              ])
  556              navigation = args.explore or args.click_to_walk or (args.dashboard and not stair_course)
  557              camera, pending, explorer = camera_feeds(
  558                  stack, navigation or (args.dashboard and args.landmarks), goal_only=args.click_to_walk or (args.dashboard and not args.explore),
  559              )
  560              stairs = (StairTraversal(camera, ODOM_FRAME, args.stair_rise)
  561                        if stair_course and steep_preview is None else None)
  562              transport = Node()
  563              publish_sim_clock(stack, transport, camera)
  564              publish_camera_transforms(stack, transport, camera, camera_pitch)
  565              start_process(stack, [
  566                  "ros2", "run", "tf2_ros", "static_transform_publisher",
  567                  "--roll", "-1.57079632679", "--yaw", "-1.57079632679",
  568                  "--frame-id", "camera_link", "--child-frame-id", "camera_optical_frame",
  569              ])
  570              # Use the simulation odometry as the pose prior in the corridor's
  571              # repetitive geometry. RTAB-Map builds the map from the RGB-D frames.
  572              exploration_grid = (
  573                  " --Grid/RayTracing true --GridGlobal/FootprintRadius 0.40 "
  574                  "--Grid/FootprintLength 0.88 --Grid/FootprintWidth 0.72 --Grid/FootprintHeight 1.50"
  575                  if navigation else ""
  576              )
  577              angular_update = 0.12 if args.click_to_walk else 0.14
  578              obstacle_height = 2.55 if args.click_to_walk else 1.65
  579              mapping = start_process(stack, [
  580                  "ros2", "launch", str(SLAM / "launch/rgbd_mapping.launch.py"),
  581                  "use_sim_time:=true", "approx_rgbd_sync:=false",
  582                  f"frame_id:={BASE_FRAME}", f"odom_frame_id:={ODOM_FRAME}",
  583                  "visual_odometry:=false", f"database_path:={database}",
  584                  "slam_args:=--Reg/Force3DoF true --RGBD/CreateOccupancyGrid true "
  585                  "--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 "
  586                  f"--Grid/MaxGroundHeight 0.16 --Grid/MaxObstacleHeight {obstacle_height} "
  587                  f"--RGBD/LinearUpdate 0.20 --RGBD/AngularUpdate {angular_update} --Rtabmap/DetectionRate 2.0 "
  588                  "--Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false "
  589                  "--RGBD/LocalRadius 0.65 --RGBD/ProximityAngle 12 "
  590                  "--RGBD/ProximityPathFilteringRadius 0.25 --RGBD/MaxLoopClosureDistance 0.40 "
  591                  f"--RGBD/NeighborLinkRefining false{exploration_grid}",
  592              ])
  593              print(f"RTAB-Map database: {database}", flush=True)
  594              windows = []
  595              tasks = None
  596              dashboard_state = None
  597              control = None
  598              gazebo_goals = None
  599              if not args.headless:
  600                  gazebo_clicks = args.click_to_walk and bool(os.getenv("BOOSTER_GAZEBO_WALK_GOAL"))
  601                  view_pose = "1.6 0 4.8 0 1.55 0" if gazebo_clicks else "1.65 -1.2 3.8 0 1.03 1.5708"
  602                  view = corridor_view(directory, view_pose)
  603                  if gazebo_clicks:
  604                      gazebo_goals = deque(maxlen=1)
  605  
  606                      def receive_gazebo_goal(msg):
  607                          point = (msg.x, msg.y, msg.z)
  608                          if explorer.goals_enabled and np.isfinite(point).all() and abs(msg.z) < 0.15:
  609                              gazebo_goals.append(point)
  610  
  611                      if not transport.subscribe(Vector3d, GAZEBO_GOAL_TOPIC, receive_gazebo_goal):
  612                          raise RuntimeError("Could not subscribe to Gazebo walking goals.")
  613                      stack.callback(transport.unsubscribe, GAZEBO_GOAL_TOPIC)
  614                      with view.open("a") as config_file:
  615                          config_file.write(
  616                              '\n<plugin filename="GazeboWalkGoal" name="Click to walk">\n'
  617                              '  <gz-gui><property type="string" key="state">docked</property>\n'
  618                              '    <property type="bool" key="showTitleBar">false</property></gz-gui>\n'
  619                              '</plugin>\n'
  620                          )
  621                      print("Gazebo and RViz2 goal input will open after the survey.", flush=True)
  622                  windows.append(start_process(stack, ["gz", "sim", "-g", "--gui-config", str(view)]))
  623                  windows.append(start_process(stack, ["rviz2", "-d", str(config / "gazebo_t2_walk.rviz"),
  624                                                      "--ros-args", "-p", "use_sim_time:=true"]))
  625                  if args.dashboard:
  626                      script = Path(__file__).with_name("dashboard_simulation_capture.py")
  627                      output = script.resolve().parents[2] / ".booster-runtime/dashboard-simulation"
  628                      dashboard_state = DashboardWalkState(output)
  629                      if not stair_course:
  630                          control = stack.enter_context(dashboard_walk_control(output))
  631                      if args.click_to_walk or args.explore:
  632                          tasks = stack.enter_context(dashboard_tasks(output, explorer, database, pickup=pickup))
  633                      start_process(stack, [
  634                          sys.executable, str(script), str(output), *(str(window.pid) for window in windows),
  635                      ])
  636              # OpenCV can set Qt plugin paths. Start native windows before importing it.
  637              landmarks = None
  638              if args.landmarks or args.click_to_walk:
  639                  from corridor_landmarks import CorridorLandmarks
  640                  landmarks = CorridorLandmarks(stack, camera, database)
  641                  print(f"Landmark map: {landmarks.output}", flush=True)
  642              walk(transport, controller, names, server, mapping, camera, pending, windows, explorer,
  643                   args.insert_desk, tasks, survey_first=not (args.explore or stair_course), stairs=stairs,
  644                   steep_preview=steep_preview, gazebo_goals=gazebo_goals, landmarks=landmarks, pickup=pickup, dashboard_state=dashboard_state, control=control)
  645              if stair_course and args.headless:
  646                  return
  647              while (rclpy.ok() and server.poll() is None and mapping.poll() is None
  648                     and all(window.poll() is None for window in windows)):
  649                  if dashboard_state:
  650                      dashboard_state.publish(controller.mj_data, "Simulation motion complete")
  651                  rclpy.spin_once(camera, timeout_sec=0.2)
  652      except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
  653          pass
  654  
  655  
  656  if __name__ == "__main__":
  657      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Walk the T2 through the Gazebo corridor and map it with the head RGB-D camera.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from contextlib import ExitStack | Python import | from contextlib import ExitStack | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from datetime import datetime | Python import | from datetime import datetime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import signal | Python import | import signal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from tempfile import TemporaryDirectory | Python import | from tempfile import TemporaryDirectory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from xml.etree import ElementTree as ET | Python import | from xml.etree import ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from builtin_interfaces.msg import Time | Python import | from builtin_interfaces.msg import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from geometry_msgs.msg import TransformStamped | Python import | from geometry_msgs.msg import TransformStamped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from gz.msgs11.boolean_pb2 import Boolean | Python import | from gz.msgs11.boolean_pb2 import Boolean | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from gz.msgs11.clock_pb2 import Clock as GazeboClock | Python import | from gz.msgs11.clock_pb2 import Clock as GazeboClock | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from gz.msgs11.pose_v_pb2 import Pose_V | Python import | from gz.msgs11.pose_v_pb2 import Pose_V | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from gz.msgs11.vector3d_pb2 import Vector3d | Python import | from gz.msgs11.vector3d_pb2 import Vector3d | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from gz.transport14 import Node | Python import | from gz.transport14 import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from nav_msgs.msg import OccupancyGrid | Python import | from nav_msgs.msg import OccupancyGrid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from rclpy.parameter import Parameter | Python import | from rclpy.parameter import Parameter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from rclpy.signals import SignalHandlerOptions | Python import | from rclpy.signals import SignalHandlerOptions | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from rclpy.time import Time as RosTime | Python import | from rclpy.time import Time as RosTime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from rosgraph_msgs.msg import Clock | Python import | from rosgraph_msgs.msg import Clock | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from scipy.spatial.transform import Rotation | Python import | from scipy.spatial.transform import Rotation | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from sensor_msgs.msg import Image, JointState, PointCloud2 | Python import | from sensor_msgs.msg import Image, JointState, PointCloud2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from std_srvs.srv import Empty | Python import | from std_srvs.srv import Empty | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from tf2_ros import TransformBroadcaster, TransformException | Python import | from tf2_ros import TransformBroadcaster, TransformException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | import torch | Python import | import torch | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | import yaml | Python import | import yaml | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from tasks.locomotion.robots.t2 import T2WalkTaskCfg | Python import | from tasks.locomotion.robots.t2 import T2WalkTaskCfg | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | from run_t2_gazebo_preview import SLAM, corridor_view, gazebo_model | Python import | from run_t2_gazebo_preview import SLAM, corridor_view, gazebo_model | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from dashboard_simulation_tasks import dashboard_tasks | Python import | from dashboard_simulation_tasks import dashboard_tasks | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from dashboard_walk_control import dashboard_walk_control | Python import | from dashboard_walk_control import dashboard_walk_control | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | from dashboard_walk_state import DashboardWalkState | Python import | from dashboard_walk_state import DashboardWalkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 | from run_t2_walk import STOP_COMMAND, WalkController | Python import | from run_t2_walk import STOP_COMMAND, WalkController | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 | from t2_corridor_course import ( | Python import | from t2_corridor_course import DESK_HIDDEN, DESK_NAME, DESK_POSITION, DESK_SIZE, CorridorContacts, CorridorSurvey, with_corridor_collisions | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 45 | DESK_HIDDEN, DESK_NAME, DESK_POSITION, DESK_SIZE, CorridorContacts, CorridorSurvey, | Statement / continuation | Contributes DESK_HIDDEN, DESK_NAME, DESK_POSITION, DESK_SIZE, CorridorContacts, CorridorSurvey, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | with_corridor_collisions, | Statement / continuation | Contributes with_corridor_collisions, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | from t2_frontier_explorer import FrontierExplorer | Python import | from t2_frontier_explorer import FrontierExplorer | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 49 | from t2_corridor_stairs import STANDARD_RISE, WALKABLE_RISE, cut_floor, staircase_model | Python import | from t2_corridor_stairs import STANDARD_RISE, WALKABLE_RISE, cut_floor, staircase_model | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 50 | from t2_stair_traversal import StairTraversal | Python import | from t2_stair_traversal import StairTraversal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 51 | from t2_steep_stair_preview import SteepStairPreview | Python import | from t2_steep_stair_preview import SteepStairPreview | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 52 | from t2_simulated_pickup import BALL_MODEL, SimulatedPickup, split_football | Python import | from t2_simulated_pickup import BALL_MODEL, SimulatedPickup, split_football | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | CAMERA_OFFSET = (0.08684, 0.0349, 0.08245) | Assignment / annotation | Updates CAMERA_OFFSET from (0.08684, 0.0349, 0.08245). | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_OFFSET |
| 56 | CAMERA_PITCH = 0.6084217732 | Assignment / annotation | Updates CAMERA_PITCH from 0.6084217732. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_PITCH |
| 57 | CAMERA = """ | Assignment / annotation | Updates CAMERA from '\\n&lt;sensor name="head_rgbd" type="rgbd_camera"&gt;\\n &lt;pose&gt;{offset} 0 {pitch} 0&lt;/pose&gt;\\n &lt;always_on&gt;true&lt;/always_on&gt;\\n &lt;update_rate&gt;12&lt;/update_rate&gt;\\n &lt;topic&gt;/boo…. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA |
| 58 | &lt;sensor name="head_rgbd" type="rgbd_camera"&gt; | Statement / continuation | Contributes &lt;sensor name="head_rgbd" type="rgbd_camera"&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | &lt;pose&gt;{offset} 0 {pitch} 0&lt;/pose&gt; | Statement / continuation | Contributes &lt;pose&gt;{offset} 0 {pitch} 0&lt;/pose&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | &lt;always_on&gt;true&lt;/always_on&gt; | Statement / continuation | Contributes &lt;always_on&gt;true&lt;/always_on&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;update_rate&gt;12&lt;/update_rate&gt; | Statement / continuation | Contributes &lt;update_rate&gt;12&lt;/update_rate&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;topic&gt;/booster_rgbd&lt;/topic&gt; | Statement / continuation | Contributes &lt;topic&gt;/booster_rgbd&lt;/topic&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | &lt;frame_id&gt;camera_optical_frame&lt;/frame_id&gt; | Statement / continuation | Contributes &lt;frame_id&gt;camera_optical_frame&lt;/frame_id&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;camera&gt; | Statement / continuation | Contributes &lt;camera&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;horizontal_fov&gt;1.52&lt;/horizontal_fov&gt; | Statement / continuation | Contributes &lt;horizontal_fov&gt;1.52&lt;/horizontal_fov&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | &lt;image&gt;&lt;width&gt;640&lt;/width&gt;&lt;height&gt;480&lt;/height&gt;&lt;format&gt;R8G8B8&lt;/format&gt;&lt;/image&gt; | Statement / continuation | Contributes &lt;image&gt;&lt;width&gt;640&lt;/width&gt;&lt;height&gt;480&lt;/height&gt;&lt;format&gt;R8G8B8&lt;/format&gt;&lt;/image&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | &lt;clip&gt;&lt;near&gt;0.12&lt;/near&gt;&lt;far&gt;8.0&lt;/far&gt;&lt;/clip&gt; | Statement / continuation | Contributes &lt;clip&gt;&lt;near&gt;0.12&lt;/near&gt;&lt;far&gt;8.0&lt;/far&gt;&lt;/clip&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;/camera&gt; | Statement / continuation | Contributes &lt;/camera&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &lt;/sensor&gt; | Statement / continuation | Contributes &lt;/sensor&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | POSE_SERVICE = "/world/booster_rgbd/set_pose_vector" | Assignment / annotation | Updates POSE_SERVICE from '/world/booster_rgbd/set_pose_vector'. | Evaluated in module / file scope; state changes may affect later calls. | POSE_SERVICE |
| 72 | POSE_TOPIC = "/world/booster_rgbd/pose/info" | Assignment / annotation | Updates POSE_TOPIC from '/world/booster_rgbd/pose/info'. | Evaluated in module / file scope; state changes may affect later calls. | POSE_TOPIC |
| 73 | ODOM_FRAME = "t2_gazebo_odom" | Assignment / annotation | Updates ODOM_FRAME from 't2_gazebo_odom'. | Evaluated in module / file scope; state changes may affect later calls. | ODOM_FRAME |
| 74 | BASE_FRAME = "base_footprint" | Assignment / annotation | Updates BASE_FRAME from 'base_footprint'. | Evaluated in module / file scope; state changes may affect later calls. | BASE_FRAME |
| 75 | GAZEBO_GOAL_TOPIC = "/booster_t2/gazebo/walk_goal" | Assignment / annotation | Updates GAZEBO_GOAL_TOPIC from '/booster_t2/gazebo/walk_goal'. | Evaluated in module / file scope; state changes may affect later calls. | GAZEBO_GOAL_TOPIC |
| 76 | FEEDS = { | Assignment / annotation | Updates FEEDS from {'/boostercamera/head/rgb': Image, '/boostercamera/head/depth': Image, '/booster_t2/gazebo/cloud': PointCloud2}. | Evaluated in module / file scope; state changes may affect later calls. | FEEDS |
| 77 | "/boostercamera/head/rgb": Image, | Statement / continuation | Contributes "/boostercamera/head/rgb": Image, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | "/boostercamera/head/depth": Image, | Statement / continuation | Contributes "/boostercamera/head/depth": Image, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | "/booster_t2/gazebo/cloud": PointCloud2, | Statement / continuation | Contributes "/booster_t2/gazebo/cloud": PointCloud2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def corridor_world(directory, controller, *, insert_desk=False, stair_rise=None, | Function definition | Binds corridor_world with arguments directory, controller, *, insert_desk=False, stair_rise=None, camera_pitch=CAMERA_PITCH, football=False . | Defines the callable during module or class initialization; body runs on invocation. | corridor_world |
| 84 | camera_pitch=CAMERA_PITCH, football=False): | Statement / continuation | Contributes camera_pitch=CAMERA_PITCH, football=False): to the surrounding expression, declaration or configuration. | Interpreted in corridor_world; effects depend on adjacent lines. | Enclosing construct |
| 85 | tree = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf") | Assignment / annotation | Updates tree from ET.parse(SLAM / 'worlds/booster_rgbd_corridor.sdf'). | Evaluated in corridor_world; state changes may affect later calls. | tree |
| 86 | world = tree.find("world") | Assignment / annotation | Updates world from tree.find('world'). | Evaluated in corridor_world; state changes may affect later calls. | world |
| 87 | world.remove(next(item for item in world.findall("include") | Function or method call | Applies world.remove to next((item for item in world.findall('include') if item.findtext('name') == 'booster_rgbd_rig')). | Runs when corridor_world reaches the expression. | world.remove |
| 88 | if item.findtext("name") == "booster_rgbd_rig")) | Function or method call | Applies item.findtext to 'name'. | Runs when corridor_world reaches the expression. | item.findtext |
| 89 | if stair_rise is not None: | Conditional | Checks stair_rise is not None. | Only the matching branch executes in corridor_world. | Branch body |
| 90 | cut_floor(world) | Function or method call | Applies cut_floor to world. | Runs when corridor_world reaches the expression. | cut_floor |
| 91 | world.append(staircase_model(stair_rise)) | Function or method call | Applies world.append to staircase_model(stair_rise). | Runs when corridor_world reaches the expression. | world.append |
| 92 | if insert_desk: | Conditional | Checks insert_desk. | Only the matching branch executes in corridor_world. | Branch body |
| 93 | desk = ET.SubElement(world, "model", name=DESK_NAME) | Assignment / annotation | Updates desk from ET.SubElement(world, 'model', name=DESK_NAME). | Evaluated in corridor_world; state changes may affect later calls. | desk |
| 94 | ET.SubElement(desk, "static").text = "true" | Assignment / annotation | Updates ET.SubElement(desk, 'static').text from 'true'. | Evaluated in corridor_world; state changes may affect later calls. | ET.SubElement(desk, 'static').text |
| 95 | ET.SubElement(desk, "pose").text = " ".join(map(str, (*DESK_HIDDEN, 0, 0, 0))) | Assignment / annotation | Updates ET.SubElement(desk, 'pose').text from ' '.join(map(str, (*DESK_HIDDEN, 0, 0, 0))). | Evaluated in corridor_world; state changes may affect later calls. | ET.SubElement(desk, 'pose').text |
| 96 | link = ET.SubElement(desk, "link", name="desk") | Assignment / annotation | Updates link from ET.SubElement(desk, 'link', name='desk'). | Evaluated in corridor_world; state changes may affect later calls. | link |
| 97 | for tag in ("collision", "visual"): | Iteration | Binds tag for members of ('collision', 'visual'). | Repeats the enclosed operations in corridor_world. | Loop body |
| 98 | element = ET.SubElement(link, tag, name=tag) | Assignment / annotation | Updates element from ET.SubElement(link, tag, name=tag). | Evaluated in corridor_world; state changes may affect later calls. | element |
| 99 | box = ET.SubElement(ET.SubElement(element, "geometry"), "box") | Assignment / annotation | Updates box from ET.SubElement(ET.SubElement(element, 'geometry'), 'box'). | Evaluated in corridor_world; state changes may affect later calls. | box |
| 100 | ET.SubElement(box, "size").text = " ".join(map(str, DESK_SIZE)) | Assignment / annotation | Updates ET.SubElement(box, 'size').text from ' '.join(map(str, DESK_SIZE)). | Evaluated in corridor_world; state changes may affect later calls. | ET.SubElement(box, 'size').text |
| 101 | material = ET.SubElement(link.find("visual"), "material") | Assignment / annotation | Updates material from ET.SubElement(link.find('visual'), 'material'). | Evaluated in corridor_world; state changes may affect later calls. | material |
| 102 | ET.SubElement(material, "ambient").text = "0.84 0.39 0.10 1" | Assignment / annotation | Updates ET.SubElement(material, 'ambient').text from '0.84 0.39 0.10 1'. | Evaluated in corridor_world; state changes may affect later calls. | ET.SubElement(material, 'ambient').text |
| 103 | ET.SubElement(material, "diffuse").text = "0.84 0.39 0.10 1" | Assignment / annotation | Updates ET.SubElement(material, 'diffuse').text from '0.84 0.39 0.10 1'. | Evaluated in corridor_world; state changes may affect later calls. | ET.SubElement(material, 'diffuse').text |
| 104 | # MuJoCo owns contact dynamics. A batched pose command moves the matching | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | # Gazebo link visuals and their head sensor together. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | pickup = SimulatedPickup(controller, split_football(world)) if football else None | Assignment / annotation | Updates pickup from SimulatedPickup(controller, split_football(world)) if football else None. | Evaluated in corridor_world; state changes may affect later calls. | pickup |
| 107 | source = gazebo_model(directory, standing_preview=False, revo2=football) | Assignment / annotation | Updates source from gazebo_model(directory, standing_preview=False, revo2=football). | Evaluated in corridor_world; state changes may affect later calls. | source |
| 108 | state = pickup.data if pickup is not None else controller.mj_data | Assignment / annotation | Updates state from pickup.data if pickup is not None else controller.mj_data. | Evaluated in corridor_world; state changes may affect later calls. | state |
| 109 | names = [] | Assignment / annotation | Updates names from []. | Evaluated in corridor_world; state changes may affect later calls. | names |
| 110 | for link in source.findall("link"): | Iteration | Binds link for members of source.findall('link'). | Repeats the enclosed operations in corridor_world. | Loop body |
| 111 | name = link.attrib["name"] | Assignment / annotation | Updates name from link.attrib['name']. | Evaluated in corridor_world; state changes may affect later calls. | name |
| 112 | visuals = link.findall("visual") | Assignment / annotation | Updates visuals from link.findall('visual'). | Evaluated in corridor_world; state changes may affect later calls. | visuals |
| 113 | if not visuals: | Conditional | Checks not visuals. | Only the matching branch executes in corridor_world. | Branch body |
| 114 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in corridor_world; effects depend on adjacent lines. | Enclosing construct |
| 115 | body = state.body(name) | Assignment / annotation | Updates body from state.body(name). | Evaluated in corridor_world; state changes may affect later calls. | body |
| 116 | q = body.xquat | Assignment / annotation | Updates q from body.xquat. | Evaluated in corridor_world; state changes may affect later calls. | q |
| 117 | # Preserve each link's local visual offsets from the original Gazebo model. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | model = ET.SubElement(world, "model", name=f"t2_{name}") | Assignment / annotation | Updates model from ET.SubElement(world, 'model', name=f't2_{name}'). | Evaluated in corridor_world; state changes may affect later calls. | model |
| 119 | ET.SubElement(model, "static").text = "true" | Assignment / annotation | Updates ET.SubElement(model, 'static').text from 'true'. | Evaluated in corridor_world; state changes may affect later calls. | ET.SubElement(model, 'static').text |
| 120 | # SDFormat's quat_xyzw pose uses the same rotation as the pose service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | ET.SubElement(model, "pose", rotation_format="quat_xyzw").text = " ".join( | Assignment / annotation | Updates ET.SubElement(model, 'pose', rotation_format='quat_xyzw').text from ' '.join(map(str, (*body.xpos, q[1], q[2], q[3], q[0]))). | Evaluated in corridor_world; state changes may affect later calls. | ET.SubElement(model, 'pose', rotation_format='quat_xyzw').text |
| 122 | map(str, (*body.xpos, q[1], q[2], q[3], q[0])) | Function or method call | Applies map to str, (*body.xpos, q[1], q[2], q[3], q[0]). | Runs when corridor_world reaches the expression. | map |
| 123 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | render_link = ET.SubElement(model, "link", name=name) | Assignment / annotation | Updates render_link from ET.SubElement(model, 'link', name=name). | Evaluated in corridor_world; state changes may affect later calls. | render_link |
| 125 | render_link.extend(visuals) | Function or method call | Applies render_link.extend to visuals. | Runs when corridor_world reaches the expression. | render_link.extend |
| 126 | if name == "head_pitch_link": | Conditional | Checks name == 'head_pitch_link'. | Only the matching branch executes in corridor_world. | Branch body |
| 127 | render_link.append(ET.fromstring(CAMERA.format( | Function or method call | Applies render_link.append to ET.fromstring(CAMERA.format(offset=' '.join(map(str, CAMERA_OFFSET)), pitch=camera_pitch)). | Runs when corridor_world reaches the expression. | render_link.append |
| 128 | offset=" ".join(map(str, CAMERA_OFFSET)), pitch=camera_pitch, | Function or method call | Applies ' '.join to map(str, CAMERA_OFFSET). | Runs when corridor_world reaches the expression. | ' '.join |
| 129 | ))) | Statement / continuation | Contributes ))) to the surrounding expression, declaration or configuration. | Interpreted in corridor_world; effects depend on adjacent lines. | Enclosing construct |
| 130 | names.append(name) | Function or method call | Applies names.append to name. | Runs when corridor_world reaches the expression. | names.append |
| 131 | if "head_pitch_link" not in names: | Conditional | Checks 'head_pitch_link' not in names. | Only the matching branch executes in corridor_world. | Branch body |
| 132 | raise RuntimeError("The T2 model has no head pitch link for the RGB-D camera.") | Exception | Raises RuntimeError('The T2 model has no head pitch link for the RGB-D camera.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 133 | path = directory / "corridor_walk.sdf" | Assignment / annotation | Updates path from directory / 'corridor_walk.sdf'. | Evaluated in corridor_world; state changes may affect later calls. | path |
| 134 | tree.write(path, encoding="utf-8", xml_declaration=True) | Function or method call | Applies tree.write to path. | Runs when corridor_world reaches the expression. | tree.write |
| 135 | return path, names, pickup | Return | Exits with (path, names, pickup). | Control and any result return to the caller. | Caller |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def stop_process(process): | Function definition | Binds stop_process with arguments process . | Defines the callable during module or class initialization; body runs on invocation. | stop_process |
| 139 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in stop_process; effects depend on adjacent lines. | Enclosing construct |
| 140 | if process.poll() is None: | Conditional | Checks process.poll() is None. | Only the matching branch executes in stop_process. | Branch body |
| 141 | process.send_signal(signal.SIGINT) | Function or method call | Applies process.send_signal to signal.SIGINT. | Runs when stop_process reaches the expression. | process.send_signal |
| 142 | process.wait(timeout=10) | Function or method call | Applies process.wait to the configured arguments. | Runs when stop_process reaches the expression. | process.wait |
| 143 | except subprocess.TimeoutExpired: | Statement / continuation | Contributes except subprocess.TimeoutExpired: to the surrounding expression, declaration or configuration. | Interpreted in stop_process; effects depend on adjacent lines. | Enclosing construct |
| 144 | os.killpg(process.pid, signal.SIGKILL) | Function or method call | Applies os.killpg to process.pid, signal.SIGKILL. | Runs when stop_process reaches the expression. | os.killpg |
| 145 | process.wait() | Function or method call | Applies process.wait to the configured arguments. | Runs when stop_process reaches the expression. | process.wait |
| 146 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in stop_process; effects depend on adjacent lines. | Enclosing construct |
| 147 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in stop_process; effects depend on adjacent lines. | Enclosing construct |
| 148 | # Ruby and ros2 run can exit before their own children. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | os.killpg(process.pid, signal.SIGTERM) | Function or method call | Applies os.killpg to process.pid, signal.SIGTERM. | Runs when stop_process reaches the expression. | os.killpg |
| 150 | except ProcessLookupError: | Statement / continuation | Contributes except ProcessLookupError: to the surrounding expression, declaration or configuration. | Interpreted in stop_process; effects depend on adjacent lines. | Enclosing construct |
| 151 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | def start_process(stack, command): | Function definition | Binds start_process with arguments stack, command . | Defines the callable during module or class initialization; body runs on invocation. | start_process |
| 155 | process = subprocess.Popen(command, start_new_session=True) | API call | Invokes subprocess.Popen with the resolved arguments. | command, start_new_session=True. Runs in start_process. | subprocess.Popen |
| 156 | stack.callback(stop_process, process) | Function or method call | Applies stack.callback to stop_process, process. | Runs when start_process reaches the expression. | stack.callback |
| 157 | return process | Return | Exits with process. | Control and any result return to the caller. | Caller |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | def sync_poses(node, controller, names, timeout=1500, *, pickup=None): | Function definition | Binds sync_poses with arguments node, controller, names, timeout=1500, *, pickup=None . | Defines the callable during module or class initialization; body runs on invocation. | sync_poses |
| 161 | poses = Pose_V() | Assignment / annotation | Updates poses from Pose_V(). | Evaluated in sync_poses; state changes may affect later calls. | poses |
| 162 | if pickup is not None: | Conditional | Checks pickup is not None. | Only the matching branch executes in sync_poses. | Branch body |
| 163 | pickup.update() | Function or method call | Applies pickup.update to the configured arguments. | Runs when sync_poses reaches the expression. | pickup.update |
| 164 | ball = poses.pose.add(name=BALL_MODEL) | Assignment / annotation | Updates ball from poses.pose.add(name=BALL_MODEL). | Evaluated in sync_poses; state changes may affect later calls. | ball |
| 165 | ball.position.x, ball.position.y, ball.position.z = pickup.ball | Assignment / annotation | Updates (ball.position.x, ball.position.y, ball.position.z) from pickup.ball. | Evaluated in sync_poses; state changes may affect later calls. | (ball.position.x, ball.position.y, ball.position.z) |
| 166 | ball.orientation.w = 1.0 | Assignment / annotation | Updates ball.orientation.w from 1.0. | Evaluated in sync_poses; state changes may affect later calls. | ball.orientation.w |
| 167 | state = pickup.data if pickup is not None else controller.mj_data | Assignment / annotation | Updates state from pickup.data if pickup is not None else controller.mj_data. | Evaluated in sync_poses; state changes may affect later calls. | state |
| 168 | for name in names: | Iteration | Binds name for members of names. | Repeats the enclosed operations in sync_poses. | Loop body |
| 169 | body = state.body(name) | Assignment / annotation | Updates body from state.body(name). | Evaluated in sync_poses; state changes may affect later calls. | body |
| 170 | p = poses.pose.add(name=f"t2_{name}") | Assignment / annotation | Updates p from poses.pose.add(name=f't2_{name}'). | Evaluated in sync_poses; state changes may affect later calls. | p |
| 171 | p.position.x, p.position.y, p.position.z = body.xpos | Assignment / annotation | Updates (p.position.x, p.position.y, p.position.z) from body.xpos. | Evaluated in sync_poses; state changes may affect later calls. | (p.position.x, p.position.y, p.position.z) |
| 172 | p.orientation.w, p.orientation.x, p.orientation.y, p.orientation.z = body.xquat | Assignment / annotation | Updates (p.orientation.w, p.orientation.x, p.orientation.y, p.orientation.z) from body.xquat. | Evaluated in sync_poses; state changes may affect later calls. | (p.orientation.w, p.orientation.x, p.orientation.y, p.orientation.z) |
| 173 | okay, reply = node.request(POSE_SERVICE, poses, Pose_V, Boolean, timeout) | Assignment / annotation | Updates (okay, reply) from node.request(POSE_SERVICE, poses, Pose_V, Boolean, timeout). | Evaluated in sync_poses; state changes may affect later calls. | (okay, reply) |
| 174 | return okay and reply.data | Return | Exits with okay and reply.data. | Control and any result return to the caller. | Caller |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def publish_sim_clock(stack, transport, node): | Function definition | Binds publish_sim_clock with arguments stack, transport, node . | Defines the callable during module or class initialization; body runs on invocation. | publish_sim_clock |
| 178 | topic = "/world/booster_rgbd/clock" | Assignment / annotation | Updates topic from '/world/booster_rgbd/clock'. | Evaluated in publish_sim_clock; state changes may affect later calls. | topic |
| 179 | publisher = node.create_publisher(Clock, "/clock", qos_profile_sensor_data) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Clock, '/clock', qos_profile_sensor_data. Runs in publish_sim_clock. | node.create_publisher |
| 180 | last_stamp = None | Assignment / annotation | Updates last_stamp from None. | Evaluated in publish_sim_clock; state changes may affect later calls. | last_stamp |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | def receive(message): | Function definition | Binds receive with arguments message . | Defines the callable during module or class initialization; body runs on invocation. | receive |
| 183 | nonlocal last_stamp | Statement / continuation | Contributes nonlocal last_stamp to the surrounding expression, declaration or configuration. | Interpreted in publish_sim_clock.receive; effects depend on adjacent lines. | Enclosing construct |
| 184 | if not rclpy.ok() or not message.HasField("sim"): | Conditional | Checks not rclpy.ok() or not message.HasField('sim'). | Only the matching branch executes in publish_sim_clock.receive. | Branch body |
| 185 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 186 | seconds, nanoseconds = message.sim.sec, message.sim.nsec | Assignment / annotation | Updates (seconds, nanoseconds) from (message.sim.sec, message.sim.nsec). | Evaluated in publish_sim_clock.receive; state changes may affect later calls. | (seconds, nanoseconds) |
| 187 | stamp = seconds * 1_000_000_000 + nanoseconds | Assignment / annotation | Updates stamp from seconds * 1000000000 + nanoseconds. | Evaluated in publish_sim_clock.receive; state changes may affect later calls. | stamp |
| 188 | if last_stamp is not None and 0 &lt;= stamp - last_stamp &lt; 16_000_000: | Conditional | Checks last_stamp is not None and 0 &lt;= stamp - last_stamp &lt; 16000000. | Only the matching branch executes in publish_sim_clock.receive. | Branch body |
| 189 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 190 | last_stamp = stamp | Assignment / annotation | Updates last_stamp from stamp. | Evaluated in publish_sim_clock.receive; state changes may affect later calls. | last_stamp |
| 191 | publisher.publish(Clock(clock=Time(sec=seconds, nanosec=nanoseconds))) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Clock(clock=Time(sec=seconds, nanosec=nanoseconds)). Runs in publish_sim_clock.receive. | publisher.publish |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | if not transport.subscribe(GazeboClock, topic, receive): | Conditional | Checks not transport.subscribe(GazeboClock, topic, receive). | Only the matching branch executes in publish_sim_clock. | Branch body |
| 194 | raise RuntimeError("Could not subscribe to the Gazebo simulation clock.") | Exception | Raises RuntimeError('Could not subscribe to the Gazebo simulation clock.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 195 | stack.callback(transport.unsubscribe, topic) | Function or method call | Applies stack.callback to transport.unsubscribe, topic. | Runs when publish_sim_clock reaches the expression. | stack.callback |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | def publish_camera_transforms(stack, transport, node, camera_pitch=CAMERA_PITCH): | Function definition | Binds publish_camera_transforms with arguments stack, transport, node, camera_pitch=CAMERA_PITCH . | Defines the callable during module or class initialization; body runs on invocation. | publish_camera_transforms |
| 199 | broadcaster = TransformBroadcaster(node) | Dynamic TF setup | Creates a TF broadcaster. A separate send call transmits transforms. | node. Runs in publish_camera_transforms. | TransformBroadcaster |
| 200 | mount = Rotation.from_euler("y", camera_pitch) | Assignment / annotation | Updates mount from Rotation.from_euler('y', camera_pitch). | Evaluated in publish_camera_transforms; state changes may affect later calls. | mount |
| 201 | last_stamp = None | Assignment / annotation | Updates last_stamp from None. | Evaluated in publish_camera_transforms; state changes may affect later calls. | last_stamp |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | def pose(p): | Function definition | Binds pose with arguments p . | Defines the callable during module or class initialization; body runs on invocation. | pose |
| 204 | xyz = p.position | Assignment / annotation | Updates xyz from p.position. | Evaluated in publish_camera_transforms.pose; state changes may affect later calls. | xyz |
| 205 | q = p.orientation | Assignment / annotation | Updates q from p.orientation. | Evaluated in publish_camera_transforms.pose; state changes may affect later calls. | q |
| 206 | return np.array((xyz.x, xyz.y, xyz.z)), Rotation.from_quat((q.x, q.y, q.z, q.w)) | Return | Exits with (np.array((xyz.x, xyz.y, xyz.z)), Rotation.from_quat((q.x, q.y, q.z, q.w))). | Control and any result return to the caller. | Caller |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | def transform(stamp, parent, child, xyz, rotation): | Function definition | Binds transform with arguments stamp, parent, child, xyz, rotation . | Defines the callable during module or class initialization; body runs on invocation. | transform |
| 209 | msg = TransformStamped() | Assignment / annotation | Updates msg from TransformStamped(). | Evaluated in publish_camera_transforms.transform; state changes may affect later calls. | msg |
| 210 | msg.header.stamp = stamp | Assignment / annotation | Updates msg.header.stamp from stamp. | Evaluated in publish_camera_transforms.transform; state changes may affect later calls. | msg.header.stamp |
| 211 | msg.header.frame_id = parent | Assignment / annotation | Updates msg.header.frame_id from parent. | Evaluated in publish_camera_transforms.transform; state changes may affect later calls. | msg.header.frame_id |
| 212 | msg.child_frame_id = child | Assignment / annotation | Updates msg.child_frame_id from child. | Evaluated in publish_camera_transforms.transform; state changes may affect later calls. | msg.child_frame_id |
| 213 | msg.transform.translation.x, msg.transform.translation.y, msg.transform.translation.z = xyz | Assignment / annotation | Updates (msg.transform.translation.x, msg.transform.translation.y, msg.transform.translation.z) from xyz. | Evaluated in publish_camera_transforms.transform; state changes may affect later calls. | (msg.transform.translation.x, msg.transform.translation.y, msg.transform.translation.z) |
| 214 | q = msg.transform.rotation | Assignment / annotation | Updates q from msg.transform.rotation. | Evaluated in publish_camera_transforms.transform; state changes may affect later calls. | q |
| 215 | q.x, q.y, q.z, q.w = rotation.as_quat() | Assignment / annotation | Updates (q.x, q.y, q.z, q.w) from rotation.as_quat(). | Evaluated in publish_camera_transforms.transform; state changes may affect later calls. | (q.x, q.y, q.z, q.w) |
| 216 | return msg | Return | Exits with msg. | Control and any result return to the caller. | Caller |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | def receive(poses): | Function definition | Binds receive with arguments poses . | Defines the callable during module or class initialization; body runs on invocation. | receive |
| 219 | nonlocal last_stamp | Statement / continuation | Contributes nonlocal last_stamp to the surrounding expression, declaration or configuration. | Interpreted in publish_camera_transforms.receive; effects depend on adjacent lines. | Enclosing construct |
| 220 | if not rclpy.ok() or not poses.header.HasField("stamp"): | Conditional | Checks not rclpy.ok() or not poses.header.HasField('stamp'). | Only the matching branch executes in publish_camera_transforms.receive. | Branch body |
| 221 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 222 | sim_time = poses.header.stamp | Assignment / annotation | Updates sim_time from poses.header.stamp. | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | sim_time |
| 223 | stamp_ns = sim_time.sec * 1_000_000_000 + sim_time.nsec | Assignment / annotation | Updates stamp_ns from sim_time.sec * 1000000000 + sim_time.nsec. | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | stamp_ns |
| 224 | if last_stamp is not None and 0 &lt;= stamp_ns - last_stamp &lt; 20_000_000: | Conditional | Checks last_stamp is not None and 0 &lt;= stamp_ns - last_stamp &lt; 20000000. | Only the matching branch executes in publish_camera_transforms.receive. | Branch body |
| 225 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 226 | links = {p.name: p for p in poses.pose if p.name in ("t2_trunk", "t2_head_pitch_link")} | Assignment / annotation | Updates links from {p.name: p for p in poses.pose if p.name in ('t2_trunk', 't2_head_pitch_link')}. | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | links |
| 227 | if len(links) != 2: | Conditional | Checks len(links) != 2. | Only the matching branch executes in publish_camera_transforms.receive. | Branch body |
| 228 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 229 | last_stamp = stamp_ns | Assignment / annotation | Updates last_stamp from stamp_ns. | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | last_stamp |
| 230 | base_xyz, trunk_rotation = pose(links["t2_trunk"]) | Assignment / annotation | Updates (base_xyz, trunk_rotation) from pose(links['t2_trunk']). | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | (base_xyz, trunk_rotation) |
| 231 | head_xyz, head_rotation = pose(links["t2_head_pitch_link"]) | Assignment / annotation | Updates (head_xyz, head_rotation) from pose(links['t2_head_pitch_link']). | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | (head_xyz, head_rotation) |
| 232 | forward = trunk_rotation.apply((1, 0, 0)) | Assignment / annotation | Updates forward from trunk_rotation.apply((1, 0, 0)). | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | forward |
| 233 | base_rotation = Rotation.from_euler("z", np.arctan2(forward[1], forward[0])) | Assignment / annotation | Updates base_rotation from Rotation.from_euler('z', np.arctan2(forward[1], forward[0])). | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | base_rotation |
| 234 | base_xyz[2] = 0.0 | Assignment / annotation | Updates base_xyz[2] from 0.0. | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | base_xyz[2] |
| 235 | camera_xyz = head_xyz + head_rotation.apply(CAMERA_OFFSET) | Assignment / annotation | Updates camera_xyz from head_xyz + head_rotation.apply(CAMERA_OFFSET). | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | camera_xyz |
| 236 | world_to_base = base_rotation.inv() | Assignment / annotation | Updates world_to_base from base_rotation.inv(). | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | world_to_base |
| 237 | stamp = Time(sec=sim_time.sec, nanosec=sim_time.nsec) | Assignment / annotation | Updates stamp from Time(sec=sim_time.sec, nanosec=sim_time.nsec). | Evaluated in publish_camera_transforms.receive; state changes may affect later calls. | stamp |
| 238 | # Use Gazebo timestamps so the transforms and images share a clock. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 239 | # Keep the footprint level while preserving the walking camera's full pose. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 240 | broadcaster.sendTransform([ | Function or method call | Applies broadcaster.sendTransform to [transform(stamp, ODOM_FRAME, BASE_FRAME, base_xyz, base_rotation), transform(stamp, BASE_FRAME, 'camera_link', world_to_base.apply(camera_xyz -…. | Runs when publish_camera_transforms.receive reaches the expression. | broadcaster.sendTransform |
| 241 | transform(stamp, ODOM_FRAME, BASE_FRAME, base_xyz, base_rotation), | Function or method call | Applies transform to stamp, ODOM_FRAME, BASE_FRAME, base_xyz, base_rotation. | Runs when publish_camera_transforms.receive reaches the expression. | transform |
| 242 | transform(stamp, BASE_FRAME, "camera_link", | Function or method call | Applies transform to stamp, BASE_FRAME, 'camera_link', world_to_base.apply(camera_xyz - base_xyz), world_to_base * head_rotation * mount. | Runs when publish_camera_transforms.receive reaches the expression. | transform |
| 243 | world_to_base.apply(camera_xyz - base_xyz), | Function or method call | Applies world_to_base.apply to camera_xyz - base_xyz. | Runs when publish_camera_transforms.receive reaches the expression. | world_to_base.apply |
| 244 | world_to_base * head_rotation * mount), | Statement / continuation | Contributes world_to_base * head_rotation * mount), to the surrounding expression, declaration or configuration. | Interpreted in publish_camera_transforms.receive; effects depend on adjacent lines. | Enclosing construct |
| 245 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in publish_camera_transforms.receive; effects depend on adjacent lines. | Enclosing construct |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | if not transport.subscribe(Pose_V, POSE_TOPIC, receive): | Conditional | Checks not transport.subscribe(Pose_V, POSE_TOPIC, receive). | Only the matching branch executes in publish_camera_transforms. | Branch body |
| 248 | raise RuntimeError(f"Could not subscribe to {POSE_TOPIC}.") | Exception | Raises RuntimeError(f'Could not subscribe to {POSE_TOPIC}.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 249 | stack.callback(transport.unsubscribe, POSE_TOPIC) | Function or method call | Applies stack.callback to transport.unsubscribe, POSE_TOPIC. | Runs when publish_camera_transforms reaches the expression. | stack.callback |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | def camera_feeds(stack, navigation, *, goal_only=False): | Function definition | Binds camera_feeds with arguments stack, navigation, *, goal_only=False . | Defines the callable during module or class initialization; body runs on invocation. | camera_feeds |
| 253 | # Let Ctrl+C unwind the stack so RTAB-Map stops while TF is still available. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | stack.enter_context(rclpy.init(args=[], signal_handler_options=SignalHandlerOptions.SIGTERM)) | Function or method call | Applies stack.enter_context to rclpy.init(args=[], signal_handler_options=SignalHandlerOptions.SIGTERM). | Runs when camera_feeds reaches the expression. | stack.enter_context |
| 255 | node = rclpy.create_node("t2_gazebo_camera", parameter_overrides=[Parameter("use_sim_time", value=True)]) | API call | Invokes rclpy.create_node with the resolved arguments. | 't2_gazebo_camera', parameter_overrides=[Parameter('use_sim_time', value=True)]. Runs in camera_feeds. | rclpy.create_node |
| 256 | stack.callback(node.destroy_node) | Function or method call | Applies stack.callback to node.destroy_node. | Runs when camera_feeds reaches the expression. | stack.callback |
| 257 | explorer = FrontierExplorer(node, goal_only=goal_only) if navigation else None | Assignment / annotation | Updates explorer from FrontierExplorer(node, goal_only=goal_only) if navigation else None. | Evaluated in camera_feeds; state changes may affect later calls. | explorer |
| 258 | map_topic = "/rtabmap/map" | Assignment / annotation | Updates map_topic from '/rtabmap/map'. | Evaluated in camera_feeds; state changes may affect later calls. | map_topic |
| 259 | pending = {*FEEDS, map_topic} | Assignment / annotation | Updates pending from {*FEEDS, map_topic}. | Evaluated in camera_feeds; state changes may affect later calls. | pending |
| 260 | depth_view = node.create_publisher(Image, "/booster_t2/gazebo/depth_view", qos_profile_sensor_data) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, '/booster_t2/gazebo/depth_view', qos_profile_sensor_data. Runs in camera_feeds. | node.create_publisher |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | def receiver(topic): | Function definition | Binds receiver with arguments topic . | Defines the callable during module or class initialization; body runs on invocation. | receiver |
| 263 | def on_message(msg): | Function definition | Binds on_message with arguments msg . | Defines the callable during module or class initialization; body runs on invocation. | on_message |
| 264 | if msg.header.frame_id != "camera_optical_frame" or not msg.data: | Conditional | Checks msg.header.frame_id != 'camera_optical_frame' or not msg.data. | Only the matching branch executes in camera_feeds.receiver.on_message. | Branch body |
| 265 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 266 | pending.discard(topic) | Function or method call | Applies pending.discard to topic. | Runs when camera_feeds.receiver.on_message reaches the expression. | pending.discard |
| 267 | if explorer is not None and topic == "/booster_t2/gazebo/cloud": | Conditional | Checks explorer is not None and topic == '/booster_t2/gazebo/cloud'. | Only the matching branch executes in camera_feeds.receiver.on_message. | Branch body |
| 268 | explorer.receive_cloud(msg) | Function or method call | Applies explorer.receive_cloud to msg. | Runs when camera_feeds.receiver.on_message reaches the expression. | explorer.receive_cloud |
| 269 | if topic.endswith("/depth") and msg.encoding == "32FC1": | Conditional | Checks topic.endswith('/depth') and msg.encoding == '32FC1'. | Only the matching branch executes in camera_feeds.receiver.on_message. | Branch body |
| 270 | depth = np.ndarray( | Assignment / annotation | Updates depth from np.ndarray((msg.height, msg.width), dtype='&gt;f4' if msg.is_bigendian else '&lt;f4', buffer=msg.data, strides=(msg.step, 4)). | Evaluated in camera_feeds.receiver.on_message; state changes may affect later calls. | depth |
| 271 | (msg.height, msg.width), dtype="&gt;f4" if msg.is_bigendian else "&lt;f4", | Statement / continuation | Contributes (msg.height, msg.width), dtype="&gt;f4" if msg.is_bigendian else "&lt;f4", to the surrounding expression, declaration or configuration. | Interpreted in camera_feeds.receiver.on_message; effects depend on adjacent lines. | Enclosing construct |
| 272 | buffer=msg.data, strides=(msg.step, 4), | Statement / continuation | Contributes buffer=msg.data, strides=(msg.step, 4), to the surrounding expression, declaration or configuration. | Interpreted in camera_feeds.receiver.on_message; effects depend on adjacent lines. | Enclosing construct |
| 273 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | # Out-of-range Gazebo pixels contain infinities. RViz gets a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | # bounded grayscale preview, while processing uses raw depth. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 | valid = np.isfinite(depth) & (depth &gt; 0) | Assignment / annotation | Updates valid from np.isfinite(depth) & (depth &gt; 0). | Evaluated in camera_feeds.receiver.on_message; state changes may affect later calls. | valid |
| 277 | gray = np.zeros(depth.shape, dtype=np.uint8) | Assignment / annotation | Updates gray from np.zeros(depth.shape, dtype=np.uint8). | Evaluated in camera_feeds.receiver.on_message; state changes may affect later calls. | gray |
| 278 | gray[valid] = np.clip(255 * (1 - depth[valid] / 8.0), 1, 255) | Assignment / annotation | Updates gray[valid] from np.clip(255 * (1 - depth[valid] / 8.0), 1, 255). | Evaluated in camera_feeds.receiver.on_message; state changes may affect later calls. | gray[valid] |
| 279 | view = Image(header=msg.header, width=msg.width, height=msg.height, | Assignment / annotation | Updates view from Image(header=msg.header, width=msg.width, height=msg.height, encoding='mono8', step=msg.width, data=gray.tobytes()). | Evaluated in camera_feeds.receiver.on_message; state changes may affect later calls. | view |
| 280 | encoding="mono8", step=msg.width, data=gray.tobytes()) | Function or method call | Applies gray.tobytes to the configured arguments. | Runs when camera_feeds.receiver.on_message reaches the expression. | gray.tobytes |
| 281 | depth_view.publish(view) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | view. Runs in camera_feeds.receiver.on_message. | depth_view.publish |
| 282 | return on_message | Return | Exits with on_message. | Control and any result return to the caller. | Caller |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | for topic, message_type in FEEDS.items(): | Iteration | Binds (topic, message_type) for members of FEEDS.items(). | Repeats the enclosed operations in camera_feeds. | Loop body |
| 285 | node.create_subscription(message_type, topic, receiver(topic), qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | message_type, topic, receiver(topic), qos_profile_sensor_data. Runs in camera_feeds. | node.create_subscription |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | def map_received(msg): | Function definition | Binds map_received with arguments msg . | Defines the callable during module or class initialization; body runs on invocation. | map_received |
| 288 | if msg.header.frame_id == "map" and msg.data: | Conditional | Checks msg.header.frame_id == 'map' and msg.data. | Only the matching branch executes in camera_feeds.map_received. | Branch body |
| 289 | pending.discard(map_topic) | Function or method call | Applies pending.discard to map_topic. | Runs when camera_feeds.map_received reaches the expression. | pending.discard |
| 290 | if explorer is not None and not (explorer.goal_only and explorer.goals_enabled): | Conditional | Checks explorer is not None and (not (explorer.goal_only and explorer.goals_enabled)). | Only the matching branch executes in camera_feeds.map_received. | Branch body |
| 291 | explorer.map = msg | Assignment / annotation | Updates explorer.map from msg. | Evaluated in camera_feeds.map_received; state changes may affect later calls. | explorer.map |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | # Wait for the initial grid before walking and keep it updating in headless mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 294 | node.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | OccupancyGrid, map_topic, map_received, QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL). Runs in camera_feeds. | node.create_subscription |
| 295 | OccupancyGrid, map_topic, map_received, | Statement / continuation | Contributes OccupancyGrid, map_topic, map_received, to the surrounding expression, declaration or configuration. | Interpreted in camera_feeds; effects depend on adjacent lines. | Enclosing construct |
| 296 | QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL), | Function or method call | Applies QoSProfile to the configured arguments. | Runs when camera_feeds reaches the expression. | QoSProfile |
| 297 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | return node, pending, explorer | Return | Exits with (node, pending, explorer). | Control and any result return to the caller. | Caller |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | def walk(node, controller, names, server, mapping, camera, pending, windows, explorer, insert_desk, tasks, | Function definition | Binds walk with arguments node, controller, names, server, mapping, camera, pending, windows, explorer, insert_desk, tasks, survey_first, stairs=None, stee… . | Defines the callable during module or class initialization; body runs on invocation. | walk |
| 302 | survey_first, stairs=None, steep_preview=None, gazebo_goals=None, landmarks=None, pickup=None, dashboard_state=None, control=None): | Statement / continuation | Contributes survey_first, stairs=None, steep_preview=None, gazebo_goals=None, landmarks=None, pickup=None, dashboard_state=None, control=None): to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 303 | deadline = time.monotonic() + 25 | Assignment / annotation | Updates deadline from time.monotonic() + 25. | Evaluated in walk; state changes may affect later calls. | deadline |
| 304 | while not sync_poses(node, controller, names, pickup=pickup): | Conditional loop | Repeats while not sync_poses(node, controller, names, pickup=pickup) is true. | Runs until the guard changes or control exits. | Loop body |
| 305 | if server.poll() is not None or time.monotonic() &gt;= deadline: | Conditional | Checks server.poll() is not None or time.monotonic() &gt;= deadline. | Only the matching branch executes in walk. | Branch body |
| 306 | raise RuntimeError("Gazebo did not accept the T2 pose updates.") | Exception | Raises RuntimeError('Gazebo did not accept the T2 pose updates.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 307 | deadline = time.monotonic() + 55 | Assignment / annotation | Updates deadline from time.monotonic() + 55. | Evaluated in walk; state changes may affect later calls. | deadline |
| 308 | while pending and rclpy.ok() and time.monotonic() &lt; deadline: | Conditional loop | Repeats while pending and rclpy.ok() and (time.monotonic() &lt; deadline) is true. | Runs until the guard changes or control exits. | Loop body |
| 309 | if dashboard_state: | Conditional | Checks dashboard_state. | Only the matching branch executes in walk. | Branch body |
| 310 | dashboard_state.publish(controller.mj_data, "Waiting for RGB-D and the first map") | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | controller.mj_data, 'Waiting for RGB-D and the first map'. Runs in walk. | dashboard_state.publish |
| 311 | if mapping.poll() is not None: | Conditional | Checks mapping.poll() is not None. | Only the matching branch executes in walk. | Branch body |
| 312 | raise RuntimeError("RTAB-Map exited before publishing the initial map.") | Exception | Raises RuntimeError('RTAB-Map exited before publishing the initial map.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 313 | rclpy.spin_once(camera, timeout_sec=0.2) | API call | Invokes rclpy.spin_once with the resolved arguments. | camera, timeout_sec=0.2. Runs in walk. | rclpy.spin_once |
| 314 | if pending: | Conditional | Checks pending. | Only the matching branch executes in walk. | Branch body |
| 315 | raise RuntimeError(f"Camera or map feeds unavailable: {', '.join(sorted(pending))}") | Exception | Raises RuntimeError(f'Camera or map feeds unavailable: {', '.join(sorted(pending))}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 316 | period = controller.cfg.policy_dt if steep_preview is None else 0.08 | Assignment / annotation | Updates period from controller.cfg.policy_dt if steep_preview is None else 0.08. | Evaluated in walk; state changes may affect later calls. | period |
| 317 | click_to_walk = explorer is not None and explorer.goal_only | Assignment / annotation | Updates click_to_walk from explorer is not None and explorer.goal_only. | Evaluated in walk; state changes may affect later calls. | click_to_walk |
| 318 | if pickup is not None and explorer is not None: | Conditional | Checks pickup is not None and explorer is not None. | Only the matching branch executes in walk. | Branch body |
| 319 | explorer.grasp_geometry = pickup.grasp_geometry_in_base | Assignment / annotation | Updates explorer.grasp_geometry from pickup.grasp_geometry_in_base. | Evaluated in walk; state changes may affect later calls. | explorer.grasp_geometry |
| 320 | localization = None | Assignment / annotation | Updates localization from None. | Evaluated in walk; state changes may affect later calls. | localization |
| 321 | survey = CorridorSurvey(controller.mj_model, face_start_heading=click_to_walk) if survey_first else None | Assignment / annotation | Updates survey from CorridorSurvey(controller.mj_model, face_start_heading=click_to_walk) if survey_first else None. | Evaluated in walk; state changes may affect later calls. | survey |
| 322 | contacts = CorridorContacts(controller.mj_model) if explorer is not None else None | Assignment / annotation | Updates contacts from CorridorContacts(controller.mj_model) if explorer is not None else None. | Evaluated in walk; state changes may affect later calls. | contacts |
| 323 | obstacle = None | Assignment / annotation | Updates obstacle from None. | Evaluated in walk; state changes may affect later calls. | obstacle |
| 324 | desk_pending = insert_desk | Assignment / annotation | Updates desk_pending from insert_desk. | Evaluated in walk; state changes may affect later calls. | desk_pending |
| 325 | if steep_preview is None: | Conditional | Checks steep_preview is None. | Only the matching branch executes in walk. | Branch body |
| 326 | controller.update_state() | Function or method call | Applies controller.update_state to the configured arguments. | Runs when walk reaches the expression. | controller.update_state |
| 327 | controller.start() | Function or method call | Applies controller.start to the configured arguments. | Runs when walk reaches the expression. | controller.start |
| 328 | if steep_preview is not None: | Conditional | Checks steep_preview is not None. | Only the matching branch executes in walk. | Branch body |
| 329 | print("Starting 25 cm stair kinematic preview.", flush=True) | Function or method call | Applies print to 'Starting 25 cm stair kinematic preview.'. | Runs when walk reaches the expression. | print |
| 330 | elif stairs is not None: | Conditional | Checks stairs is not None. | Only the matching branch executes in walk. | Branch body |
| 331 | print("Waiting for RGB-D staircase recognition.", flush=True) | Function or method call | Applies print to 'Waiting for RGB-D staircase recognition.'. | Runs when walk reaches the expression. | print |
| 332 | elif survey is not None: | Conditional | Checks survey is not None. | Only the matching branch executes in walk. | Branch body |
| 333 | print(f"T2 corridor survey started with {len(survey.points)} waypoints.", flush=True) | Function or method call | Applies print to f'T2 corridor survey started with {len(survey.points)} waypoints.'. | Runs when walk reaches the expression. | print |
| 334 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 335 | print("Walking exploration started with a live RGB-D map.", flush=True) | Function or method call | Applies print to 'Walking exploration started with a live RGB-D map.'. | Runs when walk reaches the expression. | print |
| 336 | model = controller.mj_model | Assignment / annotation | Updates model from controller.mj_model. | Evaluated in walk; state changes may affect later calls. | model |
| 337 | joints = [model.joint(i) for i in range(1, model.njnt) if int(model.jnt_type[i]) in (2, 3)] | Assignment / annotation | Updates joints from [model.joint(i) for i in range(1, model.njnt) if int(model.jnt_type[i]) in (2, 3)]. | Evaluated in walk; state changes may affect later calls. | joints |
| 338 | feedback = camera.create_publisher(JointState, "/booster_t2/gazebo/joint_states", qos_profile_sensor_data) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | JointState, '/booster_t2/gazebo/joint_states', qos_profile_sensor_data. Runs in walk. | camera.create_publisher |
| 339 | frame = 0 | Assignment / annotation | Updates frame from 0. | Evaluated in walk; state changes may affect later calls. | frame |
| 340 | pose_interval = 1 if steep_preview is not None else 4 if pickup is not None else 2 | Assignment / annotation | Updates pose_interval from 1 if steep_preview is not None else 4 if pickup is not None else 2. | Evaluated in walk; state changes may affect later calls. | pose_interval |
| 341 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 342 | if control is not None and control.poll(): | Conditional | Checks control is not None and control.poll(). | Only the matching branch executes in walk. | Branch body |
| 343 | explorer.clear_path() | Function or method call | Applies explorer.clear_path to the configured arguments. | Runs when walk reaches the expression. | explorer.clear_path |
| 344 | explorer.plan_at = 0.0 | Assignment / annotation | Updates explorer.plan_at from 0.0. | Evaluated in walk; state changes may affect later calls. | explorer.plan_at |
| 345 | manual = control is not None and not control.automatic | Assignment / annotation | Updates manual from control is not None and (not control.automatic). | Evaluated in walk; state changes may affect later calls. | manual |
| 346 | if manual and tasks is not None: | Conditional | Checks manual and tasks is not None. | Only the matching branch executes in walk. | Branch body |
| 347 | tasks.manual_status() | Function or method call | Applies tasks.manual_status to the configured arguments. | Runs when walk reaches the expression. | tasks.manual_status |
| 348 | if steep_preview is not None and steep_preview.done: | Conditional | Checks steep_preview is not None and steep_preview.done. | Only the matching branch executes in walk. | Branch body |
| 349 | if not sync_poses(node, controller, names): | Conditional | Checks not sync_poses(node, controller, names). | Only the matching branch executes in walk. | Branch body |
| 350 | raise RuntimeError("Gazebo did not accept the final stair preview pose.") | Exception | Raises RuntimeError('Gazebo did not accept the final stair preview pose.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 351 | print("25 cm stair preview complete. T2 is standing on the far floor.", flush=True) | Function or method call | Applies print to '25 cm stair preview complete. T2 is standing on the far floor.'. | Runs when walk reaches the expression. | print |
| 352 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 353 | if gazebo_goals and not manual: | Conditional | Checks gazebo_goals and (not manual). | Only the matching branch executes in walk. | Branch body |
| 354 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 355 | world = explorer.tf.lookup_transform("map", ODOM_FRAME, RosTime()).transform | Assignment / annotation | Updates world from explorer.tf.lookup_transform('map', ODOM_FRAME, RosTime()).transform. | Evaluated in walk; state changes may affect later calls. | world |
| 356 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 357 | pass  # Retry once SLAM has published its map transform. | Statement / continuation | Contributes pass # Retry once SLAM has published its map transform. to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 358 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 359 | q, offset = world.rotation, world.translation | Assignment / annotation | Updates (q, offset) from (world.rotation, world.translation). | Evaluated in walk; state changes may affect later calls. | (q, offset) |
| 360 | point = gazebo_goals.popleft() | Assignment / annotation | Updates point from gazebo_goals.popleft(). | Evaluated in walk; state changes may affect later calls. | point |
| 361 | x, y, _ = (Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(point) | Assignment / annotation | Updates (x, y, _) from Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(point) + (offset.x, offset.y, offset.z). | Evaluated in walk; state changes may affect later calls. | (x, y, _) |
| 362 | + (offset.x, offset.y, offset.z)) | Statement / continuation | Contributes + (offset.x, offset.y, offset.z)) to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 363 | explorer.request_goal("map", x, y) | Function or method call | Applies explorer.request_goal to 'map', x, y. | Runs when walk reaches the expression. | explorer.request_goal |
| 364 | if stairs is not None and stairs.done: | Conditional | Checks stairs is not None and stairs.done. | Only the matching branch executes in walk. | Branch body |
| 365 | if not sync_poses(node, controller, names, pickup=pickup): | Conditional | Checks not sync_poses(node, controller, names, pickup=pickup). | Only the matching branch executes in walk. | Branch body |
| 366 | raise RuntimeError("Gazebo did not accept the final standing pose.") | Exception | Raises RuntimeError('Gazebo did not accept the final standing pose.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 367 | if stairs.can_cross: | Conditional | Checks stairs.can_cross. | Only the matching branch executes in walk. | Branch body |
| 368 | print("Stair traversal complete. T2 is standing on the far corridor floor.", flush=True) | Function or method call | Applies print to 'Stair traversal complete. T2 is standing on the far corridor floor.'. | Runs when walk reaches the expression. | print |
| 369 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 370 | if survey is not None and survey.done and not manual: | Conditional | Checks survey is not None and survey.done and (not manual). | Only the matching branch executes in walk. | Branch body |
| 371 | if explorer is None: | Conditional | Checks explorer is None. | Only the matching branch executes in walk. | Branch body |
| 372 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 373 | print(f"Corridor survey complete. Inspected {', '.join(survey.inspected)}. " | Function or method call | Applies print to f'Corridor survey complete. Inspected {', '.join(survey.inspected)}. The T2 is standing at the start.'. | Runs when walk reaches the expression. | print |
| 374 | "The T2 is standing at the start.", flush=True) | Statement / continuation | Contributes "The T2 is standing at the start.", flush=True) to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 375 | if landmarks is not None and click_to_walk: | Conditional | Checks landmarks is not None and click_to_walk. | Only the matching branch executes in walk. | Branch body |
| 376 | landmarks.finish() | Function or method call | Applies landmarks.finish to the configured arguments. | Runs when walk reaches the expression. | landmarks.finish |
| 377 | survey = None | Assignment / annotation | Updates survey from None. | Evaluated in walk; state changes may affect later calls. | survey |
| 378 | if tasks is not None: | Conditional | Checks tasks is not None. | Only the matching branch executes in walk. | Branch body |
| 379 | tasks.paused = not click_to_walk | Assignment / annotation | Updates tasks.paused from not click_to_walk. | Evaluated in walk; state changes may affect later calls. | tasks.paused |
| 380 | tasks.task = "Survey complete" | Assignment / annotation | Updates tasks.task from 'Survey complete'. | Evaluated in walk; state changes may affect later calls. | tasks.task |
| 381 | tasks.message = "Waiting for a task or a floor click." | Assignment / annotation | Updates tasks.message from 'Waiting for a task or a floor click.'. | Evaluated in walk; state changes may affect later calls. | tasks.message |
| 382 | if click_to_walk and control is None: | Conditional | Checks click_to_walk and control is None. | Only the matching branch executes in walk. | Branch body |
| 383 | names_and_types = camera.get_service_names_and_types() | Assignment / annotation | Updates names_and_types from camera.get_service_names_and_types(). | Evaluated in walk; state changes may affect later calls. | names_and_types |
| 384 | service = next((name for name, types in names_and_types | Assignment / annotation | Updates service from next((name for name, types in names_and_types if name.startswith('/rtabmap/') and name.endswith('/set_mode_localization') and ('std_srvs/srv/Empty' in types)),…. | Evaluated in walk; state changes may affect later calls. | service |
| 385 | if name.startswith("/rtabmap/") and name.endswith("/set_mode_localization") | Function or method call | Applies name.startswith to '/rtabmap/'. | Runs when walk reaches the expression. | name.startswith |
| 386 | and "std_srvs/srv/Empty" in types), None) | Statement / continuation | Contributes and "std_srvs/srv/Empty" in types), None) to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 387 | if service is not None: | Conditional | Checks service is not None. | Only the matching branch executes in walk. | Branch body |
| 388 | localization = camera.create_client(Empty, service) | Service client creation | Configures a typed request endpoint; a later call sends traffic. | Empty, service. Runs in walk. | camera.create_client |
| 389 | if localization is not None and localization.wait_for_service(timeout_sec=1.0): | Conditional | Checks localization is not None and localization.wait_for_service(timeout_sec=1.0). | Only the matching branch executes in walk. | Branch body |
| 390 | localization.call_async(Empty.Request()) | API call | Invokes localization.call_async with the resolved arguments. | Empty.Request(). Runs in walk. | localization.call_async |
| 391 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 392 | camera.get_logger().warning("RTAB-Map localization service is unavailable. Task planning uses the completed survey grid.") | Function or method call | Applies camera.get_logger().warning to 'RTAB-Map localization service is unavailable. Task planning uses the completed survey grid.'. | Runs when walk reaches the expression. | camera.get_logger().warning |
| 393 | if click_to_walk: | Conditional | Checks click_to_walk. | Only the matching branch executes in walk. | Branch body |
| 394 | explorer.goals_enabled = True | Assignment / annotation | Updates explorer.goals_enabled from True. | Evaluated in walk; state changes may affect later calls. | explorer.goals_enabled |
| 395 | destinations = "Gazebo or RViz2" if gazebo_goals is not None else "RViz2" | Assignment / annotation | Updates destinations from 'Gazebo or RViz2' if gazebo_goals is not None else 'RViz2'. | Evaluated in walk; state changes may affect later calls. | destinations |
| 396 | print(f"Click-to-walk ready. Select a mapped floor point in {destinations}.", flush=True) | Function or method call | Applies print to f'Click-to-walk ready. Select a mapped floor point in {destinations}.'. | Runs when walk reaches the expression. | print |
| 397 | if mapping.poll() is not None: | Conditional | Checks mapping.poll() is not None. | Only the matching branch executes in walk. | Branch body |
| 398 | raise RuntimeError("RTAB-Map exited before the corridor survey finished.") | Exception | Raises RuntimeError('RTAB-Map exited before the corridor survey finished.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 399 | if not rclpy.ok(): | Conditional | Checks not rclpy.ok(). | Only the matching branch executes in walk. | Branch body |
| 400 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 401 | for window in windows: | Iteration | Binds window for members of windows. | Repeats the enclosed operations in walk. | Loop body |
| 402 | if window.poll() is not None: | Conditional | Checks window.poll() is not None. | Only the matching branch executes in walk. | Branch body |
| 403 | print(f"Simulation window closed ({window.args[0]}, exit {window.returncode}).", flush=True) | Function or method call | Applies print to f'Simulation window closed ({window.args[0]}, exit {window.returncode}).'. | Runs when walk reaches the expression. | print |
| 404 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 405 | tick = time.monotonic() | Assignment / annotation | Updates tick from time.monotonic(). | Evaluated in walk; state changes may affect later calls. | tick |
| 406 | if desk_pending and controller.mj_data.qpos[0] &gt;= 0.9: | Conditional | Checks desk_pending and controller.mj_data.qpos[0] &gt;= 0.9. | Only the matching branch executes in walk. | Branch body |
| 407 | poses = Pose_V() | Assignment / annotation | Updates poses from Pose_V(). | Evaluated in walk; state changes may affect later calls. | poses |
| 408 | desk = poses.pose.add(name=DESK_NAME) | Assignment / annotation | Updates desk from poses.pose.add(name=DESK_NAME). | Evaluated in walk; state changes may affect later calls. | desk |
| 409 | desk.position.x, desk.position.y, desk.position.z = DESK_POSITION | Assignment / annotation | Updates (desk.position.x, desk.position.y, desk.position.z) from DESK_POSITION. | Evaluated in walk; state changes may affect later calls. | (desk.position.x, desk.position.y, desk.position.z) |
| 410 | desk.orientation.w = 1.0 | Assignment / annotation | Updates desk.orientation.w from 1.0. | Evaluated in walk; state changes may affect later calls. | desk.orientation.w |
| 411 | okay, reply = node.request(POSE_SERVICE, poses, Pose_V, Boolean, 1500) | Assignment / annotation | Updates (okay, reply) from node.request(POSE_SERVICE, poses, Pose_V, Boolean, 1500). | Evaluated in walk; state changes may affect later calls. | (okay, reply) |
| 412 | if not okay or not reply.data: | Conditional | Checks not okay or not reply.data. | Only the matching branch executes in walk. | Branch body |
| 413 | raise RuntimeError("Gazebo could not insert the demonstration desk.") | Exception | Raises RuntimeError('Gazebo could not insert the demonstration desk.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 414 | mocap = controller.mj_model.body(DESK_NAME).mocapid[0] | Assignment / annotation | Updates mocap from controller.mj_model.body(DESK_NAME).mocapid[0]. | Evaluated in walk; state changes may affect later calls. | mocap |
| 415 | controller.mj_data.mocap_pos[mocap] = DESK_POSITION | Assignment / annotation | Updates controller.mj_data.mocap_pos[mocap] from DESK_POSITION. | Evaluated in walk; state changes may affect later calls. | controller.mj_data.mocap_pos[mocap] |
| 416 | print("Demonstration desk inserted into the corridor.", flush=True) | Function or method call | Applies print to 'Demonstration desk inserted into the corridor.'. | Runs when walk reaches the expression. | print |
| 417 | desk_pending = False | Assignment / annotation | Updates desk_pending from False. | Evaluated in walk; state changes may affect later calls. | desk_pending |
| 418 | if manual: | Conditional | Checks manual. | Only the matching branch executes in walk. | Branch body |
| 419 | controller.step(control.command()) | Function or method call | Applies controller.step to control.command(). | Runs when walk reaches the expression. | controller.step |
| 420 | activity = "Manual drive" if control.direction != "stop" else "Manual mode · standing" | Assignment / annotation | Updates activity from 'Manual drive' if control.direction != 'stop' else 'Manual mode · standing'. | Evaluated in walk; state changes may affect later calls. | activity |
| 421 | elif steep_preview is not None: | Conditional | Checks steep_preview is not None. | Only the matching branch executes in walk. | Branch body |
| 422 | activity = "Stair motion preview" | Assignment / annotation | Updates activity from 'Stair motion preview'. | Evaluated in walk; state changes may affect later calls. | activity |
| 423 | steep_preview.advance(period) | Function or method call | Applies steep_preview.advance to period. | Runs when walk reaches the expression. | steep_preview.advance |
| 424 | controller.mj_data.time += period | Assignment / annotation | Updates controller.mj_data.time from period. | Evaluated in walk; state changes may affect later calls. | controller.mj_data.time |
| 425 | elif stairs is not None: | Conditional | Checks stairs is not None. | Only the matching branch executes in walk. | Branch body |
| 426 | activity = "RGB-D stair traversal" | Assignment / annotation | Updates activity from 'RGB-D stair traversal'. | Evaluated in walk; state changes may affect later calls. | activity |
| 427 | controller.step(stairs.command(controller.mj_data)) | Function or method call | Applies controller.step to stairs.command(controller.mj_data). | Runs when walk reaches the expression. | controller.step |
| 428 | elif survey is not None: | Conditional | Checks survey is not None. | Only the matching branch executes in walk. | Branch body |
| 429 | activity = f"Corridor survey · waypoint {min(survey.index + 1, len(survey.points))}/{len(survey.points)}" | Assignment / annotation | Updates activity from f'Corridor survey · waypoint {min(survey.index + 1, len(survey.points))}/{len(survey.points)}'. | Evaluated in walk; state changes may affect later calls. | activity |
| 430 | before = survey.index | Assignment / annotation | Updates before from survey.index. | Evaluated in walk; state changes may affect later calls. | before |
| 431 | head_yaw = 0.48 * np.sin(controller.mj_data.time * 1.1) if click_to_walk else None | Assignment / annotation | Updates head_yaw from 0.48 * np.sin(controller.mj_data.time * 1.1) if click_to_walk else None. | Evaluated in walk; state changes may affect later calls. | head_yaw |
| 432 | controller.step(survey.command(controller.mj_data), head_yaw=head_yaw) | Function or method call | Applies controller.step to survey.command(controller.mj_data). | Runs when walk reaches the expression. | controller.step |
| 433 | if tasks is not None: | Conditional | Checks tasks is not None. | Only the matching branch executes in walk. | Branch body |
| 434 | tasks.survey_status(survey.index, len(survey.points)) | Function or method call | Applies tasks.survey_status to survey.index, len(survey.points). | Runs when walk reaches the expression. | tasks.survey_status |
| 435 | if survey.index != before: | Conditional | Checks survey.index != before. | Only the matching branch executes in walk. | Branch body |
| 436 | print(f"Reached corridor waypoint {survey.index}/{len(survey.points)}.", flush=True) | Function or method call | Applies print to f'Reached corridor waypoint {survey.index}/{len(survey.points)}.'. | Runs when walk reaches the expression. | print |
| 437 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 438 | if obstacle is None: | Conditional | Checks obstacle is None. | Only the matching branch executes in walk. | Branch body |
| 439 | obstacle = contacts.obstacle(controller.mj_data) | Assignment / annotation | Updates obstacle from contacts.obstacle(controller.mj_data). | Evaluated in walk; state changes may affect later calls. | obstacle |
| 440 | if obstacle: | Conditional | Checks obstacle. | Only the matching branch executes in walk. | Branch body |
| 441 | explorer.clear_path() | Function or method call | Applies explorer.clear_path to the configured arguments. | Runs when walk reaches the expression. | explorer.clear_path |
| 442 | print(f"Standing after simulator contact with {obstacle}.", flush=True) | Function or method call | Applies print to f'Standing after simulator contact with {obstacle}.'. | Runs when walk reaches the expression. | print |
| 443 | command = (tasks.command(controller.mj_data, obstacle) if tasks else | Assignment / annotation | Updates command from tasks.command(controller.mj_data, obstacle) if tasks else STOP_COMMAND if obstacle else explorer.command(controller.mj_data). | Evaluated in walk; state changes may affect later calls. | command |
| 444 | STOP_COMMAND if obstacle else explorer.command(controller.mj_data)) | Function or method call | Applies explorer.command to controller.mj_data. | Runs when walk reaches the expression. | explorer.command |
| 445 | controller.step(command) | Function or method call | Applies controller.step to command. | Runs when walk reaches the expression. | controller.step |
| 446 | activity = (f"Blocked by {obstacle}" if obstacle else | Assignment / annotation | Updates activity from f'Blocked by {obstacle}' if obstacle else explorer.last_state or 'Waiting for a goal'. | Evaluated in walk; state changes may affect later calls. | activity |
| 447 | explorer.last_state or "Waiting for a goal") | Statement / continuation | Contributes explorer.last_state or "Waiting for a goal") to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 448 | if dashboard_state: | Conditional | Checks dashboard_state. | Only the matching branch executes in walk. | Branch body |
| 449 | dashboard_state.publish(controller.mj_data, activity, control) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | controller.mj_data, activity, control. Runs in walk. | dashboard_state.publish |
| 450 | if frame % pose_interval == 0: | Conditional | Checks frame % pose_interval == 0. | Only the matching branch executes in walk. | Branch body |
| 451 | if not sync_poses(node, controller, names, timeout=1800, pickup=pickup): | Conditional | Checks not sync_poses(node, controller, names, timeout=1800, pickup=pickup). | Only the matching branch executes in walk. | Branch body |
| 452 | print("Waiting for Gazebo pose synchronization.", flush=True) | Function or method call | Applies print to 'Waiting for Gazebo pose synchronization.'. | Runs when walk reaches the expression. | print |
| 453 | pose_deadline = time.monotonic() + 45. | Assignment / annotation | Updates pose_deadline from time.monotonic() + 45.0. | Evaluated in walk; state changes may affect later calls. | pose_deadline |
| 454 | while not sync_poses(node, controller, names, timeout=1800, pickup=pickup): | Conditional loop | Repeats while not sync_poses(node, controller, names, timeout=1800, pickup=pickup) is true. | Runs until the guard changes or control exits. | Loop body |
| 455 | if server.poll() is not None or time.monotonic() &gt;= pose_deadline: | Conditional | Checks server.poll() is not None or time.monotonic() &gt;= pose_deadline. | Only the matching branch executes in walk. | Branch body |
| 456 | raise RuntimeError("Gazebo stopped accepting synchronized T2 poses.") | Exception | Raises RuntimeError('Gazebo stopped accepting synchronized T2 poses.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 457 | rclpy.spin_once(camera, timeout_sec=0) | API call | Invokes rclpy.spin_once with the resolved arguments. | camera, timeout_sec=0. Runs in walk. | rclpy.spin_once |
| 458 | if frame % pose_interval == 0: | Conditional | Checks frame % pose_interval == 0. | Only the matching branch executes in walk. | Branch body |
| 459 | data = controller.mj_data | Assignment / annotation | Updates data from controller.mj_data. | Evaluated in walk; state changes may affect later calls. | data |
| 460 | message = JointState( | Assignment / annotation | Updates message from JointState(name=[joint.name for joint in joints], position=[float(data.qpos[int(joint.qposadr[0])]) for joint in joints], velocity=[float(data.qvel[int(joint.d…. | Evaluated in walk; state changes may affect later calls. | message |
| 461 | name=[joint.name for joint in joints], | Statement / continuation | Contributes name=[joint.name for joint in joints], to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 462 | position=[float(data.qpos[int(joint.qposadr[0])]) for joint in joints], | Function or method call | Applies float to data.qpos[int(joint.qposadr[0])]. | Runs when walk reaches the expression. | float |
| 463 | velocity=[float(data.qvel[int(joint.dofadr[0])]) for joint in joints], | Function or method call | Applies float to data.qvel[int(joint.dofadr[0])]. | Runs when walk reaches the expression. | float |
| 464 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 465 | message.header.stamp = camera.get_clock().now().to_msg() | Assignment / annotation | Updates message.header.stamp from camera.get_clock().now().to_msg(). | Evaluated in walk; state changes may affect later calls. | message.header.stamp |
| 466 | message.header.frame_id = BASE_FRAME | Assignment / annotation | Updates message.header.frame_id from BASE_FRAME. | Evaluated in walk; state changes may affect later calls. | message.header.frame_id |
| 467 | feedback.publish(message) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | message. Runs in walk. | feedback.publish |
| 468 | frame += 1 | Assignment / annotation | Updates frame from 1. | Evaluated in walk; state changes may affect later calls. | frame |
| 469 | for _ in range(8): | Iteration | Binds _ for members of range(8). | Repeats the enclosed operations in walk. | Loop body |
| 470 | rclpy.spin_once(camera, timeout_sec=0) | API call | Invokes rclpy.spin_once with the resolved arguments. | camera, timeout_sec=0. Runs in walk. | rclpy.spin_once |
| 471 | time.sleep(max(0.0, period - (time.monotonic() - tick))) | Function or method call | Applies time.sleep to max(0.0, period - (time.monotonic() - tick)). | Runs when walk reaches the expression. | time.sleep |
| 472 | if not sync_poses(node, controller, names, pickup=pickup): | Conditional | Checks not sync_poses(node, controller, names, pickup=pickup). | Only the matching branch executes in walk. | Branch body |
| 473 | raise RuntimeError("Gazebo did not accept the final standing pose.") | Exception | Raises RuntimeError('Gazebo did not accept the final standing pose.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 474 | print(f"Corridor survey complete. Inspected {', '.join(survey.inspected)}. " | Function or method call | Applies print to f'Corridor survey complete. Inspected {', '.join(survey.inspected)}. The T2 is standing at the start. Press Ctrl+C to close the demo.'. | Runs when walk reaches the expression. | print |
| 475 | "The T2 is standing at the start. Press Ctrl+C to close the demo.", flush=True) | Statement / continuation | Contributes "The T2 is standing at the start. Press Ctrl+C to close the demo.", flush=True) to the surrounding expression, declaration or configuration. | Interpreted in walk; effects depend on adjacent lines. | Enclosing construct |
| 476 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 477 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 478 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 479 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 480 | parser.add_argument("--headless", action="store_true", help="Walk and map without GUI windows.") | Function or method call | Applies parser.add_argument to '--headless'. | Runs when main reaches the expression. | parser.add_argument |
| 481 | parser.add_argument("--dashboard", action="store_true", help="Stream Gazebo and RViz to the local dashboard.") | Function or method call | Applies parser.add_argument to '--dashboard'. | Runs when main reaches the expression. | parser.add_argument |
| 482 | parser.add_argument("--database-path", type=Path, help="RTAB-Map database to save during the walk.") | Function or method call | Applies parser.add_argument to '--database-path'. | Runs when main reaches the expression. | parser.add_argument |
| 483 | parser.add_argument("--landmarks", action="store_true", help="Record visual landmarks in the map.") | Function or method call | Applies parser.add_argument to '--landmarks'. | Runs when main reaches the expression. | parser.add_argument |
| 484 | navigation_modes = parser.add_mutually_exclusive_group() | Assignment / annotation | Updates navigation_modes from parser.add_mutually_exclusive_group(). | Evaluated in main; state changes may affect later calls. | navigation_modes |
| 485 | navigation_modes.add_argument("--explore", action="store_true", | Function or method call | Applies navigation_modes.add_argument to '--explore'. | Runs when main reaches the expression. | navigation_modes.add_argument |
| 486 | help="Choose walking routes from the live map.") | Statement / continuation | Contributes help="Choose walking routes from the live map.") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 487 | navigation_modes.add_argument("--click-to-walk", action="store_true", | Function or method call | Applies navigation_modes.add_argument to '--click-to-walk'. | Runs when main reaches the expression. | navigation_modes.add_argument |
| 488 | help="Survey the corridor, return to the start, then wait for a clicked destination.") | Statement / continuation | Contributes help="Survey the corridor, return to the start, then wait for a clicked destination.") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 489 | parser.add_argument("--insert-desk", action="store_true", help="Introduce an obstacle during exploration.") | Function or method call | Applies parser.add_argument to '--insert-desk'. | Runs when main reaches the expression. | parser.add_argument |
| 490 | stair_modes = parser.add_mutually_exclusive_group() | Assignment / annotation | Updates stair_modes from parser.add_mutually_exclusive_group(). | Evaluated in main; state changes may affect later calls. | stair_modes |
| 491 | stair_modes.add_argument("--stairs", dest="stair_rise", action="store_const", const=STANDARD_RISE, | Function or method call | Applies stair_modes.add_argument to '--stairs'. | Runs when main reaches the expression. | stair_modes.add_argument |
| 492 | help="Recognize the five 25 cm risers and stand at the approach.") | Statement / continuation | Contributes help="Recognize the five 25 cm risers and stand at the approach.") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 493 | stair_modes.add_argument("--shallow-stairs", dest="stair_rise", action="store_const", const=WALKABLE_RISE, | Function or method call | Applies stair_modes.add_argument to '--shallow-stairs'. | Runs when main reaches the expression. | stair_modes.add_argument |
| 494 | help="Recognize and cross the five 6 cm risers.") | Statement / continuation | Contributes help="Recognize and cross the five 6 cm risers.") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 495 | stair_modes.add_argument("--steep-stairs-preview", action="store_true", | Function or method call | Applies stair_modes.add_argument to '--steep-stairs-preview'. | Runs when main reaches the expression. | stair_modes.add_argument |
| 496 | help="Preview footsteps across the 25 cm staircase using kinematics.") | Statement / continuation | Contributes help="Preview footsteps across the 25 cm staircase using kinematics.") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 497 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 498 | if args.steep_stairs_preview: | Conditional | Checks args.steep_stairs_preview. | Only the matching branch executes in main. | Branch body |
| 499 | args.stair_rise = STANDARD_RISE | Assignment / annotation | Updates args.stair_rise from STANDARD_RISE. | Evaluated in main; state changes may affect later calls. | args.stair_rise |
| 500 | stair_course = args.stair_rise is not None | Assignment / annotation | Updates stair_course from args.stair_rise is not None. | Evaluated in main; state changes may affect later calls. | stair_course |
| 501 | if stair_course and (args.explore or args.click_to_walk or args.landmarks): | Conditional | Checks stair_course and (args.explore or args.click_to_walk or args.landmarks). | Only the matching branch executes in main. | Branch body |
| 502 | parser.error("Stair courses cannot be combined with corridor navigation or landmark survey") | Function or method call | Applies parser.error to 'Stair courses cannot be combined with corridor navigation or landmark survey'. | Runs when main reaches the expression. | parser.error |
| 503 | camera_pitch = CAMERA_PITCH if stair_course else 0.39 if args.click_to_walk else CAMERA_PITCH | Assignment / annotation | Updates camera_pitch from CAMERA_PITCH if stair_course else 0.39 if args.click_to_walk else CAMERA_PITCH. | Evaluated in main; state changes may affect later calls. | camera_pitch |
| 504 | if args.dashboard and args.headless: | Conditional | Checks args.dashboard and args.headless. | Only the matching branch executes in main. | Branch body |
| 505 | parser.error("--dashboard requires Gazebo and RViz windows") | Function or method call | Applies parser.error to '--dashboard requires Gazebo and RViz windows'. | Runs when main reaches the expression. | parser.error |
| 506 | if args.insert_desk and not args.explore: | Conditional | Checks args.insert_desk and (not args.explore). | Only the matching branch executes in main. | Branch body |
| 507 | parser.error("--insert-desk requires --explore") | Function or method call | Applies parser.error to '--insert-desk requires --explore'. | Runs when main reaches the expression. | parser.error |
| 508 | database = args.database_path or Path.home() / ".ros" / ( | Assignment / annotation | Updates database from args.database_path or Path.home() / '.ros' / f'booster_t2_walk_{datetime.now():%Y%m%d_%H%M%S_%f}.db'. | Evaluated in main; state changes may affect later calls. | database |
| 509 | f"booster_t2_walk_{datetime.now():%Y%m%d_%H%M%S_%f}.db" | Function or method call | Applies datetime.now to the configured arguments. | Runs when main reaches the expression. | datetime.now |
| 510 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 511 | database = database.expanduser().resolve() | Assignment / annotation | Updates database from database.expanduser().resolve(). | Evaluated in main; state changes may affect later calls. | database |
| 512 | database.parent.mkdir(parents=True, exist_ok=True) | Function or method call | Applies database.parent.mkdir to the configured arguments. | Runs when main reaches the expression. | database.parent.mkdir |
| 513 | models = SLAM / "models" | Assignment / annotation | Updates models from SLAM / 'models'. | Evaluated in main; state changes may affect later calls. | models |
| 514 | portraits = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets" | Assignment / annotation | Updates portraits from Path.home() / '.local/share/booster_t2/face_video_demo/corridor_assets'. | Evaluated in main; state changes may affect later calls. | portraits |
| 515 | os.environ.setdefault("GZ_PARTITION", "booster_t2_gazebo_walk") | Function or method call | Applies os.environ.setdefault to 'GZ_PARTITION', 'booster_t2_gazebo_walk'. | Runs when main reaches the expression. | os.environ.setdefault |
| 516 | os.environ["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(filter(None, ( | Assignment / annotation | Updates os.environ['GZ_SIM_RESOURCE_PATH'] from os.pathsep.join(filter(None, (str(models), str(portraits), os.environ.get('GZ_SIM_RESOURCE_PATH')))). | Evaluated in main; state changes may affect later calls. | os.environ['GZ_SIM_RESOURCE_PATH'] |
| 517 | str(models), str(portraits), os.environ.get("GZ_SIM_RESOURCE_PATH"), | Function or method call | Applies str to models. | Runs when main reaches the expression. | str |
| 518 | ))) | Statement / continuation | Contributes ))) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 519 | config = SLAM / "config" | Assignment / annotation | Updates config from SLAM / 'config'. | Evaluated in main; state changes may affect later calls. | config |
| 520 | torch.set_num_threads(1) | Function or method call | Applies torch.set_num_threads to 1. | Runs when main reaches the expression. | torch.set_num_threads |
| 521 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 522 | with ExitStack() as stack: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 523 | directory = Path(stack.enter_context(TemporaryDirectory(prefix="t2-gazebo-walk-"))) | Assignment / annotation | Updates directory from Path(stack.enter_context(TemporaryDirectory(prefix='t2-gazebo-walk-'))). | Evaluated in main; state changes may affect later calls. | directory |
| 524 | model_path, collisions = with_corridor_collisions( | Assignment / annotation | Updates (model_path, collisions) from with_corridor_collisions(directory, insert_desk=args.insert_desk, stair_rise=args.stair_rise). | Evaluated in main; state changes may affect later calls. | (model_path, collisions) |
| 525 | directory, insert_desk=args.insert_desk, stair_rise=args.stair_rise, | Statement / continuation | Contributes directory, insert_desk=args.insert_desk, stair_rise=args.stair_rise, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 526 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 527 | task = T2WalkTaskCfg() | Assignment / annotation | Updates task from T2WalkTaskCfg(). | Evaluated in main; state changes may affect later calls. | task |
| 528 | task.robot.mjcf_path = str(model_path) | Assignment / annotation | Updates task.robot.mjcf_path from str(model_path). | Evaluated in main; state changes may affect later calls. | task.robot.mjcf_path |
| 529 | controller = WalkController(task) | Assignment / annotation | Updates controller from WalkController(task). | Evaluated in main; state changes may affect later calls. | controller |
| 530 | stack.callback(controller.stop) | Function or method call | Applies stack.callback to controller.stop. | Runs when main reaches the expression. | stack.callback |
| 531 | controller.verify_model_order() | Function or method call | Applies controller.verify_model_order to the configured arguments. | Runs when main reaches the expression. | controller.verify_model_order |
| 532 | print(f"Loaded {collisions} corridor collision shapes into MuJoCo.", flush=True) | Function or method call | Applies print to f'Loaded {collisions} corridor collision shapes into MuJoCo.'. | Runs when main reaches the expression. | print |
| 533 | steep_preview = (SteepStairPreview(controller.mj_model, controller.mj_data) | Assignment / annotation | Updates steep_preview from SteepStairPreview(controller.mj_model, controller.mj_data) if args.steep_stairs_preview else None. | Evaluated in main; state changes may affect later calls. | steep_preview |
| 534 | if args.steep_stairs_preview else None) | Statement / continuation | Contributes if args.steep_stairs_preview else None) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 535 | world, names, pickup = corridor_world( | Assignment / annotation | Updates (world, names, pickup) from corridor_world(directory, controller, insert_desk=args.insert_desk, stair_rise=args.stair_rise, camera_pitch=camera_pitch, football=args.click_to_walk and args…. | Evaluated in main; state changes may affect later calls. | (world, names, pickup) |
| 536 | directory, controller, insert_desk=args.insert_desk, stair_rise=args.stair_rise, | Statement / continuation | Contributes directory, controller, insert_desk=args.insert_desk, stair_rise=args.stair_rise, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 537 | camera_pitch=camera_pitch, football=args.click_to_walk and args.dashboard, | Statement / continuation | Contributes camera_pitch=camera_pitch, football=args.click_to_walk and args.dashboard, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 538 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 539 | server = start_process(stack, ["gz", "sim", "-s", "-r", "--headless-rendering", str(world)]) | Assignment / annotation | Updates server from start_process(stack, ['gz', 'sim', '-s', '-r', '--headless-rendering', str(world)]). | Evaluated in main; state changes may affect later calls. | server |
| 540 | bridges = yaml.safe_load((config / "gazebo_rgbd_bridge.yaml").read_text()) | API call | Invokes yaml.safe_load with the resolved arguments. | (config / 'gazebo_rgbd_bridge.yaml').read_text(). Runs in main. | yaml.safe_load |
| 541 | bridge_path = directory / "camera_bridge.yaml" | Assignment / annotation | Updates bridge_path from directory / 'camera_bridge.yaml'. | Evaluated in main; state changes may affect later calls. | bridge_path |
| 542 | bridge_path.write_text(yaml.safe_dump([bridge for bridge in bridges if bridge["ros_topic_name"] != "/clock"])) | Function or method call | Applies bridge_path.write_text to yaml.safe_dump([bridge for bridge in bridges if bridge['ros_topic_name'] != '/clock']). | Runs when main reaches the expression. | bridge_path.write_text |
| 543 | start_process(stack, [ | Function or method call | Applies start_process to stack, ['ros2', 'run', 'ros_gz_bridge', 'parameter_bridge', '--ros-args', '-p', f'config_file:={bridge_path}']. | Runs when main reaches the expression. | start_process |
| 544 | "ros2", "run", "ros_gz_bridge", "parameter_bridge", "--ros-args", "-p", | Statement / continuation | Contributes "ros2", "run", "ros_gz_bridge", "parameter_bridge", "--ros-args", "-p", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 545 | f"config_file:={bridge_path}", | Statement / continuation | Contributes f"config_file:={bridge_path}", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 546 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 547 | start_process(stack, [ | Function or method call | Applies start_process to stack, ['ros2', 'run', 'rtabmap_util', 'point_cloud_xyzrgb', '--ros-args', '-p', 'use_sim_time:=true', '-p', 'approx_sync:=false', '-p', 'decima…. | Runs when main reaches the expression. | start_process |
| 548 | "ros2", "run", "rtabmap_util", "point_cloud_xyzrgb", "--ros-args", | Statement / continuation | Contributes "ros2", "run", "rtabmap_util", "point_cloud_xyzrgb", "--ros-args", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 549 | "-p", "use_sim_time:=true", "-p", "approx_sync:=false", | Statement / continuation | Contributes "-p", "use_sim_time:=true", "-p", "approx_sync:=false", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 550 | "-p", "decimation:=4", "-p", "qos:=2", "-p", "qos_camera_info:=2", | Statement / continuation | Contributes "-p", "decimation:=4", "-p", "qos:=2", "-p", "qos_camera_info:=2", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 551 | "-r", "rgb/image:=/boostercamera/head/rgb", | Statement / continuation | Contributes "-r", "rgb/image:=/boostercamera/head/rgb", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 552 | "-r", "depth/image:=/boostercamera/head/depth", | Statement / continuation | Contributes "-r", "depth/image:=/boostercamera/head/depth", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 553 | "-r", "rgb/camera_info:=/boostercamera/head/rgb/camera_info", | Statement / continuation | Contributes "-r", "rgb/camera_info:=/boostercamera/head/rgb/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 554 | "-r", "cloud:=/booster_t2/gazebo/cloud", | Statement / continuation | Contributes "-r", "cloud:=/booster_t2/gazebo/cloud", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 555 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 556 | navigation = args.explore or args.click_to_walk or (args.dashboard and not stair_course) | Assignment / annotation | Updates navigation from args.explore or args.click_to_walk or (args.dashboard and (not stair_course)). | Evaluated in main; state changes may affect later calls. | navigation |
| 557 | camera, pending, explorer = camera_feeds( | Assignment / annotation | Updates (camera, pending, explorer) from camera_feeds(stack, navigation or (args.dashboard and args.landmarks), goal_only=args.click_to_walk or (args.dashboard and (not args.explore))). | Evaluated in main; state changes may affect later calls. | (camera, pending, explorer) |
| 558 | stack, navigation or (args.dashboard and args.landmarks), goal_only=args.click_to_walk or (args.dashboard and not args.explore), | Statement / continuation | Contributes stack, navigation or (args.dashboard and args.landmarks), goal_only=args.click_to_walk or (args.dashboard and not args.explore), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 559 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 560 | stairs = (StairTraversal(camera, ODOM_FRAME, args.stair_rise) | Assignment / annotation | Updates stairs from StairTraversal(camera, ODOM_FRAME, args.stair_rise) if stair_course and steep_preview is None else None. | Evaluated in main; state changes may affect later calls. | stairs |
| 561 | if stair_course and steep_preview is None else None) | Statement / continuation | Contributes if stair_course and steep_preview is None else None) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 562 | transport = Node() | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | Node. Runs in main. | Node |
| 563 | publish_sim_clock(stack, transport, camera) | Function or method call | Applies publish_sim_clock to stack, transport, camera. | Runs when main reaches the expression. | publish_sim_clock |
| 564 | publish_camera_transforms(stack, transport, camera, camera_pitch) | Function or method call | Applies publish_camera_transforms to stack, transport, camera, camera_pitch. | Runs when main reaches the expression. | publish_camera_transforms |
| 565 | start_process(stack, [ | Function or method call | Applies start_process to stack, ['ros2', 'run', 'tf2_ros', 'static_transform_publisher', '--roll', '-1.57079632679', '--yaw', '-1.57079632679', '--frame-id', 'camera_lin…. | Runs when main reaches the expression. | start_process |
| 566 | "ros2", "run", "tf2_ros", "static_transform_publisher", | Statement / continuation | Contributes "ros2", "run", "tf2_ros", "static_transform_publisher", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 567 | "--roll", "-1.57079632679", "--yaw", "-1.57079632679", | Statement / continuation | Contributes "--roll", "-1.57079632679", "--yaw", "-1.57079632679", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 568 | "--frame-id", "camera_link", "--child-frame-id", "camera_optical_frame", | Statement / continuation | Contributes "--frame-id", "camera_link", "--child-frame-id", "camera_optical_frame", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 569 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 570 | # Use the simulation odometry as the pose prior in the corridor's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 571 | # repetitive geometry. RTAB-Map builds the map from the RGB-D frames. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 572 | exploration_grid = ( | Assignment / annotation | Updates exploration_grid from ' --Grid/RayTracing true --GridGlobal/FootprintRadius 0.40 --Grid/FootprintLength 0.88 --Grid/FootprintWidth 0.72 --Grid/FootprintHeight 1.50' if navigation el…. | Evaluated in main; state changes may affect later calls. | exploration_grid |
| 573 | " --Grid/RayTracing true --GridGlobal/FootprintRadius 0.40 " | Statement / continuation | Contributes " --Grid/RayTracing true --GridGlobal/FootprintRadius 0.40 " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 574 | "--Grid/FootprintLength 0.88 --Grid/FootprintWidth 0.72 --Grid/FootprintHeight 1.50" | Statement / continuation | Contributes "--Grid/FootprintLength 0.88 --Grid/FootprintWidth 0.72 --Grid/FootprintHeight 1.50" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 575 | if navigation else "" | Statement / continuation | Contributes if navigation else "" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 576 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 577 | angular_update = 0.12 if args.click_to_walk else 0.14 | Assignment / annotation | Updates angular_update from 0.12 if args.click_to_walk else 0.14. | Evaluated in main; state changes may affect later calls. | angular_update |
| 578 | obstacle_height = 2.55 if args.click_to_walk else 1.65 | Assignment / annotation | Updates obstacle_height from 2.55 if args.click_to_walk else 1.65. | Evaluated in main; state changes may affect later calls. | obstacle_height |
| 579 | mapping = start_process(stack, [ | Assignment / annotation | Updates mapping from start_process(stack, ['ros2', 'launch', str(SLAM / 'launch/rgbd_mapping.launch.py'), 'use_sim_time:=true', 'approx_rgbd_sync:=false', f'frame_id:={BASE_FRAME}'…. | Evaluated in main; state changes may affect later calls. | mapping |
| 580 | "ros2", "launch", str(SLAM / "launch/rgbd_mapping.launch.py"), | Function or method call | Applies str to SLAM / 'launch/rgbd_mapping.launch.py'. | Runs when main reaches the expression. | str |
| 581 | "use_sim_time:=true", "approx_rgbd_sync:=false", | Statement / continuation | Contributes "use_sim_time:=true", "approx_rgbd_sync:=false", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 582 | f"frame_id:={BASE_FRAME}", f"odom_frame_id:={ODOM_FRAME}", | Statement / continuation | Contributes f"frame_id:={BASE_FRAME}", f"odom_frame_id:={ODOM_FRAME}", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 583 | "visual_odometry:=false", f"database_path:={database}", | Statement / continuation | Contributes "visual_odometry:=false", f"database_path:={database}", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 584 | "slam_args:=--Reg/Force3DoF true --RGBD/CreateOccupancyGrid true " | Statement / continuation | Contributes "slam_args:=--Reg/Force3DoF true --RGBD/CreateOccupancyGrid true " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 585 | "--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 " | Statement / continuation | Contributes "--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 586 | f"--Grid/MaxGroundHeight 0.16 --Grid/MaxObstacleHeight {obstacle_height} " | Statement / continuation | Contributes f"--Grid/MaxGroundHeight 0.16 --Grid/MaxObstacleHeight {obstacle_height} " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 587 | f"--RGBD/LinearUpdate 0.20 --RGBD/AngularUpdate {angular_update} --Rtabmap/DetectionRate 2.0 " | Statement / continuation | Contributes f"--RGBD/LinearUpdate 0.20 --RGBD/AngularUpdate {angular_update} --Rtabmap/DetectionRate 2.0 " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 588 | "--Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false " | Statement / continuation | Contributes "--Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 589 | "--RGBD/LocalRadius 0.65 --RGBD/ProximityAngle 12 " | Statement / continuation | Contributes "--RGBD/LocalRadius 0.65 --RGBD/ProximityAngle 12 " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 590 | "--RGBD/ProximityPathFilteringRadius 0.25 --RGBD/MaxLoopClosureDistance 0.40 " | Statement / continuation | Contributes "--RGBD/ProximityPathFilteringRadius 0.25 --RGBD/MaxLoopClosureDistance 0.40 " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 591 | f"--RGBD/NeighborLinkRefining false{exploration_grid}", | Statement / continuation | Contributes f"--RGBD/NeighborLinkRefining false{exploration_grid}", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 592 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 593 | print(f"RTAB-Map database: {database}", flush=True) | Function or method call | Applies print to f'RTAB-Map database: {database}'. | Runs when main reaches the expression. | print |
| 594 | windows = [] | Assignment / annotation | Updates windows from []. | Evaluated in main; state changes may affect later calls. | windows |
| 595 | tasks = None | Assignment / annotation | Updates tasks from None. | Evaluated in main; state changes may affect later calls. | tasks |
| 596 | dashboard_state = None | Assignment / annotation | Updates dashboard_state from None. | Evaluated in main; state changes may affect later calls. | dashboard_state |
| 597 | control = None | Assignment / annotation | Updates control from None. | Evaluated in main; state changes may affect later calls. | control |
| 598 | gazebo_goals = None | Assignment / annotation | Updates gazebo_goals from None. | Evaluated in main; state changes may affect later calls. | gazebo_goals |
| 599 | if not args.headless: | Conditional | Checks not args.headless. | Only the matching branch executes in main. | Branch body |
| 600 | gazebo_clicks = args.click_to_walk and bool(os.getenv("BOOSTER_GAZEBO_WALK_GOAL")) | Assignment / annotation | Updates gazebo_clicks from args.click_to_walk and bool(os.getenv('BOOSTER_GAZEBO_WALK_GOAL')). | Evaluated in main; state changes may affect later calls. | gazebo_clicks |
| 601 | view_pose = "1.6 0 4.8 0 1.55 0" if gazebo_clicks else "1.65 -1.2 3.8 0 1.03 1.5708" | Assignment / annotation | Updates view_pose from '1.6 0 4.8 0 1.55 0' if gazebo_clicks else '1.65 -1.2 3.8 0 1.03 1.5708'. | Evaluated in main; state changes may affect later calls. | view_pose |
| 602 | view = corridor_view(directory, view_pose) | Assignment / annotation | Updates view from corridor_view(directory, view_pose). | Evaluated in main; state changes may affect later calls. | view |
| 603 | if gazebo_clicks: | Conditional | Checks gazebo_clicks. | Only the matching branch executes in main. | Branch body |
| 604 | gazebo_goals = deque(maxlen=1) | Assignment / annotation | Updates gazebo_goals from deque(maxlen=1). | Evaluated in main; state changes may affect later calls. | gazebo_goals |
| 605 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 606 | def receive_gazebo_goal(msg): | Function definition | Binds receive_gazebo_goal with arguments msg . | Defines the callable during module or class initialization; body runs on invocation. | receive_gazebo_goal |
| 607 | point = (msg.x, msg.y, msg.z) | Assignment / annotation | Updates point from (msg.x, msg.y, msg.z). | Evaluated in main.receive_gazebo_goal; state changes may affect later calls. | point |
| 608 | if explorer.goals_enabled and np.isfinite(point).all() and abs(msg.z) &lt; 0.15: | Conditional | Checks explorer.goals_enabled and np.isfinite(point).all() and (abs(msg.z) &lt; 0.15). | Only the matching branch executes in main.receive_gazebo_goal. | Branch body |
| 609 | gazebo_goals.append(point) | Function or method call | Applies gazebo_goals.append to point. | Runs when main.receive_gazebo_goal reaches the expression. | gazebo_goals.append |
| 610 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 611 | if not transport.subscribe(Vector3d, GAZEBO_GOAL_TOPIC, receive_gazebo_goal): | Conditional | Checks not transport.subscribe(Vector3d, GAZEBO_GOAL_TOPIC, receive_gazebo_goal). | Only the matching branch executes in main. | Branch body |
| 612 | raise RuntimeError("Could not subscribe to Gazebo walking goals.") | Exception | Raises RuntimeError('Could not subscribe to Gazebo walking goals.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 613 | stack.callback(transport.unsubscribe, GAZEBO_GOAL_TOPIC) | Function or method call | Applies stack.callback to transport.unsubscribe, GAZEBO_GOAL_TOPIC. | Runs when main reaches the expression. | stack.callback |
| 614 | with view.open("a") as config_file: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 615 | config_file.write( | Function or method call | Applies config_file.write to '\\n&lt;plugin filename="GazeboWalkGoal" name="Click to walk"&gt;\\n &lt;gz-gui&gt;&lt;property type="string" key="state"&gt;docked&lt;/property&gt;\\n &lt;property type="boo…. | Runs when main reaches the expression. | config_file.write |
| 616 | '\\n&lt;plugin filename="GazeboWalkGoal" name="Click to walk"&gt;\\n' | Statement / continuation | Contributes '\\n&lt;plugin filename="GazeboWalkGoal" name="Click to walk"&gt;\\n' to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 617 | '  &lt;gz-gui&gt;&lt;property type="string" key="state"&gt;docked&lt;/property&gt;\\n' | Statement / continuation | Contributes ' &lt;gz-gui&gt;&lt;property type="string" key="state"&gt;docked&lt;/property&gt;\\n' to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 618 | '    &lt;property type="bool" key="showTitleBar"&gt;false&lt;/property&gt;&lt;/gz-gui&gt;\\n' | Statement / continuation | Contributes ' &lt;property type="bool" key="showTitleBar"&gt;false&lt;/property&gt;&lt;/gz-gui&gt;\\n' to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 619 | '&lt;/plugin&gt;\\n' | Statement / continuation | Contributes '&lt;/plugin&gt;\\n' to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 620 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 621 | print("Gazebo and RViz2 goal input will open after the survey.", flush=True) | Function or method call | Applies print to 'Gazebo and RViz2 goal input will open after the survey.'. | Runs when main reaches the expression. | print |
| 622 | windows.append(start_process(stack, ["gz", "sim", "-g", "--gui-config", str(view)])) | Function or method call | Applies windows.append to start_process(stack, ['gz', 'sim', '-g', '--gui-config', str(view)]). | Runs when main reaches the expression. | windows.append |
| 623 | windows.append(start_process(stack, ["rviz2", "-d", str(config / "gazebo_t2_walk.rviz"), | Function or method call | Applies windows.append to start_process(stack, ['rviz2', '-d', str(config / 'gazebo_t2_walk.rviz'), '--ros-args', '-p', 'use_sim_time:=true']). | Runs when main reaches the expression. | windows.append |
| 624 | "--ros-args", "-p", "use_sim_time:=true"])) | Statement / continuation | Contributes "--ros-args", "-p", "use_sim_time:=true"])) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 625 | if args.dashboard: | Conditional | Checks args.dashboard. | Only the matching branch executes in main. | Branch body |
| 626 | script = Path(__file__).with_name("dashboard_simulation_capture.py") | Assignment / annotation | Updates script from Path(__file__).with_name('dashboard_simulation_capture.py'). | Evaluated in main; state changes may affect later calls. | script |
| 627 | output = script.resolve().parents[2] / ".booster-runtime/dashboard-simulation" | Assignment / annotation | Updates output from script.resolve().parents[2] / '.booster-runtime/dashboard-simulation'. | Evaluated in main; state changes may affect later calls. | output |
| 628 | dashboard_state = DashboardWalkState(output) | Assignment / annotation | Updates dashboard_state from DashboardWalkState(output). | Evaluated in main; state changes may affect later calls. | dashboard_state |
| 629 | if not stair_course: | Conditional | Checks not stair_course. | Only the matching branch executes in main. | Branch body |
| 630 | control = stack.enter_context(dashboard_walk_control(output)) | Assignment / annotation | Updates control from stack.enter_context(dashboard_walk_control(output)). | Evaluated in main; state changes may affect later calls. | control |
| 631 | if args.click_to_walk or args.explore: | Conditional | Checks args.click_to_walk or args.explore. | Only the matching branch executes in main. | Branch body |
| 632 | tasks = stack.enter_context(dashboard_tasks(output, explorer, database, pickup=pickup)) | Assignment / annotation | Updates tasks from stack.enter_context(dashboard_tasks(output, explorer, database, pickup=pickup)). | Evaluated in main; state changes may affect later calls. | tasks |
| 633 | start_process(stack, [ | Function or method call | Applies start_process to stack, [sys.executable, str(script), str(output), *(str(window.pid) for window in windows)]. | Runs when main reaches the expression. | start_process |
| 634 | sys.executable, str(script), str(output), *(str(window.pid) for window in windows), | Function or method call | Applies str to script. | Runs when main reaches the expression. | str |
| 635 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 636 | # OpenCV can set Qt plugin paths. Start native windows before importing it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 637 | landmarks = None | Assignment / annotation | Updates landmarks from None. | Evaluated in main; state changes may affect later calls. | landmarks |
| 638 | if args.landmarks or args.click_to_walk: | Conditional | Checks args.landmarks or args.click_to_walk. | Only the matching branch executes in main. | Branch body |
| 639 | from corridor_landmarks import CorridorLandmarks | Python import | from corridor_landmarks import CorridorLandmarks | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 640 | landmarks = CorridorLandmarks(stack, camera, database) | Assignment / annotation | Updates landmarks from CorridorLandmarks(stack, camera, database). | Evaluated in main; state changes may affect later calls. | landmarks |
| 641 | print(f"Landmark map: {landmarks.output}", flush=True) | Function or method call | Applies print to f'Landmark map: {landmarks.output}'. | Runs when main reaches the expression. | print |
| 642 | walk(transport, controller, names, server, mapping, camera, pending, windows, explorer, | Function or method call | Applies walk to transport, controller, names, server, mapping, camera, pending, windows, explorer, args.insert_desk, tasks. | Runs when main reaches the expression. | walk |
| 643 | args.insert_desk, tasks, survey_first=not (args.explore or stair_course), stairs=stairs, | Statement / continuation | Contributes args.insert_desk, tasks, survey_first=not (args.explore or stair_course), stairs=stairs, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 644 | steep_preview=steep_preview, gazebo_goals=gazebo_goals, landmarks=landmarks, pickup=pickup, dashboard_state=dashboard_state, control=control) | Statement / continuation | Contributes steep_preview=steep_preview, gazebo_goals=gazebo_goals, landmarks=landmarks, pickup=pickup, dashboard_state=dashboard_state, control=control) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 645 | if stair_course and args.headless: | Conditional | Checks stair_course and args.headless. | Only the matching branch executes in main. | Branch body |
| 646 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 647 | while (rclpy.ok() and server.poll() is None and mapping.poll() is None | Conditional loop | Repeats while rclpy.ok() and server.poll() is None and (mapping.poll() is None) and all((window.poll() is None for window in windows)) is true. | Runs until the guard changes or control exits. | Loop body |
| 648 | and all(window.poll() is None for window in windows)): | Function or method call | Applies all to (window.poll() is None for window in windows). | Runs when main reaches the expression. | all |
| 649 | if dashboard_state: | Conditional | Checks dashboard_state. | Only the matching branch executes in main. | Branch body |
| 650 | dashboard_state.publish(controller.mj_data, "Simulation motion complete") | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | controller.mj_data, 'Simulation motion complete'. Runs in main. | dashboard_state.publish |
| 651 | rclpy.spin_once(camera, timeout_sec=0.2) | API call | Invokes rclpy.spin_once with the resolved arguments. | camera, timeout_sec=0.2. Runs in main. | rclpy.spin_once |
| 652 | except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 653 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 654 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 657 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-18a2351b1eaaa4"></a>

#### 10.1240 Booster_T2/tools/run_t2_walk.py

- Package and format — · python · mode depends on caller. 205 lines.
- Role Run Booster Robotics' T2 walking policy under MuJoCo physics..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/tools/dashboard_simulation_tasks.py](part_088.md#f-8f6643e63b0b0c), [Booster_T2/tools/run_t2_gazebo_walk.py](#f-b5896f9323314c), [Booster_T2/tools/run_t2_walk.sh](#f-42d88aa5ee82da), [Booster_T2/tools/t2_corridor_course.py](#f-f62d6c87446e24), [Booster_T2/tools/t2_frontier_explorer.py](#f-5cef4fb98a4a62), [Booster_T2/tools/t2_stair_physics_trial.py](part_090.md#f-16218a809bca62), [Booster_T2/tools/t2_stair_traversal.py](part_090.md#f-055d715a7aead9).
- Definitions WalkController L36, WalkIO L64, phase_result L102, walking_viewer L113, run L130, main L194, update_vel_command L39, verify_model_order L42, step L52, __init__ L65, receive_command L72, current_command L81, publish_pose L86, yaw L103.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  """Run Booster Robotics' T2 walking policy under MuJoCo physics."""
    3  
    4  import argparse
    5  from contextlib import ExitStack, contextmanager, nullcontext
    6  import math
    7  import threading
    8  import time
    9  
   10  from booster_deploy.controllers.mujoco_controller import MujocoController
   11  from geometry_msgs.msg import Twist
   12  import mujoco
   13  import mujoco.viewer
   14  from nav_msgs.msg import Odometry
   15  import numpy as np
   16  import rclpy
   17  from rclpy.node import Node
   18  from tasks.locomotion.robots.t2 import T2WalkTaskCfg
   19  import torch
   20  
   21  
   22  DEMO = (
   23      ("Stand", 3, (0.0, 0.0, 0.0)),
   24      ("Walk forward", 5, (0.50, 0.0, 0.0)),
   25      ("Stop", 3, (0.0, 0.0, 0.0)),
   26      ("Turn left", 4, (0.0, 0.0, 0.55)),
   27      ("Stand", 3, (0.0, 0.0, 0.0)),
   28  )
   29  COMMAND_TOPIC = "/booster_t2/mujoco/cmd_vel"
   30  ODOMETRY_TOPIC = "/booster_t2/mujoco/odom"
   31  WATCHDOG_SECONDS = 0.5
   32  COMMAND_LIMITS = (0.50, 0.25, 0.65)
   33  STOP_COMMAND = (0.0, 0.0, 0.0)
   34  
   35  
   36  class WalkController(MujocoController):
   37      """Keep the upstream inference and actuator loop, with commands from this demo."""
   38  
   39      def update_vel_command(self):
   40          """Commands are already set before stepping the upstream controller."""
   41  
   42      def verify_model_order(self):
   43          model = self.mj_model
   44          order = list(self.robot.cfg.joint_names)
   45          joints = [model.joint(i).name for i in range(1, model.njnt)]
   46          motors = [model.joint(int(i)).name for i in model.actuator_trnid[:, 0]]
   47          if joints != order or motors != order:
   48              raise RuntimeError("The MuJoCo model's joint and motor order must match the T2 policy.")
   49          if not math.isclose(self.cfg.policy_dt, model.opt.timestep * self.decimation):
   50              raise RuntimeError("The MuJoCo timestep and decimation must match the T2 policy period.")
   51  
   52      def step(self, command, *, head_yaw=None):
   53          self.vel_command.lin_vel_x, self.vel_command.lin_vel_y, self.vel_command.ang_vel_yaw = command
   54          self.update_state()
   55          targets = self.policy_step()
   56          if head_yaw is not None:
   57              targets[self.mj_model.joint("aa_head_yaw_joint").id - 1] = head_yaw
   58          if self.is_running:
   59              self.ctrl_step(targets)
   60          if not self.is_running or self.mj_data.qpos[2] < 0.45:
   61              raise RuntimeError("The simulated T2 fell. Restart the demo to reset its pose.")
   62  
   63  
   64  class WalkIO(Node):
   65      def __init__(self):
   66          super().__init__("booster_t2_mujoco_walk")
   67          self.command = STOP_COMMAND
   68          self.received_at = -math.inf
   69          self.create_subscription(Twist, COMMAND_TOPIC, self.receive_command, 1)
   70          self.odometry = self.create_publisher(Odometry, ODOMETRY_TOPIC, 10)
   71  
   72      def receive_command(self, msg):
   73          requested = msg.linear.x, msg.linear.y, msg.angular.z
   74          if all(math.isfinite(value) for value in requested):
   75              self.command = tuple(
   76                  max(-limit, min(limit, value))
   77                  for value, limit in zip(requested, COMMAND_LIMITS, strict=True)
   78              )
   79              self.received_at = time.monotonic()
   80  
   81      def current_command(self):
   82          if time.monotonic() - self.received_at > WATCHDOG_SECONDS:
   83              return STOP_COMMAND
   84          return self.command
   85  
   86      def publish_pose(self, data):
   87          msg = Odometry()
   88          msg.header.stamp = self.get_clock().now().to_msg()
   89          msg.header.frame_id = "t2_mujoco_odom"
   90          msg.child_frame_id = "t2_mujoco_base_link"
   91          position, orientation = msg.pose.pose.position, msg.pose.pose.orientation
   92          position.x, position.y, position.z = map(float, data.qpos[:3])
   93          orientation.w, orientation.x, orientation.y, orientation.z = map(float, data.qpos[3:7])
   94          # MuJoCo's free-joint translation velocity is in the world frame.
   95          trunk_rotation = data.body("trunk").xmat.reshape(3, 3)
   96          linear = trunk_rotation.T @ data.qvel[:3]
   97          msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z = map(float, linear)
   98          msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z = map(float, data.qvel[3:6])
   99          self.odometry.publish(msg)
  100  
  101  
  102  def phase_result(label, start, end):
  103      def yaw(pose):
  104          w, x, y, z = pose[3:7]
  105          return math.atan2(2 * (w * z + x * y), 1 - 2 * (y*y + z*z))
  106  
  107      distance = np.linalg.norm(end[:2] - start[:2])
  108      rotation = math.degrees(math.remainder(yaw(end) - yaw(start), math.tau))
  109      print(f"{label} finished. Travel {distance:.2f} m, yaw change {rotation:.1f}°.", flush=True)
  110  
  111  
  112  @contextmanager
  113  def walking_viewer(model, data):
  114      before = set(threading.enumerate())
  115      viewer = mujoco.viewer.launch_passive(model, data, show_left_ui=False, show_right_ui=False)
  116      # MuJoCo's passive handle requests closure asynchronously on Linux.
  117      # Let the render thread finish before Python runs GLFW's exit handler.
  118      threads = [
  119          thread for thread in threading.enumerate()
  120          if thread not in before and thread.name.endswith("(_launch_internal)")
  121      ]
  122      try:
  123          yield viewer
  124      finally:
  125          viewer.close()
  126          for thread in threads:
  127              thread.join()
  128  
  129  
  130  def run(args):
  131      torch.set_num_threads(1)
  132      controller = WalkController(T2WalkTaskCfg())
  133      controller.verify_model_order()
  134      model, data = controller.mj_model, controller.mj_data
  135      controller.update_state()
  136      controller.start()
  137  
  138      with ExitStack() as stack:
  139          stack.callback(controller.stop)
  140          ros = None
  141          if args.ros:
  142              stack.enter_context(rclpy.init(args=[]))
  143              ros = WalkIO()
  144              stack.callback(ros.destroy_node)
  145              print(f"Send simulated velocity commands on {COMMAND_TOPIC}.", flush=True)
  146  
  147          viewer = None
  148          if not args.headless:
  149              viewer = stack.enter_context(walking_viewer(model, data))
  150              with viewer.lock():
  151                  viewer.cam.distance = 3.5
  152                  viewer.cam.elevation = -20
  153                  viewer.cam.azimuth = 120
  154  
  155          next_step = time.monotonic()
  156          phase_start = data.qpos[:7].copy()
  157          phase_index, phase_steps = 0, 0
  158          period = controller.cfg.policy_dt
  159          while ros is None or rclpy.ok():
  160              if viewer is not None and not viewer.is_running():
  161                  return
  162              if ros is not None:
  163                  rclpy.spin_once(ros, timeout_sec=0)
  164                  command = ros.current_command()
  165              elif phase_index == len(DEMO):
  166                  if viewer is None:
  167                      return
  168                  command = STOP_COMMAND
  169              else:
  170                  label, seconds, command = DEMO[phase_index]
  171  
  172              with viewer.lock() if viewer is not None else nullcontext():
  173                  controller.step(command)
  174                  if viewer is not None:
  175                      viewer.cam.lookat[:] = data.qpos[:3]
  176              if ros is not None:
  177                  ros.publish_pose(data)
  178              elif phase_index < len(DEMO):
  179                  phase_steps += 1
  180                  if phase_steps >= round(seconds / period):
  181                      phase_result(label, phase_start, data.qpos)
  182                      phase_start = data.qpos[:7].copy()
  183                      phase_steps = 0
  184                      phase_index += 1
  185                      if phase_index == len(DEMO) and viewer is not None:
  186                          print("Demo complete. Close the MuJoCo window to exit.", flush=True)
  187              if viewer is not None:
  188                  viewer.sync()
  189              if viewer is not None or ros is not None:
  190                  next_step = max(next_step + period, time.monotonic())
  191                  time.sleep(max(0.0, next_step - time.monotonic()))
  192  
  193  
  194  def main():
  195      parser = argparse.ArgumentParser(description=__doc__)
  196      parser.add_argument("--headless", action="store_true", help="Run without the MuJoCo window.")
  197      parser.add_argument("--ros", action="store_true", help="Accept ROS velocity commands and publish simulated odometry.")
  198      try:
  199          run(parser.parse_args())
  200      except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
  201          pass
  202  
  203  
  204  if __name__ == "__main__":
  205      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | """Run Booster Robotics' T2 walking policy under MuJoCo physics.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from contextlib import ExitStack, contextmanager, nullcontext | Python import | from contextlib import ExitStack, contextmanager, nullcontext | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from booster_deploy.controllers.mujoco_controller import MujocoController | Python import | from booster_deploy.controllers.mujoco_controller import MujocoController | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from geometry_msgs.msg import Twist | Python import | from geometry_msgs.msg import Twist | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import mujoco | Python import | import mujoco | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import mujoco.viewer | Python import | import mujoco.viewer | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from nav_msgs.msg import Odometry | Python import | from nav_msgs.msg import Odometry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from tasks.locomotion.robots.t2 import T2WalkTaskCfg | Python import | from tasks.locomotion.robots.t2 import T2WalkTaskCfg | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | import torch | Python import | import torch | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | DEMO = ( | Assignment / annotation | Updates DEMO from (('Stand', 3, (0.0, 0.0, 0.0)), ('Walk forward', 5, (0.5, 0.0, 0.0)), ('Stop', 3, (0.0, 0.0, 0.0)), ('Turn left', 4, (0.0, 0.0, 0.55)), ('Stand', 3, (0.0, 0.0,…. | Evaluated in module / file scope; state changes may affect later calls. | DEMO |
| 23 | ("Stand", 3, (0.0, 0.0, 0.0)), | Statement / continuation | Contributes ("Stand", 3, (0.0, 0.0, 0.0)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ("Walk forward", 5, (0.50, 0.0, 0.0)), | Statement / continuation | Contributes ("Walk forward", 5, (0.50, 0.0, 0.0)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ("Stop", 3, (0.0, 0.0, 0.0)), | Statement / continuation | Contributes ("Stop", 3, (0.0, 0.0, 0.0)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ("Turn left", 4, (0.0, 0.0, 0.55)), | Statement / continuation | Contributes ("Turn left", 4, (0.0, 0.0, 0.55)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | ("Stand", 3, (0.0, 0.0, 0.0)), | Statement / continuation | Contributes ("Stand", 3, (0.0, 0.0, 0.0)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | COMMAND_TOPIC = "/booster_t2/mujoco/cmd_vel" | Assignment / annotation | Updates COMMAND_TOPIC from '/booster_t2/mujoco/cmd_vel'. | Evaluated in module / file scope; state changes may affect later calls. | COMMAND_TOPIC |
| 30 | ODOMETRY_TOPIC = "/booster_t2/mujoco/odom" | Assignment / annotation | Updates ODOMETRY_TOPIC from '/booster_t2/mujoco/odom'. | Evaluated in module / file scope; state changes may affect later calls. | ODOMETRY_TOPIC |
| 31 | WATCHDOG_SECONDS = 0.5 | Assignment / annotation | Updates WATCHDOG_SECONDS from 0.5. | Evaluated in module / file scope; state changes may affect later calls. | WATCHDOG_SECONDS |
| 32 | COMMAND_LIMITS = (0.50, 0.25, 0.65) | Assignment / annotation | Updates COMMAND_LIMITS from (0.5, 0.25, 0.65). | Evaluated in module / file scope; state changes may affect later calls. | COMMAND_LIMITS |
| 33 | STOP_COMMAND = (0.0, 0.0, 0.0) | Assignment / annotation | Updates STOP_COMMAND from (0.0, 0.0, 0.0). | Evaluated in module / file scope; state changes may affect later calls. | STOP_COMMAND |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | class WalkController(MujocoController): | Class definition | Binds WalkController with bases MujocoController. | Class body is evaluated when the definition is reached. | WalkController |
| 37 | """Keep the upstream inference and actuator loop, with commands from this demo.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def update_vel_command(self): | Function definition | Binds update_vel_command with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | update_vel_command |
| 40 | """Commands are already set before stepping the upstream controller.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def verify_model_order(self): | Function definition | Binds verify_model_order with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | verify_model_order |
| 43 | model = self.mj_model | Assignment / annotation | Updates model from self.mj_model. | Evaluated in WalkController.verify_model_order; state changes may affect later calls. | model |
| 44 | order = list(self.robot.cfg.joint_names) | Assignment / annotation | Updates order from list(self.robot.cfg.joint_names). | Evaluated in WalkController.verify_model_order; state changes may affect later calls. | order |
| 45 | joints = [model.joint(i).name for i in range(1, model.njnt)] | Assignment / annotation | Updates joints from [model.joint(i).name for i in range(1, model.njnt)]. | Evaluated in WalkController.verify_model_order; state changes may affect later calls. | joints |
| 46 | motors = [model.joint(int(i)).name for i in model.actuator_trnid[:, 0]] | Assignment / annotation | Updates motors from [model.joint(int(i)).name for i in model.actuator_trnid[:, 0]]. | Evaluated in WalkController.verify_model_order; state changes may affect later calls. | motors |
| 47 | if joints != order or motors != order: | Conditional | Checks joints != order or motors != order. | Only the matching branch executes in WalkController.verify_model_order. | Branch body |
| 48 | raise RuntimeError("The MuJoCo model's joint and motor order must match the T2 policy.") | Exception | Raises RuntimeError("The MuJoCo model's joint and motor order must match the T2 policy."). | Unwinds until a compatible handler catches it. | Exception handlers |
| 49 | if not math.isclose(self.cfg.policy_dt, model.opt.timestep * self.decimation): | Conditional | Checks not math.isclose(self.cfg.policy_dt, model.opt.timestep * self.decimation). | Only the matching branch executes in WalkController.verify_model_order. | Branch body |
| 50 | raise RuntimeError("The MuJoCo timestep and decimation must match the T2 policy period.") | Exception | Raises RuntimeError('The MuJoCo timestep and decimation must match the T2 policy period.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def step(self, command, *, head_yaw=None): | Function definition | Binds step with arguments self, command, *, head_yaw=None . | Defines the callable during module or class initialization; body runs on invocation. | step |
| 53 | self.vel_command.lin_vel_x, self.vel_command.lin_vel_y, self.vel_command.ang_vel_yaw = command | Assignment / annotation | Updates (self.vel_command.lin_vel_x, self.vel_command.lin_vel_y, self.vel_command.ang_vel_yaw) from command. | Evaluated in WalkController.step; state changes may affect later calls. | (self.vel_command.lin_vel_x, self.vel_command.lin_vel_y, self.vel_command.ang_vel_yaw) |
| 54 | self.update_state() | Function or method call | Applies self.update_state to the configured arguments. | Runs when WalkController.step reaches the expression. | self.update_state |
| 55 | targets = self.policy_step() | Assignment / annotation | Updates targets from self.policy_step(). | Evaluated in WalkController.step; state changes may affect later calls. | targets |
| 56 | if head_yaw is not None: | Conditional | Checks head_yaw is not None. | Only the matching branch executes in WalkController.step. | Branch body |
| 57 | targets[self.mj_model.joint("aa_head_yaw_joint").id - 1] = head_yaw | Assignment / annotation | Updates targets[self.mj_model.joint('aa_head_yaw_joint').id - 1] from head_yaw. | Evaluated in WalkController.step; state changes may affect later calls. | targets[self.mj_model.joint('aa_head_yaw_joint').id - 1] |
| 58 | if self.is_running: | Conditional | Checks self.is_running. | Only the matching branch executes in WalkController.step. | Branch body |
| 59 | self.ctrl_step(targets) | Function or method call | Applies self.ctrl_step to targets. | Runs when WalkController.step reaches the expression. | self.ctrl_step |
| 60 | if not self.is_running or self.mj_data.qpos[2] &lt; 0.45: | Conditional | Checks not self.is_running or self.mj_data.qpos[2] &lt; 0.45. | Only the matching branch executes in WalkController.step. | Branch body |
| 61 | raise RuntimeError("The simulated T2 fell. Restart the demo to reset its pose.") | Exception | Raises RuntimeError('The simulated T2 fell. Restart the demo to reset its pose.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | class WalkIO(Node): | Class definition | Binds WalkIO with bases Node. | Class body is evaluated when the definition is reached. | WalkIO |
| 65 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 66 | super().__init__("booster_t2_mujoco_walk") | Function or method call | Applies super().__init__ to 'booster_t2_mujoco_walk'. | Runs when WalkIO.__init__ reaches the expression. | super().__init__ |
| 67 | self.command = STOP_COMMAND | Assignment / annotation | Updates self.command from STOP_COMMAND. | Evaluated in WalkIO.__init__; state changes may affect later calls. | self.command |
| 68 | self.received_at = -math.inf | Assignment / annotation | Updates self.received_at from -math.inf. | Evaluated in WalkIO.__init__; state changes may affect later calls. | self.received_at |
| 69 | self.create_subscription(Twist, COMMAND_TOPIC, self.receive_command, 1) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Twist, COMMAND_TOPIC, self.receive_command, 1. Runs in WalkIO.__init__. | self.create_subscription |
| 70 | self.odometry = self.create_publisher(Odometry, ODOMETRY_TOPIC, 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Odometry, ODOMETRY_TOPIC, 10. Runs in WalkIO.__init__. | self.create_publisher |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def receive_command(self, msg): | Function definition | Binds receive_command with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | receive_command |
| 73 | requested = msg.linear.x, msg.linear.y, msg.angular.z | Assignment / annotation | Updates requested from (msg.linear.x, msg.linear.y, msg.angular.z). | Evaluated in WalkIO.receive_command; state changes may affect later calls. | requested |
| 74 | if all(math.isfinite(value) for value in requested): | Conditional | Checks all((math.isfinite(value) for value in requested)). | Only the matching branch executes in WalkIO.receive_command. | Branch body |
| 75 | self.command = tuple( | Assignment / annotation | Updates self.command from tuple((max(-limit, min(limit, value)) for value, limit in zip(requested, COMMAND_LIMITS, strict=True))). | Evaluated in WalkIO.receive_command; state changes may affect later calls. | self.command |
| 76 | max(-limit, min(limit, value)) | Function or method call | Applies max to -limit, min(limit, value). | Runs when WalkIO.receive_command reaches the expression. | max |
| 77 | for value, limit in zip(requested, COMMAND_LIMITS, strict=True) | Function or method call | Applies zip to requested, COMMAND_LIMITS. | Runs when WalkIO.receive_command reaches the expression. | zip |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | self.received_at = time.monotonic() | Assignment / annotation | Updates self.received_at from time.monotonic(). | Evaluated in WalkIO.receive_command; state changes may affect later calls. | self.received_at |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def current_command(self): | Function definition | Binds current_command with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | current_command |
| 82 | if time.monotonic() - self.received_at &gt; WATCHDOG_SECONDS: | Conditional | Checks time.monotonic() - self.received_at &gt; WATCHDOG_SECONDS. | Only the matching branch executes in WalkIO.current_command. | Branch body |
| 83 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 84 | return self.command | Return | Exits with self.command. | Control and any result return to the caller. | Caller |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def publish_pose(self, data): | Function definition | Binds publish_pose with arguments self, data . | Defines the callable during module or class initialization; body runs on invocation. | publish_pose |
| 87 | msg = Odometry() | Assignment / annotation | Updates msg from Odometry(). | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | msg |
| 88 | msg.header.stamp = self.get_clock().now().to_msg() | Assignment / annotation | Updates msg.header.stamp from self.get_clock().now().to_msg(). | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | msg.header.stamp |
| 89 | msg.header.frame_id = "t2_mujoco_odom" | Assignment / annotation | Updates msg.header.frame_id from 't2_mujoco_odom'. | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | msg.header.frame_id |
| 90 | msg.child_frame_id = "t2_mujoco_base_link" | Assignment / annotation | Updates msg.child_frame_id from 't2_mujoco_base_link'. | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | msg.child_frame_id |
| 91 | position, orientation = msg.pose.pose.position, msg.pose.pose.orientation | Assignment / annotation | Updates (position, orientation) from (msg.pose.pose.position, msg.pose.pose.orientation). | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | (position, orientation) |
| 92 | position.x, position.y, position.z = map(float, data.qpos[:3]) | Assignment / annotation | Updates (position.x, position.y, position.z) from map(float, data.qpos[:3]). | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | (position.x, position.y, position.z) |
| 93 | orientation.w, orientation.x, orientation.y, orientation.z = map(float, data.qpos[3:7]) | Assignment / annotation | Updates (orientation.w, orientation.x, orientation.y, orientation.z) from map(float, data.qpos[3:7]). | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | (orientation.w, orientation.x, orientation.y, orientation.z) |
| 94 | # MuJoCo's free-joint translation velocity is in the world frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | trunk_rotation = data.body("trunk").xmat.reshape(3, 3) | Assignment / annotation | Updates trunk_rotation from data.body('trunk').xmat.reshape(3, 3). | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | trunk_rotation |
| 96 | linear = trunk_rotation.T @ data.qvel[:3] | Assignment / annotation | Updates linear from trunk_rotation.T @ data.qvel[:3]. | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | linear |
| 97 | msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z = map(float, linear) | Assignment / annotation | Updates (msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z) from map(float, linear). | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | (msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z) |
| 98 | msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z = map(float, data.qvel[3:6]) | Assignment / annotation | Updates (msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z) from map(float, data.qvel[3:6]). | Evaluated in WalkIO.publish_pose; state changes may affect later calls. | (msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z) |
| 99 | self.odometry.publish(msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | msg. Runs in WalkIO.publish_pose. | self.odometry.publish |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def phase_result(label, start, end): | Function definition | Binds phase_result with arguments label, start, end . | Defines the callable during module or class initialization; body runs on invocation. | phase_result |
| 103 | def yaw(pose): | Function definition | Binds yaw with arguments pose . | Defines the callable during module or class initialization; body runs on invocation. | yaw |
| 104 | w, x, y, z = pose[3:7] | Assignment / annotation | Updates (w, x, y, z) from pose[3:7]. | Evaluated in phase_result.yaw; state changes may affect later calls. | (w, x, y, z) |
| 105 | return math.atan2(2 * (w * z + x * y), 1 - 2 * (y*y + z*z)) | Return | Exits with math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z)). | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | distance = np.linalg.norm(end[:2] - start[:2]) | Assignment / annotation | Updates distance from np.linalg.norm(end[:2] - start[:2]). | Evaluated in phase_result; state changes may affect later calls. | distance |
| 108 | rotation = math.degrees(math.remainder(yaw(end) - yaw(start), math.tau)) | Assignment / annotation | Updates rotation from math.degrees(math.remainder(yaw(end) - yaw(start), math.tau)). | Evaluated in phase_result; state changes may affect later calls. | rotation |
| 109 | print(f"{label} finished. Travel {distance:.2f} m, yaw change {rotation:.1f}°.", flush=True) | Function or method call | Applies print to f'{label} finished. Travel {distance:.2f} m, yaw change {rotation:.1f}°.'. | Runs when phase_result reaches the expression. | print |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | @contextmanager | Statement / continuation | Contributes @contextmanager to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | def walking_viewer(model, data): | Function definition | Binds walking_viewer with arguments model, data . | Defines the callable during module or class initialization; body runs on invocation. | walking_viewer |
| 114 | before = set(threading.enumerate()) | Assignment / annotation | Updates before from set(threading.enumerate()). | Evaluated in walking_viewer; state changes may affect later calls. | before |
| 115 | viewer = mujoco.viewer.launch_passive(model, data, show_left_ui=False, show_right_ui=False) | Assignment / annotation | Updates viewer from mujoco.viewer.launch_passive(model, data, show_left_ui=False, show_right_ui=False). | Evaluated in walking_viewer; state changes may affect later calls. | viewer |
| 116 | # MuJoCo's passive handle requests closure asynchronously on Linux. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | # Let the render thread finish before Python runs GLFW's exit handler. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | threads = [ | Assignment / annotation | Updates threads from [thread for thread in threading.enumerate() if thread not in before and thread.name.endswith('(_launch_internal)')]. | Evaluated in walking_viewer; state changes may affect later calls. | threads |
| 119 | thread for thread in threading.enumerate() | Function or method call | Applies threading.enumerate to the configured arguments. | Runs when walking_viewer reaches the expression. | threading.enumerate |
| 120 | if thread not in before and thread.name.endswith("(_launch_internal)") | Function or method call | Applies thread.name.endswith to '(_launch_internal)'. | Runs when walking_viewer reaches the expression. | thread.name.endswith |
| 121 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in walking_viewer; effects depend on adjacent lines. | Enclosing construct |
| 123 | yield viewer | Statement / continuation | Contributes yield viewer to the surrounding expression, declaration or configuration. | Interpreted in walking_viewer; effects depend on adjacent lines. | Enclosing construct |
| 124 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in walking_viewer; effects depend on adjacent lines. | Enclosing construct |
| 125 | viewer.close() | Function or method call | Applies viewer.close to the configured arguments. | Runs when walking_viewer reaches the expression. | viewer.close |
| 126 | for thread in threads: | Iteration | Binds thread for members of threads. | Repeats the enclosed operations in walking_viewer. | Loop body |
| 127 | thread.join() | Function or method call | Applies thread.join to the configured arguments. | Runs when walking_viewer reaches the expression. | thread.join |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | def run(args): | Function definition | Binds run with arguments args . | Defines the callable during module or class initialization; body runs on invocation. | run |
| 131 | torch.set_num_threads(1) | Function or method call | Applies torch.set_num_threads to 1. | Runs when run reaches the expression. | torch.set_num_threads |
| 132 | controller = WalkController(T2WalkTaskCfg()) | Assignment / annotation | Updates controller from WalkController(T2WalkTaskCfg()). | Evaluated in run; state changes may affect later calls. | controller |
| 133 | controller.verify_model_order() | Function or method call | Applies controller.verify_model_order to the configured arguments. | Runs when run reaches the expression. | controller.verify_model_order |
| 134 | model, data = controller.mj_model, controller.mj_data | Assignment / annotation | Updates (model, data) from (controller.mj_model, controller.mj_data). | Evaluated in run; state changes may affect later calls. | (model, data) |
| 135 | controller.update_state() | Function or method call | Applies controller.update_state to the configured arguments. | Runs when run reaches the expression. | controller.update_state |
| 136 | controller.start() | Function or method call | Applies controller.start to the configured arguments. | Runs when run reaches the expression. | controller.start |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | with ExitStack() as stack: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 139 | stack.callback(controller.stop) | Function or method call | Applies stack.callback to controller.stop. | Runs when run reaches the expression. | stack.callback |
| 140 | ros = None | Assignment / annotation | Updates ros from None. | Evaluated in run; state changes may affect later calls. | ros |
| 141 | if args.ros: | Conditional | Checks args.ros. | Only the matching branch executes in run. | Branch body |
| 142 | stack.enter_context(rclpy.init(args=[])) | Function or method call | Applies stack.enter_context to rclpy.init(args=[]). | Runs when run reaches the expression. | stack.enter_context |
| 143 | ros = WalkIO() | Assignment / annotation | Updates ros from WalkIO(). | Evaluated in run; state changes may affect later calls. | ros |
| 144 | stack.callback(ros.destroy_node) | Function or method call | Applies stack.callback to ros.destroy_node. | Runs when run reaches the expression. | stack.callback |
| 145 | print(f"Send simulated velocity commands on {COMMAND_TOPIC}.", flush=True) | Function or method call | Applies print to f'Send simulated velocity commands on {COMMAND_TOPIC}.'. | Runs when run reaches the expression. | print |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | viewer = None | Assignment / annotation | Updates viewer from None. | Evaluated in run; state changes may affect later calls. | viewer |
| 148 | if not args.headless: | Conditional | Checks not args.headless. | Only the matching branch executes in run. | Branch body |
| 149 | viewer = stack.enter_context(walking_viewer(model, data)) | Assignment / annotation | Updates viewer from stack.enter_context(walking_viewer(model, data)). | Evaluated in run; state changes may affect later calls. | viewer |
| 150 | with viewer.lock(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 151 | viewer.cam.distance = 3.5 | Assignment / annotation | Updates viewer.cam.distance from 3.5. | Evaluated in run; state changes may affect later calls. | viewer.cam.distance |
| 152 | viewer.cam.elevation = -20 | Assignment / annotation | Updates viewer.cam.elevation from -20. | Evaluated in run; state changes may affect later calls. | viewer.cam.elevation |
| 153 | viewer.cam.azimuth = 120 | Assignment / annotation | Updates viewer.cam.azimuth from 120. | Evaluated in run; state changes may affect later calls. | viewer.cam.azimuth |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | next_step = time.monotonic() | Assignment / annotation | Updates next_step from time.monotonic(). | Evaluated in run; state changes may affect later calls. | next_step |
| 156 | phase_start = data.qpos[:7].copy() | Assignment / annotation | Updates phase_start from data.qpos[:7].copy(). | Evaluated in run; state changes may affect later calls. | phase_start |
| 157 | phase_index, phase_steps = 0, 0 | Assignment / annotation | Updates (phase_index, phase_steps) from (0, 0). | Evaluated in run; state changes may affect later calls. | (phase_index, phase_steps) |
| 158 | period = controller.cfg.policy_dt | Assignment / annotation | Updates period from controller.cfg.policy_dt. | Evaluated in run; state changes may affect later calls. | period |
| 159 | while ros is None or rclpy.ok(): | Conditional loop | Repeats while ros is None or rclpy.ok() is true. | Runs until the guard changes or control exits. | Loop body |
| 160 | if viewer is not None and not viewer.is_running(): | Conditional | Checks viewer is not None and (not viewer.is_running()). | Only the matching branch executes in run. | Branch body |
| 161 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 162 | if ros is not None: | Conditional | Checks ros is not None. | Only the matching branch executes in run. | Branch body |
| 163 | rclpy.spin_once(ros, timeout_sec=0) | API call | Invokes rclpy.spin_once with the resolved arguments. | ros, timeout_sec=0. Runs in run. | rclpy.spin_once |
| 164 | command = ros.current_command() | Assignment / annotation | Updates command from ros.current_command(). | Evaluated in run; state changes may affect later calls. | command |
| 165 | elif phase_index == len(DEMO): | Conditional | Checks phase_index == len(DEMO). | Only the matching branch executes in run. | Branch body |
| 166 | if viewer is None: | Conditional | Checks viewer is None. | Only the matching branch executes in run. | Branch body |
| 167 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 168 | command = STOP_COMMAND | Assignment / annotation | Updates command from STOP_COMMAND. | Evaluated in run; state changes may affect later calls. | command |
| 169 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in run; effects depend on adjacent lines. | Enclosing construct |
| 170 | label, seconds, command = DEMO[phase_index] | Assignment / annotation | Updates (label, seconds, command) from DEMO[phase_index]. | Evaluated in run; state changes may affect later calls. | (label, seconds, command) |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | with viewer.lock() if viewer is not None else nullcontext(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 173 | controller.step(command) | Function or method call | Applies controller.step to command. | Runs when run reaches the expression. | controller.step |
| 174 | if viewer is not None: | Conditional | Checks viewer is not None. | Only the matching branch executes in run. | Branch body |
| 175 | viewer.cam.lookat[:] = data.qpos[:3] | Assignment / annotation | Updates viewer.cam.lookat[:] from data.qpos[:3]. | Evaluated in run; state changes may affect later calls. | viewer.cam.lookat[:] |
| 176 | if ros is not None: | Conditional | Checks ros is not None. | Only the matching branch executes in run. | Branch body |
| 177 | ros.publish_pose(data) | Function or method call | Applies ros.publish_pose to data. | Runs when run reaches the expression. | ros.publish_pose |
| 178 | elif phase_index &lt; len(DEMO): | Conditional | Checks phase_index &lt; len(DEMO). | Only the matching branch executes in run. | Branch body |
| 179 | phase_steps += 1 | Assignment / annotation | Updates phase_steps from 1. | Evaluated in run; state changes may affect later calls. | phase_steps |
| 180 | if phase_steps &gt;= round(seconds / period): | Conditional | Checks phase_steps &gt;= round(seconds / period). | Only the matching branch executes in run. | Branch body |
| 181 | phase_result(label, phase_start, data.qpos) | Function or method call | Applies phase_result to label, phase_start, data.qpos. | Runs when run reaches the expression. | phase_result |
| 182 | phase_start = data.qpos[:7].copy() | Assignment / annotation | Updates phase_start from data.qpos[:7].copy(). | Evaluated in run; state changes may affect later calls. | phase_start |
| 183 | phase_steps = 0 | Assignment / annotation | Updates phase_steps from 0. | Evaluated in run; state changes may affect later calls. | phase_steps |
| 184 | phase_index += 1 | Assignment / annotation | Updates phase_index from 1. | Evaluated in run; state changes may affect later calls. | phase_index |
| 185 | if phase_index == len(DEMO) and viewer is not None: | Conditional | Checks phase_index == len(DEMO) and viewer is not None. | Only the matching branch executes in run. | Branch body |
| 186 | print("Demo complete. Close the MuJoCo window to exit.", flush=True) | Function or method call | Applies print to 'Demo complete. Close the MuJoCo window to exit.'. | Runs when run reaches the expression. | print |
| 187 | if viewer is not None: | Conditional | Checks viewer is not None. | Only the matching branch executes in run. | Branch body |
| 188 | viewer.sync() | Function or method call | Applies viewer.sync to the configured arguments. | Runs when run reaches the expression. | viewer.sync |
| 189 | if viewer is not None or ros is not None: | Conditional | Checks viewer is not None or ros is not None. | Only the matching branch executes in run. | Branch body |
| 190 | next_step = max(next_step + period, time.monotonic()) | Assignment / annotation | Updates next_step from max(next_step + period, time.monotonic()). | Evaluated in run; state changes may affect later calls. | next_step |
| 191 | time.sleep(max(0.0, next_step - time.monotonic())) | Function or method call | Applies time.sleep to max(0.0, next_step - time.monotonic()). | Runs when run reaches the expression. | time.sleep |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 195 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 196 | parser.add_argument("--headless", action="store_true", help="Run without the MuJoCo window.") | Function or method call | Applies parser.add_argument to '--headless'. | Runs when main reaches the expression. | parser.add_argument |
| 197 | parser.add_argument("--ros", action="store_true", help="Accept ROS velocity commands and publish simulated odometry.") | Function or method call | Applies parser.add_argument to '--ros'. | Runs when main reaches the expression. | parser.add_argument |
| 198 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 199 | run(parser.parse_args()) | Function or method call | Applies run to parser.parse_args(). | Runs when main reaches the expression. | run |
| 200 | except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 201 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 205 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-42d88aa5ee82da"></a>

#### 10.1241 Booster_T2/tools/run_t2_walk.sh

- Package and format — · bash · mode depends on caller. 83 lines.
- Role run t2 walk — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry Bash script or sourced environment.
- References [Booster_T2/tools/run_t2_gazebo_walk.py](#f-b5896f9323314c), [Booster_T2/tools/run_t2_walk.py](#f-18a2351b1eaaa4), [Booster_T2/tools/t2_stair_physics_trial.py](part_090.md#f-16218a809bca62).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```bash
    1  #!/usr/bin/env bash
    2  set -eo pipefail
    3  
    4  workspace="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
    5  deploy="${BOOSTER_T2_DEPLOY_DIR:-$workspace/.booster-runtime/booster_deploy}"
    6  python="${BOOSTER_T2_WALK_PYTHON:-$HOME/booster_t2_yolo_venv/bin/python}"
    7  mujoco_python="${BOOSTER_T2_MUJOCO_PYTHON:-$HOME/booster_t2_venv/bin/python}"
    8  
    9  if [[ ! -s "$deploy/tasks/locomotion/robots/t2/models/t2_walk.pt" ]]; then
   10      printf 'Booster Deploy or the T2 walk policy is missing at %s. See Booster_T2/docs/mujoco_walking.md.\n' "$deploy" >&2
   11      exit 1
   12  fi
   13  if [[ ! -x "$python" ]]; then
   14      printf 'Python with PyTorch is missing at %s. Set BOOSTER_T2_WALK_PYTHON or see Booster_T2/docs/mujoco_walking.md.\n' "$python" >&2
   15      exit 1
   16  fi
   17  
   18  source /opt/ros/kilted/setup.bash
   19  export PYTHONPATH="$deploy:$workspace/Booster_T2/assets/booster_assets/src${PYTHONPATH:+:$PYTHONPATH}"
   20  if ! "$python" -c 'import mujoco' >/dev/null 2>&1 && [[ -x "$mujoco_python" ]]; then
   21      mujoco_site="$("$mujoco_python" -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
   22      export PYTHONPATH="$mujoco_site:$PYTHONPATH"
   23  fi
   24  
   25  if [[ "${1:-}" == --stair-physics-trial ]]; then
   26      shift
   27      exec "$python" "$workspace/Booster_T2/tools/t2_stair_physics_trial.py" "$@"
   28  fi
   29  
   30  if [[ "${1:-}" == --gazebo ]]; then
   31      shift
   32      gazebo_runtime="$workspace/Booster_T2/ros2_ws/.gazebo-runtime"
   33      if [[ -f "$gazebo_runtime/setup.bash" ]]; then
   34          source "$gazebo_runtime/setup.bash"
   35      fi
   36      gazebo_clicks=false
   37      headless=false
   38      for argument in "$@"; do
   39          case "$argument" in
   40              --click-to-walk) gazebo_clicks=true ;;
   41              --headless) headless=true ;;
   42          esac
   43      done
   44      if $gazebo_clicks && ! $headless; then
   45          plugin_source="$workspace/Booster_T2/tools/gazebo_walk_goal"
   46          plugin_build="$workspace/.booster-runtime/gazebo-walk-goal"
   47          if (
   48              # The extracted Gazebo packages keep their development files under this root.
   49              cmake_args=()
   50              if [[ -d "$gazebo_runtime/root" ]]; then
   51                  root="$gazebo_runtime/root"
   52                  multiarch="$(gcc -print-multiarch)"
   53                  lib="$root/usr/lib/$multiarch"
   54                  prefixes="$(printf '%s;' "$root"/opt/ros/kilted/opt/* /opt/ros/kilted/opt/* "$root/usr")"
   55                  export PKG_CONFIG_PATH="$lib/pkgconfig:$root/usr/share/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
   56                  export LIBRARY_PATH="$lib${LIBRARY_PATH:+:$LIBRARY_PATH}"
   57                  cmake_args+=("-DCMAKE_PREFIX_PATH=$prefixes")
   58                  if [[ -d "$lib/cmake/Qt5QuickControls2" ]]; then
   59                      cmake_args+=("-DQt5QuickControls2_DIR=$lib/cmake/Qt5QuickControls2")
   60                  fi
   61                  if [[ -e "$lib/libprotobuf.so" ]]; then
   62                      cmake_args+=("-DProtobuf_INCLUDE_DIR=$root/usr/include" "-DProtobuf_LIBRARY=$lib/libprotobuf.so")
   63                  elif [[ -L "$lib/libprotobuf.so" ]]; then
   64                      protobuf="$(readlink "$lib/libprotobuf.so")"
   65                      cmake_args+=("-DProtobuf_INCLUDE_DIR=$root/usr/include" "-DProtobuf_LIBRARY=/usr/lib/$multiarch/$protobuf")
   66                  fi
   67              fi
   68              cmake -S "$plugin_source" -B "$plugin_build" "${cmake_args[@]}" &&
   69                  cmake --build "$plugin_build" -j2
   70          ); then
   71              export GZ_GUI_PLUGIN_PATH="$plugin_build${GZ_GUI_PLUGIN_PATH:+:$GZ_GUI_PLUGIN_PATH}"
   72              export BOOSTER_GAZEBO_WALK_GOAL=1
   73          else
   74              printf 'Gazebo click plugin could not build. Use 2D Goal Pose in RViz2.\n' >&2
   75          fi
   76      fi
   77      transport="$(ros2 pkg prefix gz_transport_vendor)/opt/gz_transport_vendor/lib/python"
   78      messages="$(ros2 pkg prefix gz_msgs_vendor)/opt/gz_msgs_vendor/lib/python"
   79      export PYTHONPATH="$transport:$messages:$gazebo_runtime/root/usr/lib/python3/dist-packages:$PYTHONPATH"
   80      exec "$python" "$workspace/Booster_T2/tools/run_t2_gazebo_walk.py" "$@"
   81  fi
   82  
   83  exec "$python" "$workspace/Booster_T2/tools/run_t2_walk.py" "$@"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env bash | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | set -eo pipefail | Shell command / continuation | Assembles or runs set -eo pipefail. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | workspace="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)" | Shell variable assignment | Sets workspace after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 5 | deploy="${BOOSTER_T2_DEPLOY_DIR:-$workspace/.booster-runtime/booster_deploy}" | Shell variable assignment | Sets deploy after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 6 | python="${BOOSTER_T2_WALK_PYTHON:-$HOME/booster_t2_yolo_venv/bin/python}" | Shell variable assignment | Sets python after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 7 | mujoco_python="${BOOSTER_T2_MUJOCO_PYTHON:-$HOME/booster_t2_venv/bin/python}" | Shell variable assignment | Sets mujoco_python after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | if [[ ! -s "$deploy/tasks/locomotion/robots/t2/models/t2_walk.pt" ]]; then | Shell control flow | Controls execution with if [[ ! -s "$deploy/tasks/locomotion/robots/t2/models/t2_walk.pt" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 10 | printf 'Booster Deploy or the T2 walk policy is missing at %s. See Booster_T2/docs/mujoco_walking.md.\\n' "$deploy" &gt;&2 | Shell command / continuation | Assembles or runs printf 'Booster Deploy or the T2 walk policy is missing at %s. See Booster_T2/docs/mujoco_walking.md.\\n' "$deploy" &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 11 | exit 1 | Shell command / continuation | Assembles or runs exit 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 12 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 13 | if [[ ! -x "$python" ]]; then | Shell control flow | Controls execution with if [[ ! -x "$python" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 14 | printf 'Python with PyTorch is missing at %s. Set BOOSTER_T2_WALK_PYTHON or see Booster_T2/docs/mujoco_walking.md.\\n' "$python" &gt;&2 | Shell command / continuation | Assembles or runs printf 'Python with PyTorch is missing at %s. Set BOOSTER_T2_WALK_PYTHON or see Booster_T2/docs/mujoco_walking.md.\\n' "$python" &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 15 | exit 1 | Shell command / continuation | Assembles or runs exit 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 16 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | source /opt/ros/kilted/setup.bash | Shell command / continuation | Assembles or runs source /opt/ros/kilted/setup.bash. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 19 | export PYTHONPATH="$deploy:$workspace/Booster_T2/assets/booster_assets/src${PYTHONPATH:+:$PYTHONPATH}" | Shell command / continuation | Assembles or runs export PYTHONPATH="$deploy:$workspace/Booster_T2/assets/booster_assets/src${PYTHONPATH:+:$PYTHONPATH}". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 20 | if ! "$python" -c 'import mujoco' &gt;/dev/null 2&gt;&1 && [[ -x "$mujoco_python" ]]; then | Shell control flow | Controls execution with if ! "$python" -c 'import mujoco' &gt;/dev/null 2&gt;&1 && [[ -x "$mujoco_python" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 21 | mujoco_site="$("$mujoco_python" -c 'import sysconfig; print(sysconfig.get_path("purelib"))')" | Shell variable assignment | Sets mujoco_site after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 22 | export PYTHONPATH="$mujoco_site:$PYTHONPATH" | Shell command / continuation | Assembles or runs export PYTHONPATH="$mujoco_site:$PYTHONPATH". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 23 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | if [[ "${1:-}" == --stair-physics-trial ]]; then | Shell control flow | Controls execution with if [[ "${1:-}" == --stair-physics-trial ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 26 | shift | Shell command / continuation | Assembles or runs shift. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 27 | exec "$python" "$workspace/Booster_T2/tools/t2_stair_physics_trial.py" "$@" | Shell command / continuation | Assembles or runs exec "$python" "$workspace/Booster_T2/tools/t2_stair_physics_trial.py" "$@". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 28 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | if [[ "${1:-}" == --gazebo ]]; then | Shell control flow | Controls execution with if [[ "${1:-}" == --gazebo ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 31 | shift | Shell command / continuation | Assembles or runs shift. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 32 | gazebo_runtime="$workspace/Booster_T2/ros2_ws/.gazebo-runtime" | Shell variable assignment | Sets gazebo_runtime after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 33 | if [[ -f "$gazebo_runtime/setup.bash" ]]; then | Shell control flow | Controls execution with if [[ -f "$gazebo_runtime/setup.bash" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 34 | source "$gazebo_runtime/setup.bash" | Shell command / continuation | Assembles or runs source "$gazebo_runtime/setup.bash". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 35 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 36 | gazebo_clicks=false | Shell variable assignment | Sets gazebo_clicks after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 37 | headless=false | Shell variable assignment | Sets headless after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 38 | for argument in "$@"; do | Shell control flow | Controls execution with for argument in "$@"; do. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 39 | case "$argument" in | Shell control flow | Controls execution with case "$argument" in. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 40 | --click-to-walk) gazebo_clicks=true ;; | Shell command / continuation | Assembles or runs --click-to-walk) gazebo_clicks=true ;;. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 41 | --headless) headless=true ;; | Shell command / continuation | Assembles or runs --headless) headless=true ;;. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 42 | esac | Shell control flow | Controls execution with esac. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 43 | done | Shell control flow | Controls execution with done. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 44 | if $gazebo_clicks && ! $headless; then | Shell control flow | Controls execution with if $gazebo_clicks && ! $headless; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 45 | plugin_source="$workspace/Booster_T2/tools/gazebo_walk_goal" | Shell variable assignment | Sets plugin_source after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 46 | plugin_build="$workspace/.booster-runtime/gazebo-walk-goal" | Shell variable assignment | Sets plugin_build after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 47 | if ( | Shell control flow | Controls execution with if (. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 48 | # The extracted Gazebo packages keep their development files under this root. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | cmake_args=() | Shell variable assignment | Sets cmake_args after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 50 | if [[ -d "$gazebo_runtime/root" ]]; then | Shell control flow | Controls execution with if [[ -d "$gazebo_runtime/root" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 51 | root="$gazebo_runtime/root" | Shell variable assignment | Sets root after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 52 | multiarch="$(gcc -print-multiarch)" | Shell variable assignment | Sets multiarch after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 53 | lib="$root/usr/lib/$multiarch" | Shell variable assignment | Sets lib after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 54 | prefixes="$(printf '%s;' "$root"/opt/ros/kilted/opt/* /opt/ros/kilted/opt/* "$root/usr")" | Shell variable assignment | Sets prefixes after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 55 | export PKG_CONFIG_PATH="$lib/pkgconfig:$root/usr/share/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}" | Shell command / continuation | Assembles or runs export PKG_CONFIG_PATH="$lib/pkgconfig:$root/usr/share/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 56 | export LIBRARY_PATH="$lib${LIBRARY_PATH:+:$LIBRARY_PATH}" | Shell command / continuation | Assembles or runs export LIBRARY_PATH="$lib${LIBRARY_PATH:+:$LIBRARY_PATH}". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 57 | cmake_args+=("-DCMAKE_PREFIX_PATH=$prefixes") | Shell command / continuation | Assembles or runs cmake_args+=("-DCMAKE_PREFIX_PATH=$prefixes"). | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 58 | if [[ -d "$lib/cmake/Qt5QuickControls2" ]]; then | Shell control flow | Controls execution with if [[ -d "$lib/cmake/Qt5QuickControls2" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 59 | cmake_args+=("-DQt5QuickControls2_DIR=$lib/cmake/Qt5QuickControls2") | Shell command / continuation | Assembles or runs cmake_args+=("-DQt5QuickControls2_DIR=$lib/cmake/Qt5QuickControls2"). | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 60 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 61 | if [[ -e "$lib/libprotobuf.so" ]]; then | Shell control flow | Controls execution with if [[ -e "$lib/libprotobuf.so" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 62 | cmake_args+=("-DProtobuf_INCLUDE_DIR=$root/usr/include" "-DProtobuf_LIBRARY=$lib/libprotobuf.so") | Shell command / continuation | Assembles or runs cmake_args+=("-DProtobuf_INCLUDE_DIR=$root/usr/include" "-DProtobuf_LIBRARY=$lib/libprotobuf.so"). | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 63 | elif [[ -L "$lib/libprotobuf.so" ]]; then | Shell control flow | Controls execution with elif [[ -L "$lib/libprotobuf.so" ]]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 64 | protobuf="$(readlink "$lib/libprotobuf.so")" | Shell variable assignment | Sets protobuf after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 65 | cmake_args+=("-DProtobuf_INCLUDE_DIR=$root/usr/include" "-DProtobuf_LIBRARY=/usr/lib/$multiarch/$protobuf") | Shell command / continuation | Assembles or runs cmake_args+=("-DProtobuf_INCLUDE_DIR=$root/usr/include" "-DProtobuf_LIBRARY=/usr/lib/$multiarch/$protobuf"). | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 66 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 67 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 68 | cmake -S "$plugin_source" -B "$plugin_build" "${cmake_args[@]}" && | Shell command / continuation | Assembles or runs cmake -S "$plugin_source" -B "$plugin_build" "${cmake_args[@]}" &&. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 69 | cmake --build "$plugin_build" -j2 | Shell command / continuation | Assembles or runs cmake --build "$plugin_build" -j2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 70 | ); then | Shell command / continuation | Assembles or runs ); then. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 71 | export GZ_GUI_PLUGIN_PATH="$plugin_build${GZ_GUI_PLUGIN_PATH:+:$GZ_GUI_PLUGIN_PATH}" | Shell command / continuation | Assembles or runs export GZ_GUI_PLUGIN_PATH="$plugin_build${GZ_GUI_PLUGIN_PATH:+:$GZ_GUI_PLUGIN_PATH}". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 72 | export BOOSTER_GAZEBO_WALK_GOAL=1 | Shell command / continuation | Assembles or runs export BOOSTER_GAZEBO_WALK_GOAL=1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 73 | else | Shell control flow | Controls execution with else. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 74 | printf 'Gazebo click plugin could not build. Use 2D Goal Pose in RViz2.\\n' &gt;&2 | Shell command / continuation | Assembles or runs printf 'Gazebo click plugin could not build. Use 2D Goal Pose in RViz2.\\n' &gt;&2. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 75 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 76 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 77 | transport="$(ros2 pkg prefix gz_transport_vendor)/opt/gz_transport_vendor/lib/python" | Shell variable assignment | Sets transport after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 78 | messages="$(ros2 pkg prefix gz_msgs_vendor)/opt/gz_msgs_vendor/lib/python" | Shell variable assignment | Sets messages after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 79 | export PYTHONPATH="$transport:$messages:$gazebo_runtime/root/usr/lib/python3/dist-packages:$PYTHONPATH" | Shell command / continuation | Assembles or runs export PYTHONPATH="$transport:$messages:$gazebo_runtime/root/usr/lib/python3/dist-packages:$PYTHONPATH". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 80 | exec "$python" "$workspace/Booster_T2/tools/run_t2_gazebo_walk.py" "$@" | Shell command / continuation | Assembles or runs exec "$python" "$workspace/Booster_T2/tools/run_t2_gazebo_walk.py" "$@". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 81 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | exec "$python" "$workspace/Booster_T2/tools/run_t2_walk.py" "$@" | Shell command / continuation | Assembles or runs exec "$python" "$workspace/Booster_T2/tools/run_t2_walk.py" "$@". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |

<a id="f-f62d6c87446e24"></a>

#### 10.1242 Booster_T2/tools/t2_corridor_course.py

- Package and format — · python · mode depends on caller. 182 lines.
- Role The shared corridor survey and its MuJoCo contact geometry..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml](part_028.md#f-680829c6eaa2af), [Booster_T2/tools/run_t2_gazebo_preview.py](#f-7666ab75992e13), [Booster_T2/tools/run_t2_walk.py](#f-18a2351b1eaaa4), [Booster_T2/tools/t2_corridor_stairs.py](#f-ac08116b3c3592).
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](#f-b5896f9323314c), [Booster_T2/tools/t2_stair_physics_trial.py](part_090.md#f-16218a809bca62).
- Definitions pose L24, collision_parts L34, with_corridor_collisions L49, CorridorContacts L96, CorridorSurvey L115, __init__ L97, obstacle L105, __init__ L116, command L131.

**Original source with line numbers**

```python
    1  """The shared corridor survey and its MuJoCo contact geometry."""
    2  
    3  from collections.abc import Iterator
    4  import math
    5  from pathlib import Path
    6  from xml.etree import ElementTree as ET
    7  
    8  import mujoco
    9  import numpy as np
   10  from scipy.spatial.transform import Rotation
   11  import yaml
   12  
   13  from run_t2_gazebo_preview import PROJECT, SLAM
   14  from run_t2_walk import STOP_COMMAND
   15  from t2_corridor_stairs import cut_floor, staircase_model
   16  
   17  
   18  DESK_NAME = "exploration_test_desk"
   19  DESK_SIZE = (0.48, 0.54, 0.76)
   20  DESK_HIDDEN = (3.25, -0.32, -1.0)
   21  DESK_POSITION = (3.25, -0.32, DESK_SIZE[2] / 2)
   22  
   23  
   24  def pose(element):
   25      definition = element.find("pose")
   26      if definition is None:
   27          return np.zeros(3), Rotation.identity()
   28      if definition.get("relative_to"):
   29          raise ValueError("Corridor collision has an unsupported relative_to frame.")
   30      values = np.fromstring(definition.text, sep=" ")
   31      return values[:3], Rotation.from_euler("xyz", values[3:])
   32  
   33  
   34  def collision_parts(*, stair_rise=None) -> Iterator:
   35      world = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf").find("world")
   36      if stair_rise is not None:
   37          cut_floor(world)
   38          world.append(staircase_model(stair_rise))
   39      for model in world.findall("model"):
   40          yield model, *pose(model)
   41      for include in world.findall("include"):
   42          uri = include.findtext("uri").removeprefix("model://")
   43          if uri == "corridor_cart":
   44              continue
   45          model = ET.parse(SLAM / "models" / uri / "model.sdf").find("model")
   46          yield model, *pose(include)
   47  
   48  
   49  def with_corridor_collisions(directory, *, insert_desk=False, stair_rise=None):
   50      source = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml"
   51      xml = ET.parse(source)
   52      xml.find("compiler").set("meshdir", str(source.parent / "meshes"))
   53      world = xml.find("worldbody")
   54      if stair_rise is not None:
   55          world.remove(world.find("geom[@name='floor']"))
   56      count = 0
   57      for model, origin, rotation in collision_parts(stair_rise=stair_rise):
   58          for link in model.findall("link"):
   59              link_pos, link_rot = pose(link)
   60              for collision in link.findall("collision"):
   61                  name = collision.get("name")
   62                  if name == "foundation_collision":
   63                      continue  # The existing MJCF floor has the same walking surface at z=0.
   64                  geometry = collision.find("geometry")[0]
   65                  if geometry.tag == "box":
   66                      size = np.fromstring(geometry.findtext("size"), sep=" ") / 2
   67                  elif geometry.tag == "cylinder":
   68                      size = (float(geometry.findtext("radius")), float(geometry.findtext("length")) / 2)
   69                  elif geometry.tag == "sphere":
   70                      size = (float(geometry.findtext("radius")),)
   71                  else:
   72                      raise ValueError(f"Unsupported corridor collision type: {geometry.tag}")
   73                  p, r = pose(collision)
   74                  position = origin + rotation.apply(link_pos + link_rot.apply(p))
   75                  x, y, z, w = (rotation * link_rot * r).as_quat()
   76                  ET.SubElement(world, "geom", {
   77                      "name": f"corridor_{count}_{name}", "type": geometry.tag,
   78                      "pos": " ".join(map(str, position)), "quat": f"{w} {x} {y} {z}",
   79                      "size": " ".join(map(str, size)), "friction": "0.8 0.005 0.0001",
   80                  })
   81                  count += 1
   82      if insert_desk:
   83          body = ET.SubElement(world, "body", {
   84              "name": DESK_NAME, "mocap": "true", "pos": " ".join(map(str, DESK_HIDDEN)),
   85          })
   86          ET.SubElement(body, "geom", {
   87              "name": f"corridor_{DESK_NAME}", "type": "box",
   88              "size": " ".join(str(size / 2) for size in DESK_SIZE), "friction": "0.8 0.005 0.0001",
   89          })
   90          count += 1
   91      path = directory / "t2_corridor.xml"
   92      xml.write(path, encoding="utf-8")
   93      return path, count
   94  
   95  
   96  class CorridorContacts:
   97      def __init__(self, model):
   98          self.geometry = {}
   99          for i in range(model.ngeom):
  100              name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, i) or ""
  101              if name.startswith("corridor_") and "threshold" not in name:
  102                  self.geometry[i] = name
  103          self.robot_geoms = set(np.flatnonzero(model.geom_bodyid != 0)) - self.geometry.keys()
  104  
  105      def obstacle(self, data):
  106          for contact in data.contact:
  107              first, second = contact.geom1, contact.geom2
  108              if second in self.geometry:
  109                  first, second = second, first
  110              if first in self.geometry and second in self.robot_geoms:
  111                  return self.geometry[first]
  112          return None
  113  
  114  
  115  class CorridorSurvey:
  116      def __init__(self, model, *, face_start_heading=False):
  117          config = SLAM / "config/gazebo_corridor_survey.yaml"
  118          params = yaml.safe_load(config.read_text())["gazebo_corridor_mission"]["ros__parameters"]
  119          self.points = np.asarray(params["survey_waypoints"]).reshape(-1, 2)
  120          self.stations = dict(zip(params["inspection_indices"], params["inspection_names"], strict=True))
  121          self.index = 0
  122          self.ready_at = 3.0
  123          self.aligned_since = None
  124          self.started_at = self.ready_at
  125          self.inspected = []
  126          self.stop_at = None
  127          self.done = False
  128          self.face_start_heading = face_start_heading
  129          self.contacts = CorridorContacts(model)
  130  
  131      def command(self, data):
  132          obstacle = self.contacts.obstacle(data)
  133          if obstacle:
  134              raise RuntimeError(f"Route stopped at contact with {obstacle}.")
  135          now = data.time
  136          if now < self.ready_at:
  137              return STOP_COMMAND
  138          w, x, y, z = data.qpos[3:7]
  139          yaw = math.atan2(2 * (w*z + x*y), 1 - 2 * (y*y + z*z))
  140          if self.index == len(self.points):
  141              if self.face_start_heading and self.stop_at is None and abs(yaw) > 0.10:
  142                  if now - self.started_at > 25:
  143                      raise RuntimeError("The T2 could not align at the survey start.")
  144                  return 0.0, 0.0, float(np.clip(-1.6 * yaw, -0.5, 0.5))
  145              if self.stop_at is None:
  146                  self.stop_at = now + 2.0
  147              self.done = now >= self.stop_at
  148              return STOP_COMMAND
  149          if now - self.started_at > 65:
  150              raise RuntimeError(f"The T2 could not reach corridor waypoint {self.index + 1}.")
  151  
  152          position = data.qpos[:2]
  153          delta = self.points[self.index] - position
  154          distance = float(np.linalg.norm(delta))
  155          station = self.stations.get(self.index)
  156          tolerance = 0.20 if station else 0.17
  157          if distance <= tolerance or self.aligned_since is not None:
  158              if station:
  159                  if self.aligned_since is None:
  160                      last = self.points[self.index - 1] if self.index else np.zeros(2)
  161                      direction = self.points[self.index] - last
  162                      error = math.remainder(math.atan2(direction[1], direction[0]) - yaw, math.tau)
  163                      if abs(error) > 0.11:
  164                          return 0.0, 0.0, float(np.clip(1.6 * error, -0.5, 0.5))
  165                      # Once the inspection begins, let the gait settle without
  166                      # restarting the hold as the robot shifts its weight.
  167                      self.aligned_since = now
  168                      print(f"Inspecting {station} at ({position[0]:.2f}, {position[1]:.2f}).", flush=True)
  169                  if now - self.aligned_since < 2.5:
  170                      return STOP_COMMAND
  171                  self.inspected.append(station)
  172              self.index += 1
  173              self.started_at = now
  174              self.aligned_since = None
  175              return STOP_COMMAND
  176  
  177          bearing = math.atan2(delta[1], delta[0])
  178          error = math.remainder(bearing - yaw, math.tau)
  179          speed = min(0.42, max(0.09, 0.68 * (distance - 0.09)))
  180          forward = speed * max(0.0, 1 - abs(error) / 0.48)
  181          turn = float(np.clip(1.85 * error, -0.6, 0.6))
  182          return forward, 0.0, turn
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The shared corridor survey and its MuJoCo contact geometry.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from collections.abc import Iterator | Python import | from collections.abc import Iterator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from xml.etree import ElementTree as ET | Python import | from xml.etree import ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import mujoco | Python import | import mujoco | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from scipy.spatial.transform import Rotation | Python import | from scipy.spatial.transform import Rotation | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import yaml | Python import | import yaml | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from run_t2_gazebo_preview import PROJECT, SLAM | Python import | from run_t2_gazebo_preview import PROJECT, SLAM | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from run_t2_walk import STOP_COMMAND | Python import | from run_t2_walk import STOP_COMMAND | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from t2_corridor_stairs import cut_floor, staircase_model | Python import | from t2_corridor_stairs import cut_floor, staircase_model | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | DESK_NAME = "exploration_test_desk" | Assignment / annotation | Updates DESK_NAME from 'exploration_test_desk'. | Evaluated in module / file scope; state changes may affect later calls. | DESK_NAME |
| 19 | DESK_SIZE = (0.48, 0.54, 0.76) | Assignment / annotation | Updates DESK_SIZE from (0.48, 0.54, 0.76). | Evaluated in module / file scope; state changes may affect later calls. | DESK_SIZE |
| 20 | DESK_HIDDEN = (3.25, -0.32, -1.0) | Assignment / annotation | Updates DESK_HIDDEN from (3.25, -0.32, -1.0). | Evaluated in module / file scope; state changes may affect later calls. | DESK_HIDDEN |
| 21 | DESK_POSITION = (3.25, -0.32, DESK_SIZE[2] / 2) | Assignment / annotation | Updates DESK_POSITION from (3.25, -0.32, DESK_SIZE[2] / 2). | Evaluated in module / file scope; state changes may affect later calls. | DESK_POSITION |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | def pose(element): | Function definition | Binds pose with arguments element . | Defines the callable during module or class initialization; body runs on invocation. | pose |
| 25 | definition = element.find("pose") | Assignment / annotation | Updates definition from element.find('pose'). | Evaluated in pose; state changes may affect later calls. | definition |
| 26 | if definition is None: | Conditional | Checks definition is None. | Only the matching branch executes in pose. | Branch body |
| 27 | return np.zeros(3), Rotation.identity() | Return | Exits with (np.zeros(3), Rotation.identity()). | Control and any result return to the caller. | Caller |
| 28 | if definition.get("relative_to"): | Conditional | Checks definition.get('relative_to'). | Only the matching branch executes in pose. | Branch body |
| 29 | raise ValueError("Corridor collision has an unsupported relative_to frame.") | Exception | Raises ValueError('Corridor collision has an unsupported relative_to frame.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 30 | values = np.fromstring(definition.text, sep=" ") | Assignment / annotation | Updates values from np.fromstring(definition.text, sep=' '). | Evaluated in pose; state changes may affect later calls. | values |
| 31 | return values[:3], Rotation.from_euler("xyz", values[3:]) | Return | Exits with (values[:3], Rotation.from_euler('xyz', values[3:])). | Control and any result return to the caller. | Caller |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def collision_parts(*, stair_rise=None) -&gt; Iterator: | Function definition | Binds collision_parts with arguments *, stair_rise=None . | Defines the callable during module or class initialization; body runs on invocation. | collision_parts |
| 35 | world = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf").find("world") | Assignment / annotation | Updates world from ET.parse(SLAM / 'worlds/booster_rgbd_corridor.sdf').find('world'). | Evaluated in collision_parts; state changes may affect later calls. | world |
| 36 | if stair_rise is not None: | Conditional | Checks stair_rise is not None. | Only the matching branch executes in collision_parts. | Branch body |
| 37 | cut_floor(world) | Function or method call | Applies cut_floor to world. | Runs when collision_parts reaches the expression. | cut_floor |
| 38 | world.append(staircase_model(stair_rise)) | Function or method call | Applies world.append to staircase_model(stair_rise). | Runs when collision_parts reaches the expression. | world.append |
| 39 | for model in world.findall("model"): | Iteration | Binds model for members of world.findall('model'). | Repeats the enclosed operations in collision_parts. | Loop body |
| 40 | yield model, *pose(model) | Function or method call | Applies pose to model. | Runs when collision_parts reaches the expression. | pose |
| 41 | for include in world.findall("include"): | Iteration | Binds include for members of world.findall('include'). | Repeats the enclosed operations in collision_parts. | Loop body |
| 42 | uri = include.findtext("uri").removeprefix("model://") | Assignment / annotation | Updates uri from include.findtext('uri').removeprefix('model://'). | Evaluated in collision_parts; state changes may affect later calls. | uri |
| 43 | if uri == "corridor_cart": | Conditional | Checks uri == 'corridor_cart'. | Only the matching branch executes in collision_parts. | Branch body |
| 44 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in collision_parts; effects depend on adjacent lines. | Enclosing construct |
| 45 | model = ET.parse(SLAM / "models" / uri / "model.sdf").find("model") | Assignment / annotation | Updates model from ET.parse(SLAM / 'models' / uri / 'model.sdf').find('model'). | Evaluated in collision_parts; state changes may affect later calls. | model |
| 46 | yield model, *pose(include) | Function or method call | Applies pose to include. | Runs when collision_parts reaches the expression. | pose |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def with_corridor_collisions(directory, *, insert_desk=False, stair_rise=None): | Function definition | Binds with_corridor_collisions with arguments directory, *, insert_desk=False, stair_rise=None . | Defines the callable during module or class initialization; body runs on invocation. | with_corridor_collisions |
| 50 | source = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml" | Assignment / annotation | Updates source from PROJECT / 'assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml'. | Evaluated in with_corridor_collisions; state changes may affect later calls. | source |
| 51 | xml = ET.parse(source) | Assignment / annotation | Updates xml from ET.parse(source). | Evaluated in with_corridor_collisions; state changes may affect later calls. | xml |
| 52 | xml.find("compiler").set("meshdir", str(source.parent / "meshes")) | Function or method call | Applies xml.find('compiler').set to 'meshdir', str(source.parent / 'meshes'). | Runs when with_corridor_collisions reaches the expression. | xml.find('compiler').set |
| 53 | world = xml.find("worldbody") | Assignment / annotation | Updates world from xml.find('worldbody'). | Evaluated in with_corridor_collisions; state changes may affect later calls. | world |
| 54 | if stair_rise is not None: | Conditional | Checks stair_rise is not None. | Only the matching branch executes in with_corridor_collisions. | Branch body |
| 55 | world.remove(world.find("geom[@name='floor']")) | Function or method call | Applies world.remove to world.find("geom[@name='floor']"). | Runs when with_corridor_collisions reaches the expression. | world.remove |
| 56 | count = 0 | Assignment / annotation | Updates count from 0. | Evaluated in with_corridor_collisions; state changes may affect later calls. | count |
| 57 | for model, origin, rotation in collision_parts(stair_rise=stair_rise): | Iteration | Binds (model, origin, rotation) for members of collision_parts(stair_rise=stair_rise). | Repeats the enclosed operations in with_corridor_collisions. | Loop body |
| 58 | for link in model.findall("link"): | Iteration | Binds link for members of model.findall('link'). | Repeats the enclosed operations in with_corridor_collisions. | Loop body |
| 59 | link_pos, link_rot = pose(link) | Assignment / annotation | Updates (link_pos, link_rot) from pose(link). | Evaluated in with_corridor_collisions; state changes may affect later calls. | (link_pos, link_rot) |
| 60 | for collision in link.findall("collision"): | Iteration | Binds collision for members of link.findall('collision'). | Repeats the enclosed operations in with_corridor_collisions. | Loop body |
| 61 | name = collision.get("name") | Assignment / annotation | Updates name from collision.get('name'). | Evaluated in with_corridor_collisions; state changes may affect later calls. | name |
| 62 | if name == "foundation_collision": | Conditional | Checks name == 'foundation_collision'. | Only the matching branch executes in with_corridor_collisions. | Branch body |
| 63 | continue  # The existing MJCF floor has the same walking surface at z=0. | Statement / continuation | Contributes continue # The existing MJCF floor has the same walking surface at z=0. to the surrounding expression, declaration or configuration. | Interpreted in with_corridor_collisions; effects depend on adjacent lines. | Enclosing construct |
| 64 | geometry = collision.find("geometry")[0] | Assignment / annotation | Updates geometry from collision.find('geometry')[0]. | Evaluated in with_corridor_collisions; state changes may affect later calls. | geometry |
| 65 | if geometry.tag == "box": | Conditional | Checks geometry.tag == 'box'. | Only the matching branch executes in with_corridor_collisions. | Branch body |
| 66 | size = np.fromstring(geometry.findtext("size"), sep=" ") / 2 | Assignment / annotation | Updates size from np.fromstring(geometry.findtext('size'), sep=' ') / 2. | Evaluated in with_corridor_collisions; state changes may affect later calls. | size |
| 67 | elif geometry.tag == "cylinder": | Conditional | Checks geometry.tag == 'cylinder'. | Only the matching branch executes in with_corridor_collisions. | Branch body |
| 68 | size = (float(geometry.findtext("radius")), float(geometry.findtext("length")) / 2) | Assignment / annotation | Updates size from (float(geometry.findtext('radius')), float(geometry.findtext('length')) / 2). | Evaluated in with_corridor_collisions; state changes may affect later calls. | size |
| 69 | elif geometry.tag == "sphere": | Conditional | Checks geometry.tag == 'sphere'. | Only the matching branch executes in with_corridor_collisions. | Branch body |
| 70 | size = (float(geometry.findtext("radius")),) | Assignment / annotation | Updates size from (float(geometry.findtext('radius')),). | Evaluated in with_corridor_collisions; state changes may affect later calls. | size |
| 71 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in with_corridor_collisions; effects depend on adjacent lines. | Enclosing construct |
| 72 | raise ValueError(f"Unsupported corridor collision type: {geometry.tag}") | Exception | Raises ValueError(f'Unsupported corridor collision type: {geometry.tag}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 73 | p, r = pose(collision) | Assignment / annotation | Updates (p, r) from pose(collision). | Evaluated in with_corridor_collisions; state changes may affect later calls. | (p, r) |
| 74 | position = origin + rotation.apply(link_pos + link_rot.apply(p)) | Assignment / annotation | Updates position from origin + rotation.apply(link_pos + link_rot.apply(p)). | Evaluated in with_corridor_collisions; state changes may affect later calls. | position |
| 75 | x, y, z, w = (rotation * link_rot * r).as_quat() | Assignment / annotation | Updates (x, y, z, w) from (rotation * link_rot * r).as_quat(). | Evaluated in with_corridor_collisions; state changes may affect later calls. | (x, y, z, w) |
| 76 | ET.SubElement(world, "geom", { | Function or method call | Applies ET.SubElement to world, 'geom', {'name': f'corridor_{count}_{name}', 'type': geometry.tag, 'pos': ' '.join(map(str, position)), 'quat': f'{w} {x} {y} {z}', 'size…. | Runs when with_corridor_collisions reaches the expression. | ET.SubElement |
| 77 | "name": f"corridor_{count}_{name}", "type": geometry.tag, | Statement / continuation | Contributes "name": f"corridor_{count}_{name}", "type": geometry.tag, to the surrounding expression, declaration or configuration. | Interpreted in with_corridor_collisions; effects depend on adjacent lines. | Enclosing construct |
| 78 | "pos": " ".join(map(str, position)), "quat": f"{w} {x} {y} {z}", | Function or method call | Applies ' '.join to map(str, position). | Runs when with_corridor_collisions reaches the expression. | ' '.join |
| 79 | "size": " ".join(map(str, size)), "friction": "0.8 0.005 0.0001", | Function or method call | Applies ' '.join to map(str, size). | Runs when with_corridor_collisions reaches the expression. | ' '.join |
| 80 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in with_corridor_collisions; effects depend on adjacent lines. | Enclosing construct |
| 81 | count += 1 | Assignment / annotation | Updates count from 1. | Evaluated in with_corridor_collisions; state changes may affect later calls. | count |
| 82 | if insert_desk: | Conditional | Checks insert_desk. | Only the matching branch executes in with_corridor_collisions. | Branch body |
| 83 | body = ET.SubElement(world, "body", { | Assignment / annotation | Updates body from ET.SubElement(world, 'body', {'name': DESK_NAME, 'mocap': 'true', 'pos': ' '.join(map(str, DESK_HIDDEN))}). | Evaluated in with_corridor_collisions; state changes may affect later calls. | body |
| 84 | "name": DESK_NAME, "mocap": "true", "pos": " ".join(map(str, DESK_HIDDEN)), | Function or method call | Applies ' '.join to map(str, DESK_HIDDEN). | Runs when with_corridor_collisions reaches the expression. | ' '.join |
| 85 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in with_corridor_collisions; effects depend on adjacent lines. | Enclosing construct |
| 86 | ET.SubElement(body, "geom", { | Function or method call | Applies ET.SubElement to body, 'geom', {'name': f'corridor_{DESK_NAME}', 'type': 'box', 'size': ' '.join((str(size / 2) for size in DESK_SIZE)), 'friction': '0.8 0.005 0…. | Runs when with_corridor_collisions reaches the expression. | ET.SubElement |
| 87 | "name": f"corridor_{DESK_NAME}", "type": "box", | Statement / continuation | Contributes "name": f"corridor_{DESK_NAME}", "type": "box", to the surrounding expression, declaration or configuration. | Interpreted in with_corridor_collisions; effects depend on adjacent lines. | Enclosing construct |
| 88 | "size": " ".join(str(size / 2) for size in DESK_SIZE), "friction": "0.8 0.005 0.0001", | Function or method call | Applies ' '.join to (str(size / 2) for size in DESK_SIZE). | Runs when with_corridor_collisions reaches the expression. | ' '.join |
| 89 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in with_corridor_collisions; effects depend on adjacent lines. | Enclosing construct |
| 90 | count += 1 | Assignment / annotation | Updates count from 1. | Evaluated in with_corridor_collisions; state changes may affect later calls. | count |
| 91 | path = directory / "t2_corridor.xml" | Assignment / annotation | Updates path from directory / 't2_corridor.xml'. | Evaluated in with_corridor_collisions; state changes may affect later calls. | path |
| 92 | xml.write(path, encoding="utf-8") | Function or method call | Applies xml.write to path. | Runs when with_corridor_collisions reaches the expression. | xml.write |
| 93 | return path, count | Return | Exits with (path, count). | Control and any result return to the caller. | Caller |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | class CorridorContacts: | Class definition | Binds CorridorContacts with bases object. | Class body is evaluated when the definition is reached. | CorridorContacts |
| 97 | def __init__(self, model): | Function definition | Binds __init__ with arguments self, model . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 98 | self.geometry = {} | Assignment / annotation | Updates self.geometry from {}. | Evaluated in CorridorContacts.__init__; state changes may affect later calls. | self.geometry |
| 99 | for i in range(model.ngeom): | Iteration | Binds i for members of range(model.ngeom). | Repeats the enclosed operations in CorridorContacts.__init__. | Loop body |
| 100 | name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, i) or "" | Assignment / annotation | Updates name from mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, i) or ''. | Evaluated in CorridorContacts.__init__; state changes may affect later calls. | name |
| 101 | if name.startswith("corridor_") and "threshold" not in name: | Conditional | Checks name.startswith('corridor_') and 'threshold' not in name. | Only the matching branch executes in CorridorContacts.__init__. | Branch body |
| 102 | self.geometry[i] = name | Assignment / annotation | Updates self.geometry[i] from name. | Evaluated in CorridorContacts.__init__; state changes may affect later calls. | self.geometry[i] |
| 103 | self.robot_geoms = set(np.flatnonzero(model.geom_bodyid != 0)) - self.geometry.keys() | Assignment / annotation | Updates self.robot_geoms from set(np.flatnonzero(model.geom_bodyid != 0)) - self.geometry.keys(). | Evaluated in CorridorContacts.__init__; state changes may affect later calls. | self.robot_geoms |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def obstacle(self, data): | Function definition | Binds obstacle with arguments self, data . | Defines the callable during module or class initialization; body runs on invocation. | obstacle |
| 106 | for contact in data.contact: | Iteration | Binds contact for members of data.contact. | Repeats the enclosed operations in CorridorContacts.obstacle. | Loop body |
| 107 | first, second = contact.geom1, contact.geom2 | Assignment / annotation | Updates (first, second) from (contact.geom1, contact.geom2). | Evaluated in CorridorContacts.obstacle; state changes may affect later calls. | (first, second) |
| 108 | if second in self.geometry: | Conditional | Checks second in self.geometry. | Only the matching branch executes in CorridorContacts.obstacle. | Branch body |
| 109 | first, second = second, first | Assignment / annotation | Updates (first, second) from (second, first). | Evaluated in CorridorContacts.obstacle; state changes may affect later calls. | (first, second) |
| 110 | if first in self.geometry and second in self.robot_geoms: | Conditional | Checks first in self.geometry and second in self.robot_geoms. | Only the matching branch executes in CorridorContacts.obstacle. | Branch body |
| 111 | return self.geometry[first] | Return | Exits with self.geometry[first]. | Control and any result return to the caller. | Caller |
| 112 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | class CorridorSurvey: | Class definition | Binds CorridorSurvey with bases object. | Class body is evaluated when the definition is reached. | CorridorSurvey |
| 116 | def __init__(self, model, *, face_start_heading=False): | Function definition | Binds __init__ with arguments self, model, *, face_start_heading=False . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 117 | config = SLAM / "config/gazebo_corridor_survey.yaml" | Assignment / annotation | Updates config from SLAM / 'config/gazebo_corridor_survey.yaml'. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | config |
| 118 | params = yaml.safe_load(config.read_text())["gazebo_corridor_mission"]["ros__parameters"] | API call | Invokes yaml.safe_load with the resolved arguments. | config.read_text(). Runs in CorridorSurvey.__init__. | yaml.safe_load |
| 119 | self.points = np.asarray(params["survey_waypoints"]).reshape(-1, 2) | Assignment / annotation | Updates self.points from np.asarray(params['survey_waypoints']).reshape(-1, 2). | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.points |
| 120 | self.stations = dict(zip(params["inspection_indices"], params["inspection_names"], strict=True)) | Assignment / annotation | Updates self.stations from dict(zip(params['inspection_indices'], params['inspection_names'], strict=True)). | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.stations |
| 121 | self.index = 0 | Assignment / annotation | Updates self.index from 0. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.index |
| 122 | self.ready_at = 3.0 | Assignment / annotation | Updates self.ready_at from 3.0. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.ready_at |
| 123 | self.aligned_since = None | Assignment / annotation | Updates self.aligned_since from None. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.aligned_since |
| 124 | self.started_at = self.ready_at | Assignment / annotation | Updates self.started_at from self.ready_at. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.started_at |
| 125 | self.inspected = [] | Assignment / annotation | Updates self.inspected from []. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.inspected |
| 126 | self.stop_at = None | Assignment / annotation | Updates self.stop_at from None. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.stop_at |
| 127 | self.done = False | Assignment / annotation | Updates self.done from False. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.done |
| 128 | self.face_start_heading = face_start_heading | Assignment / annotation | Updates self.face_start_heading from face_start_heading. | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.face_start_heading |
| 129 | self.contacts = CorridorContacts(model) | Assignment / annotation | Updates self.contacts from CorridorContacts(model). | Evaluated in CorridorSurvey.__init__; state changes may affect later calls. | self.contacts |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | def command(self, data): | Function definition | Binds command with arguments self, data . | Defines the callable during module or class initialization; body runs on invocation. | command |
| 132 | obstacle = self.contacts.obstacle(data) | Assignment / annotation | Updates obstacle from self.contacts.obstacle(data). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | obstacle |
| 133 | if obstacle: | Conditional | Checks obstacle. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 134 | raise RuntimeError(f"Route stopped at contact with {obstacle}.") | Exception | Raises RuntimeError(f'Route stopped at contact with {obstacle}.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 135 | now = data.time | Assignment / annotation | Updates now from data.time. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | now |
| 136 | if now &lt; self.ready_at: | Conditional | Checks now &lt; self.ready_at. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 137 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 138 | w, x, y, z = data.qpos[3:7] | Assignment / annotation | Updates (w, x, y, z) from data.qpos[3:7]. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | (w, x, y, z) |
| 139 | yaw = math.atan2(2 * (w*z + x*y), 1 - 2 * (y*y + z*z)) | Assignment / annotation | Updates yaw from math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z)). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | yaw |
| 140 | if self.index == len(self.points): | Conditional | Checks self.index == len(self.points). | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 141 | if self.face_start_heading and self.stop_at is None and abs(yaw) &gt; 0.10: | Conditional | Checks self.face_start_heading and self.stop_at is None and (abs(yaw) &gt; 0.1). | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 142 | if now - self.started_at &gt; 25: | Conditional | Checks now - self.started_at &gt; 25. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 143 | raise RuntimeError("The T2 could not align at the survey start.") | Exception | Raises RuntimeError('The T2 could not align at the survey start.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 144 | return 0.0, 0.0, float(np.clip(-1.6 * yaw, -0.5, 0.5)) | Return | Exits with (0.0, 0.0, float(np.clip(-1.6 * yaw, -0.5, 0.5))). | Control and any result return to the caller. | Caller |
| 145 | if self.stop_at is None: | Conditional | Checks self.stop_at is None. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 146 | self.stop_at = now + 2.0 | Assignment / annotation | Updates self.stop_at from now + 2.0. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | self.stop_at |
| 147 | self.done = now &gt;= self.stop_at | Assignment / annotation | Updates self.done from now &gt;= self.stop_at. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | self.done |
| 148 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 149 | if now - self.started_at &gt; 65: | Conditional | Checks now - self.started_at &gt; 65. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 150 | raise RuntimeError(f"The T2 could not reach corridor waypoint {self.index + 1}.") | Exception | Raises RuntimeError(f'The T2 could not reach corridor waypoint {self.index + 1}.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | position = data.qpos[:2] | Assignment / annotation | Updates position from data.qpos[:2]. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | position |
| 153 | delta = self.points[self.index] - position | Assignment / annotation | Updates delta from self.points[self.index] - position. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | delta |
| 154 | distance = float(np.linalg.norm(delta)) | Assignment / annotation | Updates distance from float(np.linalg.norm(delta)). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | distance |
| 155 | station = self.stations.get(self.index) | Assignment / annotation | Updates station from self.stations.get(self.index). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | station |
| 156 | tolerance = 0.20 if station else 0.17 | Assignment / annotation | Updates tolerance from 0.2 if station else 0.17. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | tolerance |
| 157 | if distance &lt;= tolerance or self.aligned_since is not None: | Conditional | Checks distance &lt;= tolerance or self.aligned_since is not None. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 158 | if station: | Conditional | Checks station. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 159 | if self.aligned_since is None: | Conditional | Checks self.aligned_since is None. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 160 | last = self.points[self.index - 1] if self.index else np.zeros(2) | Assignment / annotation | Updates last from self.points[self.index - 1] if self.index else np.zeros(2). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | last |
| 161 | direction = self.points[self.index] - last | Assignment / annotation | Updates direction from self.points[self.index] - last. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | direction |
| 162 | error = math.remainder(math.atan2(direction[1], direction[0]) - yaw, math.tau) | Assignment / annotation | Updates error from math.remainder(math.atan2(direction[1], direction[0]) - yaw, math.tau). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | error |
| 163 | if abs(error) &gt; 0.11: | Conditional | Checks abs(error) &gt; 0.11. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 164 | return 0.0, 0.0, float(np.clip(1.6 * error, -0.5, 0.5)) | Return | Exits with (0.0, 0.0, float(np.clip(1.6 * error, -0.5, 0.5))). | Control and any result return to the caller. | Caller |
| 165 | # Once the inspection begins, let the gait settle without | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | # restarting the hold as the robot shifts its weight. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 167 | self.aligned_since = now | Assignment / annotation | Updates self.aligned_since from now. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | self.aligned_since |
| 168 | print(f"Inspecting {station} at ({position[0]:.2f}, {position[1]:.2f}).", flush=True) | Function or method call | Applies print to f'Inspecting {station} at ({position[0]:.2f}, {position[1]:.2f}).'. | Runs when CorridorSurvey.command reaches the expression. | print |
| 169 | if now - self.aligned_since &lt; 2.5: | Conditional | Checks now - self.aligned_since &lt; 2.5. | Only the matching branch executes in CorridorSurvey.command. | Branch body |
| 170 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 171 | self.inspected.append(station) | Function or method call | Applies self.inspected.append to station. | Runs when CorridorSurvey.command reaches the expression. | self.inspected.append |
| 172 | self.index += 1 | Assignment / annotation | Updates self.index from 1. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | self.index |
| 173 | self.started_at = now | Assignment / annotation | Updates self.started_at from now. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | self.started_at |
| 174 | self.aligned_since = None | Assignment / annotation | Updates self.aligned_since from None. | Evaluated in CorridorSurvey.command; state changes may affect later calls. | self.aligned_since |
| 175 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | bearing = math.atan2(delta[1], delta[0]) | Assignment / annotation | Updates bearing from math.atan2(delta[1], delta[0]). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | bearing |
| 178 | error = math.remainder(bearing - yaw, math.tau) | Assignment / annotation | Updates error from math.remainder(bearing - yaw, math.tau). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | error |
| 179 | speed = min(0.42, max(0.09, 0.68 * (distance - 0.09))) | Assignment / annotation | Updates speed from min(0.42, max(0.09, 0.68 * (distance - 0.09))). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | speed |
| 180 | forward = speed * max(0.0, 1 - abs(error) / 0.48) | Assignment / annotation | Updates forward from speed * max(0.0, 1 - abs(error) / 0.48). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | forward |
| 181 | turn = float(np.clip(1.85 * error, -0.6, 0.6)) | Assignment / annotation | Updates turn from float(np.clip(1.85 * error, -0.6, 0.6)). | Evaluated in CorridorSurvey.command; state changes may affect later calls. | turn |
| 182 | return forward, 0.0, turn | Return | Exits with (forward, 0.0, turn). | Control and any result return to the caller. | Caller |

<a id="f-ac08116b3c3592"></a>

#### 10.1243 Booster_T2/tools/t2_corridor_stairs.py

- Package and format — · python · mode depends on caller. 75 lines.
- Role Geometry for the optional T2 stair course in the south corridor..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](#f-b5896f9323314c), [Booster_T2/tools/t2_corridor_course.py](#f-f62d6c87446e24), [Booster_T2/tools/t2_stair_physics_trial.py](part_090.md#f-16218a809bca62), [Booster_T2/tools/t2_stair_traversal.py](part_090.md#f-055d715a7aead9), [Booster_T2/tools/t2_steep_stair_preview.py](part_090.md#f-0fb94c426aef2c).
- Definitions treads L17, staircase_model L25, cut_floor L44.

**Original source with line numbers**

```python
    1  """Geometry for the optional T2 stair course in the south corridor."""
    2  
    3  from copy import deepcopy
    4  from xml.etree import ElementTree as ET
    5  
    6  START = 1.40
    7  TREAD = 0.28
    8  STANDARD_RISE = 0.25
    9  WALKABLE_RISE = 0.06
   10  LEVELS = (1, 2, 3, 4, 5, 4, 3, 2, 1)
   11  LANDING = 2.0
   12  END = START + TREAD * 8 + LANDING
   13  WIDTH = 0.85
   14  MODEL_NAME = "corridor_staircase"
   15  
   16  
   17  def treads(rise):
   18      x = START
   19      for level in LEVELS:
   20          depth = LANDING if level == 5 else TREAD
   21          yield x, depth, -level * rise
   22          x += depth
   23  
   24  
   25  def staircase_model(rise):
   26      model = ET.Element("model", name=MODEL_NAME)
   27      ET.SubElement(model, "static").text = "true"
   28      link = ET.SubElement(model, "link", name="stairs")
   29      bottom = -5 * rise - 0.16
   30      for index, (x, depth, height) in enumerate(treads(rise)):
   31          for tag in ("visual", "collision"):
   32              part = ET.SubElement(link, tag, name=f"stair_tread_{index}_{tag}")
   33              ET.SubElement(part, "pose").text = f"{x + depth / 2} 0 {(height + bottom) / 2} 0 0 0"
   34              box = ET.SubElement(ET.SubElement(part, "geometry"), "box")
   35              ET.SubElement(box, "size").text = f"{depth} {WIDTH} {height - bottom}"
   36              if tag == "visual":
   37                  material = ET.SubElement(part, "material")
   38                  color = "0.74 0.49 0.20 1" if index % 2 else "0.33 0.44 0.49 1"
   39                  ET.SubElement(material, "ambient").text = color
   40                  ET.SubElement(material, "diffuse").text = color
   41      return model
   42  
   43  
   44  def cut_floor(world):
   45      """Cut the same opening in both the collision floor and textured surface."""
   46      link = world.find("model[@name='corridor_architecture']/link")
   47      for part in list(link):
   48          name = part.get("name", "")
   49          if not (name.startswith("foundation") or name.startswith("floor_")):
   50              continue
   51          pose = part.find("pose")
   52          x, y, z, roll, pitch, yaw = map(float, pose.text.split())
   53          size = part.find("geometry/box/size")
   54          if size is None:
   55              size = part.find("geometry/mesh/scale")
   56          width, length, thickness = map(float, size.text.split())
   57          x0, x1 = x - width / 2, x + width / 2
   58          y0, y1 = y - length / 2, y + length / 2
   59          lo, hi = max(x0, START), min(x1, END)
   60          south, north = max(y0, -WIDTH / 2), min(y1, WIDTH / 2)
   61          if lo >= hi or south >= north:
   62              continue
   63          size_path = "geometry/box/size" if part.find("geometry/box") is not None else "geometry/mesh/scale"
   64          link.remove(part)
   65          for index, (left, right, low, high) in enumerate((
   66              (x0, lo, y0, y1), (hi, x1, y0, y1),
   67              (lo, hi, y0, south), (lo, hi, north, y1),
   68          )):
   69              if right - left < 1e-6 or high - low < 1e-6:
   70                  continue
   71              piece = deepcopy(part)
   72              piece.set("name", f"{name}_pit_edge_{index}")
   73              piece.find("pose").text = f"{(left + right)/2} {(low + high)/2} {z} {roll} {pitch} {yaw}"
   74              piece.find(size_path).text = f"{right - left} {high - low} {thickness}"
   75              link.append(piece)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Geometry for the optional T2 stair course in the south corridor.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from copy import deepcopy | Python import | from copy import deepcopy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from xml.etree import ElementTree as ET | Python import | from xml.etree import ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | START = 1.40 | Assignment / annotation | Updates START from 1.4. | Evaluated in module / file scope; state changes may affect later calls. | START |
| 7 | TREAD = 0.28 | Assignment / annotation | Updates TREAD from 0.28. | Evaluated in module / file scope; state changes may affect later calls. | TREAD |
| 8 | STANDARD_RISE = 0.25 | Assignment / annotation | Updates STANDARD_RISE from 0.25. | Evaluated in module / file scope; state changes may affect later calls. | STANDARD_RISE |
| 9 | WALKABLE_RISE = 0.06 | Assignment / annotation | Updates WALKABLE_RISE from 0.06. | Evaluated in module / file scope; state changes may affect later calls. | WALKABLE_RISE |
| 10 | LEVELS = (1, 2, 3, 4, 5, 4, 3, 2, 1) | Assignment / annotation | Updates LEVELS from (1, 2, 3, 4, 5, 4, 3, 2, 1). | Evaluated in module / file scope; state changes may affect later calls. | LEVELS |
| 11 | LANDING = 2.0 | Assignment / annotation | Updates LANDING from 2.0. | Evaluated in module / file scope; state changes may affect later calls. | LANDING |
| 12 | END = START + TREAD * 8 + LANDING | Assignment / annotation | Updates END from START + TREAD * 8 + LANDING. | Evaluated in module / file scope; state changes may affect later calls. | END |
| 13 | WIDTH = 0.85 | Assignment / annotation | Updates WIDTH from 0.85. | Evaluated in module / file scope; state changes may affect later calls. | WIDTH |
| 14 | MODEL_NAME = "corridor_staircase" | Assignment / annotation | Updates MODEL_NAME from 'corridor_staircase'. | Evaluated in module / file scope; state changes may affect later calls. | MODEL_NAME |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | def treads(rise): | Function definition | Binds treads with arguments rise . | Defines the callable during module or class initialization; body runs on invocation. | treads |
| 18 | x = START | Assignment / annotation | Updates x from START. | Evaluated in treads; state changes may affect later calls. | x |
| 19 | for level in LEVELS: | Iteration | Binds level for members of LEVELS. | Repeats the enclosed operations in treads. | Loop body |
| 20 | depth = LANDING if level == 5 else TREAD | Assignment / annotation | Updates depth from LANDING if level == 5 else TREAD. | Evaluated in treads; state changes may affect later calls. | depth |
| 21 | yield x, depth, -level * rise | Statement / continuation | Contributes yield x, depth, -level * rise to the surrounding expression, declaration or configuration. | Interpreted in treads; effects depend on adjacent lines. | Enclosing construct |
| 22 | x += depth | Assignment / annotation | Updates x from depth. | Evaluated in treads; state changes may affect later calls. | x |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def staircase_model(rise): | Function definition | Binds staircase_model with arguments rise . | Defines the callable during module or class initialization; body runs on invocation. | staircase_model |
| 26 | model = ET.Element("model", name=MODEL_NAME) | Assignment / annotation | Updates model from ET.Element('model', name=MODEL_NAME). | Evaluated in staircase_model; state changes may affect later calls. | model |
| 27 | ET.SubElement(model, "static").text = "true" | Assignment / annotation | Updates ET.SubElement(model, 'static').text from 'true'. | Evaluated in staircase_model; state changes may affect later calls. | ET.SubElement(model, 'static').text |
| 28 | link = ET.SubElement(model, "link", name="stairs") | Assignment / annotation | Updates link from ET.SubElement(model, 'link', name='stairs'). | Evaluated in staircase_model; state changes may affect later calls. | link |
| 29 | bottom = -5 * rise - 0.16 | Assignment / annotation | Updates bottom from -5 * rise - 0.16. | Evaluated in staircase_model; state changes may affect later calls. | bottom |
| 30 | for index, (x, depth, height) in enumerate(treads(rise)): | Iteration | Binds (index, (x, depth, height)) for members of enumerate(treads(rise)). | Repeats the enclosed operations in staircase_model. | Loop body |
| 31 | for tag in ("visual", "collision"): | Iteration | Binds tag for members of ('visual', 'collision'). | Repeats the enclosed operations in staircase_model. | Loop body |
| 32 | part = ET.SubElement(link, tag, name=f"stair_tread_{index}_{tag}") | Assignment / annotation | Updates part from ET.SubElement(link, tag, name=f'stair_tread_{index}_{tag}'). | Evaluated in staircase_model; state changes may affect later calls. | part |
| 33 | ET.SubElement(part, "pose").text = f"{x + depth / 2} 0 {(height + bottom) / 2} 0 0 0" | Assignment / annotation | Updates ET.SubElement(part, 'pose').text from f'{x + depth / 2} 0 {(height + bottom) / 2} 0 0 0'. | Evaluated in staircase_model; state changes may affect later calls. | ET.SubElement(part, 'pose').text |
| 34 | box = ET.SubElement(ET.SubElement(part, "geometry"), "box") | Assignment / annotation | Updates box from ET.SubElement(ET.SubElement(part, 'geometry'), 'box'). | Evaluated in staircase_model; state changes may affect later calls. | box |
| 35 | ET.SubElement(box, "size").text = f"{depth} {WIDTH} {height - bottom}" | Assignment / annotation | Updates ET.SubElement(box, 'size').text from f'{depth} {WIDTH} {height - bottom}'. | Evaluated in staircase_model; state changes may affect later calls. | ET.SubElement(box, 'size').text |
| 36 | if tag == "visual": | Conditional | Checks tag == 'visual'. | Only the matching branch executes in staircase_model. | Branch body |
| 37 | material = ET.SubElement(part, "material") | Assignment / annotation | Updates material from ET.SubElement(part, 'material'). | Evaluated in staircase_model; state changes may affect later calls. | material |
| 38 | color = "0.74 0.49 0.20 1" if index % 2 else "0.33 0.44 0.49 1" | Assignment / annotation | Updates color from '0.74 0.49 0.20 1' if index % 2 else '0.33 0.44 0.49 1'. | Evaluated in staircase_model; state changes may affect later calls. | color |
| 39 | ET.SubElement(material, "ambient").text = color | Assignment / annotation | Updates ET.SubElement(material, 'ambient').text from color. | Evaluated in staircase_model; state changes may affect later calls. | ET.SubElement(material, 'ambient').text |
| 40 | ET.SubElement(material, "diffuse").text = color | Assignment / annotation | Updates ET.SubElement(material, 'diffuse').text from color. | Evaluated in staircase_model; state changes may affect later calls. | ET.SubElement(material, 'diffuse').text |
| 41 | return model | Return | Exits with model. | Control and any result return to the caller. | Caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def cut_floor(world): | Function definition | Binds cut_floor with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | cut_floor |
| 45 | """Cut the same opening in both the collision floor and textured surface.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 46 | link = world.find("model[@name='corridor_architecture']/link") | Assignment / annotation | Updates link from world.find("model[@name='corridor_architecture']/link"). | Evaluated in cut_floor; state changes may affect later calls. | link |
| 47 | for part in list(link): | Iteration | Binds part for members of list(link). | Repeats the enclosed operations in cut_floor. | Loop body |
| 48 | name = part.get("name", "") | Assignment / annotation | Updates name from part.get('name', ''). | Evaluated in cut_floor; state changes may affect later calls. | name |
| 49 | if not (name.startswith("foundation") or name.startswith("floor_")): | Conditional | Checks not (name.startswith('foundation') or name.startswith('floor_')). | Only the matching branch executes in cut_floor. | Branch body |
| 50 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in cut_floor; effects depend on adjacent lines. | Enclosing construct |
| 51 | pose = part.find("pose") | Assignment / annotation | Updates pose from part.find('pose'). | Evaluated in cut_floor; state changes may affect later calls. | pose |
| 52 | x, y, z, roll, pitch, yaw = map(float, pose.text.split()) | Assignment / annotation | Updates (x, y, z, roll, pitch, yaw) from map(float, pose.text.split()). | Evaluated in cut_floor; state changes may affect later calls. | (x, y, z, roll, pitch, yaw) |
| 53 | size = part.find("geometry/box/size") | Assignment / annotation | Updates size from part.find('geometry/box/size'). | Evaluated in cut_floor; state changes may affect later calls. | size |
| 54 | if size is None: | Conditional | Checks size is None. | Only the matching branch executes in cut_floor. | Branch body |
| 55 | size = part.find("geometry/mesh/scale") | Assignment / annotation | Updates size from part.find('geometry/mesh/scale'). | Evaluated in cut_floor; state changes may affect later calls. | size |
| 56 | width, length, thickness = map(float, size.text.split()) | Assignment / annotation | Updates (width, length, thickness) from map(float, size.text.split()). | Evaluated in cut_floor; state changes may affect later calls. | (width, length, thickness) |
| 57 | x0, x1 = x - width / 2, x + width / 2 | Assignment / annotation | Updates (x0, x1) from (x - width / 2, x + width / 2). | Evaluated in cut_floor; state changes may affect later calls. | (x0, x1) |
| 58 | y0, y1 = y - length / 2, y + length / 2 | Assignment / annotation | Updates (y0, y1) from (y - length / 2, y + length / 2). | Evaluated in cut_floor; state changes may affect later calls. | (y0, y1) |
| 59 | lo, hi = max(x0, START), min(x1, END) | Assignment / annotation | Updates (lo, hi) from (max(x0, START), min(x1, END)). | Evaluated in cut_floor; state changes may affect later calls. | (lo, hi) |
| 60 | south, north = max(y0, -WIDTH / 2), min(y1, WIDTH / 2) | Assignment / annotation | Updates (south, north) from (max(y0, -WIDTH / 2), min(y1, WIDTH / 2)). | Evaluated in cut_floor; state changes may affect later calls. | (south, north) |
| 61 | if lo &gt;= hi or south &gt;= north: | Conditional | Checks lo &gt;= hi or south &gt;= north. | Only the matching branch executes in cut_floor. | Branch body |
| 62 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in cut_floor; effects depend on adjacent lines. | Enclosing construct |
| 63 | size_path = "geometry/box/size" if part.find("geometry/box") is not None else "geometry/mesh/scale" | Assignment / annotation | Updates size_path from 'geometry/box/size' if part.find('geometry/box') is not None else 'geometry/mesh/scale'. | Evaluated in cut_floor; state changes may affect later calls. | size_path |
| 64 | link.remove(part) | Function or method call | Applies link.remove to part. | Runs when cut_floor reaches the expression. | link.remove |
| 65 | for index, (left, right, low, high) in enumerate(( | Iteration | Binds (index, (left, right, low, high)) for members of enumerate(((x0, lo, y0, y1), (hi, x1, y0, y1), (lo, hi, y0, south), (lo, hi, north, y1))). | Repeats the enclosed operations in cut_floor. | Loop body |
| 66 | (x0, lo, y0, y1), (hi, x1, y0, y1), | Statement / continuation | Contributes (x0, lo, y0, y1), (hi, x1, y0, y1), to the surrounding expression, declaration or configuration. | Interpreted in cut_floor; effects depend on adjacent lines. | Enclosing construct |
| 67 | (lo, hi, y0, south), (lo, hi, north, y1), | Statement / continuation | Contributes (lo, hi, y0, south), (lo, hi, north, y1), to the surrounding expression, declaration or configuration. | Interpreted in cut_floor; effects depend on adjacent lines. | Enclosing construct |
| 68 | )): | Statement / continuation | Contributes )): to the surrounding expression, declaration or configuration. | Interpreted in cut_floor; effects depend on adjacent lines. | Enclosing construct |
| 69 | if right - left &lt; 1e-6 or high - low &lt; 1e-6: | Conditional | Checks right - left &lt; 1e-06 or high - low &lt; 1e-06. | Only the matching branch executes in cut_floor. | Branch body |
| 70 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in cut_floor; effects depend on adjacent lines. | Enclosing construct |
| 71 | piece = deepcopy(part) | Assignment / annotation | Updates piece from deepcopy(part). | Evaluated in cut_floor; state changes may affect later calls. | piece |
| 72 | piece.set("name", f"{name}_pit_edge_{index}") | Function or method call | Applies piece.set to 'name', f'{name}_pit_edge_{index}'. | Runs when cut_floor reaches the expression. | piece.set |
| 73 | piece.find("pose").text = f"{(left + right)/2} {(low + high)/2} {z} {roll} {pitch} {yaw}" | Assignment / annotation | Updates piece.find('pose').text from f'{(left + right) / 2} {(low + high) / 2} {z} {roll} {pitch} {yaw}'. | Evaluated in cut_floor; state changes may affect later calls. | piece.find('pose').text |
| 74 | piece.find(size_path).text = f"{right - left} {high - low} {thickness}" | Assignment / annotation | Updates piece.find(size_path).text from f'{right - left} {high - low} {thickness}'. | Evaluated in cut_floor; state changes may affect later calls. | piece.find(size_path).text |
| 75 | link.append(piece) | Function or method call | Applies link.append to piece. | Runs when cut_floor reaches the expression. | link.append |

<a id="f-5cef4fb98a4a62"></a>

#### 10.1244 Booster_T2/tools/t2_frontier_explorer.py

- Package and format — · python · mode depends on caller. 411 lines.
- Role Choose walking routes using the RGB-D occupancy grid and the current map pose..
- Entry Python import / console entry point if registered.
- References [Booster_T2/tools/run_t2_walk.py](#f-18a2351b1eaaa4).
- Referenced by [Booster_T2/tools/dashboard_simulation_tasks.py](part_088.md#f-8f6643e63b0b0c), [Booster_T2/tools/run_t2_gazebo_walk.py](#f-b5896f9323314c).
- Definitions WalkingGrid L30, FrontierExplorer L152, __init__ L31, cell L53, world L57, contains L61, clear L65, visible L68, frontier_goal L73, approach_goal L93, route L107, shortcuts L139, __init__ L153, goal L188, clicked_point L192, request_goal L195, state L211, publish_path L216, clear_path L228, replan L234, receive_cloud L240, observe L245, command L295.

**Original source with line numbers**

```python
    1  """Choose walking routes using the RGB-D occupancy grid and the current map pose."""
    2  
    3  import heapq
    4  from itertools import pairwise
    5  import math
    6  import time
    7  
    8  from geometry_msgs.msg import PointStamped, PoseStamped
    9  from nav_msgs.msg import Path
   10  import numpy as np
   11  from rclpy.qos import DurabilityPolicy, QoSProfile
   12  from rclpy.time import Time
   13  from scipy.ndimage import distance_transform_edt, label, uniform_filter
   14  from sensor_msgs_py import point_cloud2
   15  from scipy.spatial.transform import Rotation
   16  from tf2_ros import Buffer, TransformException, TransformListener
   17  
   18  from run_t2_walk import STOP_COMMAND
   19  
   20  
   21  CLEARANCE = 0.38
   22  CARRY_CLEARANCE = 0.33
   23  NEAR_FIELD = 0.86
   24  PLAN_INTERVAL = 0.7
   25  GOAL_TOLERANCE = 0.10
   26  NEIGHBORS = ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1))
   27  EIGHT_CONNECTED = np.ones((3, 3), dtype=bool)
   28  
   29  
   30  class WalkingGrid:
   31      def __init__(self, message, live_obstacles, *, clearance=CLEARANCE):
   32          info = message.info
   33          self.origin = np.array([info.origin.position.x, info.origin.position.y])
   34          self.resolution = info.resolution
   35          cells = np.asarray(message.data).reshape(info.height, info.width)
   36          self.shape = cells.shape
   37          solid = cells >= 50
   38          for point in live_obstacles:
   39              cell = self.cell(point)
   40              if self.contains(cell):
   41                  solid[cell] = True
   42          self.clearance = distance_transform_edt(~solid) * self.resolution if solid.any() else np.full(cells.shape, np.inf)
   43          self.free = (cells == 0) & (self.clearance >= clearance)
   44          # A frontier has unexplored space nearby and enough clearance to stop
   45          # on measured floor. The density check rejects tiny holes in the grid.
   46          unknown = cells < 0
   47          window = max(3, round(1.5 / self.resolution))
   48          near_unknown = distance_transform_edt(~unknown) * self.resolution
   49          self.frontier = self.free & (near_unknown <= 0.55) & (
   50              uniform_filter(unknown.astype(np.float32), size=window, mode="nearest") > 0.19
   51          )
   52  
   53      def cell(self, xy):
   54          column, row = np.floor((xy - self.origin) / self.resolution).astype(int)
   55          return row, column
   56  
   57      def world(self, cell):
   58          row, column = cell
   59          return self.origin + (np.array([column, row]) + 0.5) * self.resolution
   60  
   61      def contains(self, cell):
   62          row, column = cell
   63          return 0 <= row < self.shape[0] and 0 <= column < self.shape[1]
   64  
   65      def clear(self, cell):
   66          return self.contains(cell) and self.free[cell]
   67  
   68      def visible(self, first, last):
   69          # Oversample to keep shortcuts inside the inflated, observed area.
   70          steps = max(1, math.ceil(math.dist(first, last) / (self.resolution * 0.45)))
   71          return all(self.clear(self.cell(point)) for point in np.linspace(first, last, steps + 1))
   72  
   73      def frontier_goal(self, start, position, yaw, visited):
   74          regions, _ = label(self.free)
   75          region = regions[start]
   76          candidates = np.argwhere(self.frontier & (regions == region))
   77          if len(candidates) == 0:
   78              return None
   79          coordinates = self.origin + (candidates[:, ::-1] + 0.5) * self.resolution
   80          offsets = coordinates - position
   81          distances = np.linalg.norm(offsets, axis=1)
   82          usable = distances > 0.9
   83          for point in visited:
   84              usable &= np.linalg.norm(coordinates - point, axis=1) > 0.65
   85          if not usable.any():
   86              return None
   87          turns = np.abs(np.arctan2(np.sin(np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw),
   88                                   np.cos(np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw)))
   89          # Prefer a reachable frontier ahead, with space to turn when we get there.
   90          score = np.abs(distances - 2.0) + 2.0 * turns - 0.6 * np.minimum(0.8, self.clearance[tuple(candidates.T)])
   91          return tuple(candidates[np.argmin(np.where(usable, score, np.inf))])
   92  
   93      def approach_goal(self, position, landmark, *, min_range=0.70, max_range=1.25):
   94          start = self.cell(position)
   95          if not self.clear(start):
   96              return None
   97          regions, _ = label(self.free)
   98          cells = np.argwhere(regions == regions[start])
   99          points = self.origin + (cells[:, ::-1] + 0.5) * self.resolution
  100          distance = np.linalg.norm(points - landmark, axis=1)
  101          candidates = (distance >= min_range) & (distance <= max_range)
  102          if not candidates.any():
  103              return None
  104          score = np.abs(distance - min(min_range + 0.20, (min_range + max_range) / 2)) + 0.1 * np.linalg.norm(points - position, axis=1)
  105          return points[np.argmin(np.where(candidates, score, np.inf))]
  106  
  107      def route(self, start, goal):
  108          if not self.clear(start) or not self.clear(goal):
  109              return []
  110          cost = {start: 0.0}
  111          parent = {}
  112          queue = [(math.dist(start, goal), 0.0, start)]
  113          while queue:
  114              _, distance, current = heapq.heappop(queue)
  115              if distance != cost[current]:
  116                  continue
  117              if current == goal:
  118                  cells = [current]
  119                  while current != start:
  120                      current = parent[current]
  121                      cells.append(current)
  122                  points = [self.world(cell) for cell in reversed(cells)]
  123                  return self.shortcuts(points)
  124              row, column = current
  125              for dr, dc in NEIGHBORS:
  126                  neighbor = row + dr, column + dc
  127                  if not self.clear(neighbor):
  128                      continue
  129                  if dr and dc and not (self.clear((row + dr, column)) and self.clear((row, column + dc))):
  130                      continue
  131                  penalty = max(0.0, 0.72 - self.clearance[neighbor])
  132                  candidate = distance + math.hypot(dr, dc) * (1.0 + 3.0 * penalty)
  133                  if candidate < cost.get(neighbor, math.inf):
  134                      parent[neighbor] = current
  135                      cost[neighbor] = candidate
  136                      heapq.heappush(queue, (candidate + math.dist(neighbor, goal), candidate, neighbor))
  137          return []
  138  
  139      def shortcuts(self, points):
  140          route = []
  141          index = 0
  142          while index < len(points) - 1:
  143              end = index + 1
  144              while (end + 1 < len(points) and math.dist(points[index], points[end + 1]) < 1.0
  145                     and self.visible(points[index], points[end + 1])):
  146                  end += 1
  147              route.append(points[end])
  148              index = end
  149          return route
  150  
  151  
  152  class FrontierExplorer:
  153      def __init__(self, node, *, goal_only=False):
  154          self.node = node
  155          self.goal_only = goal_only
  156          self.goals_enabled = not goal_only
  157          self.tf = Buffer(node=node)
  158          self.listener = TransformListener(self.tf, node)
  159          self.map = None
  160          self.grid = None
  161          self.cloud = None
  162          self.cloud_received = -math.inf
  163          self.processed_stamp = None
  164          self.blocked = False
  165          self.grasp_geometry = None
  166          self.path = []
  167          self.target = None
  168          self.requested = None
  169          self.visited = []
  170          self.deferred = []
  171          self.blockers = []
  172          self.plan_at = 0.0
  173          self.scan_remaining = math.tau
  174          self.scan_yaw = None
  175          self.progress_at = 0.0
  176          self.best_distance = math.inf
  177          self.goal_stalled = False
  178          self.goal_settled_at = None
  179          self.goal_tolerance = GOAL_TOLERANCE
  180          self.on_manual_goal = None
  181          self.last_state = None
  182          self.path_pub = node.create_publisher(
  183              Path, "/booster_t2/explore/path", QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
  184          )
  185          node.create_subscription(PoseStamped, "/booster_t2/explore/goal", self.goal, 1)
  186          node.create_subscription(PointStamped, "/booster_t2/explore/clicked_point", self.clicked_point, 1)
  187  
  188      def goal(self, message):
  189          position = message.pose.position
  190          self.request_goal(message.header.frame_id, position.x, position.y)
  191  
  192      def clicked_point(self, message):
  193          self.request_goal(message.header.frame_id, message.point.x, message.point.y)
  194  
  195      def request_goal(self, frame, x, y, *, manual=True, tolerance=GOAL_TOLERANCE):
  196          if not self.goals_enabled:
  197              return
  198          if frame != "map" or not all(map(math.isfinite, (x, y))):
  199              self.node.get_logger().warning("The walking goal must have a finite position in the map frame.")
  200              return
  201          print(f"Received walking goal at ({x:.2f}, {y:.2f}).", flush=True)
  202          if manual and self.on_manual_goal is not None:
  203              self.on_manual_goal()
  204          self.goal_settled_at = None
  205          self.goal_tolerance = tolerance
  206          self.requested = np.array([x, y])
  207          self.goal_stalled = False
  208          self.clear_path()
  209          self.plan_at = 0.0
  210  
  211      def state(self, message):
  212          if message != self.last_state:
  213              print(message, flush=True)
  214              self.last_state = message
  215  
  216      def publish_path(self, points):
  217          path = Path()
  218          path.header.frame_id = "map"
  219          path.header.stamp = self.node.get_clock().now().to_msg()
  220          for x, y in points:
  221              pose = PoseStamped(header=path.header)
  222              pose.pose.position.x = float(x)
  223              pose.pose.position.y = float(y)
  224              pose.pose.orientation.w = 1.0
  225              path.poses.append(pose)
  226          self.path_pub.publish(path)
  227  
  228      def clear_path(self):
  229          if self.path:
  230              self.publish_path([])
  231          self.path.clear()
  232          self.target = None
  233  
  234      def replan(self, message, now):
  235          self.state(message)
  236          if self.requested is None and self.target is not None:
  237              self.deferred.append((now + 20.0, self.target))
  238          self.clear_path()
  239  
  240      def receive_cloud(self, message):
  241          if self.cloud is None or self.cloud.header.stamp != message.header.stamp:
  242              self.cloud_received = time.monotonic()
  243              self.cloud = message
  244  
  245      def observe(self):
  246          if self.cloud is None or self.map is None or time.monotonic() - self.cloud_received > 0.8:
  247              return None
  248          stamp = Time.from_msg(self.cloud.header.stamp, clock_type=self.node.get_clock().clock_type)
  249          now = self.node.get_clock().now()
  250          if not -0.10 <= (now - stamp).nanoseconds / 1e9 <= 0.6:
  251              return None
  252          try:
  253              estimate = self.tf.lookup_transform("map", "base_footprint", Time())
  254          except TransformException:
  255              return None
  256          pose_stamp = Time.from_msg(estimate.header.stamp, clock_type=now.clock_type)
  257          if not -0.15 <= (now - pose_stamp).nanoseconds / 1e9 <= 0.6:
  258              return None
  259          base = estimate.transform
  260          q = base.rotation
  261          yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y*q.y + q.z*q.z))
  262          position = np.array([base.translation.x, base.translation.y])
  263          if stamp == self.processed_stamp:
  264              return position, yaw, self.blocked
  265          try:
  266              camera = self.tf.lookup_transform("base_footprint", self.cloud.header.frame_id, stamp).transform
  267          except TransformException:
  268              if self.processed_stamp is None or (now - self.processed_stamp).nanoseconds > 350_000_000:
  269                  return None
  270              return position, yaw, self.blocked
  271          points = point_cloud2.read_points_numpy(self.cloud, field_names=("x", "y", "z"), skip_nans=True)
  272          q = camera.rotation
  273          xyz = camera.translation
  274          points = Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(points) + [xyz.x, xyz.y, xyz.z]
  275          near = ((points[:, 0] > 0.47) & (points[:, 0] < NEAR_FIELD) & (np.abs(points[:, 1]) < 0.34)
  276                  & (points[:, 2] > 0.20) & (points[:, 2] < 1.50))
  277          obstacles = points[near]
  278          if self.grasp_geometry is not None and len(obstacles):
  279              for center, radius in self.grasp_geometry():
  280                  obstacles = obstacles[np.linalg.norm(obstacles - center, axis=1) > radius]
  281          if len(obstacles) >= 12:
  282              # Use the camera's pose at image time to add observed obstacles in map coordinates.
  283              try:
  284                  captured = self.tf.lookup_transform("map", "base_footprint", stamp).transform
  285              except TransformException:
  286                  return None
  287              q = captured.rotation
  288              xyz = captured.translation
  289              obstacles = Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(obstacles) + [xyz.x, xyz.y, xyz.z]
  290              self.blockers.append((time.monotonic(), np.unique(np.round(obstacles[:, :2] * 10) / 10, axis=0)))
  291          self.processed_stamp = stamp
  292          self.blocked = len(obstacles) >= 12
  293          return position, yaw, self.blocked
  294  
  295      def command(self, data):
  296          if data.time < 2.5:
  297              return STOP_COMMAND
  298          observation = self.observe()
  299          if observation is None:
  300              self.state("Standing: waiting for fresh RGB-D and pose data.")
  301              return STOP_COMMAND
  302          if self.goal_only and self.requested is None:
  303              self.state("Standing: select a walking goal.")
  304              return STOP_COMMAND
  305          position, yaw, blocked = observation
  306          now = time.monotonic()
  307          clearance_radius = CARRY_CLEARANCE if self.grasp_geometry is not None and self.grasp_geometry() else CLEARANCE
  308          if self.requested is not None and math.dist(position, self.requested) <= self.goal_tolerance:
  309              if self.goal_settled_at is None:
  310                  self.goal_settled_at = data.time
  311                  self.clear_path()
  312              if data.time - self.goal_settled_at >= 0.35:
  313                  self.state("Walking goal reached. Standing.")
  314                  if self.goal_only:
  315                      self.requested = None
  316              return STOP_COMMAND
  317          self.goal_settled_at = None
  318          if self.goal_stalled:
  319              self.state("Standing: walking stalled. Select a new goal to retry.")
  320              return STOP_COMMAND
  321          if (self.path and (len(self.path) > 1 or self.requested is None)
  322                  and math.dist(position, self.path[0]) <= 0.20
  323                  and (len(self.path) == 1 or self.grid.visible(position, self.path[1]))):
  324              self.path.pop(0)
  325              self.best_distance = math.inf
  326              if not self.path:
  327                  self.publish_path([])
  328                  self.visited.append(self.target)
  329                  self.target = None
  330                  self.scan_remaining = math.pi * 0.85
  331                  self.scan_yaw = None
  332                  self.plan_at = 0.0
  333  
  334          if now >= self.plan_at:
  335              self.plan_at = now + PLAN_INTERVAL
  336              self.blockers = [(stamp, points) for stamp, points in self.blockers if now - stamp < 12.0]
  337              self.deferred = [(until, point) for until, point in self.deferred if now < until]
  338              self.grid = grid = WalkingGrid(
  339                  self.map, (point for _, points in self.blockers for point in points), clearance=clearance_radius,
  340              )
  341              if any(not grid.visible(a, b) for a, b in pairwise([position, *self.path])):
  342                  self.replan("The observed free path changed. Replanning.", now)
  343              if not self.path and grid.clear(grid.cell(position)):
  344                  start = grid.cell(position)
  345                  explored = [*self.visited, *(point for _, point in self.deferred)]
  346                  goal = (grid.cell(self.requested) if self.requested is not None
  347                          else grid.frontier_goal(start, position, yaw, explored))
  348                  if goal is not None:
  349                      self.path = grid.route(start, goal)
  350                      if self.requested is not None and grid.clear(goal):
  351                          if start == goal and grid.visible(position, self.requested):
  352                              self.path = [self.requested]
  353                          elif self.path:
  354                              previous = self.path[-2] if len(self.path) > 1 else position
  355                              if grid.visible(previous, self.requested):
  356                                  self.path[-1] = self.requested
  357                              elif grid.visible(self.path[-1], self.requested):
  358                                  self.path.append(self.requested)
  359                      if self.path:
  360                          self.target = self.path[-1]
  361                          name = "Walking goal" if self.requested is not None else "Exploring frontier"
  362                          self.state(f"{name} at ({self.target[0]:.2f}, {self.target[1]:.2f}) via {len(self.path)} points.")
  363                          self.publish_path([position, *self.path])
  364                          self.scan_remaining = math.tau
  365                          self.scan_yaw = None
  366                          self.best_distance = math.inf
  367  
  368          if self.path:
  369              delta = self.path[0] - position
  370              distance = float(np.linalg.norm(delta))
  371              error = math.remainder(math.atan2(delta[1], delta[0]) - yaw, math.tau)
  372              if blocked and self.blockers and abs(error) < 0.24:
  373                  # A surface beyond a reachable stopping point must not prevent arrival.
  374                  # Compare the newest depth obstacles with the segment the robot will walk.
  375                  offsets = self.blockers[-1][1] - position
  376                  along = np.clip((offsets @ delta) / max(distance**2, 1e-9), 0., 1.)
  377                  clearance = np.linalg.norm(offsets - along[:, None] * delta, axis=1)
  378                  if np.any(clearance < clearance_radius):
  379                      self.replan("Obstacle detected on the walking segment. Replanning.", now)
  380                      self.plan_at = 0.0
  381                      return STOP_COMMAND
  382              if distance < self.best_distance - 0.07:
  383                  self.best_distance = distance
  384                  self.progress_at = now
  385              elif now - self.progress_at > 12.0:
  386                  self.state("Walking progress stalled. Stopping.")
  387                  if self.requested is None:
  388                      self.visited.append(self.target)
  389                  else:
  390                      self.goal_stalled = True
  391                  self.clear_path()
  392                  return STOP_COMMAND
  393              final = len(self.path) == 1 and self.requested is not None
  394              speed = (min(0.23, max(0.07, 0.72 * distance)) if final
  395                       else min(0.30, max(0.13, 0.65 * (distance - 0.08))))
  396              ahead = position + min(distance, 0.25) * np.array([math.cos(yaw), math.sin(yaw)])
  397              forward = speed if abs(error) < 0.24 and self.grid.visible(position, ahead) else 0.0
  398              return forward, 0.0, float(np.clip(1.65 * error, -0.48, 0.48))
  399  
  400          if self.requested is not None:
  401              if math.dist(position, self.requested) > 0.19:
  402                  self.state("Standing: no observed walkable route to the requested goal.")
  403              return STOP_COMMAND
  404          if self.scan_yaw is not None:
  405              self.scan_remaining -= max(0.0, math.remainder(yaw - self.scan_yaw, math.tau))
  406          self.scan_yaw = yaw
  407          if self.scan_remaining > 0.0:
  408              self.state("Scanning for reachable unexplored space.")
  409              return 0.0, 0.0, 0.42
  410          self.state("Standing: no reachable frontier in the observed map.")
  411          return STOP_COMMAND
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Choose walking routes using the RGB-D occupancy grid and the current map pose.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import heapq | Python import | import heapq | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from itertools import pairwise | Python import | from itertools import pairwise | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from geometry_msgs.msg import PointStamped, PoseStamped | Python import | from geometry_msgs.msg import PointStamped, PoseStamped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from nav_msgs.msg import Path | Python import | from nav_msgs.msg import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.qos import DurabilityPolicy, QoSProfile | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from scipy.ndimage import distance_transform_edt, label, uniform_filter | Python import | from scipy.ndimage import distance_transform_edt, label, uniform_filter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from sensor_msgs_py import point_cloud2 | Python import | from sensor_msgs_py import point_cloud2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from scipy.spatial.transform import Rotation | Python import | from scipy.spatial.transform import Rotation | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from run_t2_walk import STOP_COMMAND | Python import | from run_t2_walk import STOP_COMMAND | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | CLEARANCE = 0.38 | Assignment / annotation | Updates CLEARANCE from 0.38. | Evaluated in module / file scope; state changes may affect later calls. | CLEARANCE |
| 22 | CARRY_CLEARANCE = 0.33 | Assignment / annotation | Updates CARRY_CLEARANCE from 0.33. | Evaluated in module / file scope; state changes may affect later calls. | CARRY_CLEARANCE |
| 23 | NEAR_FIELD = 0.86 | Assignment / annotation | Updates NEAR_FIELD from 0.86. | Evaluated in module / file scope; state changes may affect later calls. | NEAR_FIELD |
| 24 | PLAN_INTERVAL = 0.7 | Assignment / annotation | Updates PLAN_INTERVAL from 0.7. | Evaluated in module / file scope; state changes may affect later calls. | PLAN_INTERVAL |
| 25 | GOAL_TOLERANCE = 0.10 | Assignment / annotation | Updates GOAL_TOLERANCE from 0.1. | Evaluated in module / file scope; state changes may affect later calls. | GOAL_TOLERANCE |
| 26 | NEIGHBORS = ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)) | Assignment / annotation | Updates NEIGHBORS from ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)). | Evaluated in module / file scope; state changes may affect later calls. | NEIGHBORS |
| 27 | EIGHT_CONNECTED = np.ones((3, 3), dtype=bool) | Assignment / annotation | Updates EIGHT_CONNECTED from np.ones((3, 3), dtype=bool). | Evaluated in module / file scope; state changes may affect later calls. | EIGHT_CONNECTED |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | class WalkingGrid: | Class definition | Binds WalkingGrid with bases object. | Class body is evaluated when the definition is reached. | WalkingGrid |
| 31 | def __init__(self, message, live_obstacles, *, clearance=CLEARANCE): | Function definition | Binds __init__ with arguments self, message, live_obstacles, *, clearance=CLEARANCE . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 32 | info = message.info | Assignment / annotation | Updates info from message.info. | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | info |
| 33 | self.origin = np.array([info.origin.position.x, info.origin.position.y]) | Assignment / annotation | Updates self.origin from np.array([info.origin.position.x, info.origin.position.y]). | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | self.origin |
| 34 | self.resolution = info.resolution | Assignment / annotation | Updates self.resolution from info.resolution. | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | self.resolution |
| 35 | cells = np.asarray(message.data).reshape(info.height, info.width) | Assignment / annotation | Updates cells from np.asarray(message.data).reshape(info.height, info.width). | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | cells |
| 36 | self.shape = cells.shape | Assignment / annotation | Updates self.shape from cells.shape. | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | self.shape |
| 37 | solid = cells &gt;= 50 | Assignment / annotation | Updates solid from cells &gt;= 50. | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | solid |
| 38 | for point in live_obstacles: | Iteration | Binds point for members of live_obstacles. | Repeats the enclosed operations in WalkingGrid.__init__. | Loop body |
| 39 | cell = self.cell(point) | Assignment / annotation | Updates cell from self.cell(point). | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | cell |
| 40 | if self.contains(cell): | Conditional | Checks self.contains(cell). | Only the matching branch executes in WalkingGrid.__init__. | Branch body |
| 41 | solid[cell] = True | Assignment / annotation | Updates solid[cell] from True. | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | solid[cell] |
| 42 | self.clearance = distance_transform_edt(~solid) * self.resolution if solid.any() else np.full(cells.shape, np.inf) | Assignment / annotation | Updates self.clearance from distance_transform_edt(~solid) * self.resolution if solid.any() else np.full(cells.shape, np.inf). | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | self.clearance |
| 43 | self.free = (cells == 0) & (self.clearance &gt;= clearance) | Assignment / annotation | Updates self.free from (cells == 0) & (self.clearance &gt;= clearance). | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | self.free |
| 44 | # A frontier has unexplored space nearby and enough clearance to stop | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | # on measured floor. The density check rejects tiny holes in the grid. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | unknown = cells &lt; 0 | Assignment / annotation | Updates unknown from cells &lt; 0. | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | unknown |
| 47 | window = max(3, round(1.5 / self.resolution)) | Assignment / annotation | Updates window from max(3, round(1.5 / self.resolution)). | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | window |
| 48 | near_unknown = distance_transform_edt(~unknown) * self.resolution | Assignment / annotation | Updates near_unknown from distance_transform_edt(~unknown) * self.resolution. | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | near_unknown |
| 49 | self.frontier = self.free & (near_unknown &lt;= 0.55) & ( | Assignment / annotation | Updates self.frontier from self.free & (near_unknown &lt;= 0.55) & (uniform_filter(unknown.astype(np.float32), size=window, mode='nearest') &gt; 0.19). | Evaluated in WalkingGrid.__init__; state changes may affect later calls. | self.frontier |
| 50 | uniform_filter(unknown.astype(np.float32), size=window, mode="nearest") &gt; 0.19 | Function or method call | Applies uniform_filter to unknown.astype(np.float32). | Runs when WalkingGrid.__init__ reaches the expression. | uniform_filter |
| 51 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def cell(self, xy): | Function definition | Binds cell with arguments self, xy . | Defines the callable during module or class initialization; body runs on invocation. | cell |
| 54 | column, row = np.floor((xy - self.origin) / self.resolution).astype(int) | Assignment / annotation | Updates (column, row) from np.floor((xy - self.origin) / self.resolution).astype(int). | Evaluated in WalkingGrid.cell; state changes may affect later calls. | (column, row) |
| 55 | return row, column | Return | Exits with (row, column). | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def world(self, cell): | Function definition | Binds world with arguments self, cell . | Defines the callable during module or class initialization; body runs on invocation. | world |
| 58 | row, column = cell | Assignment / annotation | Updates (row, column) from cell. | Evaluated in WalkingGrid.world; state changes may affect later calls. | (row, column) |
| 59 | return self.origin + (np.array([column, row]) + 0.5) * self.resolution | Return | Exits with self.origin + (np.array([column, row]) + 0.5) * self.resolution. | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def contains(self, cell): | Function definition | Binds contains with arguments self, cell . | Defines the callable during module or class initialization; body runs on invocation. | contains |
| 62 | row, column = cell | Assignment / annotation | Updates (row, column) from cell. | Evaluated in WalkingGrid.contains; state changes may affect later calls. | (row, column) |
| 63 | return 0 &lt;= row &lt; self.shape[0] and 0 &lt;= column &lt; self.shape[1] | Return | Exits with 0 &lt;= row &lt; self.shape[0] and 0 &lt;= column &lt; self.shape[1]. | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | def clear(self, cell): | Function definition | Binds clear with arguments self, cell . | Defines the callable during module or class initialization; body runs on invocation. | clear |
| 66 | return self.contains(cell) and self.free[cell] | Return | Exits with self.contains(cell) and self.free[cell]. | Control and any result return to the caller. | Caller |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def visible(self, first, last): | Function definition | Binds visible with arguments self, first, last . | Defines the callable during module or class initialization; body runs on invocation. | visible |
| 69 | # Oversample to keep shortcuts inside the inflated, observed area. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | steps = max(1, math.ceil(math.dist(first, last) / (self.resolution * 0.45))) | Assignment / annotation | Updates steps from max(1, math.ceil(math.dist(first, last) / (self.resolution * 0.45))). | Evaluated in WalkingGrid.visible; state changes may affect later calls. | steps |
| 71 | return all(self.clear(self.cell(point)) for point in np.linspace(first, last, steps + 1)) | Return | Exits with all((self.clear(self.cell(point)) for point in np.linspace(first, last, steps + 1))). | Control and any result return to the caller. | Caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def frontier_goal(self, start, position, yaw, visited): | Function definition | Binds frontier_goal with arguments self, start, position, yaw, visited . | Defines the callable during module or class initialization; body runs on invocation. | frontier_goal |
| 74 | regions, _ = label(self.free) | Assignment / annotation | Updates (regions, _) from label(self.free). | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | (regions, _) |
| 75 | region = regions[start] | Assignment / annotation | Updates region from regions[start]. | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | region |
| 76 | candidates = np.argwhere(self.frontier & (regions == region)) | Assignment / annotation | Updates candidates from np.argwhere(self.frontier & (regions == region)). | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | candidates |
| 77 | if len(candidates) == 0: | Conditional | Checks len(candidates) == 0. | Only the matching branch executes in WalkingGrid.frontier_goal. | Branch body |
| 78 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 79 | coordinates = self.origin + (candidates[:, ::-1] + 0.5) * self.resolution | Assignment / annotation | Updates coordinates from self.origin + (candidates[:, ::-1] + 0.5) * self.resolution. | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | coordinates |
| 80 | offsets = coordinates - position | Assignment / annotation | Updates offsets from coordinates - position. | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | offsets |
| 81 | distances = np.linalg.norm(offsets, axis=1) | Assignment / annotation | Updates distances from np.linalg.norm(offsets, axis=1). | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | distances |
| 82 | usable = distances &gt; 0.9 | Assignment / annotation | Updates usable from distances &gt; 0.9. | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | usable |
| 83 | for point in visited: | Iteration | Binds point for members of visited. | Repeats the enclosed operations in WalkingGrid.frontier_goal. | Loop body |
| 84 | usable &= np.linalg.norm(coordinates - point, axis=1) &gt; 0.65 | Assignment / annotation | Updates usable from np.linalg.norm(coordinates - point, axis=1) &gt; 0.65. | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | usable |
| 85 | if not usable.any(): | Conditional | Checks not usable.any(). | Only the matching branch executes in WalkingGrid.frontier_goal. | Branch body |
| 86 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 87 | turns = np.abs(np.arctan2(np.sin(np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw), | Assignment / annotation | Updates turns from np.abs(np.arctan2(np.sin(np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw), np.cos(np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw))). | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | turns |
| 88 | np.cos(np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw))) | Function or method call | Applies np.cos to np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw. | Runs when WalkingGrid.frontier_goal reaches the expression. | np.cos |
| 89 | # Prefer a reachable frontier ahead, with space to turn when we get there. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | score = np.abs(distances - 2.0) + 2.0 * turns - 0.6 * np.minimum(0.8, self.clearance[tuple(candidates.T)]) | Assignment / annotation | Updates score from np.abs(distances - 2.0) + 2.0 * turns - 0.6 * np.minimum(0.8, self.clearance[tuple(candidates.T)]). | Evaluated in WalkingGrid.frontier_goal; state changes may affect later calls. | score |
| 91 | return tuple(candidates[np.argmin(np.where(usable, score, np.inf))]) | Return | Exits with tuple(candidates[np.argmin(np.where(usable, score, np.inf))]). | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def approach_goal(self, position, landmark, *, min_range=0.70, max_range=1.25): | Function definition | Binds approach_goal with arguments self, position, landmark, *, min_range=0.7, max_range=1.25 . | Defines the callable during module or class initialization; body runs on invocation. | approach_goal |
| 94 | start = self.cell(position) | Assignment / annotation | Updates start from self.cell(position). | Evaluated in WalkingGrid.approach_goal; state changes may affect later calls. | start |
| 95 | if not self.clear(start): | Conditional | Checks not self.clear(start). | Only the matching branch executes in WalkingGrid.approach_goal. | Branch body |
| 96 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 97 | regions, _ = label(self.free) | Assignment / annotation | Updates (regions, _) from label(self.free). | Evaluated in WalkingGrid.approach_goal; state changes may affect later calls. | (regions, _) |
| 98 | cells = np.argwhere(regions == regions[start]) | Assignment / annotation | Updates cells from np.argwhere(regions == regions[start]). | Evaluated in WalkingGrid.approach_goal; state changes may affect later calls. | cells |
| 99 | points = self.origin + (cells[:, ::-1] + 0.5) * self.resolution | Assignment / annotation | Updates points from self.origin + (cells[:, ::-1] + 0.5) * self.resolution. | Evaluated in WalkingGrid.approach_goal; state changes may affect later calls. | points |
| 100 | distance = np.linalg.norm(points - landmark, axis=1) | Assignment / annotation | Updates distance from np.linalg.norm(points - landmark, axis=1). | Evaluated in WalkingGrid.approach_goal; state changes may affect later calls. | distance |
| 101 | candidates = (distance &gt;= min_range) & (distance &lt;= max_range) | Assignment / annotation | Updates candidates from (distance &gt;= min_range) & (distance &lt;= max_range). | Evaluated in WalkingGrid.approach_goal; state changes may affect later calls. | candidates |
| 102 | if not candidates.any(): | Conditional | Checks not candidates.any(). | Only the matching branch executes in WalkingGrid.approach_goal. | Branch body |
| 103 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 104 | score = np.abs(distance - min(min_range + 0.20, (min_range + max_range) / 2)) + 0.1 * np.linalg.norm(points - position, axis=1) | Assignment / annotation | Updates score from np.abs(distance - min(min_range + 0.2, (min_range + max_range) / 2)) + 0.1 * np.linalg.norm(points - position, axis=1). | Evaluated in WalkingGrid.approach_goal; state changes may affect later calls. | score |
| 105 | return points[np.argmin(np.where(candidates, score, np.inf))] | Return | Exits with points[np.argmin(np.where(candidates, score, np.inf))]. | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | def route(self, start, goal): | Function definition | Binds route with arguments self, start, goal . | Defines the callable during module or class initialization; body runs on invocation. | route |
| 108 | if not self.clear(start) or not self.clear(goal): | Conditional | Checks not self.clear(start) or not self.clear(goal). | Only the matching branch executes in WalkingGrid.route. | Branch body |
| 109 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 110 | cost = {start: 0.0} | Assignment / annotation | Updates cost from {start: 0.0}. | Evaluated in WalkingGrid.route; state changes may affect later calls. | cost |
| 111 | parent = {} | Assignment / annotation | Updates parent from {}. | Evaluated in WalkingGrid.route; state changes may affect later calls. | parent |
| 112 | queue = [(math.dist(start, goal), 0.0, start)] | Assignment / annotation | Updates queue from [(math.dist(start, goal), 0.0, start)]. | Evaluated in WalkingGrid.route; state changes may affect later calls. | queue |
| 113 | while queue: | Conditional loop | Repeats while queue is true. | Runs until the guard changes or control exits. | Loop body |
| 114 | _, distance, current = heapq.heappop(queue) | Assignment / annotation | Updates (_, distance, current) from heapq.heappop(queue). | Evaluated in WalkingGrid.route; state changes may affect later calls. | (_, distance, current) |
| 115 | if distance != cost[current]: | Conditional | Checks distance != cost[current]. | Only the matching branch executes in WalkingGrid.route. | Branch body |
| 116 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in WalkingGrid.route; effects depend on adjacent lines. | Enclosing construct |
| 117 | if current == goal: | Conditional | Checks current == goal. | Only the matching branch executes in WalkingGrid.route. | Branch body |
| 118 | cells = [current] | Assignment / annotation | Updates cells from [current]. | Evaluated in WalkingGrid.route; state changes may affect later calls. | cells |
| 119 | while current != start: | Conditional loop | Repeats while current != start is true. | Runs until the guard changes or control exits. | Loop body |
| 120 | current = parent[current] | Assignment / annotation | Updates current from parent[current]. | Evaluated in WalkingGrid.route; state changes may affect later calls. | current |
| 121 | cells.append(current) | Function or method call | Applies cells.append to current. | Runs when WalkingGrid.route reaches the expression. | cells.append |
| 122 | points = [self.world(cell) for cell in reversed(cells)] | Assignment / annotation | Updates points from [self.world(cell) for cell in reversed(cells)]. | Evaluated in WalkingGrid.route; state changes may affect later calls. | points |
| 123 | return self.shortcuts(points) | Return | Exits with self.shortcuts(points). | Control and any result return to the caller. | Caller |
| 124 | row, column = current | Assignment / annotation | Updates (row, column) from current. | Evaluated in WalkingGrid.route; state changes may affect later calls. | (row, column) |
| 125 | for dr, dc in NEIGHBORS: | Iteration | Binds (dr, dc) for members of NEIGHBORS. | Repeats the enclosed operations in WalkingGrid.route. | Loop body |
| 126 | neighbor = row + dr, column + dc | Assignment / annotation | Updates neighbor from (row + dr, column + dc). | Evaluated in WalkingGrid.route; state changes may affect later calls. | neighbor |
| 127 | if not self.clear(neighbor): | Conditional | Checks not self.clear(neighbor). | Only the matching branch executes in WalkingGrid.route. | Branch body |
| 128 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in WalkingGrid.route; effects depend on adjacent lines. | Enclosing construct |
| 129 | if dr and dc and not (self.clear((row + dr, column)) and self.clear((row, column + dc))): | Conditional | Checks dr and dc and (not (self.clear((row + dr, column)) and self.clear((row, column + dc)))). | Only the matching branch executes in WalkingGrid.route. | Branch body |
| 130 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in WalkingGrid.route; effects depend on adjacent lines. | Enclosing construct |
| 131 | penalty = max(0.0, 0.72 - self.clearance[neighbor]) | Assignment / annotation | Updates penalty from max(0.0, 0.72 - self.clearance[neighbor]). | Evaluated in WalkingGrid.route; state changes may affect later calls. | penalty |
| 132 | candidate = distance + math.hypot(dr, dc) * (1.0 + 3.0 * penalty) | Assignment / annotation | Updates candidate from distance + math.hypot(dr, dc) * (1.0 + 3.0 * penalty). | Evaluated in WalkingGrid.route; state changes may affect later calls. | candidate |
| 133 | if candidate &lt; cost.get(neighbor, math.inf): | Conditional | Checks candidate &lt; cost.get(neighbor, math.inf). | Only the matching branch executes in WalkingGrid.route. | Branch body |
| 134 | parent[neighbor] = current | Assignment / annotation | Updates parent[neighbor] from current. | Evaluated in WalkingGrid.route; state changes may affect later calls. | parent[neighbor] |
| 135 | cost[neighbor] = candidate | Assignment / annotation | Updates cost[neighbor] from candidate. | Evaluated in WalkingGrid.route; state changes may affect later calls. | cost[neighbor] |
| 136 | heapq.heappush(queue, (candidate + math.dist(neighbor, goal), candidate, neighbor)) | Function or method call | Applies heapq.heappush to queue, (candidate + math.dist(neighbor, goal), candidate, neighbor). | Runs when WalkingGrid.route reaches the expression. | heapq.heappush |
| 137 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | def shortcuts(self, points): | Function definition | Binds shortcuts with arguments self, points . | Defines the callable during module or class initialization; body runs on invocation. | shortcuts |
| 140 | route = [] | Assignment / annotation | Updates route from []. | Evaluated in WalkingGrid.shortcuts; state changes may affect later calls. | route |
| 141 | index = 0 | Assignment / annotation | Updates index from 0. | Evaluated in WalkingGrid.shortcuts; state changes may affect later calls. | index |
| 142 | while index &lt; len(points) - 1: | Conditional loop | Repeats while index &lt; len(points) - 1 is true. | Runs until the guard changes or control exits. | Loop body |
| 143 | end = index + 1 | Assignment / annotation | Updates end from index + 1. | Evaluated in WalkingGrid.shortcuts; state changes may affect later calls. | end |
| 144 | while (end + 1 &lt; len(points) and math.dist(points[index], points[end + 1]) &lt; 1.0 | Conditional loop | Repeats while end + 1 &lt; len(points) and math.dist(points[index], points[end + 1]) &lt; 1.0 and self.visible(points[index], points[end + 1]) is true. | Runs until the guard changes or control exits. | Loop body |
| 145 | and self.visible(points[index], points[end + 1])): | Function or method call | Applies self.visible to points[index], points[end + 1]. | Runs when WalkingGrid.shortcuts reaches the expression. | self.visible |
| 146 | end += 1 | Assignment / annotation | Updates end from 1. | Evaluated in WalkingGrid.shortcuts; state changes may affect later calls. | end |
| 147 | route.append(points[end]) | Function or method call | Applies route.append to points[end]. | Runs when WalkingGrid.shortcuts reaches the expression. | route.append |
| 148 | index = end | Assignment / annotation | Updates index from end. | Evaluated in WalkingGrid.shortcuts; state changes may affect later calls. | index |
| 149 | return route | Return | Exits with route. | Control and any result return to the caller. | Caller |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | class FrontierExplorer: | Class definition | Binds FrontierExplorer with bases object. | Class body is evaluated when the definition is reached. | FrontierExplorer |
| 153 | def __init__(self, node, *, goal_only=False): | Function definition | Binds __init__ with arguments self, node, *, goal_only=False . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 154 | self.node = node | Assignment / annotation | Updates self.node from node. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.node |
| 155 | self.goal_only = goal_only | Assignment / annotation | Updates self.goal_only from goal_only. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.goal_only |
| 156 | self.goals_enabled = not goal_only | Assignment / annotation | Updates self.goals_enabled from not goal_only. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.goals_enabled |
| 157 | self.tf = Buffer(node=node) | Assignment / annotation | Updates self.tf from Buffer(node=node). | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.tf |
| 158 | self.listener = TransformListener(self.tf, node) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | self.tf, node. Runs in FrontierExplorer.__init__. | TransformListener |
| 159 | self.map = None | Assignment / annotation | Updates self.map from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.map |
| 160 | self.grid = None | Assignment / annotation | Updates self.grid from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.grid |
| 161 | self.cloud = None | Assignment / annotation | Updates self.cloud from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.cloud |
| 162 | self.cloud_received = -math.inf | Assignment / annotation | Updates self.cloud_received from -math.inf. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.cloud_received |
| 163 | self.processed_stamp = None | Assignment / annotation | Updates self.processed_stamp from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.processed_stamp |
| 164 | self.blocked = False | Assignment / annotation | Updates self.blocked from False. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.blocked |
| 165 | self.grasp_geometry = None | Assignment / annotation | Updates self.grasp_geometry from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.grasp_geometry |
| 166 | self.path = [] | Assignment / annotation | Updates self.path from []. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.path |
| 167 | self.target = None | Assignment / annotation | Updates self.target from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.target |
| 168 | self.requested = None | Assignment / annotation | Updates self.requested from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.requested |
| 169 | self.visited = [] | Assignment / annotation | Updates self.visited from []. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.visited |
| 170 | self.deferred = [] | Assignment / annotation | Updates self.deferred from []. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.deferred |
| 171 | self.blockers = [] | Assignment / annotation | Updates self.blockers from []. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.blockers |
| 172 | self.plan_at = 0.0 | Assignment / annotation | Updates self.plan_at from 0.0. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.plan_at |
| 173 | self.scan_remaining = math.tau | Assignment / annotation | Updates self.scan_remaining from math.tau. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.scan_remaining |
| 174 | self.scan_yaw = None | Assignment / annotation | Updates self.scan_yaw from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.scan_yaw |
| 175 | self.progress_at = 0.0 | Assignment / annotation | Updates self.progress_at from 0.0. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.progress_at |
| 176 | self.best_distance = math.inf | Assignment / annotation | Updates self.best_distance from math.inf. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.best_distance |
| 177 | self.goal_stalled = False | Assignment / annotation | Updates self.goal_stalled from False. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.goal_stalled |
| 178 | self.goal_settled_at = None | Assignment / annotation | Updates self.goal_settled_at from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.goal_settled_at |
| 179 | self.goal_tolerance = GOAL_TOLERANCE | Assignment / annotation | Updates self.goal_tolerance from GOAL_TOLERANCE. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.goal_tolerance |
| 180 | self.on_manual_goal = None | Assignment / annotation | Updates self.on_manual_goal from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.on_manual_goal |
| 181 | self.last_state = None | Assignment / annotation | Updates self.last_state from None. | Evaluated in FrontierExplorer.__init__; state changes may affect later calls. | self.last_state |
| 182 | self.path_pub = node.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Path, '/booster_t2/explore/path', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL). Runs in FrontierExplorer.__init__. | node.create_publisher |
| 183 | Path, "/booster_t2/explore/path", QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL), | Function or method call | Applies QoSProfile to the configured arguments. | Runs when FrontierExplorer.__init__ reaches the expression. | QoSProfile |
| 184 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | node.create_subscription(PoseStamped, "/booster_t2/explore/goal", self.goal, 1) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | PoseStamped, '/booster_t2/explore/goal', self.goal, 1. Runs in FrontierExplorer.__init__. | node.create_subscription |
| 186 | node.create_subscription(PointStamped, "/booster_t2/explore/clicked_point", self.clicked_point, 1) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | PointStamped, '/booster_t2/explore/clicked_point', self.clicked_point, 1. Runs in FrontierExplorer.__init__. | node.create_subscription |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | def goal(self, message): | Function definition | Binds goal with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | goal |
| 189 | position = message.pose.position | Assignment / annotation | Updates position from message.pose.position. | Evaluated in FrontierExplorer.goal; state changes may affect later calls. | position |
| 190 | self.request_goal(message.header.frame_id, position.x, position.y) | Function or method call | Applies self.request_goal to message.header.frame_id, position.x, position.y. | Runs when FrontierExplorer.goal reaches the expression. | self.request_goal |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | def clicked_point(self, message): | Function definition | Binds clicked_point with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | clicked_point |
| 193 | self.request_goal(message.header.frame_id, message.point.x, message.point.y) | Function or method call | Applies self.request_goal to message.header.frame_id, message.point.x, message.point.y. | Runs when FrontierExplorer.clicked_point reaches the expression. | self.request_goal |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | def request_goal(self, frame, x, y, *, manual=True, tolerance=GOAL_TOLERANCE): | Function definition | Binds request_goal with arguments self, frame, x, y, *, manual=True, tolerance=GOAL_TOLERANCE . | Defines the callable during module or class initialization; body runs on invocation. | request_goal |
| 196 | if not self.goals_enabled: | Conditional | Checks not self.goals_enabled. | Only the matching branch executes in FrontierExplorer.request_goal. | Branch body |
| 197 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 198 | if frame != "map" or not all(map(math.isfinite, (x, y))): | Conditional | Checks frame != 'map' or not all(map(math.isfinite, (x, y))). | Only the matching branch executes in FrontierExplorer.request_goal. | Branch body |
| 199 | self.node.get_logger().warning("The walking goal must have a finite position in the map frame.") | Function or method call | Applies self.node.get_logger().warning to 'The walking goal must have a finite position in the map frame.'. | Runs when FrontierExplorer.request_goal reaches the expression. | self.node.get_logger().warning |
| 200 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 201 | print(f"Received walking goal at ({x:.2f}, {y:.2f}).", flush=True) | Function or method call | Applies print to f'Received walking goal at ({x:.2f}, {y:.2f}).'. | Runs when FrontierExplorer.request_goal reaches the expression. | print |
| 202 | if manual and self.on_manual_goal is not None: | Conditional | Checks manual and self.on_manual_goal is not None. | Only the matching branch executes in FrontierExplorer.request_goal. | Branch body |
| 203 | self.on_manual_goal() | Function or method call | Applies self.on_manual_goal to the configured arguments. | Runs when FrontierExplorer.request_goal reaches the expression. | self.on_manual_goal |
| 204 | self.goal_settled_at = None | Assignment / annotation | Updates self.goal_settled_at from None. | Evaluated in FrontierExplorer.request_goal; state changes may affect later calls. | self.goal_settled_at |
| 205 | self.goal_tolerance = tolerance | Assignment / annotation | Updates self.goal_tolerance from tolerance. | Evaluated in FrontierExplorer.request_goal; state changes may affect later calls. | self.goal_tolerance |
| 206 | self.requested = np.array([x, y]) | Assignment / annotation | Updates self.requested from np.array([x, y]). | Evaluated in FrontierExplorer.request_goal; state changes may affect later calls. | self.requested |
| 207 | self.goal_stalled = False | Assignment / annotation | Updates self.goal_stalled from False. | Evaluated in FrontierExplorer.request_goal; state changes may affect later calls. | self.goal_stalled |
| 208 | self.clear_path() | Function or method call | Applies self.clear_path to the configured arguments. | Runs when FrontierExplorer.request_goal reaches the expression. | self.clear_path |
| 209 | self.plan_at = 0.0 | Assignment / annotation | Updates self.plan_at from 0.0. | Evaluated in FrontierExplorer.request_goal; state changes may affect later calls. | self.plan_at |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | def state(self, message): | Function definition | Binds state with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | state |
| 212 | if message != self.last_state: | Conditional | Checks message != self.last_state. | Only the matching branch executes in FrontierExplorer.state. | Branch body |
| 213 | print(message, flush=True) | Function or method call | Applies print to message. | Runs when FrontierExplorer.state reaches the expression. | print |
| 214 | self.last_state = message | Assignment / annotation | Updates self.last_state from message. | Evaluated in FrontierExplorer.state; state changes may affect later calls. | self.last_state |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | def publish_path(self, points): | Function definition | Binds publish_path with arguments self, points . | Defines the callable during module or class initialization; body runs on invocation. | publish_path |
| 217 | path = Path() | Assignment / annotation | Updates path from Path(). | Evaluated in FrontierExplorer.publish_path; state changes may affect later calls. | path |
| 218 | path.header.frame_id = "map" | Assignment / annotation | Updates path.header.frame_id from 'map'. | Evaluated in FrontierExplorer.publish_path; state changes may affect later calls. | path.header.frame_id |
| 219 | path.header.stamp = self.node.get_clock().now().to_msg() | Assignment / annotation | Updates path.header.stamp from self.node.get_clock().now().to_msg(). | Evaluated in FrontierExplorer.publish_path; state changes may affect later calls. | path.header.stamp |
| 220 | for x, y in points: | Iteration | Binds (x, y) for members of points. | Repeats the enclosed operations in FrontierExplorer.publish_path. | Loop body |
| 221 | pose = PoseStamped(header=path.header) | Assignment / annotation | Updates pose from PoseStamped(header=path.header). | Evaluated in FrontierExplorer.publish_path; state changes may affect later calls. | pose |
| 222 | pose.pose.position.x = float(x) | Assignment / annotation | Updates pose.pose.position.x from float(x). | Evaluated in FrontierExplorer.publish_path; state changes may affect later calls. | pose.pose.position.x |
| 223 | pose.pose.position.y = float(y) | Assignment / annotation | Updates pose.pose.position.y from float(y). | Evaluated in FrontierExplorer.publish_path; state changes may affect later calls. | pose.pose.position.y |
| 224 | pose.pose.orientation.w = 1.0 | Assignment / annotation | Updates pose.pose.orientation.w from 1.0. | Evaluated in FrontierExplorer.publish_path; state changes may affect later calls. | pose.pose.orientation.w |
| 225 | path.poses.append(pose) | Function or method call | Applies path.poses.append to pose. | Runs when FrontierExplorer.publish_path reaches the expression. | path.poses.append |
| 226 | self.path_pub.publish(path) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | path. Runs in FrontierExplorer.publish_path. | self.path_pub.publish |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | def clear_path(self): | Function definition | Binds clear_path with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | clear_path |
| 229 | if self.path: | Conditional | Checks self.path. | Only the matching branch executes in FrontierExplorer.clear_path. | Branch body |
| 230 | self.publish_path([]) | Function or method call | Applies self.publish_path to []. | Runs when FrontierExplorer.clear_path reaches the expression. | self.publish_path |
| 231 | self.path.clear() | Function or method call | Applies self.path.clear to the configured arguments. | Runs when FrontierExplorer.clear_path reaches the expression. | self.path.clear |
| 232 | self.target = None | Assignment / annotation | Updates self.target from None. | Evaluated in FrontierExplorer.clear_path; state changes may affect later calls. | self.target |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | def replan(self, message, now): | Function definition | Binds replan with arguments self, message, now . | Defines the callable during module or class initialization; body runs on invocation. | replan |
| 235 | self.state(message) | Function or method call | Applies self.state to message. | Runs when FrontierExplorer.replan reaches the expression. | self.state |
| 236 | if self.requested is None and self.target is not None: | Conditional | Checks self.requested is None and self.target is not None. | Only the matching branch executes in FrontierExplorer.replan. | Branch body |
| 237 | self.deferred.append((now + 20.0, self.target)) | Function or method call | Applies self.deferred.append to (now + 20.0, self.target). | Runs when FrontierExplorer.replan reaches the expression. | self.deferred.append |
| 238 | self.clear_path() | Function or method call | Applies self.clear_path to the configured arguments. | Runs when FrontierExplorer.replan reaches the expression. | self.clear_path |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def receive_cloud(self, message): | Function definition | Binds receive_cloud with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | receive_cloud |
| 241 | if self.cloud is None or self.cloud.header.stamp != message.header.stamp: | Conditional | Checks self.cloud is None or self.cloud.header.stamp != message.header.stamp. | Only the matching branch executes in FrontierExplorer.receive_cloud. | Branch body |
| 242 | self.cloud_received = time.monotonic() | Assignment / annotation | Updates self.cloud_received from time.monotonic(). | Evaluated in FrontierExplorer.receive_cloud; state changes may affect later calls. | self.cloud_received |
| 243 | self.cloud = message | Assignment / annotation | Updates self.cloud from message. | Evaluated in FrontierExplorer.receive_cloud; state changes may affect later calls. | self.cloud |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | def observe(self): | Function definition | Binds observe with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | observe |
| 246 | if self.cloud is None or self.map is None or time.monotonic() - self.cloud_received &gt; 0.8: | Conditional | Checks self.cloud is None or self.map is None or time.monotonic() - self.cloud_received &gt; 0.8. | Only the matching branch executes in FrontierExplorer.observe. | Branch body |
| 247 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 248 | stamp = Time.from_msg(self.cloud.header.stamp, clock_type=self.node.get_clock().clock_type) | Assignment / annotation | Updates stamp from Time.from_msg(self.cloud.header.stamp, clock_type=self.node.get_clock().clock_type). | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | stamp |
| 249 | now = self.node.get_clock().now() | Assignment / annotation | Updates now from self.node.get_clock().now(). | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | now |
| 250 | if not -0.10 &lt;= (now - stamp).nanoseconds / 1e9 &lt;= 0.6: | Conditional | Checks not -0.1 &lt;= (now - stamp).nanoseconds / 1000000000.0 &lt;= 0.6. | Only the matching branch executes in FrontierExplorer.observe. | Branch body |
| 251 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 252 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.observe; effects depend on adjacent lines. | Enclosing construct |
| 253 | estimate = self.tf.lookup_transform("map", "base_footprint", Time()) | Assignment / annotation | Updates estimate from self.tf.lookup_transform('map', 'base_footprint', Time()). | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | estimate |
| 254 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.observe; effects depend on adjacent lines. | Enclosing construct |
| 255 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 256 | pose_stamp = Time.from_msg(estimate.header.stamp, clock_type=now.clock_type) | Assignment / annotation | Updates pose_stamp from Time.from_msg(estimate.header.stamp, clock_type=now.clock_type). | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | pose_stamp |
| 257 | if not -0.15 &lt;= (now - pose_stamp).nanoseconds / 1e9 &lt;= 0.6: | Conditional | Checks not -0.15 &lt;= (now - pose_stamp).nanoseconds / 1000000000.0 &lt;= 0.6. | Only the matching branch executes in FrontierExplorer.observe. | Branch body |
| 258 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 259 | base = estimate.transform | Assignment / annotation | Updates base from estimate.transform. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | base |
| 260 | q = base.rotation | Assignment / annotation | Updates q from base.rotation. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | q |
| 261 | yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y*q.y + q.z*q.z)) | Assignment / annotation | Updates yaw from math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z)). | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | yaw |
| 262 | position = np.array([base.translation.x, base.translation.y]) | Assignment / annotation | Updates position from np.array([base.translation.x, base.translation.y]). | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | position |
| 263 | if stamp == self.processed_stamp: | Conditional | Checks stamp == self.processed_stamp. | Only the matching branch executes in FrontierExplorer.observe. | Branch body |
| 264 | return position, yaw, self.blocked | Return | Exits with (position, yaw, self.blocked). | Control and any result return to the caller. | Caller |
| 265 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.observe; effects depend on adjacent lines. | Enclosing construct |
| 266 | camera = self.tf.lookup_transform("base_footprint", self.cloud.header.frame_id, stamp).transform | Assignment / annotation | Updates camera from self.tf.lookup_transform('base_footprint', self.cloud.header.frame_id, stamp).transform. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | camera |
| 267 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.observe; effects depend on adjacent lines. | Enclosing construct |
| 268 | if self.processed_stamp is None or (now - self.processed_stamp).nanoseconds &gt; 350_000_000: | Conditional | Checks self.processed_stamp is None or (now - self.processed_stamp).nanoseconds &gt; 350000000. | Only the matching branch executes in FrontierExplorer.observe. | Branch body |
| 269 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 270 | return position, yaw, self.blocked | Return | Exits with (position, yaw, self.blocked). | Control and any result return to the caller. | Caller |
| 271 | points = point_cloud2.read_points_numpy(self.cloud, field_names=("x", "y", "z"), skip_nans=True) | Assignment / annotation | Updates points from point_cloud2.read_points_numpy(self.cloud, field_names=('x', 'y', 'z'), skip_nans=True). | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | points |
| 272 | q = camera.rotation | Assignment / annotation | Updates q from camera.rotation. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | q |
| 273 | xyz = camera.translation | Assignment / annotation | Updates xyz from camera.translation. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | xyz |
| 274 | points = Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(points) + [xyz.x, xyz.y, xyz.z] | Assignment / annotation | Updates points from Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(points) + [xyz.x, xyz.y, xyz.z]. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | points |
| 275 | near = ((points[:, 0] &gt; 0.47) & (points[:, 0] &lt; NEAR_FIELD) & (np.abs(points[:, 1]) &lt; 0.34) | Assignment / annotation | Updates near from (points[:, 0] &gt; 0.47) & (points[:, 0] &lt; NEAR_FIELD) & (np.abs(points[:, 1]) &lt; 0.34) & (points[:, 2] &gt; 0.2) & (points[:, 2] &lt; 1.5). | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | near |
| 276 | & (points[:, 2] &gt; 0.20) & (points[:, 2] &lt; 1.50)) | Statement / continuation | Contributes & (points[:, 2] &gt; 0.20) & (points[:, 2] &lt; 1.50)) to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.observe; effects depend on adjacent lines. | Enclosing construct |
| 277 | obstacles = points[near] | Assignment / annotation | Updates obstacles from points[near]. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | obstacles |
| 278 | if self.grasp_geometry is not None and len(obstacles): | Conditional | Checks self.grasp_geometry is not None and len(obstacles). | Only the matching branch executes in FrontierExplorer.observe. | Branch body |
| 279 | for center, radius in self.grasp_geometry(): | Iteration | Binds (center, radius) for members of self.grasp_geometry(). | Repeats the enclosed operations in FrontierExplorer.observe. | Loop body |
| 280 | obstacles = obstacles[np.linalg.norm(obstacles - center, axis=1) &gt; radius] | Assignment / annotation | Updates obstacles from obstacles[np.linalg.norm(obstacles - center, axis=1) &gt; radius]. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | obstacles |
| 281 | if len(obstacles) &gt;= 12: | Conditional | Checks len(obstacles) &gt;= 12. | Only the matching branch executes in FrontierExplorer.observe. | Branch body |
| 282 | # Use the camera's pose at image time to add observed obstacles in map coordinates. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 283 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.observe; effects depend on adjacent lines. | Enclosing construct |
| 284 | captured = self.tf.lookup_transform("map", "base_footprint", stamp).transform | Assignment / annotation | Updates captured from self.tf.lookup_transform('map', 'base_footprint', stamp).transform. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | captured |
| 285 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.observe; effects depend on adjacent lines. | Enclosing construct |
| 286 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 287 | q = captured.rotation | Assignment / annotation | Updates q from captured.rotation. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | q |
| 288 | xyz = captured.translation | Assignment / annotation | Updates xyz from captured.translation. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | xyz |
| 289 | obstacles = Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(obstacles) + [xyz.x, xyz.y, xyz.z] | Assignment / annotation | Updates obstacles from Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(obstacles) + [xyz.x, xyz.y, xyz.z]. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | obstacles |
| 290 | self.blockers.append((time.monotonic(), np.unique(np.round(obstacles[:, :2] * 10) / 10, axis=0))) | Function or method call | Applies self.blockers.append to (time.monotonic(), np.unique(np.round(obstacles[:, :2] * 10) / 10, axis=0)). | Runs when FrontierExplorer.observe reaches the expression. | self.blockers.append |
| 291 | self.processed_stamp = stamp | Assignment / annotation | Updates self.processed_stamp from stamp. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | self.processed_stamp |
| 292 | self.blocked = len(obstacles) &gt;= 12 | Assignment / annotation | Updates self.blocked from len(obstacles) &gt;= 12. | Evaluated in FrontierExplorer.observe; state changes may affect later calls. | self.blocked |
| 293 | return position, yaw, self.blocked | Return | Exits with (position, yaw, self.blocked). | Control and any result return to the caller. | Caller |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | def command(self, data): | Function definition | Binds command with arguments self, data . | Defines the callable during module or class initialization; body runs on invocation. | command |
| 296 | if data.time &lt; 2.5: | Conditional | Checks data.time &lt; 2.5. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 297 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 298 | observation = self.observe() | Assignment / annotation | Updates observation from self.observe(). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | observation |
| 299 | if observation is None: | Conditional | Checks observation is None. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 300 | self.state("Standing: waiting for fresh RGB-D and pose data.") | Function or method call | Applies self.state to 'Standing: waiting for fresh RGB-D and pose data.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 301 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 302 | if self.goal_only and self.requested is None: | Conditional | Checks self.goal_only and self.requested is None. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 303 | self.state("Standing: select a walking goal.") | Function or method call | Applies self.state to 'Standing: select a walking goal.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 304 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 305 | position, yaw, blocked = observation | Assignment / annotation | Updates (position, yaw, blocked) from observation. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | (position, yaw, blocked) |
| 306 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | now |
| 307 | clearance_radius = CARRY_CLEARANCE if self.grasp_geometry is not None and self.grasp_geometry() else CLEARANCE | Assignment / annotation | Updates clearance_radius from CARRY_CLEARANCE if self.grasp_geometry is not None and self.grasp_geometry() else CLEARANCE. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | clearance_radius |
| 308 | if self.requested is not None and math.dist(position, self.requested) &lt;= self.goal_tolerance: | Conditional | Checks self.requested is not None and math.dist(position, self.requested) &lt;= self.goal_tolerance. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 309 | if self.goal_settled_at is None: | Conditional | Checks self.goal_settled_at is None. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 310 | self.goal_settled_at = data.time | Assignment / annotation | Updates self.goal_settled_at from data.time. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.goal_settled_at |
| 311 | self.clear_path() | Function or method call | Applies self.clear_path to the configured arguments. | Runs when FrontierExplorer.command reaches the expression. | self.clear_path |
| 312 | if data.time - self.goal_settled_at &gt;= 0.35: | Conditional | Checks data.time - self.goal_settled_at &gt;= 0.35. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 313 | self.state("Walking goal reached. Standing.") | Function or method call | Applies self.state to 'Walking goal reached. Standing.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 314 | if self.goal_only: | Conditional | Checks self.goal_only. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 315 | self.requested = None | Assignment / annotation | Updates self.requested from None. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.requested |
| 316 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 317 | self.goal_settled_at = None | Assignment / annotation | Updates self.goal_settled_at from None. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.goal_settled_at |
| 318 | if self.goal_stalled: | Conditional | Checks self.goal_stalled. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 319 | self.state("Standing: walking stalled. Select a new goal to retry.") | Function or method call | Applies self.state to 'Standing: walking stalled. Select a new goal to retry.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 320 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 321 | if (self.path and (len(self.path) &gt; 1 or self.requested is None) | Conditional | Checks self.path and (len(self.path) &gt; 1 or self.requested is None) and (math.dist(position, self.path[0]) &lt;= 0.2) and (len(self.path) == 1 or self.grid.visible(posit…. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 322 | and math.dist(position, self.path[0]) &lt;= 0.20 | Function or method call | Applies math.dist to position, self.path[0]. | Runs when FrontierExplorer.command reaches the expression. | math.dist |
| 323 | and (len(self.path) == 1 or self.grid.visible(position, self.path[1]))): | Function or method call | Applies self.grid.visible to position, self.path[1]. | Runs when FrontierExplorer.command reaches the expression. | self.grid.visible |
| 324 | self.path.pop(0) | Function or method call | Applies self.path.pop to 0. | Runs when FrontierExplorer.command reaches the expression. | self.path.pop |
| 325 | self.best_distance = math.inf | Assignment / annotation | Updates self.best_distance from math.inf. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.best_distance |
| 326 | if not self.path: | Conditional | Checks not self.path. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 327 | self.publish_path([]) | Function or method call | Applies self.publish_path to []. | Runs when FrontierExplorer.command reaches the expression. | self.publish_path |
| 328 | self.visited.append(self.target) | Function or method call | Applies self.visited.append to self.target. | Runs when FrontierExplorer.command reaches the expression. | self.visited.append |
| 329 | self.target = None | Assignment / annotation | Updates self.target from None. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.target |
| 330 | self.scan_remaining = math.pi * 0.85 | Assignment / annotation | Updates self.scan_remaining from math.pi * 0.85. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.scan_remaining |
| 331 | self.scan_yaw = None | Assignment / annotation | Updates self.scan_yaw from None. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.scan_yaw |
| 332 | self.plan_at = 0.0 | Assignment / annotation | Updates self.plan_at from 0.0. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.plan_at |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | if now &gt;= self.plan_at: | Conditional | Checks now &gt;= self.plan_at. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 335 | self.plan_at = now + PLAN_INTERVAL | Assignment / annotation | Updates self.plan_at from now + PLAN_INTERVAL. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.plan_at |
| 336 | self.blockers = [(stamp, points) for stamp, points in self.blockers if now - stamp &lt; 12.0] | Assignment / annotation | Updates self.blockers from [(stamp, points) for stamp, points in self.blockers if now - stamp &lt; 12.0]. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.blockers |
| 337 | self.deferred = [(until, point) for until, point in self.deferred if now &lt; until] | Assignment / annotation | Updates self.deferred from [(until, point) for until, point in self.deferred if now &lt; until]. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.deferred |
| 338 | self.grid = grid = WalkingGrid( | Assignment / annotation | Updates self.grid, grid from WalkingGrid(self.map, (point for _, points in self.blockers for point in points), clearance=clearance_radius). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.grid, grid |
| 339 | self.map, (point for _, points in self.blockers for point in points), clearance=clearance_radius, | Statement / continuation | Contributes self.map, (point for _, points in self.blockers for point in points), clearance=clearance_radius, to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.command; effects depend on adjacent lines. | Enclosing construct |
| 340 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 341 | if any(not grid.visible(a, b) for a, b in pairwise([position, *self.path])): | Conditional | Checks any((not grid.visible(a, b) for a, b in pairwise([position, *self.path]))). | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 342 | self.replan("The observed free path changed. Replanning.", now) | Function or method call | Applies self.replan to 'The observed free path changed. Replanning.', now. | Runs when FrontierExplorer.command reaches the expression. | self.replan |
| 343 | if not self.path and grid.clear(grid.cell(position)): | Conditional | Checks not self.path and grid.clear(grid.cell(position)). | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 344 | start = grid.cell(position) | Assignment / annotation | Updates start from grid.cell(position). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | start |
| 345 | explored = [*self.visited, *(point for _, point in self.deferred)] | Assignment / annotation | Updates explored from [*self.visited, *(point for _, point in self.deferred)]. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | explored |
| 346 | goal = (grid.cell(self.requested) if self.requested is not None | Assignment / annotation | Updates goal from grid.cell(self.requested) if self.requested is not None else grid.frontier_goal(start, position, yaw, explored). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | goal |
| 347 | else grid.frontier_goal(start, position, yaw, explored)) | Function or method call | Applies grid.frontier_goal to start, position, yaw, explored. | Runs when FrontierExplorer.command reaches the expression. | grid.frontier_goal |
| 348 | if goal is not None: | Conditional | Checks goal is not None. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 349 | self.path = grid.route(start, goal) | Assignment / annotation | Updates self.path from grid.route(start, goal). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.path |
| 350 | if self.requested is not None and grid.clear(goal): | Conditional | Checks self.requested is not None and grid.clear(goal). | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 351 | if start == goal and grid.visible(position, self.requested): | Conditional | Checks start == goal and grid.visible(position, self.requested). | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 352 | self.path = [self.requested] | Assignment / annotation | Updates self.path from [self.requested]. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.path |
| 353 | elif self.path: | Conditional | Checks self.path. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 354 | previous = self.path[-2] if len(self.path) &gt; 1 else position | Assignment / annotation | Updates previous from self.path[-2] if len(self.path) &gt; 1 else position. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | previous |
| 355 | if grid.visible(previous, self.requested): | Conditional | Checks grid.visible(previous, self.requested). | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 356 | self.path[-1] = self.requested | Assignment / annotation | Updates self.path[-1] from self.requested. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.path[-1] |
| 357 | elif grid.visible(self.path[-1], self.requested): | Conditional | Checks grid.visible(self.path[-1], self.requested). | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 358 | self.path.append(self.requested) | Function or method call | Applies self.path.append to self.requested. | Runs when FrontierExplorer.command reaches the expression. | self.path.append |
| 359 | if self.path: | Conditional | Checks self.path. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 360 | self.target = self.path[-1] | Assignment / annotation | Updates self.target from self.path[-1]. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.target |
| 361 | name = "Walking goal" if self.requested is not None else "Exploring frontier" | Assignment / annotation | Updates name from 'Walking goal' if self.requested is not None else 'Exploring frontier'. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | name |
| 362 | self.state(f"{name} at ({self.target[0]:.2f}, {self.target[1]:.2f}) via {len(self.path)} points.") | Function or method call | Applies self.state to f'{name} at ({self.target[0]:.2f}, {self.target[1]:.2f}) via {len(self.path)} points.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 363 | self.publish_path([position, *self.path]) | Function or method call | Applies self.publish_path to [position, *self.path]. | Runs when FrontierExplorer.command reaches the expression. | self.publish_path |
| 364 | self.scan_remaining = math.tau | Assignment / annotation | Updates self.scan_remaining from math.tau. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.scan_remaining |
| 365 | self.scan_yaw = None | Assignment / annotation | Updates self.scan_yaw from None. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.scan_yaw |
| 366 | self.best_distance = math.inf | Assignment / annotation | Updates self.best_distance from math.inf. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.best_distance |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | if self.path: | Conditional | Checks self.path. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 369 | delta = self.path[0] - position | Assignment / annotation | Updates delta from self.path[0] - position. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | delta |
| 370 | distance = float(np.linalg.norm(delta)) | Assignment / annotation | Updates distance from float(np.linalg.norm(delta)). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | distance |
| 371 | error = math.remainder(math.atan2(delta[1], delta[0]) - yaw, math.tau) | Assignment / annotation | Updates error from math.remainder(math.atan2(delta[1], delta[0]) - yaw, math.tau). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | error |
| 372 | if blocked and self.blockers and abs(error) &lt; 0.24: | Conditional | Checks blocked and self.blockers and (abs(error) &lt; 0.24). | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 373 | # A surface beyond a reachable stopping point must not prevent arrival. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 374 | # Compare the newest depth obstacles with the segment the robot will walk. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 375 | offsets = self.blockers[-1][1] - position | Assignment / annotation | Updates offsets from self.blockers[-1][1] - position. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | offsets |
| 376 | along = np.clip((offsets @ delta) / max(distance**2, 1e-9), 0., 1.) | Assignment / annotation | Updates along from np.clip(offsets @ delta / max(distance ** 2, 1e-09), 0.0, 1.0). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | along |
| 377 | clearance = np.linalg.norm(offsets - along[:, None] * delta, axis=1) | Assignment / annotation | Updates clearance from np.linalg.norm(offsets - along[:, None] * delta, axis=1). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | clearance |
| 378 | if np.any(clearance &lt; clearance_radius): | Conditional | Checks np.any(clearance &lt; clearance_radius). | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 379 | self.replan("Obstacle detected on the walking segment. Replanning.", now) | Function or method call | Applies self.replan to 'Obstacle detected on the walking segment. Replanning.', now. | Runs when FrontierExplorer.command reaches the expression. | self.replan |
| 380 | self.plan_at = 0.0 | Assignment / annotation | Updates self.plan_at from 0.0. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.plan_at |
| 381 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 382 | if distance &lt; self.best_distance - 0.07: | Conditional | Checks distance &lt; self.best_distance - 0.07. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 383 | self.best_distance = distance | Assignment / annotation | Updates self.best_distance from distance. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.best_distance |
| 384 | self.progress_at = now | Assignment / annotation | Updates self.progress_at from now. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.progress_at |
| 385 | elif now - self.progress_at &gt; 12.0: | Conditional | Checks now - self.progress_at &gt; 12.0. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 386 | self.state("Walking progress stalled. Stopping.") | Function or method call | Applies self.state to 'Walking progress stalled. Stopping.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 387 | if self.requested is None: | Conditional | Checks self.requested is None. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 388 | self.visited.append(self.target) | Function or method call | Applies self.visited.append to self.target. | Runs when FrontierExplorer.command reaches the expression. | self.visited.append |
| 389 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in FrontierExplorer.command; effects depend on adjacent lines. | Enclosing construct |
| 390 | self.goal_stalled = True | Assignment / annotation | Updates self.goal_stalled from True. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.goal_stalled |
| 391 | self.clear_path() | Function or method call | Applies self.clear_path to the configured arguments. | Runs when FrontierExplorer.command reaches the expression. | self.clear_path |
| 392 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 393 | final = len(self.path) == 1 and self.requested is not None | Assignment / annotation | Updates final from len(self.path) == 1 and self.requested is not None. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | final |
| 394 | speed = (min(0.23, max(0.07, 0.72 * distance)) if final | Assignment / annotation | Updates speed from min(0.23, max(0.07, 0.72 * distance)) if final else min(0.3, max(0.13, 0.65 * (distance - 0.08))). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | speed |
| 395 | else min(0.30, max(0.13, 0.65 * (distance - 0.08)))) | Function or method call | Applies min to 0.3, max(0.13, 0.65 * (distance - 0.08)). | Runs when FrontierExplorer.command reaches the expression. | min |
| 396 | ahead = position + min(distance, 0.25) * np.array([math.cos(yaw), math.sin(yaw)]) | Assignment / annotation | Updates ahead from position + min(distance, 0.25) * np.array([math.cos(yaw), math.sin(yaw)]). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | ahead |
| 397 | forward = speed if abs(error) &lt; 0.24 and self.grid.visible(position, ahead) else 0.0 | Assignment / annotation | Updates forward from speed if abs(error) &lt; 0.24 and self.grid.visible(position, ahead) else 0.0. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | forward |
| 398 | return forward, 0.0, float(np.clip(1.65 * error, -0.48, 0.48)) | Return | Exits with (forward, 0.0, float(np.clip(1.65 * error, -0.48, 0.48))). | Control and any result return to the caller. | Caller |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | if self.requested is not None: | Conditional | Checks self.requested is not None. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 401 | if math.dist(position, self.requested) &gt; 0.19: | Conditional | Checks math.dist(position, self.requested) &gt; 0.19. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 402 | self.state("Standing: no observed walkable route to the requested goal.") | Function or method call | Applies self.state to 'Standing: no observed walkable route to the requested goal.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 403 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 404 | if self.scan_yaw is not None: | Conditional | Checks self.scan_yaw is not None. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 405 | self.scan_remaining -= max(0.0, math.remainder(yaw - self.scan_yaw, math.tau)) | Assignment / annotation | Updates self.scan_remaining from max(0.0, math.remainder(yaw - self.scan_yaw, math.tau)). | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.scan_remaining |
| 406 | self.scan_yaw = yaw | Assignment / annotation | Updates self.scan_yaw from yaw. | Evaluated in FrontierExplorer.command; state changes may affect later calls. | self.scan_yaw |
| 407 | if self.scan_remaining &gt; 0.0: | Conditional | Checks self.scan_remaining &gt; 0.0. | Only the matching branch executes in FrontierExplorer.command. | Branch body |
| 408 | self.state("Scanning for reachable unexplored space.") | Function or method call | Applies self.state to 'Scanning for reachable unexplored space.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 409 | return 0.0, 0.0, 0.42 | Return | Exits with (0.0, 0.0, 0.42). | Control and any result return to the caller. | Caller |
| 410 | self.state("Standing: no reachable frontier in the observed map.") | Function or method call | Applies self.state to 'Standing: no reachable frontier in the observed map.'. | Runs when FrontierExplorer.command reaches the expression. | self.state |
| 411 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |

<a id="f-6a17120865fa8e"></a>

#### 10.1245 Booster_T2/tools/t2_revo2_model.py

- Package and format — · python · mode depends on caller. 64 lines.
- Role Build a T2 simulation description with left and right BrainCo Revo2 hands..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/tools/run_t2_gazebo_preview.py](#f-7666ab75992e13), [Booster_T2/tools/t2_revo2_motion.py](#f-85958dcd1a8c13), [Booster_T2/tools/t2_simulated_pickup.py](part_090.md#f-05ab2894ab1352).
- Definitions add_hands L14, mujoco_description L35, main L52.

**Original source with line numbers**

```python
    1  """Build a T2 simulation description with left and right BrainCo Revo2 hands."""
    2  
    3  import argparse
    4  import math
    5  from pathlib import Path
    6  from xml.etree import ElementTree as ET
    7  
    8  
    9  PROJECT = Path(__file__).resolve().parents[1]
   10  DESCRIPTION = PROJECT / "sdk/brainco_revo2/source/revo2_description"
   11  T2 = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf"
   12  
   13  
   14  def add_hands(robot):
   15      """Replace the stock hand meshes with articulated Revo2 simulation mounts."""
   16      for side, sign in (("left", 1), ("right", -1)):
   17          wrist = robot.find(f"link[@name='{side}_wrist_roll_link']")
   18          for child in list(wrist):
   19              if child.tag in ("visual", "collision"):
   20                  wrist.remove(child)
   21          hand = ET.parse(DESCRIPTION / f"urdf/revo2_{side}_hand.urdf").getroot()
   22          for mesh in hand.findall(".//mesh"):
   23              filename = mesh.get("filename").removeprefix("package://revo2_description/")
   24              path = DESCRIPTION / filename
   25              if not path.is_file():
   26                  raise FileNotFoundError(path)
   27              mesh.set("filename", str(path))
   28          robot.extend(hand)
   29          joint = ET.SubElement(robot, "joint", name=f"{side}_revo2_mount", type="fixed")
   30          ET.SubElement(joint, "parent", link=wrist.get("name"))
   31          ET.SubElement(joint, "child", link=f"{side}_base_link")
   32          ET.SubElement(joint, "origin", xyz=f"0 {sign * 0.045} 0", rpy=f"{-sign * math.pi / 2} 0 0")
   33  
   34  
   35  def mujoco_description():
   36      import mujoco
   37  
   38      robot = ET.parse(T2).getroot()
   39      for mesh in robot.findall(".//mesh"):
   40          mesh.set("filename", str(T2.parent / mesh.get("filename")))
   41      add_hands(robot)
   42      extension = ET.SubElement(robot, "mujoco")
   43      ET.SubElement(extension, "compiler", discardvisual="false", strippath="false",
   44                    balanceinertia="true", fusestatic="false")
   45      spec = mujoco.MjSpec.from_string(ET.tostring(robot, encoding="unicode"))
   46      spec.body("trunk").pos[2] += 0.98
   47      spec.worldbody.add_geom(name="preview_floor", type=mujoco.mjtGeom.mjGEOM_PLANE,
   48                              size=[4., 4., 0.1], rgba=[0.24, 0.27, 0.31, 1.])
   49      return spec
   50  
   51  
   52  def main():
   53      parser = argparse.ArgumentParser(description=__doc__)
   54      parser.add_argument("output", type=Path)
   55      args = parser.parse_args()
   56      spec = mujoco_description()
   57      model = spec.compile()
   58      args.output.parent.mkdir(parents=True, exist_ok=True)
   59      args.output.write_text(spec.to_xml())
   60      print(f"{args.output} has {model.njnt} articulated joints.")
   61  
   62  
   63  if __name__ == "__main__":
   64      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Build a T2 simulation description with left and right BrainCo Revo2 hands.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from xml.etree import ElementTree as ET | Python import | from xml.etree import ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | PROJECT = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates PROJECT from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | PROJECT |
| 10 | DESCRIPTION = PROJECT / "sdk/brainco_revo2/source/revo2_description" | Assignment / annotation | Updates DESCRIPTION from PROJECT / 'sdk/brainco_revo2/source/revo2_description'. | Evaluated in module / file scope; state changes may affect later calls. | DESCRIPTION |
| 11 | T2 = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf" | Assignment / annotation | Updates T2 from PROJECT / 'assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf'. | Evaluated in module / file scope; state changes may affect later calls. | T2 |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | def add_hands(robot): | Function definition | Binds add_hands with arguments robot . | Defines the callable during module or class initialization; body runs on invocation. | add_hands |
| 15 | """Replace the stock hand meshes with articulated Revo2 simulation mounts.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 16 | for side, sign in (("left", 1), ("right", -1)): | Iteration | Binds (side, sign) for members of (('left', 1), ('right', -1)). | Repeats the enclosed operations in add_hands. | Loop body |
| 17 | wrist = robot.find(f"link[@name='{side}_wrist_roll_link']") | Assignment / annotation | Updates wrist from robot.find(f"link[@name='{side}_wrist_roll_link']"). | Evaluated in add_hands; state changes may affect later calls. | wrist |
| 18 | for child in list(wrist): | Iteration | Binds child for members of list(wrist). | Repeats the enclosed operations in add_hands. | Loop body |
| 19 | if child.tag in ("visual", "collision"): | Conditional | Checks child.tag in ('visual', 'collision'). | Only the matching branch executes in add_hands. | Branch body |
| 20 | wrist.remove(child) | Function or method call | Applies wrist.remove to child. | Runs when add_hands reaches the expression. | wrist.remove |
| 21 | hand = ET.parse(DESCRIPTION / f"urdf/revo2_{side}_hand.urdf").getroot() | Assignment / annotation | Updates hand from ET.parse(DESCRIPTION / f'urdf/revo2_{side}_hand.urdf').getroot(). | Evaluated in add_hands; state changes may affect later calls. | hand |
| 22 | for mesh in hand.findall(".//mesh"): | Iteration | Binds mesh for members of hand.findall('.//mesh'). | Repeats the enclosed operations in add_hands. | Loop body |
| 23 | filename = mesh.get("filename").removeprefix("package://revo2_description/") | Assignment / annotation | Updates filename from mesh.get('filename').removeprefix('package://revo2_description/'). | Evaluated in add_hands; state changes may affect later calls. | filename |
| 24 | path = DESCRIPTION / filename | Assignment / annotation | Updates path from DESCRIPTION / filename. | Evaluated in add_hands; state changes may affect later calls. | path |
| 25 | if not path.is_file(): | Conditional | Checks not path.is_file(). | Only the matching branch executes in add_hands. | Branch body |
| 26 | raise FileNotFoundError(path) | Exception | Raises FileNotFoundError(path). | Unwinds until a compatible handler catches it. | Exception handlers |
| 27 | mesh.set("filename", str(path)) | Function or method call | Applies mesh.set to 'filename', str(path). | Runs when add_hands reaches the expression. | mesh.set |
| 28 | robot.extend(hand) | Function or method call | Applies robot.extend to hand. | Runs when add_hands reaches the expression. | robot.extend |
| 29 | joint = ET.SubElement(robot, "joint", name=f"{side}_revo2_mount", type="fixed") | Assignment / annotation | Updates joint from ET.SubElement(robot, 'joint', name=f'{side}_revo2_mount', type='fixed'). | Evaluated in add_hands; state changes may affect later calls. | joint |
| 30 | ET.SubElement(joint, "parent", link=wrist.get("name")) | Function or method call | Applies ET.SubElement to joint, 'parent'. | Runs when add_hands reaches the expression. | ET.SubElement |
| 31 | ET.SubElement(joint, "child", link=f"{side}_base_link") | Function or method call | Applies ET.SubElement to joint, 'child'. | Runs when add_hands reaches the expression. | ET.SubElement |
| 32 | ET.SubElement(joint, "origin", xyz=f"0 {sign * 0.045} 0", rpy=f"{-sign * math.pi / 2} 0 0") | Function or method call | Applies ET.SubElement to joint, 'origin'. | Runs when add_hands reaches the expression. | ET.SubElement |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def mujoco_description(): | Function definition | Binds mujoco_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | mujoco_description |
| 36 | import mujoco | Python import | import mujoco | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | robot = ET.parse(T2).getroot() | Assignment / annotation | Updates robot from ET.parse(T2).getroot(). | Evaluated in mujoco_description; state changes may affect later calls. | robot |
| 39 | for mesh in robot.findall(".//mesh"): | Iteration | Binds mesh for members of robot.findall('.//mesh'). | Repeats the enclosed operations in mujoco_description. | Loop body |
| 40 | mesh.set("filename", str(T2.parent / mesh.get("filename"))) | Function or method call | Applies mesh.set to 'filename', str(T2.parent / mesh.get('filename')). | Runs when mujoco_description reaches the expression. | mesh.set |
| 41 | add_hands(robot) | Function or method call | Applies add_hands to robot. | Runs when mujoco_description reaches the expression. | add_hands |
| 42 | extension = ET.SubElement(robot, "mujoco") | Assignment / annotation | Updates extension from ET.SubElement(robot, 'mujoco'). | Evaluated in mujoco_description; state changes may affect later calls. | extension |
| 43 | ET.SubElement(extension, "compiler", discardvisual="false", strippath="false", | Function or method call | Applies ET.SubElement to extension, 'compiler'. | Runs when mujoco_description reaches the expression. | ET.SubElement |
| 44 | balanceinertia="true", fusestatic="false") | Statement / continuation | Contributes balanceinertia="true", fusestatic="false") to the surrounding expression, declaration or configuration. | Interpreted in mujoco_description; effects depend on adjacent lines. | Enclosing construct |
| 45 | spec = mujoco.MjSpec.from_string(ET.tostring(robot, encoding="unicode")) | Assignment / annotation | Updates spec from mujoco.MjSpec.from_string(ET.tostring(robot, encoding='unicode')). | Evaluated in mujoco_description; state changes may affect later calls. | spec |
| 46 | spec.body("trunk").pos[2] += 0.98 | Assignment / annotation | Updates spec.body('trunk').pos[2] from 0.98. | Evaluated in mujoco_description; state changes may affect later calls. | spec.body('trunk').pos[2] |
| 47 | spec.worldbody.add_geom(name="preview_floor", type=mujoco.mjtGeom.mjGEOM_PLANE, | Function or method call | Applies spec.worldbody.add_geom to the configured arguments. | Runs when mujoco_description reaches the expression. | spec.worldbody.add_geom |
| 48 | size=[4., 4., 0.1], rgba=[0.24, 0.27, 0.31, 1.]) | Statement / continuation | Contributes size=[4., 4., 0.1], rgba=[0.24, 0.27, 0.31, 1.]) to the surrounding expression, declaration or configuration. | Interpreted in mujoco_description; effects depend on adjacent lines. | Enclosing construct |
| 49 | return spec | Return | Exits with spec. | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 53 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 54 | parser.add_argument("output", type=Path) | Function or method call | Applies parser.add_argument to 'output'. | Runs when main reaches the expression. | parser.add_argument |
| 55 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 56 | spec = mujoco_description() | Assignment / annotation | Updates spec from mujoco_description(). | Evaluated in main; state changes may affect later calls. | spec |
| 57 | model = spec.compile() | Assignment / annotation | Updates model from spec.compile(). | Evaluated in main; state changes may affect later calls. | model |
| 58 | args.output.parent.mkdir(parents=True, exist_ok=True) | Function or method call | Applies args.output.parent.mkdir to the configured arguments. | Runs when main reaches the expression. | args.output.parent.mkdir |
| 59 | args.output.write_text(spec.to_xml()) | Function or method call | Applies args.output.write_text to spec.to_xml(). | Runs when main reaches the expression. | args.output.write_text |
| 60 | print(f"{args.output} has {model.njnt} articulated joints.") | Function or method call | Applies print to f'{args.output} has {model.njnt} articulated joints.'. | Runs when main reaches the expression. | print |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 64 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-85958dcd1a8c13"></a>

#### 10.1246 Booster_T2/tools/t2_revo2_motion.py

- Package and format — · python · mode depends on caller. 132 lines.
- Role Fit a Revo2 hand-motion clip from LeRobot actions and preview it in MuJoCo..
- Entry Python import / console entry point if registered.
- References [Booster_T2/tools/t2_revo2_model.py](#f-6a17120865fa8e).
- Referenced by No incoming static filename match.
- Definitions learn L25, hand_poses L64, main L91, lookup L65.

**Original source with line numbers**

```python
    1  """Fit a Revo2 hand-motion clip from LeRobot actions and preview it in MuJoCo."""
    2  
    3  import argparse
    4  import json
    5  from pathlib import Path
    6  import time
    7  from xml.etree import ElementTree as ET
    8  
    9  import numpy as np
   10  
   11  from t2_revo2_model import DESCRIPTION, mujoco_description
   12  
   13  
   14  FINGER_CHANNELS = {
   15      "Thumb": "thumb_proximal", "ThumbAux": "thumb_metacarpal",
   16      "Index": "index_proximal", "Middle": "middle_proximal",
   17      "Ring": "ring_proximal", "Pinky": "pinky_proximal",
   18  }
   19  UNITREE_CHANNELS = {
   20      f"k{side.title()}Hand{channel}": f"{side}_{joint}_joint"
   21      for side in ("left", "right") for channel, joint in FINGER_CHANNELS.items()
   22  }
   23  
   24  
   25  def learn(dataset, model, episode, units):
   26      import duckdb
   27  
   28      info = json.loads((dataset / "meta/info.json").read_text())
   29      motion = duckdb.read_parquet(str(dataset / "data/*/*.parquet"))
   30      if episode is None and info["total_episodes"] != 1:
   31          raise ValueError("Choose one episode with --episode for this dataset.")
   32      if episode is not None:
   33          motion = motion.filter(f"episode_index = {episode:d}")
   34      rows = motion.order("frame_index").project('"action"').fetchall()
   35      if len(rows) < 6:
   36          raise ValueError("The selected episode is missing or has fewer than six frames.")
   37      actions = np.asarray([row[0] for row in rows], dtype=float)
   38      names = info["features"]["action"]["names"]
   39      if len(names) == 1 and isinstance(names[0], list):
   40          names = names[0]
   41      channels = [(i, UNITREE_CHANNELS.get(name, name)) for i, name in enumerate(names)
   42                  if name in UNITREE_CHANNELS or name.startswith(("left_", "right_"))]
   43      joints = [joint for _, joint in channels]
   44      if len(joints) != 12 or len(set(joints)) != 12:
   45          raise ValueError("Expected the twelve named Revo2 actuator channels.")
   46      positions = actions[:, [i for i, _ in channels]]
   47      if not np.isfinite(positions).all():
   48          raise ValueError("All hand actions must be finite.")
   49      if units == "degrees":
   50          positions = np.deg2rad(positions)
   51      elif units == "normalized":
   52          if positions.min() < -1e-6 or positions.max() > 1 + 1e-6:
   53              raise ValueError("Normalized hand actions must be in the range 0 to 1.")
   54          limits = model.jnt_range[[model.joint(name).id for name in joints]]
   55          positions = limits[:, 0] + np.clip(positions, 0, 1) * np.diff(limits, axis=1).ravel()
   56      frame = np.arange(len(positions))
   57      test = (frame % 5 == 2) & (frame < frame[-1])
   58      fit = np.column_stack([
   59          np.interp(frame, frame[~test], column[~test]) for column in positions.T
   60      ])
   61      return joints, fit, float(info["fps"]), float(np.mean(np.abs(positions[test] - fit[test])))
   62  
   63  
   64  def hand_poses(model, joints, positions):
   65      def lookup(names):
   66          ids = [model.joint(name).id for name in names]
   67          return model.jnt_qposadr[ids], model.jnt_range[ids]
   68  
   69      addresses, bounds = lookup(joints)
   70      if np.max(np.abs(positions)) > 3.5:
   71          raise ValueError("The actions look like degrees. Pass --degrees if the dataset uses degrees.")
   72      frames = np.clip(positions, bounds[:, 0], bounds[:, 1])
   73      mimics = {}
   74      for side in ("left", "right"):
   75          hand = ET.parse(DESCRIPTION / f"urdf/revo2_{side}_hand.urdf")
   76          for joint in hand.findall("joint"):
   77              mimic = joint.find("mimic")
   78              if mimic is not None:
   79                  mimics[joint.attrib["name"]] = (
   80                      joints.index(mimic.attrib["joint"]),
   81                      float(mimic.get("multiplier", 1)), float(mimic.get("offset", 0)),
   82                  )
   83      mimic_addresses, limits = lookup(list(mimics))
   84      coupled = np.column_stack([frames[:, index] * scale + offset
   85                                 for index, scale, offset in mimics.values()])
   86      return np.r_[addresses, mimic_addresses], np.column_stack((
   87          frames, np.clip(coupled, limits[:, 0], limits[:, 1]),
   88      ))
   89  
   90  
   91  def main():
   92      import mujoco
   93  
   94      parser = argparse.ArgumentParser(description=__doc__)
   95      parser.add_argument("dataset", type=Path)
   96      parser.add_argument("output", type=Path, help="Output fitted hand motion (.npz)")
   97      parser.add_argument("--episode", type=int, help="LeRobot episode index")
   98      units = parser.add_mutually_exclusive_group()
   99      units.add_argument("--degrees", dest="units", action="store_const", const="degrees")
  100      units.add_argument("--normalized", dest="units", action="store_const", const="normalized")
  101      parser.add_argument("--viewer", action="store_true")
  102      args = parser.parse_args()
  103      model = mujoco_description().compile()
  104      joints, positions, fps, error = learn(args.dataset, model, args.episode, args.units)
  105      indices, angles = hand_poses(model, joints, positions)
  106      args.output.parent.mkdir(parents=True, exist_ok=True)
  107      np.savez_compressed(args.output, joint_names=joints, radians=positions, fps=fps,
  108                          holdout_mae_rad=error)
  109      data = mujoco.MjData(model)
  110      for row in angles:
  111          data.qpos[indices] = row
  112          mujoco.mj_forward(model, data)
  113      print(f"Fitted {len(angles)} frames at {fps:g} Hz. Within-clip holdout MAE: {error:.4f} rad.",
  114            flush=True)
  115      if args.viewer:
  116          from mujoco import viewer
  117  
  118          with viewer.launch_passive(model, data) as window:
  119              window.cam.lookat[:] = (0, 0, 0.92)
  120              window.cam.distance = 2.6
  121              start = time.monotonic()
  122              while window.is_running():
  123                  index = int((time.monotonic() - start) * fps) % len(angles)
  124                  with window.lock():
  125                      data.qpos[indices] = angles[index]
  126                      mujoco.mj_forward(model, data)
  127                  window.sync()
  128                  time.sleep(0.015)
  129  
  130  
  131  if __name__ == "__main__":
  132      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Fit a Revo2 hand-motion clip from LeRobot actions and preview it in MuJoCo.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from xml.etree import ElementTree as ET | Python import | from xml.etree import ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from t2_revo2_model import DESCRIPTION, mujoco_description | Python import | from t2_revo2_model import DESCRIPTION, mujoco_description | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | FINGER_CHANNELS = { | Assignment / annotation | Updates FINGER_CHANNELS from {'Thumb': 'thumb_proximal', 'ThumbAux': 'thumb_metacarpal', 'Index': 'index_proximal', 'Middle': 'middle_proximal', 'Ring': 'ring_proximal', 'Pinky': 'pinky_pr…. | Evaluated in module / file scope; state changes may affect later calls. | FINGER_CHANNELS |
| 15 | "Thumb": "thumb_proximal", "ThumbAux": "thumb_metacarpal", | Statement / continuation | Contributes "Thumb": "thumb_proximal", "ThumbAux": "thumb_metacarpal", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | "Index": "index_proximal", "Middle": "middle_proximal", | Statement / continuation | Contributes "Index": "index_proximal", "Middle": "middle_proximal", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | "Ring": "ring_proximal", "Pinky": "pinky_proximal", | Statement / continuation | Contributes "Ring": "ring_proximal", "Pinky": "pinky_proximal", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | UNITREE_CHANNELS = { | Assignment / annotation | Updates UNITREE_CHANNELS from {f'k{side.title()}Hand{channel}': f'{side}_{joint}_joint' for side in ('left', 'right') for channel, joint in FINGER_CHANNELS.items()}. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_CHANNELS |
| 20 | f"k{side.title()}Hand{channel}": f"{side}_{joint}_joint" | Function or method call | Applies side.title to the configured arguments. | Runs when module / file scope reaches the expression. | side.title |
| 21 | for side in ("left", "right") for channel, joint in FINGER_CHANNELS.items() | Function or method call | Applies FINGER_CHANNELS.items to the configured arguments. | Runs when module / file scope reaches the expression. | FINGER_CHANNELS.items |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def learn(dataset, model, episode, units): | Function definition | Binds learn with arguments dataset, model, episode, units . | Defines the callable during module or class initialization; body runs on invocation. | learn |
| 26 | import duckdb | Python import | import duckdb | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | info = json.loads((dataset / "meta/info.json").read_text()) | API call | Invokes (dataset / 'meta/info.json').read_text with the resolved arguments. | (dataset / 'meta/info.json').read_text. Runs in learn. | (dataset / 'meta/info.json').read_text |
| 29 | motion = duckdb.read_parquet(str(dataset / "data/*/*.parquet")) | Assignment / annotation | Updates motion from duckdb.read_parquet(str(dataset / 'data/*/*.parquet')). | Evaluated in learn; state changes may affect later calls. | motion |
| 30 | if episode is None and info["total_episodes"] != 1: | Conditional | Checks episode is None and info['total_episodes'] != 1. | Only the matching branch executes in learn. | Branch body |
| 31 | raise ValueError("Choose one episode with --episode for this dataset.") | Exception | Raises ValueError('Choose one episode with --episode for this dataset.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 32 | if episode is not None: | Conditional | Checks episode is not None. | Only the matching branch executes in learn. | Branch body |
| 33 | motion = motion.filter(f"episode_index = {episode:d}") | Assignment / annotation | Updates motion from motion.filter(f'episode_index = {episode:d}'). | Evaluated in learn; state changes may affect later calls. | motion |
| 34 | rows = motion.order("frame_index").project('"action"').fetchall() | Assignment / annotation | Updates rows from motion.order('frame_index').project('"action"').fetchall(). | Evaluated in learn; state changes may affect later calls. | rows |
| 35 | if len(rows) &lt; 6: | Conditional | Checks len(rows) &lt; 6. | Only the matching branch executes in learn. | Branch body |
| 36 | raise ValueError("The selected episode is missing or has fewer than six frames.") | Exception | Raises ValueError('The selected episode is missing or has fewer than six frames.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 37 | actions = np.asarray([row[0] for row in rows], dtype=float) | Assignment / annotation | Updates actions from np.asarray([row[0] for row in rows], dtype=float). | Evaluated in learn; state changes may affect later calls. | actions |
| 38 | names = info["features"]["action"]["names"] | Assignment / annotation | Updates names from info['features']['action']['names']. | Evaluated in learn; state changes may affect later calls. | names |
| 39 | if len(names) == 1 and isinstance(names[0], list): | Conditional | Checks len(names) == 1 and isinstance(names[0], list). | Only the matching branch executes in learn. | Branch body |
| 40 | names = names[0] | Assignment / annotation | Updates names from names[0]. | Evaluated in learn; state changes may affect later calls. | names |
| 41 | channels = [(i, UNITREE_CHANNELS.get(name, name)) for i, name in enumerate(names) | Assignment / annotation | Updates channels from [(i, UNITREE_CHANNELS.get(name, name)) for i, name in enumerate(names) if name in UNITREE_CHANNELS or name.startswith(('left_', 'right_'))]. | Evaluated in learn; state changes may affect later calls. | channels |
| 42 | if name in UNITREE_CHANNELS or name.startswith(("left_", "right_"))] | Function or method call | Applies name.startswith to ('left_', 'right_'). | Runs when learn reaches the expression. | name.startswith |
| 43 | joints = [joint for _, joint in channels] | Assignment / annotation | Updates joints from [joint for _, joint in channels]. | Evaluated in learn; state changes may affect later calls. | joints |
| 44 | if len(joints) != 12 or len(set(joints)) != 12: | Conditional | Checks len(joints) != 12 or len(set(joints)) != 12. | Only the matching branch executes in learn. | Branch body |
| 45 | raise ValueError("Expected the twelve named Revo2 actuator channels.") | Exception | Raises ValueError('Expected the twelve named Revo2 actuator channels.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 46 | positions = actions[:, [i for i, _ in channels]] | Assignment / annotation | Updates positions from actions[:, [i for i, _ in channels]]. | Evaluated in learn; state changes may affect later calls. | positions |
| 47 | if not np.isfinite(positions).all(): | Conditional | Checks not np.isfinite(positions).all(). | Only the matching branch executes in learn. | Branch body |
| 48 | raise ValueError("All hand actions must be finite.") | Exception | Raises ValueError('All hand actions must be finite.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 49 | if units == "degrees": | Conditional | Checks units == 'degrees'. | Only the matching branch executes in learn. | Branch body |
| 50 | positions = np.deg2rad(positions) | Assignment / annotation | Updates positions from np.deg2rad(positions). | Evaluated in learn; state changes may affect later calls. | positions |
| 51 | elif units == "normalized": | Conditional | Checks units == 'normalized'. | Only the matching branch executes in learn. | Branch body |
| 52 | if positions.min() &lt; -1e-6 or positions.max() &gt; 1 + 1e-6: | Conditional | Checks positions.min() &lt; -1e-06 or positions.max() &gt; 1 + 1e-06. | Only the matching branch executes in learn. | Branch body |
| 53 | raise ValueError("Normalized hand actions must be in the range 0 to 1.") | Exception | Raises ValueError('Normalized hand actions must be in the range 0 to 1.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 54 | limits = model.jnt_range[[model.joint(name).id for name in joints]] | Assignment / annotation | Updates limits from model.jnt_range[[model.joint(name).id for name in joints]]. | Evaluated in learn; state changes may affect later calls. | limits |
| 55 | positions = limits[:, 0] + np.clip(positions, 0, 1) * np.diff(limits, axis=1).ravel() | Assignment / annotation | Updates positions from limits[:, 0] + np.clip(positions, 0, 1) * np.diff(limits, axis=1).ravel(). | Evaluated in learn; state changes may affect later calls. | positions |
| 56 | frame = np.arange(len(positions)) | Assignment / annotation | Updates frame from np.arange(len(positions)). | Evaluated in learn; state changes may affect later calls. | frame |
| 57 | test = (frame % 5 == 2) & (frame &lt; frame[-1]) | Assignment / annotation | Updates test from (frame % 5 == 2) & (frame &lt; frame[-1]). | Evaluated in learn; state changes may affect later calls. | test |
| 58 | fit = np.column_stack([ | Assignment / annotation | Updates fit from np.column_stack([np.interp(frame, frame[~test], column[~test]) for column in positions.T]). | Evaluated in learn; state changes may affect later calls. | fit |
| 59 | np.interp(frame, frame[~test], column[~test]) for column in positions.T | Function or method call | Applies np.interp to frame, frame[~test], column[~test]. | Runs when learn reaches the expression. | np.interp |
| 60 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in learn; effects depend on adjacent lines. | Enclosing construct |
| 61 | return joints, fit, float(info["fps"]), float(np.mean(np.abs(positions[test] - fit[test]))) | Return | Exits with (joints, fit, float(info['fps']), float(np.mean(np.abs(positions[test] - fit[test])))). | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def hand_poses(model, joints, positions): | Function definition | Binds hand_poses with arguments model, joints, positions . | Defines the callable during module or class initialization; body runs on invocation. | hand_poses |
| 65 | def lookup(names): | Function definition | Binds lookup with arguments names . | Defines the callable during module or class initialization; body runs on invocation. | lookup |
| 66 | ids = [model.joint(name).id for name in names] | Assignment / annotation | Updates ids from [model.joint(name).id for name in names]. | Evaluated in hand_poses.lookup; state changes may affect later calls. | ids |
| 67 | return model.jnt_qposadr[ids], model.jnt_range[ids] | Return | Exits with (model.jnt_qposadr[ids], model.jnt_range[ids]). | Control and any result return to the caller. | Caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | addresses, bounds = lookup(joints) | Assignment / annotation | Updates (addresses, bounds) from lookup(joints). | Evaluated in hand_poses; state changes may affect later calls. | (addresses, bounds) |
| 70 | if np.max(np.abs(positions)) &gt; 3.5: | Conditional | Checks np.max(np.abs(positions)) &gt; 3.5. | Only the matching branch executes in hand_poses. | Branch body |
| 71 | raise ValueError("The actions look like degrees. Pass --degrees if the dataset uses degrees.") | Exception | Raises ValueError('The actions look like degrees. Pass --degrees if the dataset uses degrees.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 72 | frames = np.clip(positions, bounds[:, 0], bounds[:, 1]) | Assignment / annotation | Updates frames from np.clip(positions, bounds[:, 0], bounds[:, 1]). | Evaluated in hand_poses; state changes may affect later calls. | frames |
| 73 | mimics = {} | Assignment / annotation | Updates mimics from {}. | Evaluated in hand_poses; state changes may affect later calls. | mimics |
| 74 | for side in ("left", "right"): | Iteration | Binds side for members of ('left', 'right'). | Repeats the enclosed operations in hand_poses. | Loop body |
| 75 | hand = ET.parse(DESCRIPTION / f"urdf/revo2_{side}_hand.urdf") | Assignment / annotation | Updates hand from ET.parse(DESCRIPTION / f'urdf/revo2_{side}_hand.urdf'). | Evaluated in hand_poses; state changes may affect later calls. | hand |
| 76 | for joint in hand.findall("joint"): | Iteration | Binds joint for members of hand.findall('joint'). | Repeats the enclosed operations in hand_poses. | Loop body |
| 77 | mimic = joint.find("mimic") | Assignment / annotation | Updates mimic from joint.find('mimic'). | Evaluated in hand_poses; state changes may affect later calls. | mimic |
| 78 | if mimic is not None: | Conditional | Checks mimic is not None. | Only the matching branch executes in hand_poses. | Branch body |
| 79 | mimics[joint.attrib["name"]] = ( | Assignment / annotation | Updates mimics[joint.attrib['name']] from (joints.index(mimic.attrib['joint']), float(mimic.get('multiplier', 1)), float(mimic.get('offset', 0))). | Evaluated in hand_poses; state changes may affect later calls. | mimics[joint.attrib['name']] |
| 80 | joints.index(mimic.attrib["joint"]), | Function or method call | Applies joints.index to mimic.attrib['joint']. | Runs when hand_poses reaches the expression. | joints.index |
| 81 | float(mimic.get("multiplier", 1)), float(mimic.get("offset", 0)), | Function or method call | Applies float to mimic.get('multiplier', 1). | Runs when hand_poses reaches the expression. | float |
| 82 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | mimic_addresses, limits = lookup(list(mimics)) | Assignment / annotation | Updates (mimic_addresses, limits) from lookup(list(mimics)). | Evaluated in hand_poses; state changes may affect later calls. | (mimic_addresses, limits) |
| 84 | coupled = np.column_stack([frames[:, index] * scale + offset | Assignment / annotation | Updates coupled from np.column_stack([frames[:, index] * scale + offset for index, scale, offset in mimics.values()]). | Evaluated in hand_poses; state changes may affect later calls. | coupled |
| 85 | for index, scale, offset in mimics.values()]) | Function or method call | Applies mimics.values to the configured arguments. | Runs when hand_poses reaches the expression. | mimics.values |
| 86 | return np.r_[addresses, mimic_addresses], np.column_stack(( | Return | Exits with (np.r_[addresses, mimic_addresses], np.column_stack((frames, np.clip(coupled, limits[:, 0], limits[:, 1])))). | Control and any result return to the caller. | Caller |
| 87 | frames, np.clip(coupled, limits[:, 0], limits[:, 1]), | Function or method call | Applies np.clip to coupled, limits[:, 0], limits[:, 1]. | Runs when hand_poses reaches the expression. | np.clip |
| 88 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in hand_poses; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 92 | import mujoco | Python import | import mujoco | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 95 | parser.add_argument("dataset", type=Path) | Function or method call | Applies parser.add_argument to 'dataset'. | Runs when main reaches the expression. | parser.add_argument |
| 96 | parser.add_argument("output", type=Path, help="Output fitted hand motion (.npz)") | Function or method call | Applies parser.add_argument to 'output'. | Runs when main reaches the expression. | parser.add_argument |
| 97 | parser.add_argument("--episode", type=int, help="LeRobot episode index") | Function or method call | Applies parser.add_argument to '--episode'. | Runs when main reaches the expression. | parser.add_argument |
| 98 | units = parser.add_mutually_exclusive_group() | Assignment / annotation | Updates units from parser.add_mutually_exclusive_group(). | Evaluated in main; state changes may affect later calls. | units |
| 99 | units.add_argument("--degrees", dest="units", action="store_const", const="degrees") | Function or method call | Applies units.add_argument to '--degrees'. | Runs when main reaches the expression. | units.add_argument |
| 100 | units.add_argument("--normalized", dest="units", action="store_const", const="normalized") | Function or method call | Applies units.add_argument to '--normalized'. | Runs when main reaches the expression. | units.add_argument |
| 101 | parser.add_argument("--viewer", action="store_true") | Function or method call | Applies parser.add_argument to '--viewer'. | Runs when main reaches the expression. | parser.add_argument |
| 102 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 103 | model = mujoco_description().compile() | Assignment / annotation | Updates model from mujoco_description().compile(). | Evaluated in main; state changes may affect later calls. | model |
| 104 | joints, positions, fps, error = learn(args.dataset, model, args.episode, args.units) | Assignment / annotation | Updates (joints, positions, fps, error) from learn(args.dataset, model, args.episode, args.units). | Evaluated in main; state changes may affect later calls. | (joints, positions, fps, error) |
| 105 | indices, angles = hand_poses(model, joints, positions) | Assignment / annotation | Updates (indices, angles) from hand_poses(model, joints, positions). | Evaluated in main; state changes may affect later calls. | (indices, angles) |
| 106 | args.output.parent.mkdir(parents=True, exist_ok=True) | Function or method call | Applies args.output.parent.mkdir to the configured arguments. | Runs when main reaches the expression. | args.output.parent.mkdir |
| 107 | np.savez_compressed(args.output, joint_names=joints, radians=positions, fps=fps, | Function or method call | Applies np.savez_compressed to args.output. | Runs when main reaches the expression. | np.savez_compressed |
| 108 | holdout_mae_rad=error) | Statement / continuation | Contributes holdout_mae_rad=error) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 109 | data = mujoco.MjData(model) | Assignment / annotation | Updates data from mujoco.MjData(model). | Evaluated in main; state changes may affect later calls. | data |
| 110 | for row in angles: | Iteration | Binds row for members of angles. | Repeats the enclosed operations in main. | Loop body |
| 111 | data.qpos[indices] = row | Assignment / annotation | Updates data.qpos[indices] from row. | Evaluated in main; state changes may affect later calls. | data.qpos[indices] |
| 112 | mujoco.mj_forward(model, data) | Function or method call | Applies mujoco.mj_forward to model, data. | Runs when main reaches the expression. | mujoco.mj_forward |
| 113 | print(f"Fitted {len(angles)} frames at {fps:g} Hz. Within-clip holdout MAE: {error:.4f} rad.", | Function or method call | Applies print to f'Fitted {len(angles)} frames at {fps:g} Hz. Within-clip holdout MAE: {error:.4f} rad.'. | Runs when main reaches the expression. | print |
| 114 | flush=True) | Statement / continuation | Contributes flush=True) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 115 | if args.viewer: | Conditional | Checks args.viewer. | Only the matching branch executes in main. | Branch body |
| 116 | from mujoco import viewer | Python import | from mujoco import viewer | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | with viewer.launch_passive(model, data) as window: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 119 | window.cam.lookat[:] = (0, 0, 0.92) | Assignment / annotation | Updates window.cam.lookat[:] from (0, 0, 0.92). | Evaluated in main; state changes may affect later calls. | window.cam.lookat[:] |
| 120 | window.cam.distance = 2.6 | Assignment / annotation | Updates window.cam.distance from 2.6. | Evaluated in main; state changes may affect later calls. | window.cam.distance |
| 121 | start = time.monotonic() | Assignment / annotation | Updates start from time.monotonic(). | Evaluated in main; state changes may affect later calls. | start |
| 122 | while window.is_running(): | Conditional loop | Repeats while window.is_running() is true. | Runs until the guard changes or control exits. | Loop body |
| 123 | index = int((time.monotonic() - start) * fps) % len(angles) | Assignment / annotation | Updates index from int((time.monotonic() - start) * fps) % len(angles). | Evaluated in main; state changes may affect later calls. | index |
| 124 | with window.lock(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 125 | data.qpos[indices] = angles[index] | Assignment / annotation | Updates data.qpos[indices] from angles[index]. | Evaluated in main; state changes may affect later calls. | data.qpos[indices] |
| 126 | mujoco.mj_forward(model, data) | Function or method call | Applies mujoco.mj_forward to model, data. | Runs when main reaches the expression. | mujoco.mj_forward |
| 127 | window.sync() | Function or method call | Applies window.sync to the configured arguments. | Runs when main reaches the expression. | window.sync |
| 128 | time.sleep(0.015) | Function or method call | Applies time.sleep to 0.015. | Runs when main reaches the expression. | time.sleep |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 132 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-cbda9283f6f114"></a>

#### 10.1247 Booster_T2/tools/t2_sensor_preflight.py

- Package and format — · python · mode depends on caller. 84 lines.
- Role Receive RGB-D samples and calibration from the selected ROS 2 domain..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions main L14, callback_for L38, receive L39.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  """Receive RGB-D samples and calibration from the selected ROS 2 domain."""
    3  
    4  import argparse
    5  import math
    6  import os
    7  import time
    8  
    9  import rclpy
   10  from rclpy.qos import qos_profile_sensor_data
   11  from sensor_msgs.msg import CameraInfo, Image
   12  
   13  
   14  def main():
   15      parser = argparse.ArgumentParser(description=__doc__)
   16      parser.add_argument("--domain", type=int, default=os.getenv("ROS_DOMAIN_ID"))
   17      parser.add_argument("--timeout", type=float, default=15)
   18      parser.add_argument("--rgb-topic", default="/boostercamera/head/rgb")
   19      parser.add_argument("--depth-topic", default="/boostercamera/head/depth")
   20      parser.add_argument("--camera-info-topic", default="/boostercamera/head/rgb/camera_info")
   21      args = parser.parse_args()
   22      if args.domain is None or not 0 <= args.domain <= 232:
   23          parser.error("set --domain or ROS_DOMAIN_ID to the robot's configured ROS domain")
   24      if not math.isfinite(args.timeout) or args.timeout <= 0:
   25          parser.error("--timeout must be finite and positive")
   26      if os.getenv("ROS_LOCALHOST_ONLY") == "1" or os.getenv(
   27          "ROS_AUTOMATIC_DISCOVERY_RANGE", ""
   28      ).upper() in {"LOCALHOST", "OFF"}:
   29          print("Discovery is restricted. Check the robot network profile and ROS discovery settings.")
   30  
   31      topics = (
   32          ("RGB", args.rgb_topic, Image),
   33          ("Depth", args.depth_topic, Image),
   34          ("CameraInfo", args.camera_info_topic, CameraInfo),
   35      )
   36      samples = {}
   37  
   38      def callback_for(label):
   39          def receive(msg):
   40              valid = bool(msg.header.frame_id and msg.width > 0 and msg.height > 0)
   41              if isinstance(msg, CameraInfo):
   42                  valid = valid and all(math.isfinite(value) for value in msg.k)
   43                  valid = valid and msg.k[0] > 0 and msg.k[4] > 0
   44              else:
   45                  valid = valid and bool(msg.encoding) and msg.step > 0
   46                  valid = valid and len(msg.data) == msg.height * msg.step
   47              if valid or label not in samples:
   48                  samples[label] = (valid, msg.header.frame_id, msg.width, msg.height)
   49  
   50          return receive
   51  
   52      rclpy.init(args=[], domain_id=args.domain)
   53      try:
   54          node = rclpy.create_node("t2_sensor_preflight", enable_rosout=False)
   55          try:
   56              for label, topic, msg_type in topics:
   57                  node.create_subscription(msg_type, topic, callback_for(label), qos_profile_sensor_data)
   58              deadline = time.monotonic() + args.timeout
   59              while not (len(samples) == len(topics) and all(s[0] for s in samples.values())):
   60                  remaining = deadline - time.monotonic()
   61                  if remaining <= 0:
   62                      break
   63                  rclpy.spin_once(node, timeout_sec=min(0.25, remaining))
   64  
   65              passed = True
   66              for label, topic, _ in topics:
   67                  if label not in samples:
   68                      print(f"FAIL {label} {topic} — no sample received")
   69                      passed = False
   70                      continue
   71                  valid, frame, width, height = samples[label]
   72                  print(f"{'PASS' if valid else 'FAIL'} {label} {topic} — {width}x{height}, frame={frame!r}")
   73                  passed = passed and valid
   74              return 0 if passed else 1
   75          finally:
   76              node.destroy_node()
   77      except KeyboardInterrupt:
   78          return 130
   79      finally:
   80          rclpy.try_shutdown()
   81  
   82  
   83  if __name__ == "__main__":
   84      raise SystemExit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | """Receive RGB-D samples and calibration from the selected ROS 2 domain.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from sensor_msgs.msg import CameraInfo, Image | Python import | from sensor_msgs.msg import CameraInfo, Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 15 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 16 | parser.add_argument("--domain", type=int, default=os.getenv("ROS_DOMAIN_ID")) | Function or method call | Applies parser.add_argument to '--domain'. | Runs when main reaches the expression. | parser.add_argument |
| 17 | parser.add_argument("--timeout", type=float, default=15) | Function or method call | Applies parser.add_argument to '--timeout'. | Runs when main reaches the expression. | parser.add_argument |
| 18 | parser.add_argument("--rgb-topic", default="/boostercamera/head/rgb") | Function or method call | Applies parser.add_argument to '--rgb-topic'. | Runs when main reaches the expression. | parser.add_argument |
| 19 | parser.add_argument("--depth-topic", default="/boostercamera/head/depth") | Function or method call | Applies parser.add_argument to '--depth-topic'. | Runs when main reaches the expression. | parser.add_argument |
| 20 | parser.add_argument("--camera-info-topic", default="/boostercamera/head/rgb/camera_info") | Function or method call | Applies parser.add_argument to '--camera-info-topic'. | Runs when main reaches the expression. | parser.add_argument |
| 21 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 22 | if args.domain is None or not 0 &lt;= args.domain &lt;= 232: | Conditional | Checks args.domain is None or not 0 &lt;= args.domain &lt;= 232. | Only the matching branch executes in main. | Branch body |
| 23 | parser.error("set --domain or ROS_DOMAIN_ID to the robot's configured ROS domain") | Function or method call | Applies parser.error to "set --domain or ROS_DOMAIN_ID to the robot's configured ROS domain". | Runs when main reaches the expression. | parser.error |
| 24 | if not math.isfinite(args.timeout) or args.timeout &lt;= 0: | Conditional | Checks not math.isfinite(args.timeout) or args.timeout &lt;= 0. | Only the matching branch executes in main. | Branch body |
| 25 | parser.error("--timeout must be finite and positive") | Function or method call | Applies parser.error to '--timeout must be finite and positive'. | Runs when main reaches the expression. | parser.error |
| 26 | if os.getenv("ROS_LOCALHOST_ONLY") == "1" or os.getenv( | Conditional | Checks os.getenv('ROS_LOCALHOST_ONLY') == '1' or os.getenv('ROS_AUTOMATIC_DISCOVERY_RANGE', '').upper() in {'LOCALHOST', 'OFF'}. | Only the matching branch executes in main. | Branch body |
| 27 | "ROS_AUTOMATIC_DISCOVERY_RANGE", "" | Statement / continuation | Contributes "ROS_AUTOMATIC_DISCOVERY_RANGE", "" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 28 | ).upper() in {"LOCALHOST", "OFF"}: | Statement / continuation | Contributes ).upper() in {"LOCALHOST", "OFF"}: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 29 | print("Discovery is restricted. Check the robot network profile and ROS discovery settings.") | Function or method call | Applies print to 'Discovery is restricted. Check the robot network profile and ROS discovery settings.'. | Runs when main reaches the expression. | print |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | topics = ( | Assignment / annotation | Updates topics from (('RGB', args.rgb_topic, Image), ('Depth', args.depth_topic, Image), ('CameraInfo', args.camera_info_topic, CameraInfo)). | Evaluated in main; state changes may affect later calls. | topics |
| 32 | ("RGB", args.rgb_topic, Image), | Statement / continuation | Contributes ("RGB", args.rgb_topic, Image), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 33 | ("Depth", args.depth_topic, Image), | Statement / continuation | Contributes ("Depth", args.depth_topic, Image), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 34 | ("CameraInfo", args.camera_info_topic, CameraInfo), | Statement / continuation | Contributes ("CameraInfo", args.camera_info_topic, CameraInfo), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 35 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | samples = {} | Assignment / annotation | Updates samples from {}. | Evaluated in main; state changes may affect later calls. | samples |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def callback_for(label): | Function definition | Binds callback_for with arguments label . | Defines the callable during module or class initialization; body runs on invocation. | callback_for |
| 39 | def receive(msg): | Function definition | Binds receive with arguments msg . | Defines the callable during module or class initialization; body runs on invocation. | receive |
| 40 | valid = bool(msg.header.frame_id and msg.width &gt; 0 and msg.height &gt; 0) | Assignment / annotation | Updates valid from bool(msg.header.frame_id and msg.width &gt; 0 and (msg.height &gt; 0)). | Evaluated in main.callback_for.receive; state changes may affect later calls. | valid |
| 41 | if isinstance(msg, CameraInfo): | Conditional | Checks isinstance(msg, CameraInfo). | Only the matching branch executes in main.callback_for.receive. | Branch body |
| 42 | valid = valid and all(math.isfinite(value) for value in msg.k) | Assignment / annotation | Updates valid from valid and all((math.isfinite(value) for value in msg.k)). | Evaluated in main.callback_for.receive; state changes may affect later calls. | valid |
| 43 | valid = valid and msg.k[0] &gt; 0 and msg.k[4] &gt; 0 | Assignment / annotation | Updates valid from valid and msg.k[0] &gt; 0 and (msg.k[4] &gt; 0). | Evaluated in main.callback_for.receive; state changes may affect later calls. | valid |
| 44 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in main.callback_for.receive; effects depend on adjacent lines. | Enclosing construct |
| 45 | valid = valid and bool(msg.encoding) and msg.step &gt; 0 | Assignment / annotation | Updates valid from valid and bool(msg.encoding) and (msg.step &gt; 0). | Evaluated in main.callback_for.receive; state changes may affect later calls. | valid |
| 46 | valid = valid and len(msg.data) == msg.height * msg.step | Assignment / annotation | Updates valid from valid and len(msg.data) == msg.height * msg.step. | Evaluated in main.callback_for.receive; state changes may affect later calls. | valid |
| 47 | if valid or label not in samples: | Conditional | Checks valid or label not in samples. | Only the matching branch executes in main.callback_for.receive. | Branch body |
| 48 | samples[label] = (valid, msg.header.frame_id, msg.width, msg.height) | Assignment / annotation | Updates samples[label] from (valid, msg.header.frame_id, msg.width, msg.height). | Evaluated in main.callback_for.receive; state changes may affect later calls. | samples[label] |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return receive | Return | Exits with receive. | Control and any result return to the caller. | Caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | rclpy.init(args=[], domain_id=args.domain) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 53 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 54 | node = rclpy.create_node("t2_sensor_preflight", enable_rosout=False) | API call | Invokes rclpy.create_node with the resolved arguments. | 't2_sensor_preflight', enable_rosout=False. Runs in main. | rclpy.create_node |
| 55 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 56 | for label, topic, msg_type in topics: | Iteration | Binds (label, topic, msg_type) for members of topics. | Repeats the enclosed operations in main. | Loop body |
| 57 | node.create_subscription(msg_type, topic, callback_for(label), qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | msg_type, topic, callback_for(label), qos_profile_sensor_data. Runs in main. | node.create_subscription |
| 58 | deadline = time.monotonic() + args.timeout | Assignment / annotation | Updates deadline from time.monotonic() + args.timeout. | Evaluated in main; state changes may affect later calls. | deadline |
| 59 | while not (len(samples) == len(topics) and all(s[0] for s in samples.values())): | Conditional loop | Repeats while not (len(samples) == len(topics) and all((s[0] for s in samples.values()))) is true. | Runs until the guard changes or control exits. | Loop body |
| 60 | remaining = deadline - time.monotonic() | Assignment / annotation | Updates remaining from deadline - time.monotonic(). | Evaluated in main; state changes may affect later calls. | remaining |
| 61 | if remaining &lt;= 0: | Conditional | Checks remaining &lt;= 0. | Only the matching branch executes in main. | Branch body |
| 62 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 63 | rclpy.spin_once(node, timeout_sec=min(0.25, remaining)) | API call | Invokes rclpy.spin_once with the resolved arguments. | node, timeout_sec=min(0.25, remaining). Runs in main. | rclpy.spin_once |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | passed = True | Assignment / annotation | Updates passed from True. | Evaluated in main; state changes may affect later calls. | passed |
| 66 | for label, topic, _ in topics: | Iteration | Binds (label, topic, _) for members of topics. | Repeats the enclosed operations in main. | Loop body |
| 67 | if label not in samples: | Conditional | Checks label not in samples. | Only the matching branch executes in main. | Branch body |
| 68 | print(f"FAIL {label} {topic} — no sample received") | Function or method call | Applies print to f'FAIL {label} {topic} — no sample received'. | Runs when main reaches the expression. | print |
| 69 | passed = False | Assignment / annotation | Updates passed from False. | Evaluated in main; state changes may affect later calls. | passed |
| 70 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 71 | valid, frame, width, height = samples[label] | Assignment / annotation | Updates (valid, frame, width, height) from samples[label]. | Evaluated in main; state changes may affect later calls. | (valid, frame, width, height) |
| 72 | print(f"{'PASS' if valid else 'FAIL'} {label} {topic} — {width}x{height}, frame={frame!r}") | Function or method call | Applies print to f'{('PASS' if valid else 'FAIL')} {label} {topic} — {width}x{height}, frame={frame!r}'. | Runs when main reaches the expression. | print |
| 73 | passed = passed and valid | Assignment / annotation | Updates passed from passed and valid. | Evaluated in main; state changes may affect later calls. | passed |
| 74 | return 0 if passed else 1 | Return | Exits with 0 if passed else 1. | Control and any result return to the caller. | Caller |
| 75 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 76 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 77 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 78 | return 130 | Return | Exits with 130. | Control and any result return to the caller. | Caller |
| 79 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 80 | rclpy.try_shutdown() | Function or method call | Applies rclpy.try_shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.try_shutdown |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 84 | raise SystemExit(main()) | Exception | Raises SystemExit(main()). | Unwinds until a compatible handler catches it. | Exception handlers |

