"""Unitree R1 common-dashboard adapter.

This adapter is the boundary between the shared browser dashboard and the
already-developed Unitree R1 application runtime (``~/robot_project/unitree_r1``).

Command chain (verified against the real source in Stage 09):

    UnitreeR1Adapter.execute_command(name, **kwargs)
        -> R1Robot                      (runtime.py factory, real signature)
        -> R1Robot.command              R1CommandManager.execute(): the single
                                        application-level command authority
        -> R1CommandManager.client      R1AuditedLocoClient (audit record per command)
        -> R1LocoClient                 execution gate: enable_commands ∧ initialized ∧ armed
        -> unitree_sdk2py LocoClient    official high-level RPC
        -> Unitree factory controller

Rules:

* No Unitree SDK is imported by the dashboard; ``R1Robot`` imports it.
* No custom motion, gait or balance controller, no joint or LowCmd path, no
  second dispatcher: commands go to ``R1Robot.command.execute``.
* Runtime creation is lazy and happens once (``get_runtime``). Identity,
  capability and status queries never construct ``R1Robot``.
* Command execution is disabled by default and cannot be enabled from the
  environment. A disabled command is refused before any runtime exists.
* ``R1Robot.start()`` is a robot command (locomotion start), not a lifecycle
  hook, and the runtime has no shutdown; it is therefore never handed to the
  app lifespan as a ``RuntimeHandle``.

Unitree stays ``integration_pending``: ``attach()`` refuses, so no Unitree
dashboard path exists and every Unitree data or command request is answered
as integration pending.
"""

from __future__ import annotations

import threading
from types import MappingProxyType
from typing import Any, Optional

from app.models.robot_api import RobotRuntimeStatus
from app.models.robots import (
    RobotDescriptor,
)
from app.robots.base import RobotAdapter
from app.robots.capabilities import summary_from_support
from app.robots.paths import AdapterAttachError, AdapterContext, RobotPaths
from app.robots.unitree_r1.runtime import UnitreeR1RuntimeFactory


# The R1 runtime implements these areas; the dashboard does not use them yet.
UNITREE_R1_SUPPORT = MappingProxyType({
    "telemetry": "integration_pending",
    "teleop": "integration_pending",
    "motions": "integration_pending",
    "sensors": "integration_pending",
    "perception": "unsupported",
    "navigation": "unsupported",
    "manipulation": "unsupported",
    "audio": "unsupported",
    "ai": "unsupported",
})


class UnitreeR1Adapter(RobotAdapter):
    """Shared-dashboard boundary for the Unitree R1 runtime."""

    capability_map = UNITREE_R1_SUPPORT

    def __init__(
        self,
        *,
        runtime_factory: Optional[UnitreeR1RuntimeFactory] = None,
        command_execution_enabled: bool = False,
    ) -> None:
        self._runtime_factory = runtime_factory if runtime_factory is not None else UnitreeR1RuntimeFactory()
        self._runtime: Any = None
        self._runtime_lock = threading.Lock()

        # Safety invariant:
        #
        # The registry creates this adapter with the default False value.
        # Merely selecting/loading the dashboard therefore cannot authorize
        # physical Unitree commands.
        self._command_execution_enabled = bool(
            command_execution_enabled
        )

    @property
    def descriptor(self) -> RobotDescriptor:
        return RobotDescriptor(
            id="unitree_r1",
            name="Unitree R1",
            manufacturer="Unitree Robotics",
            model="R1",
            workspace=str(self._runtime_factory.config().workspace),
            adapter="UnitreeR1Adapter",

            # Not selectable: the runtime boundary is implemented, but the
            # dashboard has no Unitree data or command path yet.
            integration_state="integration_pending",

            capabilities=summary_from_support(self.capability_map),
        )

    def attach(self, context: AdapterContext) -> RobotPaths:
        """Refused: Unitree has no dashboard paths, and this backend hosts one runtime.

        Never guesses a network interface and never constructs ``R1Robot``.
        """
        raise AdapterAttachError(
            "Unitree R1 cannot be attached: it has no dashboard telemetry or command paths yet, "
            "and a backend process attaches one robot runtime (Stage 01 gap G35, Stage 10)"
        )

    # ---- runtime -----------------------------------------------------------

    @property
    def command_execution_enabled(self) -> bool:
        return self._command_execution_enabled

    @property
    def runtime_loaded(self) -> bool:
        return self._runtime is not None

    def get_runtime(self) -> Any:
        """Return the existing R1Robot facade, creating it once, lazily.

        Raises ``UnitreeRuntimeUnavailable`` (and stays unloaded) when no
        network interface is configured.
        """
        with self._runtime_lock:
            if self._runtime is None:
                self._runtime = self._runtime_factory(
                    enable_commands=self._command_execution_enabled
                )
            return self._runtime

    def runtime_status(self) -> RobotRuntimeStatus:
        """Typed status from adapter state and configuration only; never constructs R1Robot."""
        loaded = self.runtime_loaded
        config = self._runtime_factory.config().describe()
        return RobotRuntimeStatus(
            loaded=loaded,
            attached=False,
            physical_commands_enabled=self.command_execution_enabled,
            detail=(
                f"R1Robot runtime loaded ({config})"
                if loaded
                else f"R1Robot runtime not loaded (lazy; {config})"
            ),
        )

    def get_runtime_status(self) -> dict[str, Any]:
        """Return dashboard-facing Unitree adapter status (dict form).

        This method deliberately does not instantiate R1Robot just to answer
        registry/status requests. The common backend uses ``runtime_status()``.
        """

        config = self._runtime_factory.config()
        status: dict[str, Any] = {
            "robot_id": "unitree_r1",
            "adapter": "UnitreeR1Adapter",
            "runtime_boundary": "R1Robot",
            "runtime_loaded": self.runtime_loaded,
            "command_execution_enabled": self.command_execution_enabled,
            "network_interface": config.network_interface,
            "initialize_dds": config.initialize_dds,
            "hardware_tested": False,
            "physical_execution": "test_later",
        }

        if not self.runtime_loaded:
            status["runtime_status"] = "not_loaded"
            return status

        status["runtime_status"] = "loaded"
        status["system"] = self._runtime.get_system_status()
        return status

    def execute_command(
        self,
        command: str,
        **kwargs: Any,
    ) -> Any:
        """Dispatch through the existing R1CommandManager (``R1Robot.command``).

        There is intentionally no SDK call and no dispatch table here.

        Commands are rejected before runtime creation unless this adapter was
        explicitly constructed with command_execution_enabled=True.
        """

        if not self.command_execution_enabled:
            raise PermissionError(
                "Unitree R1 dashboard command execution "
                "is disabled"
            )

        runtime = self.get_runtime()

        command_manager = getattr(
            runtime,
            "command",
            None,
        )

        execute = getattr(
            command_manager,
            "execute",
            None,
        )

        if not callable(
            execute
        ):
            raise RuntimeError(
                "Unitree R1 runtime does not expose "
                "R1CommandManager.execute() through runtime.command"
            )

        return execute(
            command,
            **kwargs,
        )
