"""A replay source: one approved root directory and how its lines become common frames (Stage 29).

Roots are explicit (a robot adapter declares its own recording directory; the
dashboard's own replay directory comes from settings). Nothing scans
arbitrary filesystem locations: only regular files matching ``pattern``
directly inside ``root`` are read, symlinks are skipped.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional

from app.models.replay import SourceType

# Bounds that keep a read's memory and time limited.
MAX_FILE_BYTES = 64 * 1024 * 1024
MAX_LINE_BYTES = 1024 * 1024
MAX_FRAMES = 200_000
MAX_FILES_PER_ROOT = 200


class FrameError(ValueError):
    """One line is not a valid frame (its reason is shown as a session issue)."""


# (sequence, timestamp_ns, stream, payload) from one parsed JSON object of a line.
LineNormalizer = Callable[[dict[str, Any]], tuple[int, int, str, dict[str, Any]]]


@dataclass(frozen=True)
class ReplaySource:
    name: str
    root: Path
    pattern: str
    source_type: SourceType
    # The robot every session in this root belongs to; None = each file names its robot (dashboard format).
    robot_id: Optional[str]
    # Header-less formats: how one line becomes a frame. None = the dashboard format (header + frames).
    normalize: Optional[LineNormalizer] = None
    session_prefix: str = ""


def unsigned(obj: dict[str, Any], key: str, *, positive: bool = False) -> int:
    """An integer field (never a bool, float or string), as the C++ loader's unsigned extraction."""
    value = obj.get(key)
    if isinstance(value, bool) or not isinstance(value, int):
        raise FrameError(f"{key} must be an integer")
    if value < 0 or (positive and value == 0):
        raise FrameError(f"{key} must be {'positive' if positive else 'non-negative'}")
    return value
