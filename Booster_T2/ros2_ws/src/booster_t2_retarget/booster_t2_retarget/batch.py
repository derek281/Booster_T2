"""Build a resumable, visualization-only library with the existing BVH solvers."""

import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from types import SimpleNamespace

import mujoco
import numpy as np

from .bvh import read_bvh
from .catalog import read_catalog
from .lower_body import LowerBodyMotion, retarget_lower_body
from .upper_body import UpperBodyMotion, retarget_upper_body
from .whole_body import retarget_whole_body


SOLVERS = {"upper": retarget_upper_body, "lower": retarget_lower_body, "whole": retarget_whole_body}


def digest(data):
    return hashlib.sha256(data).hexdigest()


@contextmanager
def atomic_output(destination, mode):
    with NamedTemporaryFile(mode=mode, dir=destination.parent, delete=False) as temporary:
        path = Path(temporary.name)
        try:
            yield temporary
            temporary.close()
            path.replace(destination)
        finally:
            path.unlink(missing_ok=True)


def write_manifest(path, records):
    with atomic_output(path, "w") as output:
        json.dump({"schema": 1, "motions": list(records.values())}, output, indent=2, allow_nan=False)


def select_model(path):
    model = mujoco.MjModel.from_xml_path(str(path))
    # Save the compiled model to a temporary file to fingerprint the model
    # including resolved meshes and included XML, not just the root XML text.
    with NamedTemporaryFile(suffix=".mjb") as artifact:
        mujoco.mj_saveModel(model, artifact.name, None)
        model_hash = digest(Path(artifact.name).read_bytes())
    return model, model_hash


def load_preview(artifact, model_path, mode):
    model, model_hash = select_model(model_path)
    with np.load(artifact, allow_pickle=False) as data:
        if data["model_sha256"].item() != model_hash or data["mode"].item() != mode:
            raise ValueError("Library entry does not match the selected model and mode")
        names = tuple(data["joint_names"].tolist())
        positions = data["positions_rad"]
        times = data["time_s"]
        if (times.ndim != 1 or not len(times) or len(times) != len(positions)
                or not np.isfinite(times).all() or times[0] != 0):
            raise ValueError("Invalid library playback times")
        interval = float(times[1] - times[0]) if len(times) > 1 else float(data["frame_time_s"].item())
        if interval <= 0 or not np.allclose(times, np.arange(len(times)) * interval):
            raise ValueError("Library playback requires uniformly spaced samples")
        addresses = np.array([model.joint(name).qposadr[0] for name in names])
        extras = {name: data[name] for name in ("heights", "root_xy", "root_yaw") if name in data}
    validated_arrays(SimpleNamespace(joint_names=names, qpos_indices=addresses,
                                      positions=positions, frame_time=interval, **extras), model, None)
    expected_base = {"upper": set(), "lower": {"heights"}, "whole": {"heights", "root_xy", "root_yaw"}}
    if extras.keys() != expected_base[mode]:
        raise ValueError("Library entry has invalid base trajectory for its mode")
    if mode == "upper":
        return model, UpperBodyMotion(names, addresses, positions, interval)
    if "heights" not in extras:
        raise ValueError("Lower-body library entry lacks base height")
    base = int(model.joint("world_joint").qposadr[0])
    return model, LowerBodyMotion(names, addresses, positions, interval, base + 2,
                                  extras["heights"], extras.get("root_xy"), extras.get("root_yaw"))


def validated_arrays(motion, model, rate):
    names = tuple(motion.joint_names)
    indices = np.asarray(motion.qpos_indices)
    positions = np.asarray(motion.positions)
    frame_time = float(motion.frame_time)
    if (not names or len(set(names)) != len(names) or len(positions) == 0
            or positions.shape != (len(positions), len(names))
            or not np.isfinite(positions).all() or not np.isfinite(frame_time) or frame_time <= 0):
        raise ValueError("Invalid retargeted angles or timing")
    joints = [model.joint(name) for name in names]
    if not np.array_equal(indices, [joint.qposadr[0] for joint in joints]):
        raise ValueError("Retargeted joint addresses do not match the selected model")
    for i, joint in enumerate(joints):
        if joint.limited[0] and np.any((positions[:, i] < joint.range[0] - 1e-6)
                                        | (positions[:, i] > joint.range[1] + 1e-6)):
            raise ValueError(f"Joint exceeds model position limits: {names[i]}")
    source = np.arange(len(positions)) * frame_time
    target = source
    if rate and len(source) > 1:
        intervals = max(1, round(source[-1] * rate))
        target = np.linspace(0, source[-1], intervals + 1)
    arrays = {"joint_names": np.asarray(names), "time_s": target,
              "positions_rad": np.column_stack([np.interp(target, source, col) for col in positions.T])}
    for name in ("heights", "root_xy", "root_yaw"):
        value = getattr(motion, name, None)
        if value is None:
            continue
        value = np.asarray(value)
        shape = (len(source), 2) if name == "root_xy" else source.shape
        if value.shape != shape or not np.isfinite(value).all():
            raise ValueError(f"Invalid retargeted {name}")
        if name == "root_yaw":
            value = np.unwrap(value)
        columns = np.column_stack([np.interp(target, source, col) for col in value.reshape(len(source), -1).T])
        arrays[name] = columns if value.ndim == 2 else columns[:, 0]
    return arrays


