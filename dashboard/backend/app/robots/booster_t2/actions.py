"""Booster action interface loader (Stage 17).

The dashboard reaches Booster actions only through the Booster application's
own action authority, ``BoosterActionPort`` (``<booster_t2>/python/
booster_t2_actions``), the way it reaches Unitree commands only through
``R1Robot.command``. This module imports nothing from that package until a
port is built; the package itself imports no ROS 2 or SDK module, and its
hardware backend talks only to the robot's own RPC service.

The workspace follows ``BOOSTER_T2_ROOT`` (default: this repository). The
port is built with physical execution disabled; nothing here can enable it.
"""

from __future__ import annotations

import os
import sys
from importlib import import_module
from pathlib import Path
from typing import Any, Callable, Optional

WORKSPACE_ENV = "BOOSTER_T2_ROOT"
# .../booster_t2/dashboard/backend/app/robots/booster_t2/actions.py -> .../booster_t2
DEFAULT_WORKSPACE = Path(__file__).resolve().parents[5]
PACKAGE = "booster_t2_actions"


def action_package_dir() -> Path:
    root = os.environ.get(WORKSPACE_ENV, "").strip()
    return (Path(root).expanduser() if root else DEFAULT_WORKSPACE) / "python"


def load_action_package() -> Any:
    """Import ``booster_t2_actions`` from the Booster workspace (once)."""
    source = str(action_package_dir())
    if source not in sys.path:
        sys.path.insert(0, source)
    return import_module(PACKAGE)


def create_action_port(clock: Optional[Callable[[], float]] = None, loader: Callable[[], Any] = load_action_package) -> Any:
    """The Booster action port: simulation available, hardware adapter
    installed but unconfigured, physical execution disabled."""
    return loader().create_port(clock=clock)
