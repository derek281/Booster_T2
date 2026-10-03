"""Unitree R1 runtime configuration and factory (Stage 09, gap G1).

The one place where the dashboard constructs the existing ``R1Robot``
(``~/robot_project/unitree_r1/src/unitree_r1/robot.py``). Verified contract:

    R1Robot(network_interface, enable_commands=False, initialize_dds=True, audit_enabled=True)

* ``network_interface`` is required. The Unitree project has no config file
  or environment variable for it (its CLI takes ``--interface <name>``), so
  the dashboard reads it from ``DASHBOARD_UNITREE_R1_INTERFACE``. Unset means
  the runtime is unavailable; it is never guessed and no placeholder is used.
* ``initialize_dds=True`` makes the constructor call the process-global
  ``ChannelFactoryInitialize(0, interface)``. The Unitree CLI makes that an
  explicit opt-in (``--initialize-dds``); the dashboard does the same with
  ``DASHBOARD_UNITREE_R1_INITIALIZE_DDS`` (default false). Setting it declares
  that this backend process owns DDS for that interface.
* ``enable_commands`` comes from the adapter (false in the registry); no
  environment variable can enable Unitree commands.
* Constructing ``R1Robot`` always writes a ``SESSION_CREATED`` audit record
  under the Unitree project's ``logs/``.
* The workspace follows the Unitree convention ``UNITREE_R1_ROOT``
  (``config/unitree_r1_env.sh``), default ``~/robot_project/unitree_r1``.

Importing this module imports nothing from the Unitree project or its SDK
(only the dashboard's common ``app.robots.paths``).
``R1Robot`` (and with it ``unitree_sdk2py``) is imported only when a runtime
is actually built.
"""

from __future__ import annotations

import os
import sys
from collections.abc import Mapping
from dataclasses import dataclass
from importlib import import_module
from pathlib import Path
from typing import Any, Callable, Optional

from app.robots.paths import RuntimeUnavailable

INTERFACE_ENV = "DASHBOARD_UNITREE_R1_INTERFACE"
INITIALIZE_DDS_ENV = "DASHBOARD_UNITREE_R1_INITIALIZE_DDS"
WORKSPACE_ENV = "UNITREE_R1_ROOT"

DEFAULT_WORKSPACE = Path.home() / "robot_project" / "unitree_r1"


class UnitreeRuntimeUnavailable(RuntimeUnavailable):
    """The R1 runtime cannot be built here (e.g. no network interface configured)."""


def _env_bool(environ: Mapping[str, str], name: str) -> bool:
    return environ.get(name, "").strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class UnitreeR1RuntimeConfig:
    workspace: Path = DEFAULT_WORKSPACE
    # Network interface connected to the R1 (e.g. an Ethernet NIC); None = not configured.
    network_interface: Optional[str] = None
    # Whether this process initializes DDS (ChannelFactoryInitialize) for that interface.
    initialize_dds: bool = False
    audit_enabled: bool = True

    @classmethod
    def from_env(cls, environ: Mapping[str, str] | None = None) -> "UnitreeR1RuntimeConfig":
        environ = os.environ if environ is None else environ
        interface = environ.get(INTERFACE_ENV, "").strip() or None
        workspace = environ.get(WORKSPACE_ENV, "").strip()
        return cls(
            workspace=Path(workspace).expanduser() if workspace else DEFAULT_WORKSPACE,
            network_interface=interface,
            initialize_dds=_env_bool(environ, INITIALIZE_DDS_ENV),
        )

    @property
    def source_dir(self) -> Path:
        return self.workspace / "src"

    def unavailable_reason(self) -> Optional[str]:
        """Why a runtime cannot be built with this config, or None."""
        if not self.network_interface:
            return f"no network interface configured ({INTERFACE_ENV})"
        return None

    def describe(self) -> str:
        reason = self.unavailable_reason()
        if reason:
            return reason
        dds = "DDS owned by this process" if self.initialize_dds else "DDS not initialized by this process"
        return f"interface {self.network_interface}, {dds}"


def load_r1_robot_class(config: UnitreeR1RuntimeConfig) -> type:
    """Import the existing ``R1Robot`` (and with it the Unitree SDK) lazily."""
    source = str(config.source_dir)
    if source not in sys.path:
        sys.path.insert(0, source)
    return getattr(import_module("unitree_r1.robot"), "R1Robot")


class UnitreeR1RuntimeFactory:
    """Builds the existing ``R1Robot`` with its real constructor signature.

    ``config`` None reads the environment at each call, so metadata answers
    reflect the current configuration without building anything.
    ``robot_class_loader`` is injectable for tests; the tests validate the
    keywords used here against the real ``R1Robot`` signature.
    """

    def __init__(
        self,
        config: UnitreeR1RuntimeConfig | None = None,
        robot_class_loader: Callable[[UnitreeR1RuntimeConfig], type] = load_r1_robot_class,
    ) -> None:
        self._config = config
        self._loader = robot_class_loader

    def config(self) -> UnitreeR1RuntimeConfig:
        return self._config if self._config is not None else UnitreeR1RuntimeConfig.from_env()

    def __call__(self, *, enable_commands: bool) -> Any:
        config = self.config()
        reason = config.unavailable_reason()
        if reason is not None:
            raise UnitreeRuntimeUnavailable(f"Unitree R1 runtime unavailable: {reason}")
        robot_class = self._loader(config)
        return robot_class(
            network_interface=config.network_interface,
            enable_commands=bool(enable_commands),
            initialize_dds=config.initialize_dds,
            audit_enabled=config.audit_enabled,
        )
