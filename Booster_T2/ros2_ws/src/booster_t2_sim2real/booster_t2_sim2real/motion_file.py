"""Validate and store observed joint motion without authorizing execution."""

import json
import math
from pathlib import Path
import re
from tempfile import NamedTemporaryFile


def validate(motion, expected_joints=None):
    if motion["schema"] != 1 or motion["model"] != "Booster T2" or motion["type"] != "observed_joint_states":
        raise ValueError("Unsupported robot model or motion type")
    names = motion["joints"]
    if (not isinstance(names, list) or not names
            or not all(isinstance(name, str) and name for name in names) or len(set(names)) != len(names)):
        raise ValueError("Invalid joint names")
    if expected_joints is not None and names != list(expected_joints):
        raise ValueError("Joint names or ordering differ from current feedback")
    previous = -1
    if not motion["samples"]:
        raise ValueError("Motion has no samples")
    for sample in motion["samples"]:
        stamp = sample["time_ns"]
        if type(stamp) is not int or stamp <= previous:
            raise ValueError("Motion timestamps must strictly increase")
        previous = stamp
        for field in ("positions", "velocities"):
            values = sample[field]
            if field == "velocities" and not values:
                continue
            if len(values) != len(names) or not all(type(v) in (int, float) and math.isfinite(v) for v in values):
                raise ValueError(f"Invalid joint {field}")
    return motion


def save(directory, name, motion):
    validate(motion)
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", name):
        raise ValueError("Use a simple motion name")
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=directory, mode="w", delete=False) as output:
        temporary = Path(output.name)
        try:
            json.dump(motion, output, allow_nan=False)
            output.close()
            destination = directory / f"{name}.json"
            temporary.replace(destination)
        finally:
            temporary.unlink(missing_ok=True)
    return destination
