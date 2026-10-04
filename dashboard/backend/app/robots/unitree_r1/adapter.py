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
(``motions.py``, ``simulation.py``). Physical commands stay disabled.
Stage 23: sensors are read from a loaded runtime's state reader
(``sensors.py``), never by building or starting one. Telemetry and teleop
are still integration pending; ``attach()`` still refuses
(no telemetry path), so a Booster-owned process never runs the Unitree
runtime and the Stage 10 guard refuses Unitree commands there.
Stage 27: manipulation is integration pending: the R1 project's arm action
service is reached only through its own gates; the dashboard has no path to
it (``manipulation.py``, no catalog, no requests).
Mock mode (dual-robot dashboard): with ``DASHBOARD_MOCK_MODE`` and
``DASHBOARD_UNITREE_R1_MOCK`` the runtime manager loads a simulated R1
(``mock_runtime.SimulatedR1Robot``) next to the Booster mock instead of
``R1Robot``: R1-shaped telemetry, sensors and safety facts, all labelled MOCK.
No DDS, no SDK, no robot; teleop and manipulation stay integration pending and
physical execution stays disabled. ROS mode never builds it.
"""

from __future__ import annotations

import threading
from types import MappingProxyType
from typing import Any, Optional

from app.config.schema import FieldSpec
from app.models.logs import NativeAudit
from app.models.manipulation import ManipulationSnapshot
from app.models.perception import PerceptionSnapshot
from app.models.robot_api import RobotRuntimeStatus
from app.models.runtime import RuntimeEvidence
from app.models.safety import SafetyFact
from app.models.sensors import SensorOrigin, SensorSnapshot
from app.models.robots import (
    RobotDescriptor,
)
from app.robots.base import RobotAdapter
from app.robots.capabilities import summary_from_support
from app.robots.paths import NO_PATHS, AdapterAttachError, AdapterContext, RobotPaths, RuntimeNotReleasable
from app.robots.unitree_r1.lifecycle import NO_SHUTDOWN_DETAIL, UnitreeStateReception, unitree_evidence, unitree_mock_evidence
from app.robots.unitree_r1.mock_runtime import (
    SimulatedR1Robot,
    UnitreeMockReception,
    UnitreeMockTelemetry,
    load_joint_mapping,
)
from app.models.motions import PhysicalPrerequisite
from app.robots.unitree_r1.motions import UnitreeMotionPath
from app.services.physical_policy import PhysicalFacts
from app.robots.unitree_r1.runtime import UnitreeR1RuntimeFactory
from app.robots.unitree_r1.safety import unitree_safety_facts
from app.robots.unitree_r1.sensors import unitree_sensor_snapshot
from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig


# The R1 runtime implements these areas; the dashboard does not use them yet.
UNITREE_R1_SUPPORT = MappingProxyType({
    "telemetry": "integration_pending",
    "teleop": "integration_pending",
    # Implemented through R1CommandManager (simulation tested); hardware test later.
    "motions": "test_later",
    # Stage 23: mapped from a loaded runtime's state reader (contract tested); hardware test later.
    "sensors": "test_later",
    "perception": "unsupported",
    "navigation": "unsupported",
    # Stage 27: the R1 project has an arm action service (its own gates); no dashboard path yet.
    "manipulation": "integration_pending",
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
        mock: Optional[bool] = None,
    ) -> None:
        # Mock runtime allowed (mock mode only): by default for the production adapter, not for one
        # built around an injected runtime factory (those test the real R1Robot path).
        self._mock_allowed = (runtime_factory is None) if mock is None else bool(mock)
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

            capabilities=summary_from_support({key: self.capability_support(key) for key in self.capability_map}),
        )

    # ---- mock mode ---------------------------------------------------------

    def simulated_runtime(self, settings: Any) -> bool:
        """Mock mode hosts the simulated R1 (no process resources) next to the Booster mock."""
        return self._mock_allowed and bool(settings.mock_mode) and bool(getattr(settings, "unitree_r1_mock", False))

    @property
    def mock_active(self) -> bool:
        return isinstance(self._runtime, SimulatedR1Robot)

    def capability_support(self, key: str) -> Any:
        # The mock runtime provides a (simulated) telemetry path; every other area is unchanged.
        if key == "telemetry" and self.mock_active:
            return "supported"
        return super().capability_support(key)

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
            physical=context.physical,
            physical_facts=self.physical_facts,
            physical_dispatch=self.execute_command,
            simulation=self._simulation,
            rpc=self._simulated_rpc,
        )
        self._paths = RobotPaths(motions=self._motions, runtime=self._paths.runtime)

    def physical_facts(self) -> PhysicalFacts:
        """The R1 physical side from configuration and an already-loaded runtime only (never builds one)."""
        config = self._runtime_factory.config()
        configured = config.unavailable_reason() is None and config.initialize_dds
        status: dict[str, Any] = {}
        if self._runtime is not None:
            try:
                status = dict(self._runtime.get_command_status())
            except Exception:  # noqa: BLE001 - unknown, never assumed met
                status = {}

        def known(key: str) -> Optional[bool]:
            return bool(status[key]) if key in status else None

        return PhysicalFacts(
            supports_physical=True,
            backend_configured=configured,
            backend_detail=config.unavailable_reason() or ("DDS owned by this process" if config.initialize_dds else "DDS not owned by this process"),
            robot_prerequisites=(
                PhysicalPrerequisite(key="commands_enabled", name="R1 commands enabled", ok=self.command_execution_enabled,
                                     detail="adapter command_execution_enabled (off in the registry)"),
                PhysicalPrerequisite(key="runtime_loaded", name="R1Robot runtime loaded", ok=self.runtime_loaded),
                PhysicalPrerequisite(key="initialized", name="R1 command client initialized", ok=known("initialized"),
                                     detail="from the loaded runtime" if status else "unknown: runtime not loaded"),
                PhysicalPrerequisite(key="armed", name="R1 command session armed", ok=known("armed"),
                                     detail="from the loaded runtime" if status else "unknown: runtime not loaded"),
                PhysicalPrerequisite(key="dds_owned", name="DDS owned by this process", ok=config.initialize_dds),
            ),
        )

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
        if runtime is None or self.mock_active:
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
                "Simulated R1 runtime loaded (mock mode; no DDS, no robot)"
                if self.mock_active
                else f"R1Robot runtime loaded ({config.describe()})"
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
        if self.simulated_runtime(context.settings):
            with self._runtime_lock:
                runtime = SimulatedR1Robot(load_joint_mapping(self._runtime_factory.config().workspace))
                self._runtime = runtime
                self._paths = RobotPaths(telemetry=UnitreeMockTelemetry(runtime, self.capability_support),
                                         motions=self._motions, runtime=UnitreeMockReception(runtime))
            return self._paths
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
        if self.mock_active:
            return unitree_mock_evidence(self._runtime)
        return unitree_evidence(
            self._runtime,
            self._runtime_factory.config(),
            integration_pending=self.descriptor.integration_state == "integration_pending",
        )

    def sensor_snapshot(self) -> SensorSnapshot:
        """Sensors of an already loaded runtime with a started reader (Stage 23); never builds or starts one."""
        origin = SensorOrigin.MOCK if self.mock_active else SensorOrigin.ROBOT
        return unitree_sensor_snapshot(self._runtime, self.capability_support("sensors"), origin)

    def safety_facts(self) -> list[SafetyFact]:
        """R1 session facts of an already loaded runtime (Stage 24); never builds one."""
        return unitree_safety_facts(self._runtime)

    def config_fields(self) -> list[FieldSpec]:
        """Unitree-only configuration (Stage 31): environment-owned, read from the factory config; builds nothing."""
        from app.robots.unitree_r1.config import unitree_config_fields

        return unitree_config_fields(self._runtime_factory.config)

    def native_audit(self, limit: int = 200) -> NativeAudit:
        """The R1 project's own command audit files, read-only (Stage 30); no runtime, no DDS, nothing written."""
        from app.robots.unitree_r1.audit import read_unitree_audit

        return read_unitree_audit(self._runtime_factory.config().workspace, limit)

    def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -> ManipulationSnapshot:
        """R1 arm actions: integration pending (Stage 27); touches no runtime, DDS or arm action gate."""
        from app.robots.unitree_r1.manipulation import unitree_manipulation_snapshot

        return unitree_manipulation_snapshot(self.capability_support("manipulation"),
                                             perception if perception is not None else self.perception_snapshot())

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
