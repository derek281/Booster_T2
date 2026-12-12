"""Fit a Revo2 hand-motion clip from LeRobot actions and preview it in MuJoCo."""

import argparse
import json
from pathlib import Path
import time
from xml.etree import ElementTree as ET

import numpy as np

from t2_revo2_model import DESCRIPTION, mujoco_description


FINGER_CHANNELS = {
    "Thumb": "thumb_proximal", "ThumbAux": "thumb_metacarpal",
    "Index": "index_proximal", "Middle": "middle_proximal",
    "Ring": "ring_proximal", "Pinky": "pinky_proximal",
}
UNITREE_CHANNELS = {
    f"k{side.title()}Hand{channel}": f"{side}_{joint}_joint"
    for side in ("left", "right") for channel, joint in FINGER_CHANNELS.items()
}


def learn(dataset, model, episode, units):
    import duckdb

    info = json.loads((dataset / "meta/info.json").read_text())
    motion = duckdb.read_parquet(str(dataset / "data/*/*.parquet"))
    if episode is None and info["total_episodes"] != 1:
        raise ValueError("Choose one episode with --episode for this dataset.")
    if episode is not None:
        motion = motion.filter(f"episode_index = {episode:d}")
    rows = motion.order("frame_index").project('"action"').fetchall()
    if len(rows) < 6:
        raise ValueError("The selected episode is missing or has fewer than six frames.")
    actions = np.asarray([row[0] for row in rows], dtype=float)
    names = info["features"]["action"]["names"]
    if len(names) == 1 and isinstance(names[0], list):
        names = names[0]
    channels = [(i, UNITREE_CHANNELS.get(name, name)) for i, name in enumerate(names)
                if name in UNITREE_CHANNELS or name.startswith(("left_", "right_"))]
    joints = [joint for _, joint in channels]
    if len(joints) != 12 or len(set(joints)) != 12:
        raise ValueError("Expected the twelve named Revo2 actuator channels.")
    positions = actions[:, [i for i, _ in channels]]
    if not np.isfinite(positions).all():
        raise ValueError("All hand actions must be finite.")
    if units == "degrees":
        positions = np.deg2rad(positions)
    elif units == "normalized":
        if positions.min() < -1e-6 or positions.max() > 1 + 1e-6:
            raise ValueError("Normalized hand actions must be in the range 0 to 1.")
        limits = model.jnt_range[[model.joint(name).id for name in joints]]
        positions = limits[:, 0] + np.clip(positions, 0, 1) * np.diff(limits, axis=1).ravel()
    frame = np.arange(len(positions))
    test = (frame % 5 == 2) & (frame < frame[-1])
    fit = np.column_stack([
        np.interp(frame, frame[~test], column[~test]) for column in positions.T
    ])
    return joints, fit, float(info["fps"]), float(np.mean(np.abs(positions[test] - fit[test])))


def hand_poses(model, joints, positions):
    def lookup(names):
        ids = [model.joint(name).id for name in names]
        return model.jnt_qposadr[ids], model.jnt_range[ids]

    addresses, bounds = lookup(joints)
    if np.max(np.abs(positions)) > 3.5:
        raise ValueError("The actions look like degrees. Pass --degrees if the dataset uses degrees.")
    frames = np.clip(positions, bounds[:, 0], bounds[:, 1])
    mimics = {}
    for side in ("left", "right"):
        hand = ET.parse(DESCRIPTION / f"urdf/revo2_{side}_hand.urdf")
        for joint in hand.findall("joint"):
            mimic = joint.find("mimic")
            if mimic is not None:
                mimics[joint.attrib["name"]] = (
                    joints.index(mimic.attrib["joint"]),
                    float(mimic.get("multiplier", 1)), float(mimic.get("offset", 0)),
                )
    mimic_addresses, limits = lookup(list(mimics))
    coupled = np.column_stack([frames[:, index] * scale + offset
                               for index, scale, offset in mimics.values()])
    return np.r_[addresses, mimic_addresses], np.column_stack((
        frames, np.clip(coupled, limits[:, 0], limits[:, 1]),
    ))


def main():
    import mujoco

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("output", type=Path, help="Output fitted hand motion (.npz)")
    parser.add_argument("--episode", type=int, help="LeRobot episode index")
    units = parser.add_mutually_exclusive_group()
    units.add_argument("--degrees", dest="units", action="store_const", const="degrees")
    units.add_argument("--normalized", dest="units", action="store_const", const="normalized")
    parser.add_argument("--viewer", action="store_true")
    args = parser.parse_args()
    model = mujoco_description().compile()
    joints, positions, fps, error = learn(args.dataset, model, args.episode, args.units)
    indices, angles = hand_poses(model, joints, positions)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(args.output, joint_names=joints, radians=positions, fps=fps,
                        holdout_mae_rad=error)
    data = mujoco.MjData(model)
    for row in angles:
        data.qpos[indices] = row
        mujoco.mj_forward(model, data)
    print(f"Fitted {len(angles)} frames at {fps:g} Hz. Within-clip holdout MAE: {error:.4f} rad.",
          flush=True)
    if args.viewer:
        from mujoco import viewer

        with viewer.launch_passive(model, data) as window:
            window.cam.lookat[:] = (0, 0, 0.92)
            window.cam.distance = 2.6
            start = time.monotonic()
            while window.is_running():
                index = int((time.monotonic() - start) * fps) % len(angles)
                with window.lock():
                    data.qpos[indices] = angles[index]
                    mujoco.mj_forward(model, data)
                window.sync()
                time.sleep(0.015)


if __name__ == "__main__":
    main()
