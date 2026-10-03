"""Unitree R1 common-dashboard adapter.

This adapter is the boundary between the shared browser dashboard and the
already-developed Unitree R1 application runtime.

Approved command path:

    common dashboard
        -> UnitreeR1Adapter
        -> existing R1Robot
        -> existing R1CommandManager
        -> existing R1AuditedLocoClient
        -> existing R1LocoClient
        -> official Unitree high-level SDK
        -> Unitree factory controller

Important:

* No Unitree SDK is imported directly by the common dashboard adapter.
* No custom motion controller is implemented here.
* No custom gait controller is implemented here.
* No direct joint command path is implemented here.
* No LowCmd path is implemented here.
* Runtime creation is lazy.
* Command execution is disabled by default.
"""

from __future__ import annotations

from importlib import import_module
from pathlib import Path
import sys
from typing import Any, Callable

from app.models.robots import (
    RobotCapabilitySummary,
    RobotDescriptor,
)
from app.robots.base import RobotAdapter


UNITREE_R1_WORKSPACE = Path(
    "/home/member1/robot_project/unitree_r1"
)

UNITREE_R1_SOURCE = (
    UNITREE_R1_WORKSPACE
    / "src"
)


class UnitreeR1Adapter(RobotAdapter):
    """Shared-dashboard boundary for the Unitree R1 runtime."""

    def __init__(
        self,
        *,
        runtime_factory: Callable[..., Any] | None = None,
        command_execution_enabled: bool = False,
    ) -> None:
        self._runtime_factory = runtime_factory
        self._runtime = None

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
            workspace=str(
                UNITREE_R1_WORKSPACE
            ),
            adapter="UnitreeR1Adapter",

            # Keep selection disabled during Section 36B.
            #
            # The runtime boundary is implemented here, but activation in the
            # shared selector/API is a separate integration step.
            integration_state="integration_pending",

            capabilities=RobotCapabilitySummary(
                telemetry=True,
                teleop=True,
                motions=True,
                sensors=True,
                perception=False,
                navigation=False,
                manipulation=False,
                audio=False,
                ai=False,
            ),
        )

    @property
    def command_execution_enabled(self) -> bool:
        return self._command_execution_enabled

    @property
    def runtime_loaded(self) -> bool:
        return self._runtime is not None

    def _load_runtime_factory(
        self,
    ) -> Callable[..., Any]:
        """Resolve the existing Unitree R1 facade lazily.

        Import resolution happens only when the runtime is explicitly needed.
        Dashboard startup and robot-registry enumeration therefore do not
        initialize Unitree DDS/SDK resources.
        """

        if self._runtime_factory is not None:
            return self._runtime_factory

        source_path = str(
            UNITREE_R1_SOURCE
        )

        if source_path not in sys.path:
            sys.path.insert(
                0,
                source_path,
            )

        module = import_module(
            "unitree_r1.robot"
        )

        runtime_class = getattr(
            module,
            "R1Robot",
        )

        self._runtime_factory = runtime_class

        return runtime_class

    def get_runtime(
        self,
    ) -> Any:
        """Return the existing R1Robot facade, creating it lazily."""

        if self._runtime is None:
            runtime_factory = (
                self._load_runtime_factory()
            )

            # Known gap G1 (Stage 01 doc, section 14): the real R1Robot also
            # requires network_interface and initializes DDS by default, so
            # this call only works with injected fakes until Stage 09.
            self._runtime = runtime_factory(
                enable_commands=(
                    self._command_execution_enabled
                )
            )

        return self._runtime

    def get_runtime_status(
        self,
    ) -> dict[str, Any]:
        """Return dashboard-facing Unitree adapter status.

        This method deliberately does not instantiate R1Robot just to answer
        registry/status requests.
        """

        status: dict[str, Any] = {
            "robot_id": "unitree_r1",
            "adapter": "UnitreeR1Adapter",
            "runtime_boundary": "R1Robot",
            "runtime_loaded": self.runtime_loaded,
            "command_execution_enabled": (
                self.command_execution_enabled
            ),
            "hardware_tested": False,
            "physical_execution": "test_later",
        }

        if not self.runtime_loaded:
            status["runtime_status"] = (
                "not_loaded"
            )
            return status

        runtime = self._runtime

        get_system_status = getattr(
            runtime,
            "get_system_status",
            None,
        )

        if callable(
            get_system_status
        ):
            status["runtime_status"] = (
                "loaded"
            )
            status["system"] = (
                get_system_status()
            )
        else:
            status["runtime_status"] = (
                "loaded"
            )

        return status

    def execute_command(
        self,
        command: str,
        **kwargs: Any,
    ) -> Any:
        """Dispatch through the existing R1CommandManager.

        There is intentionally no SDK call in this method.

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

        if command_manager is None:
            raise RuntimeError(
                "Unitree R1 runtime does not expose "
                "R1CommandManager through runtime.command"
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
                "Unitree R1 command manager does not expose "
                "the expected execute() dispatcher"
            )

        return execute(
            command,
            **kwargs,
        )
