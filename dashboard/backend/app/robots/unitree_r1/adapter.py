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
  hook, and is never called. The runtime manager (Stage 10) loads the runtime
  with ``load_runtime()`` and starts only state reception
  (``lifecycle.UnitreeStateReception`` -> ``start_state_reader()``), and only
  when this process owns DDS. There is no shutdown: once DDS is initialized or
  the reader started, ``release_runtime()`` refuses (``RuntimeNotReleasable``).

Stage 19: Unitree is selectable (``available``) for its motions path, which
exists without a runtime (``bind``): catalog, status and dry runs; simulated
commands run the real ``R1CommandManager`` chain with a simulated RPC
(``motions.py``, ``simulation.py``). Physical commands stay disabled. Every
other capability is still integration pending; ``attach()`` still refuses
(no telemetry path), so a Booster-owned process never runs the Unitree
runtime and the Stage 10 guard refuses Unitree commands there.
"""

from __future__ import annotations

import threading
from types import MappingProxyType
from typing import Any, Optional

from app.models.robot_api import RobotRuntimeStatus
from app.models.runtime import RuntimeEvidence
from app.models.robots import (
    RobotDescriptor,
)
from app.robots.base import RobotAdapter
from app.robots.capabilities import summary_from_support
from app.robots.paths import NO_PATHS, AdapterAttachError, AdapterContext, RobotPaths, RuntimeNotReleasable
from app.robots.unitree_r1.lifecycle import NO_SHUTDOWN_DETAIL, UnitreeStateReception, unitree_evidence
from app.robots.unitree_r1.motions import UnitreeMotionPath
from app.robots.unitree_r1.runtime import UnitreeR1RuntimeFactory
from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig


# The R1 runtime implements these areas; the dashboard does not use them yet.
UNITREE_R1_SUPPORT = MappingProxyType({
    "telemetry": "integration_pending",
    "teleop": "integration_pending",
    # Implemented through R1CommandManager (simulation tested); hardware test later.
    "motions": "test_later",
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
        simulation: Optional[UnitreeSimulationConfig] = None,
        simulated_rpc: Optional[SimulatedR1Rpc] = None,
    ) -> None:
        self._simulation = simulation
        self._simulated_rpc = simulated_rpc
        # The motions path (Stage 19), built by bind() once the command guard exists.
        self._motions: Optional[UnitreeMotionPath] = None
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

            # Selectable for its motions path (Stage 19); other capabilities are pending.
            integration_state="available",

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

    def bind(self, context: AdapterContext) -> None:
        """Build the motions path: it needs the command guard, not a runtime."""
        self._motions = UnitreeMotionPath(
            guard=context.active,
            source_dir=lambda: str(self._runtime_factory.config().source_dir),
            logs=context.logs,
            simulation=self._simulation,
            rpc=self._simulated_rpc,
        )
        self._paths = RobotPaths(motions=self._motions, runtime=self._paths.runtime)

    @property
    def motions(self) -> Optional[UnitreeMotionPath]:
        return self._motions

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

    def _holds_process_resources(self) -> bool:
        """DDS initialized by this runtime's constructor, or the reader started."""
        runtime = self._runtime
        if runtime is None:
            return False
        return bool(getattr(runtime, "initialize_dds", False) or getattr(runtime, "state_started", False))

    def runtime_status(self) -> RobotRuntimeStatus:
        """Typed status from adapter state and configuration only; never constructs R1Robot."""
        loaded = self.runtime_loaded
        config = self._runtime_factory.config()
        held = self._holds_process_resources()
        return RobotRuntimeStatus(
            loaded=loaded,
            attached=False,
            physical_commands_enabled=self.command_execution_enabled,
            detail=(
                f"R1Robot runtime loaded ({config.describe()})"
                if loaded
                else f"R1Robot runtime not loaded (lazy; {config.describe()})"
            ),
            releasable=not held,
            release_detail=NO_SHUTDOWN_DETAIL if held else None,
            unavailable_reason=None if loaded else config.unavailable_reason(),
        )

    # ---- lifecycle (Stage 10; driven by RobotRuntimeManager only) ----------

    def load_runtime(self, context: AdapterContext) -> RobotPaths:
        """Build R1Robot once (factory, real signature) and expose state reception.

        No dashboard data or command path: telemetry, teleop and motions stay
        None (integration pending). ``paths.runtime`` starts state reception only.

        An injected data source (``context.feed``) asks for dashboard paths,
        which Unitree does not have: refused like ``attach()``, before any
        R1Robot is built.
        """
        if context.feed is not None:
            return self.attach(context)
        runtime = self.get_runtime()
        self._paths = RobotPaths(motions=self._motions, runtime=UnitreeStateReception(runtime, self._runtime_factory.config()))
        return self._paths

    def release_runtime(self) -> None:
        """Drop an R1Robot that holds no DDS resources; refuse otherwise (G18)."""
        with self._runtime_lock:
            if self._runtime is None:
                return
            if self._holds_process_resources():
                raise RuntimeNotReleasable(NO_SHUTDOWN_DETAIL)
            self._runtime = None
            self._paths = RobotPaths(motions=self._motions) if self._motions is not None else NO_PATHS

    def runtime_evidence(self) -> RuntimeEvidence:
        """From the loaded runtime's own stream health, or configuration; never builds R1Robot."""
        return unitree_evidence(
            self._runtime,
            self._runtime_factory.config(),
            integration_pending=self.descriptor.integration_state == "integration_pending",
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
