"""Author, combine and inspect offline T2 trajectories. No robot transport."""

import argparse
import json
import math
from pathlib import Path
from types import SimpleNamespace

import mujoco
import numpy as np

from .batch import SOLVERS, atomic_output, load_preview, select_model, validated_arrays
from .lower_body import JOINT_NAMES as LEG_JOINTS, LowerBodyMotion, lowest_sole
from .upper_body import JOINT_NAMES as UPPER_JOINTS

MODE_JOINTS = {"upper": UPPER_JOINTS, "lower": LEG_JOINTS, "whole": LEG_JOINTS + UPPER_JOINTS}
BASE_FIELDS = {"upper": (), "lower": ("heights",), "whole": ("heights", "root_xy", "root_yaw")}


def author(spec, model, mode, rate):
    """Interpolate sparse joint keyframes in radians, carrying values forward."""
    names = MODE_JOINTS[mode]
    indices = np.asarray([model.joint(name).qposadr[0] for name in names])
    frames = spec["keyframes"]
    times = np.asarray([frame["time_s"] for frame in frames], dtype=float)
    if len(times) < 2 or not np.isfinite(times).all() or times[0] != 0 or np.any(np.diff(times) <= 0):
        raise ValueError("Keyframes need increasing finite times beginning at zero")
    if times[-1] * rate > 250_000:
        raise ValueError("Too many playback samples")
    pose = dict(zip(names, model.qpos0[indices], strict=True))
    positions = []
    for frame in frames:
        joints = frame.get("positions_rad", {})
        if not isinstance(joints, dict) or joints.keys() - pose.keys():
            raise ValueError("A keyframe names a joint outside the selected mode")
        pose.update(joints)
        positions.append([pose[name] for name in names])

    count = max(1, round(times[-1] * rate))
    playback = np.linspace(0, times[-1], count + 1)
    positions = np.column_stack([np.interp(playback, times, col) for col in np.asarray(positions, dtype=float).T])
    motion = SimpleNamespace(joint_names=names, qpos_indices=indices,
                             positions=positions, frame_time=times[-1] / count)
    if mode != "upper":
        data = mujoco.MjData(model)
        base = int(model.joint("world_joint").qposadr[0])
        soles = [model.geom(f"{side}_ankle_collision").id for side in ("left", "right")]
        motion.heights = np.empty(len(playback))
        for i, pose_values in enumerate(positions):
            data.qpos[indices] = pose_values
            mujoco.mj_forward(model, data)
            motion.heights[i] = data.qpos[base + 2] + 0.006 - lowest_sole(model, data, soles)
        if mode == "whole":
            motion.root_xy = np.broadcast_to(model.qpos0[base:base + 2], (len(playback), 2)).copy()
            motion.root_yaw = np.zeros(len(playback))
    return motion


def sequence(motions, mode, rate, transition_s):
    """Resample clips and join them with finite smoothstep transitions."""
    first = motions[0]
    fields = ("positions",) + BASE_FIELDS[mode]
    chunks = {field: [] for field in fields}
    steps = max(1, round(transition_s * rate))
    for motion in motions:
        if motion.joint_names != first.joint_names:
            raise ValueError("Sequences require identical joint layouts")
        times = np.arange(len(motion.positions)) * motion.frame_time
        samples = np.linspace(0, times[-1], max(1, round(times[-1] * rate)) + 1) if len(times) > 1 else times
        values = {}
        for field in fields:
            original = getattr(motion, field)
            matrix = original.reshape(len(times), -1)
            sampled = np.column_stack([np.interp(samples, times, column) for column in matrix.T])
            values[field] = sampled.reshape((len(samples),) + original.shape[1:])
        if chunks["positions"]:
            if mode == "whole":
                yaw = chunks["root_yaw"][-1][-1] - values["root_yaw"][0]
                c, s = math.cos(yaw), math.sin(yaw)
                xy = values["root_xy"] - values["root_xy"][0]
                values["root_xy"] = xy @ np.array([[c, s], [-s, c]]) + chunks["root_xy"][-1][-1]
                values["root_yaw"] = values["root_yaw"] + yaw
            for field in fields:
                start, end = chunks[field][-1][-1], values[field][0]
                t = np.arange(1, steps) / steps
                weight = t * t * (3 - 2 * t)
                weight = weight.reshape((-1,) + (1,) * np.ndim(start))
                chunks[field].append(start + weight * (end - start))
        for field in fields:
            chunks[field].append(values[field])

    return SimpleNamespace(joint_names=first.joint_names, qpos_indices=first.qpos_indices,
                           frame_time=1 / rate, **{key: np.concatenate(parts) for key, parts in chunks.items()})


