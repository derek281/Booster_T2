#!/usr/bin/env python3
"""Preview the articulated Booster T2 model inside the Gazebo corridor."""

import argparse
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET


PROJECT = Path(__file__).resolve().parents[1]
SLAM = PROJECT / "ros2_ws/src/booster_t2_slam"
URDF = PROJECT / "assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf"


def gazebo_model(directory, *, standing_preview=True, revo2=False):
    description = ET.parse(URDF)
    # SDFormat shares one namespace for link and joint names.
    description.find("joint[@name='logo']").set("name", "logo_fixed_joint")
    for mesh in description.findall(".//mesh"):
        path = (URDF.parent / mesh.attrib["filename"]).resolve()
        if not path.is_file():
            raise FileNotFoundError(f"T2 mesh is missing: {path}")
        mesh.set("filename", path.as_uri())

    if revo2:
        from t2_revo2_model import add_hands

        add_hands(description.getroot())
        for mesh in description.findall(".//mesh"):
            filename = mesh.get("filename")
            if not filename.startswith("file:"):
                mesh.set("filename", Path(filename).as_uri())
    expected = len(description.findall("joint[@type='revolute']"))
    source = directory / "T2.urdf"
    description.write(source, encoding="utf-8", xml_declaration=True)
    result = subprocess.check_output(["gz", "sdf", "-p", str(source)], text=True)
    model = ET.fromstring(result).find("model")
    if model is None or len(model.findall("joint[@type='revolute']")) != expected:
        raise RuntimeError(f"Gazebo conversion did not preserve all {expected} revolute joints.")
    if standing_preview:
        ET.SubElement(model, "static").text = "true"
        # Nominal zero-joint trunk height in the matching T2 MuJoCo model.
        ET.SubElement(model, "pose").text = "0 0 0.979 0 0 0"
    return model


def corridor_view(directory, pose):
    config = (SLAM / "config/gazebo_corridor.config").read_text()
    config = re.sub(r"<camera_pose>[^<]+</camera_pose>",
                    f"<camera_pose>{pose}</camera_pose>", config, count=1)
    path = directory / "corridor_view.config"
    path.write_text(config)
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server-only", action="store_true", help="Run without the Gazebo window.")
    parser.add_argument("--revo2", action="store_true", help="Preview the T2 with both BrainCo Revo2 hands.")
    options = parser.parse_args()
    if not shutil.which("gz"):
        parser.error("Gazebo is unavailable. Source the workspace's .gazebo-runtime/setup.bash.")

    portrait_assets = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets"
    env = os.environ.copy()
    env.setdefault("GZ_PARTITION", "booster_t2_gazebo_preview")
    env["GZ_SIM_RESOURCE_PATH"] = os.pathsep.join(filter(None, (
        str(SLAM / "models"), str(portrait_assets), env.get("GZ_SIM_RESOURCE_PATH"),
    )))

    with TemporaryDirectory(prefix="booster-t2-gazebo-") as temporary:
        directory = Path(temporary)
        tree = ET.parse(SLAM / "worlds/booster_rgbd_corridor.sdf")
        world = tree.find("world")
        cart = next(include for include in world.findall("include")
                    if include.findtext("name") == "booster_rgbd_rig")
        world.remove(cart)
        world.append(gazebo_model(directory, revo2=options.revo2))
        world_path = directory / "corridor_t2_preview.sdf"
        tree.write(world_path, encoding="utf-8", xml_declaration=True)

        command = ["gz", "sim", "-r"]
        if options.server_only:
            command.append("-s")
        else:
            command.extend(("--gui-config", str(corridor_view(
                directory, "3 -0.74 1.85 0 0.28 2.90",
            ))))
        with subprocess.Popen([*command, str(world_path)], env=env, start_new_session=True) as process:
            try:
                return process.wait()
            except KeyboardInterrupt:
                if process.poll() is None:
                    os.killpg(process.pid, signal.SIGINT)
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        os.killpg(process.pid, signal.SIGKILL)
                return 130


if __name__ == "__main__":
    raise SystemExit(main())
