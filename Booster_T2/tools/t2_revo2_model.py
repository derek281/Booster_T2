"""Build a T2 simulation description with left and right BrainCo Revo2 hands."""

import argparse
import math
from pathlib import Path
from xml.etree import ElementTree as ET


PROJECT = Path(__file__).resolve().parents[1]
DESCRIPTION = PROJECT / "sdk/brainco_revo2/source/revo2_description"
T2 = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf"


def add_hands(robot):
    """Replace the stock hand meshes with articulated Revo2 simulation mounts."""
    for side, sign in (("left", 1), ("right", -1)):
        wrist = robot.find(f"link[@name='{side}_wrist_roll_link']")
        for child in list(wrist):
            if child.tag in ("visual", "collision"):
                wrist.remove(child)
        hand = ET.parse(DESCRIPTION / f"urdf/revo2_{side}_hand.urdf").getroot()
        for mesh in hand.findall(".//mesh"):
            filename = mesh.get("filename").removeprefix("package://revo2_description/")
            path = DESCRIPTION / filename
            if not path.is_file():
                raise FileNotFoundError(path)
            mesh.set("filename", str(path))
        robot.extend(hand)
        joint = ET.SubElement(robot, "joint", name=f"{side}_revo2_mount", type="fixed")
        ET.SubElement(joint, "parent", link=wrist.get("name"))
        ET.SubElement(joint, "child", link=f"{side}_base_link")
        ET.SubElement(joint, "origin", xyz=f"0 {sign * 0.045} 0", rpy=f"{-sign * math.pi / 2} 0 0")


def mujoco_description():
    import mujoco

    robot = ET.parse(T2).getroot()
    for mesh in robot.findall(".//mesh"):
        mesh.set("filename", str(T2.parent / mesh.get("filename")))
    add_hands(robot)
    extension = ET.SubElement(robot, "mujoco")
    ET.SubElement(extension, "compiler", discardvisual="false", strippath="false",
                  balanceinertia="true", fusestatic="false")
    spec = mujoco.MjSpec.from_string(ET.tostring(robot, encoding="unicode"))
    spec.body("trunk").pos[2] += 0.98
    spec.worldbody.add_geom(name="preview_floor", type=mujoco.mjtGeom.mjGEOM_PLANE,
                            size=[4., 4., 0.1], rgba=[0.24, 0.27, 0.31, 1.])
    return spec


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    spec = mujoco_description()
    model = spec.compile()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(spec.to_xml())
    print(f"{args.output} has {model.njnt} articulated joints.")


if __name__ == "__main__":
    main()
