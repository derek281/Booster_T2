# batch.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Build a resumable, visualization-only library with the existing BVH solvers.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | import argparse | Loads dependency and binds names | module |
| 4 | from contextlib import contextmanager | Loads dependency and binds names | module |
| 5 | import fcntl | Loads dependency and binds names | module |
| 6 | import hashlib | Loads dependency and binds names | module |
| 7 | import json | Loads dependency and binds names | module |
| 8 | import os | Loads dependency and binds names | module |
| 9 | from pathlib import Path | Loads dependency and binds names | module |
| 10 | import re | Loads dependency and binds names | module |
| 11 | from tempfile import NamedTemporaryFile | Loads dependency and binds names | module |
| 12 | from types import SimpleNamespace | Loads dependency and binds names | module |
| 13 |  | Separator | module |
| 14 | import mujoco | Loads dependency and binds names | module |
| 15 | import numpy as np | Loads dependency and binds names | module |
| 16 |  | Separator | module |
| 17 | from .bvh import read_bvh | Loads dependency and binds names | module |
| 18 | from .catalog import read_catalog | Loads dependency and binds names | module |
| 19 | from .lower_body import LowerBodyMotion, retarget_lower_body | Loads dependency and binds names | module |
| 20 | from .upper_body import UpperBodyMotion, retarget_upper_body | Loads dependency and binds names | module |
| 21 | from .whole_body import retarget_whole_body | Loads dependency and binds names | module |
| 22 |  | Separator | module |
| 23 |  | Separator | module |
| 24 | SOLVERS = {"upper": retarget_upper_body, "lower": retarget_lower_body, "whole": retarget_whole_body} | Assigns from {'upper': retarget_upper_body, 'lower': retarget_lower_body, 'whole': retarget_whole_body} | module |
| 25 |  | Separator | module |
| 26 |  | Separator | module |
| 27 | def digest(data): | Defines digest(data). Runs on invocation. | digest |
| 28 |     return hashlib.sha256(data).hexdigest() | Returns hashlib.sha256(data).hexdigest() | digest |
| 29 |  | Separator | module |
| 30 |  | Separator | module |
| 31 | @contextmanager | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 32 | def atomic_output(destination, mode): | Defines atomic_output(destination, mode). Runs on invocation. | atomic_output |
| 33 |     with NamedTemporaryFile(mode=mode, dir=destination.parent, delete=False) as temporary: | Continuing expression, declaration or block. Inspect adjoining lines. | atomic_output |
| 34 |         path = Path(temporary.name) | Assigns from Path(temporary.name) | atomic_output |
| 35 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | atomic_output |
| 36 |             yield temporary | Continuing expression, declaration or block. Inspect adjoining lines. | atomic_output |
| 37 |             temporary.close() | Invokes temporary.close | atomic_output |
| 38 |             path.replace(destination) | Invokes path.replace | atomic_output |
| 39 |         finally: | Continuing expression, declaration or block. Inspect adjoining lines. | atomic_output |
| 40 |             path.unlink(missing_ok=True) | Invokes path.unlink | atomic_output |
| 41 |  | Separator | module |
| 42 |  | Separator | module |
| 43 | def write_manifest(path, records): | Defines write_manifest(path, records). Runs on invocation. | write_manifest |
| 44 |     with atomic_output(path, "w") as output: | Continuing expression, declaration or block. Inspect adjoining lines. | write_manifest |
| 45 |         json.dump({"schema": 1, "motions": list(records.values())}, output, indent=2, allow_nan=False) | Invokes json.dump | write_manifest |
| 46 |  | Separator | module |
| 47 |  | Separator | module |
| 48 | def select_model(path): | Defines select_model(path). Runs on invocation. | select_model |
| 49 |     model = mujoco.MjModel.from_xml_path(str(path)) | Assigns from mujoco.MjModel.from_xml_path(str(path)) | select_model |
| 50 |     # Save the compiled model to a temporary file to fingerprint the model | Comment or directive | select_model |
| 51 |     # including resolved meshes and included XML, not just the root XML text. | Comment or directive | select_model |
| 52 |     with NamedTemporaryFile(suffix=".mjb") as artifact: | Continuing expression, declaration or block. Inspect adjoining lines. | select_model |
| 53 |         mujoco.mj_saveModel(model, artifact.name, None) | Invokes mujoco.mj_saveModel | select_model |
| 54 |         model_hash = digest(Path(artifact.name).read_bytes()) | Assigns from digest(Path(artifact.name).read_bytes()) | select_model |
| 55 |     return model, model_hash | Returns (model, model_hash) | select_model |
| 56 |  | Separator | module |
| 57 |  | Separator | module |
| 58 | def load_preview(artifact, model_path, mode): | Defines load_preview(artifact, model_path, mode). Runs on invocation. | load_preview |
| 59 |     model, model_hash = select_model(model_path) | Assigns from select_model(model_path) | load_preview |
| 60 |     with np.load(artifact, allow_pickle=False) as data: | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 61 |         if data["model_sha256"].item() != model_hash or data["mode"].item() != mode: | Branches when data['model_sha256'].item() != model_hash or data['mode'].item() != mode | load_preview |
| 62 |             raise ValueError("Library entry does not match the selected model and mode") | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 63 |         names = tuple(data["joint_names"].tolist()) | Assigns from tuple(data['joint_names'].tolist()) | load_preview |
| 64 |         positions = data["positions_rad"] | Assigns from data['positions_rad'] | load_preview |
| 65 |         times = data["time_s"] | Assigns from data['time_s'] | load_preview |
| 66 |         if (times.ndim != 1 or not len(times) or len(times) != len(positions) | Branches when times.ndim != 1 or not len(times) or len(times) != len(positions) or (not np.isfinite(times).all()) or (times[0] != 0) | load_preview |
| 67 |                 or not np.isfinite(times).all() or times[0] != 0): | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 68 |             raise ValueError("Invalid library playback times") | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 69 |         interval = float(times[1] - times[0]) if len(times) &gt; 1 else float(data["frame_time_s"].item()) | Assigns from float(times[1] - times[0]) if len(times) &gt; 1 else float(data['frame_time_s'].item()) | load_preview |
| 70 |         if interval &lt;= 0 or not np.allclose(times, np.arange(len(times)) * interval): | Branches when interval &lt;= 0 or not np.allclose(times, np.arange(len(times)) * interval) | load_preview |
| 71 |             raise ValueError("Library playback requires uniformly spaced samples") | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 72 |         addresses = np.array([model.joint(name).qposadr[0] for name in names]) | Assigns from np.array([model.joint(name).qposadr[0] for name in names]) | load_preview |
| 73 |         extras = {name: data[name] for name in ("heights", "root_xy", "root_yaw") if name in data} | Assigns from {name: data[name] for name in ('heights', 'root_xy', 'root_yaw') if name in data} | load_preview |
| 74 |     validated_arrays(SimpleNamespace(joint_names=names, qpos_indices=addresses, | Invokes validated_arrays | load_preview |
| 75 |                                       positions=positions, frame_time=interval, **extras), model, None) | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 76 |     expected_base = {"upper": set(), "lower": {"heights"}, "whole": {"heights", "root_xy", "root_yaw"}} | Assigns from {'upper': set(), 'lower': {'heights'}, 'whole': {'heights', 'root_xy', 'root_yaw'}} | load_preview |
| 77 |     if extras.keys() != expected_base[mode]: | Branches when extras.keys() != expected_base[mode] | load_preview |
| 78 |         raise ValueError("Library entry has invalid base trajectory for its mode") | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 79 |     if mode == "upper": | Branches when mode == 'upper' | load_preview |
| 80 |         return model, UpperBodyMotion(names, addresses, positions, interval) | Returns (model, UpperBodyMotion(names, addresses, positions, interval)) | load_preview |
| 81 |     if "heights" not in extras: | Branches when 'heights' not in extras | load_preview |
| 82 |         raise ValueError("Lower-body library entry lacks base height") | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 83 |     base = int(model.joint("world_joint").qposadr[0]) | Assigns from int(model.joint('world_joint').qposadr[0]) | load_preview |
| 84 |     return model, LowerBodyMotion(names, addresses, positions, interval, base + 2, | Returns (model, LowerBodyMotion(names, addresses, positions, interval, base + 2, extras['heights'], extras.get('root_xy'), extras.get('root_yaw'))) | load_preview |
| 85 |                                   extras["heights"], extras.get("root_xy"), extras.get("root_yaw")) | Continuing expression, declaration or block. Inspect adjoining lines. | load_preview |
| 86 |  | Separator | module |
| 87 |  | Separator | module |
| 88 | def validated_arrays(motion, model, rate): | Defines validated_arrays(motion, model, rate). Runs on invocation. | validated_arrays |
| 89 |     names = tuple(motion.joint_names) | Assigns from tuple(motion.joint_names) | validated_arrays |
| 90 |     indices = np.asarray(motion.qpos_indices) | Assigns from np.asarray(motion.qpos_indices) | validated_arrays |
| 91 |     positions = np.asarray(motion.positions) | Assigns from np.asarray(motion.positions) | validated_arrays |
| 92 |     frame_time = float(motion.frame_time) | Assigns from float(motion.frame_time) | validated_arrays |
| 93 |     if (not names or len(set(names)) != len(names) or len(positions) == 0 | Branches when not names or len(set(names)) != len(names) or len(positions) == 0 or (positions.shape != (len(positions), len(names))) or (not np.isfinite(positions).all()) or (not np.is | validated_arrays |
| 94 |             or positions.shape != (len(positions), len(names)) | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 95 |             or not np.isfinite(positions).all() or not np.isfinite(frame_time) or frame_time &lt;= 0): | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 96 |         raise ValueError("Invalid retargeted angles or timing") | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 97 |     joints = [model.joint(name) for name in names] | Assigns from [model.joint(name) for name in names] | validated_arrays |
| 98 |     if not np.array_equal(indices, [joint.qposadr[0] for joint in joints]): | Branches when not np.array_equal(indices, [joint.qposadr[0] for joint in joints]) | validated_arrays |
| 99 |         raise ValueError("Retargeted joint addresses do not match the selected model") | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 100 |     for i, joint in enumerate(joints): | Iterates enumerate(joints) as (i, joint) | validated_arrays |
| 101 |         if joint.limited[0] and np.any((positions[:, i] &lt; joint.range[0] - 1e-6) | Branches when joint.limited[0] and np.any((positions[:, i] &lt; joint.range[0] - 1e-06) \| (positions[:, i] &gt; joint.range[1] + 1e-06)) | validated_arrays |
| 102 |                                         \| (positions[:, i] &gt; joint.range[1] + 1e-6)): | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 103 |             raise ValueError(f"Joint exceeds model position limits: {names[i]}") | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 104 |     source = np.arange(len(positions)) * frame_time | Assigns from np.arange(len(positions)) * frame_time | validated_arrays |
| 105 |     target = source | Assigns from source | validated_arrays |
| 106 |     if rate and len(source) &gt; 1: | Branches when rate and len(source) &gt; 1 | validated_arrays |
| 107 |         intervals = max(1, round(source[-1] * rate)) | Assigns from max(1, round(source[-1] * rate)) | validated_arrays |
| 108 |         target = np.linspace(0, source[-1], intervals + 1) | Assigns from np.linspace(0, source[-1], intervals + 1) | validated_arrays |
| 109 |     arrays = {"joint_names": np.asarray(names), "time_s": target, | Assigns from {'joint_names': np.asarray(names), 'time_s': target, 'positions_rad': np.column_stack([np.interp(target, source, col) for col in positions.T])} | validated_arrays |
| 110 |               "positions_rad": np.column_stack([np.interp(target, source, col) for col in positions.T])} | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 111 |     for name in ("heights", "root_xy", "root_yaw"): | Iterates ('heights', 'root_xy', 'root_yaw') as name | validated_arrays |
| 112 |         value = getattr(motion, name, None) | Assigns from getattr(motion, name, None) | validated_arrays |
| 113 |         if value is None: | Branches when value is None | validated_arrays |
| 114 |             continue | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 115 |         value = np.asarray(value) | Assigns from np.asarray(value) | validated_arrays |
| 116 |         shape = (len(source), 2) if name == "root_xy" else source.shape | Assigns from (len(source), 2) if name == 'root_xy' else source.shape | validated_arrays |
| 117 |         if value.shape != shape or not np.isfinite(value).all(): | Branches when value.shape != shape or not np.isfinite(value).all() | validated_arrays |
| 118 |             raise ValueError(f"Invalid retargeted {name}") | Continuing expression, declaration or block. Inspect adjoining lines. | validated_arrays |
| 119 |         if name == "root_yaw": | Branches when name == 'root_yaw' | validated_arrays |
| 120 |             value = np.unwrap(value) | Assigns from np.unwrap(value) | validated_arrays |
| 121 |         columns = np.column_stack([np.interp(target, source, col) for col in value.reshape(len(source), -1).T]) | Assigns from np.column_stack([np.interp(target, source, col) for col in value.reshape(len(source), -1).T]) | validated_arrays |
| 122 |         arrays[name] = columns if value.ndim == 2 else columns[:, 0] | Assigns from columns if value.ndim == 2 else columns[:, 0] | validated_arrays |
| 123 |     return arrays | Returns arrays | validated_arrays |
| 124 |  | Separator | module |
| 125 |  | Separator | module |
| 126 | def run(args): | Defines run(args). Runs on invocation. | run |
| 127 |     dataset = args.dataset.resolve(strict=True) | Assigns from args.dataset.resolve(strict=True) | run |
| 128 |     if dataset.is_file() and dataset.suffix.lower() != ".bvh": | Branches when dataset.is_file() and dataset.suffix.lower() != '.bvh' | run |
| 129 |         raise ValueError("Input file must have a .bvh extension") | Continuing expression, declaration or block. Inspect adjoining lines. | run |
| 130 |     root = dataset.parent if dataset.is_file() else dataset | Assigns from dataset.parent if dataset.is_file() else dataset | run |
| 131 |     output = args.output.resolve() | Assigns from args.output.resolve() | run |
| 132 |     if output == root or root.is_relative_to(output): | Branches when output == root or root.is_relative_to(output) | run |
| 133 |         raise ValueError("Choose a distinct library directory, not the dataset or one of its parents") | Continuing expression, declaration or block. Inspect adjoining lines. | run |
| 134 |     output.mkdir(parents=True, exist_ok=True) | Invokes output.mkdir | run |
| 135 |     with (output / ".batch.lock").open("a") as lock: | Continuing expression, declaration or block. Inspect adjoining lines. | run |
| 136 |         fcntl.flock(lock, fcntl.LOCK_EX \| fcntl.LOCK_NB) | Invokes fcntl.flock | run |
| 137 |         return process(args, dataset, root, output) | Returns process(args, dataset, root, output) | run |
| 138 |  | Separator | module |
| 139 |  | Separator | module |
| 140 | def process(args, dataset, root, output): | Defines process(args, dataset, root, output). Runs on invocation. | process |
| 141 |     catalog = read_catalog(root) | Assigns from read_catalog(root) | process |
| 142 |     all_clips = catalog.get("All actions", ()) | Assigns from catalog.get('All actions', ()) | process |
| 143 |     solo = dataset if dataset.is_file() else None | Assigns from dataset if dataset.is_file() else None | process |
| 144 |     if solo: | Branches when solo | process |
| 145 |         all_clips = [clip for clip in all_clips if clip.path.resolve() == solo] | Assigns from [clip for clip in all_clips if clip.path.resolve() == solo] | process |
| 146 |     if not all_clips: | Branches when not all_clips | process |
| 147 |         raise ValueError("No BVH files discovered") | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 148 |     if args.category is not None and args.category not in catalog: | Branches when args.category is not None and args.category not in catalog | process |
| 149 |         raise ValueError(f"No clips in category: {args.category}") | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 150 |     selected = set(catalog.get(args.category, all_clips)) | Assigns from set(catalog.get(args.category, all_clips)) | process |
| 151 |     manifest = output / "manifest.json" | Assigns from output / 'manifest.json' | process |
| 152 |     previous = ({row["source"]: row for row in json.loads(manifest.read_text())["motions"]} | Assigns from {row['source']: row for row in json.loads(manifest.read_text())['motions']} if manifest.exists() else {} | process |
| 153 |                 if manifest.exists() else {}) | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 154 |     model, model_hash = select_model(args.model.resolve(strict=True)) | Assigns from select_model(args.model.resolve(strict=True)) | process |
| 155 |     implementation = digest(b"".join(Path(__file__).with_name(name).read_bytes() for name in | Assigns from digest(b''.join((Path(__file__).with_name(name).read_bytes() for name in ('batch.py', 'bvh.py', 'upper_body.py', 'lower_body.py', 'whole_body.py')))) | process |
| 156 |                                      ("batch.py", "bvh.py", "upper_body.py", "lower_body.py", "whole_body.py"))) | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 157 |     records = dict(previous) | Assigns from dict(previous) | process |
| 158 |     for clip in all_clips: | Iterates all_clips as clip | process |
| 159 |         relative = clip.path.relative_to(root).as_posix() if not solo else clip.path.resolve().as_posix() | Assigns from clip.path.relative_to(root).as_posix() if not solo else clip.path.resolve().as_posix() | process |
| 160 |         key = str(root) + "/" + relative if not solo else str(solo) | Assigns from str(root) + '/' + relative if not solo else str(solo) | process |
| 161 |         records.setdefault(key, {"source": key, "relative_path": relative, "label": clip.label, | Invokes records.setdefault | process |
| 162 |                                  "categories": [name for name, items in catalog.items() | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 163 |                                                 if name != "All actions" and clip in items], | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 164 |                                  "subject": match[1] if (match := re.match(r"(\d+)[_-]", clip.path.stem)) else None, | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 165 |                                  "status": "pending", "hardware_execution": "unsupported"}) | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 166 |     write_manifest(manifest, records) | Invokes write_manifest | process |
| 167 |     failures = 0 | Assigns from 0 | process |
| 168 |     for item in all_clips: | Iterates all_clips as item | process |
| 169 |         relative = item.path.relative_to(root).as_posix() | Assigns from item.path.relative_to(root).as_posix() | process |
| 170 |         key = str(solo) if solo else str(root) + "/" + relative | Assigns from str(solo) if solo else str(root) + '/' + relative | process |
| 171 |         row = records[key] | Assigns from records[key] | process |
| 172 |         if item not in selected or (args.subject is not None and row["subject"] != args.subject): | Branches when item not in selected or (args.subject is not None and row['subject'] != args.subject) | process |
| 173 |             continue | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 174 |         fingerprint = None | Assigns from None | process |
| 175 |         try: | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 176 |             fingerprint = digest(json.dumps([digest(item.path.read_bytes()), model_hash, implementation, | Assigns from digest(json.dumps([digest(item.path.read_bytes()), model_hash, implementation, args.mode, args.rate, mujoco.__version__, np.__version__]).encode()) | process |
| 177 |                                              args.mode, args.rate, mujoco.__version__, np.__version__]).encode()) | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 178 |             artifact = output / f"{digest(key.encode())[:16]}-{fingerprint[:16]}.npz" | Assigns from output / f'{digest(key.encode())[:16]}-{fingerprint[:16]}.npz' | process |
| 179 |             if (not args.force and row.get("status") == "success" and row.get("fingerprint") == fingerprint | Branches when not args.force and row.get('status') == 'success' and (row.get('fingerprint') == fingerprint) and artifact.is_file() and (row.get('output_sha256') == digest(artifact.read | process |
| 180 |                     and artifact.is_file() and row.get("output_sha256") == digest(artifact.read_bytes())): | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 181 |                 continue | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 182 |             row.pop("output", None) | Invokes row.pop | process |
| 183 |             row.pop("output_sha256", None) | Invokes row.pop | process |
| 184 |             row.pop("error", None) | Invokes row.pop | process |
| 185 |             row.update(status="invalid", fingerprint=fingerprint) | Invokes row.update | process |
| 186 |             clip = read_bvh(item.path) | Assigns from read_bvh(item.path) | process |
| 187 |             row.update(frames=len(clip.frames), frame_time_s=clip.frame_time, | Invokes row.update | process |
| 188 |                        duration_s=(len(clip.frames) - 1) * clip.frame_time) | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 189 |             row["status"] = "unsupported" | Assigns from 'unsupported' | process |
| 190 |             motion = SOLVERS[args.mode](clip, model) | Assigns from SOLVERS[args.mode](clip, model) | process |
| 191 |             row["status"] = "failed" | Assigns from 'failed' | process |
| 192 |             arrays = validated_arrays(motion, model, args.rate) | Assigns from validated_arrays(motion, model, args.rate) | process |
| 193 |             arrays.update(model_sha256=np.asarray(model_hash), mode=np.asarray(args.mode), | Invokes arrays.update | process |
| 194 |                           frame_time_s=np.asarray(motion.frame_time)) | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 195 |             with atomic_output(artifact, "wb") as target: | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 196 |                 np.savez_compressed(target, **arrays) | Invokes np.savez_compressed | process |
| 197 |             row.update(status="success", output=artifact.name, output_sha256=digest(artifact.read_bytes()), | Invokes row.update | process |
| 198 |                        mode=args.mode, output_frames=len(arrays["time_s"])) | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 199 |         except (OSError, TypeError, ValueError, KeyError, RuntimeError) as error: | Continuing expression, declaration or block. Inspect adjoining lines. | process |
| 200 |             if fingerprint is None: | Branches when fingerprint is None | process |
| 201 |                 row["status"] = "failed" | Assigns from 'failed' | process |
| 202 |             row["error"] = str(error) | Assigns from str(error) | process |
| 203 |             failures += 1 | Assigns from 1 | process |
| 204 |         write_manifest(manifest, records) | Invokes write_manifest | process |
| 205 |     print(f"{manifest}: {len(all_clips)} discovered, {failures} unsuccessful in this run") | Invokes print | process |
| 206 |     return int(bool(failures)) | Returns int(bool(failures)) | process |
| 207 |  | Separator | module |
| 208 |  | Separator | module |
| 209 | def main(): | Defines main(). Runs on invocation. | main |
| 210 |     parser = argparse.ArgumentParser(description=__doc__) | Assigns from argparse.ArgumentParser(description=__doc__) | main |
| 211 |     parser.add_argument("dataset", type=Path, help="A BVH file or dataset directory") | Invokes parser.add_argument | main |
| 212 |     parser.add_argument("--model", type=Path, required=True, help="Booster T2 MuJoCo XML") | Invokes parser.add_argument | main |
| 213 |     parser.add_argument("--output", type=Path, required=True, help="Separate motion library directory") | Invokes parser.add_argument | main |
| 214 |     parser.add_argument("--mode", choices=SOLVERS, default="whole") | Invokes parser.add_argument | main |
| 215 |     parser.add_argument("--category") | Invokes parser.add_argument | main |
| 216 |     parser.add_argument("--subject", help="CMU subject number as it appears in the filename") | Invokes parser.add_argument | main |
| 217 |     parser.add_argument("--rate", type=float, help="Approximate output Hz while preserving the original endpoints") | Invokes parser.add_argument | main |
| 218 |     parser.add_argument("--force", action="store_true", help="Reprocess matching completed files") | Invokes parser.add_argument | main |
| 219 |     args = parser.parse_args() | Assigns from parser.parse_args() | main |
| 220 |     if args.rate is not None and (not np.isfinite(args.rate) or not 0 &lt; args.rate &lt;= 240): | Branches when args.rate is not None and (not np.isfinite(args.rate) or not 0 &lt; args.rate &lt;= 240) | main |
| 221 |         parser.error("--rate must be finite and greater than zero, up to 240 Hz") | Invokes parser.error | main |
| 222 |     try: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 223 |         raise SystemExit(run(args)) | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 224 |     except (OSError, ValueError) as error: | Continuing expression, declaration or block. Inspect adjoining lines. | main |
| 225 |         parser.exit(2, f"{error}\n") | Invokes parser.exit | main |
| 226 |  | Separator | module |
| 227 |  | Separator | module |
| 228 | if __name__ == "__main__": | Branches when __name__ == '__main__' | module |
| 229 |     main() | Invokes main | module |