def inspect_motion(model, motion, mode, release_s):
    """Measure prescribed poses; optionally release the first pose into gravity."""
    data = mujoco.MjData(model)
    base = int(model.joint("world_joint").qposadr[0])
    floor = model.geom("floor").id
    nonsole_distances = []
    self_distances = []
    soles = {model.geom(f"{side}_ankle_collision").id for side in ("left", "right")}
    for i, pose in enumerate(motion.positions):
        mujoco.mj_resetData(model, data)
        if mode == "lower":
            for side, angle in (("left", -1.3), ("right", 1.3)):
                data.joint(f"{side}_shoulder_roll_joint").qpos[0] = angle
        data.qpos[motion.qpos_indices] = pose
        if isinstance(motion, LowerBodyMotion):
            data.qpos[base + 2] = motion.heights[i]
            if motion.root_xy is not None:
                data.qpos[base:base + 2] = motion.root_xy[i]
                yaw = motion.root_yaw[i] / 2
                data.qpos[base + 3:base + 7] = (math.cos(yaw), 0, 0, math.sin(yaw))
        mujoco.mj_forward(model, data)
        for contact in data.contact:
            pair = {contact.geom1, contact.geom2}
            if floor in pair:
                if not pair & soles:
                    nonsole_distances.append(float(contact.dist))
            elif all(model.geom_bodyid[geom] for geom in pair):
                self_distances.append(float(contact.dist))
        if i == 0 and release_s:
            release = mujoco.MjData(model)
            release.qpos[:] = data.qpos
            mujoco.mj_forward(model, release)

    velocities = np.diff(motion.positions, axis=0) / motion.frame_time
    report = {
        "frames": len(motion.positions),
        "duration_s": (len(motion.positions) - 1) * motion.frame_time,
        "peak_joint_speed_rad_s": float(np.max(np.abs(velocities), initial=0.0)),
        "minimum_nonsole_floor_contact_distance_m": min(nonsole_distances, default=None),
        "minimum_self_contact_distance_m": min(self_distances, default=None),
        "passive_release": None,
        "hardware_compatibility": "unverified",
    }
    if release_s:
        z0 = float(release.qpos[base + 2])
        z_min = z0
        for _ in range(math.ceil(release_s / model.opt.timestep)):
            mujoco.mj_step(model, release)
            z_min = min(z_min, float(release.qpos[base + 2]))
        report["passive_release"] = {
            "elapsed_s": float(release.time), "maximum_base_drop_m": z0 - z_min,
            "final_base_height_m": float(release.qpos[base + 2]),
            "finite": bool(np.isfinite(release.qpos).all()),
            "controller": "none",
        }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, type=Path)
    parser.add_argument("--mode", choices=SOLVERS, default="upper")
    actions = parser.add_subparsers(dest="action", required=True)
    authoring = actions.add_parser("author")
    authoring.add_argument("spec", type=Path)
    blending = actions.add_parser("blend")
    blending.add_argument("inputs", nargs="+", type=Path)
    blending.add_argument("--transition-s", type=float, default=0.5)
    for action in (authoring, blending):
        action.add_argument("--rate", type=float, default=40)
        action.add_argument("--output", type=Path, required=True)
    audit = actions.add_parser("inspect")
    audit.add_argument("artifact", type=Path)
    audit.add_argument("--passive-release-s", type=float, default=0)
    args = parser.parse_args()
    try:
        if args.action == "inspect":
            if not 0 <= args.passive_release_s <= 5:
                raise ValueError("Passive release duration must be between 0 and 5 seconds")
            model, motion = load_preview(args.artifact, args.model, args.mode)
            print(json.dumps(inspect_motion(model, motion, args.mode, args.passive_release_s), indent=2, allow_nan=False))
            return
        if not 0 < args.rate <= 240 or not args.output.suffix == ".npz":
            raise ValueError("Use 0 < rate ≤ 240 and an .npz output path")
        if args.output.exists() or args.output.is_symlink():
            raise ValueError("Choose a new output file")
        model, fingerprint = select_model(args.model)
        if args.action == "author":
            motion = author(json.loads(args.spec.read_text()), model, args.mode, args.rate)
        else:
            if not 0 < args.transition_s <= 10:
                raise ValueError("Transition duration must be positive and at most 10 seconds")
            motion = sequence([load_preview(path, args.model, args.mode)[1] for path in args.inputs],
                              args.mode, args.rate, args.transition_s)
        arrays = validated_arrays(motion, model, None)
        arrays.update(model_sha256=np.asarray(fingerprint), mode=np.asarray(args.mode),
                      frame_time_s=np.asarray(motion.frame_time))
        with atomic_output(args.output, "wb") as output:
            np.savez_compressed(output, **arrays)
        print(f"{args.output}: {len(arrays['time_s'])} preview frames")
    except (OSError, TypeError, ValueError, KeyError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