def run(args):
    dataset = args.dataset.resolve(strict=True)
    if dataset.is_file() and dataset.suffix.lower() != ".bvh":
        raise ValueError("Input file must have a .bvh extension")
    root = dataset.parent if dataset.is_file() else dataset
    output = args.output.resolve()
    if output == root or root.is_relative_to(output):
        raise ValueError("Choose a distinct library directory, not the dataset or one of its parents")
    output.mkdir(parents=True, exist_ok=True)
    with (output / ".batch.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return process(args, dataset, root, output)


def process(args, dataset, root, output):
    catalog = read_catalog(root)
    all_clips = catalog.get("All actions", ())
    solo = dataset if dataset.is_file() else None
    if solo:
        all_clips = [clip for clip in all_clips if clip.path.resolve() == solo]
    if not all_clips:
        raise ValueError("No BVH files discovered")
    if args.category is not None and args.category not in catalog:
        raise ValueError(f"No clips in category: {args.category}")
    selected = set(catalog.get(args.category, all_clips))
    manifest = output / "manifest.json"
    previous = ({row["source"]: row for row in json.loads(manifest.read_text())["motions"]}
                if manifest.exists() else {})
    model, model_hash = select_model(args.model.resolve(strict=True))
    implementation = digest(b"".join(Path(__file__).with_name(name).read_bytes() for name in
                                     ("batch.py", "bvh.py", "upper_body.py", "lower_body.py", "whole_body.py")))
    records = dict(previous)
    for clip in all_clips:
        relative = clip.path.relative_to(root).as_posix() if not solo else clip.path.resolve().as_posix()
        key = str(root) + "/" + relative if not solo else str(solo)
        records.setdefault(key, {"source": key, "relative_path": relative, "label": clip.label,
                                 "categories": [name for name, items in catalog.items()
                                                if name != "All actions" and clip in items],
                                 "subject": match[1] if (match := re.match(r"(\d+)[_-]", clip.path.stem)) else None,
                                 "status": "pending", "hardware_execution": "unsupported"})
    write_manifest(manifest, records)
    failures = 0
    for item in all_clips:
        relative = item.path.relative_to(root).as_posix()
        key = str(solo) if solo else str(root) + "/" + relative
        row = records[key]
        if item not in selected or (args.subject is not None and row["subject"] != args.subject):
            continue
        fingerprint = None
        try:
            fingerprint = digest(json.dumps([digest(item.path.read_bytes()), model_hash, implementation,
                                             args.mode, args.rate, mujoco.__version__, np.__version__]).encode())
            artifact = output / f"{digest(key.encode())[:16]}-{fingerprint[:16]}.npz"
            if (not args.force and row.get("status") == "success" and row.get("fingerprint") == fingerprint
                    and artifact.is_file() and row.get("output_sha256") == digest(artifact.read_bytes())):
                continue
            row.pop("output", None)
            row.pop("output_sha256", None)
            row.pop("error", None)
            row.update(status="invalid", fingerprint=fingerprint)
            clip = read_bvh(item.path)
            row.update(frames=len(clip.frames), frame_time_s=clip.frame_time,
                       duration_s=(len(clip.frames) - 1) * clip.frame_time)
            row["status"] = "unsupported"
            motion = SOLVERS[args.mode](clip, model)
            row["status"] = "failed"
            arrays = validated_arrays(motion, model, args.rate)
            arrays.update(model_sha256=np.asarray(model_hash), mode=np.asarray(args.mode),
                          frame_time_s=np.asarray(motion.frame_time))
            with atomic_output(artifact, "wb") as target:
                np.savez_compressed(target, **arrays)
            row.update(status="success", output=artifact.name, output_sha256=digest(artifact.read_bytes()),
                       mode=args.mode, output_frames=len(arrays["time_s"]))
        except (OSError, TypeError, ValueError, KeyError, RuntimeError) as error:
            if fingerprint is None:
                row["status"] = "failed"
            row["error"] = str(error)
            failures += 1
        write_manifest(manifest, records)
    print(f"{manifest}: {len(all_clips)} discovered, {failures} unsuccessful in this run")
    return int(bool(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="A BVH file or dataset directory")
    parser.add_argument("--model", type=Path, required=True, help="Booster T2 MuJoCo XML")
    parser.add_argument("--output", type=Path, required=True, help="Separate motion library directory")
    parser.add_argument("--mode", choices=SOLVERS, default="whole")
    parser.add_argument("--category")
    parser.add_argument("--subject", help="CMU subject number as it appears in the filename")
    parser.add_argument("--rate", type=float, help="Approximate output Hz while preserving the original endpoints")
    parser.add_argument("--force", action="store_true", help="Reprocess matching completed files")
    args = parser.parse_args()
    if args.rate is not None and (not np.isfinite(args.rate) or not 0 < args.rate <= 240):
        parser.error("--rate must be finite and greater than zero, up to 240 Hz")
    try:
        raise SystemExit(run(args))
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
