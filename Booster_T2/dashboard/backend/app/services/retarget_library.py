"""Read the optional, operator-configured BVH batch manifest."""

from __future__ import annotations

import json
import os
from pathlib import Path
import re


def retarget_library() -> dict:
    configured = os.environ.get("DASHBOARD_RETARGET_LIBRARY")
    if not configured:
        return {"available": False, "detail": "Set DASHBOARD_RETARGET_LIBRARY to a BVH batch output directory.", "clips": []}
    library = Path(configured).expanduser()
    try:
        with (library / "manifest.json").open("rb") as manifest_file:
            raw = manifest_file.read(8 * 1024 * 1024 + 1)
        if len(raw) > 8 * 1024 * 1024:
            raise ValueError("manifest limit exceeded")
        manifest = json.loads(raw)
        if not isinstance(manifest, dict) or manifest.get("schema") != 1 or not isinstance(manifest.get("motions"), list):
            raise ValueError("unknown manifest schema")
    except (OSError, ValueError):
        return {"available": False, "detail": "The configured batch manifest is unavailable or invalid.", "clips": []}
    clips = []
    skipped = 0
    for row in manifest["motions"]:
        if not isinstance(row, dict):
            skipped += 1
            continue
        artifact = row.get("output")
        mode = row.get("mode")
        duration = row.get("duration_s")
        frame_count = row.get("output_frames")
        if (row.get("status") != "success" or not isinstance(artifact, str)
                or not re.fullmatch(r"[a-zA-Z0-9_-]+\.npz", artifact)
                or mode not in ("upper", "lower", "whole")
                or type(duration) not in (int, float) or not 0 <= duration < float("inf")
                or type(frame_count) is not int or frame_count < 1
                or not (library / artifact).is_file() or (library / artifact).is_symlink()):
            skipped += 1
            continue
        clips.append({
            "artifact": artifact,
            "label": str(row.get("label") or artifact)[:160],
            "mode": mode,
            "duration_s": duration,
            "frames": frame_count,
        })
    return {"available": True, "detail": f"{len(clips)} playable clips · {skipped} incomplete or unavailable", "clips": clips}
