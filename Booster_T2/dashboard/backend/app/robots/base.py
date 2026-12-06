"""Robot adapter contract (normalized in Stage 07).

The dashboard frontend and common services depend on this layer, not on a
robot's runtime, transport or vendor SDK. The adapter is the one authority
for its robot's:

* identity        ``descriptor``, ``robot_id``, ``selectable``
* capabilities    ``capability_support()``, ``capabilities()``
* paths           ``attach()``, ``paths``, ``availability()``
* status          ``runtime_status()``, ``data_source``, ``execution_mode``
* lifecycle       ``load_runtime()``, ``release_runtime()``, ``runtime_evidence()``
                  (Stage 10; driven only by ``RobotRuntimeManager``)
* sensors         ``sensor_snapshot()`` (Stage 23): the robot's sensors in the
                  common model
* safety          ``safety_facts()`` (Stage 24): safety-related state the robot
                  or its application reports (observation only)
* perception      ``perception_snapshot()`` (Stage 25): outputs of the robot's own
                  perception system in the common model
* navigation      ``navigation_snapshot()`` (Stage 26): navigation state; commands
                  go through ``paths.navigation`` and the common NavigationService
* manipulation    ``manipulation_snapshot()`` (Stage 27): the robot's manipulation
                  catalog and state; requests go through its motion path
* replay          ``replay_sources()`` (Stage 29): where the robot's own recordings
                  are (read-only roots); never a runtime
* audit           ``native_audit()`` (Stage 30): the robot project's own command audit,
                  normalized read-only; never a runtime
* configuration   ``config_fields()`` (Stage 31): the robot's own settings (never common);
                  reading them never builds a runtime

Identity, capability, availability, status, evidence, sensor, safety, perception, navigation and manipulation
queries never create
a robot runtime, connect, or open a transport. Only ``attach()`` /
``load_runtime()`` may do that, and only the runtime manager calls them, for
the one robot whose runtime this process owns.

There is no generic command dispatcher here: commands go through the typed
paths (``app.robots.paths``) into the robot's existing command authority.

The locked architecture, command paths and safety rules for adapters are in
docs/stage01_dashboard_architecture.md (sections 5-7); the contract is
documented in docs/stage07_robot_adapter_framework.md.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from typing import Any, ClassVar, Optional

from app.models.audio import AudioStatus, AudioStreamState
from app.models.cameras import CameraList
from app.models.common import ErrorCode, ExecutionMode, execution_mode_for
from app.models.robot_api import RobotCapabilityEntry, RobotPathStatus, RobotRuntimeStatus
from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotDescriptor, RobotId
from app.models.runtime import ConnectionState, RuntimeEvidence
from app.config.schema import FieldSpec
from app.models.logs import NativeAudit
from app.models.manipulation import ManipulationSnapshot
from app.models.navigation import NavigationSnapshot
from app.models.perception import PerceptionSnapshot
from app.models.safety import SafetyFact, unknown_fact
from app.models.sensors import SensorSnapshot
from app.models.status import DataSource
from app.robots.capabilities import capability_support, check_key, integration_block
from app.replay.source import ReplaySource
from app.robots.manipulation import no_manipulation_snapshot
from app.robots.navigation import no_navigation_snapshot
from app.robots.perception import placeholder_perception
from app.robots.sensors import placeholder_snapshot
from app.robots.paths import (
    NO_PATHS,
    AdapterAttachError,
    AdapterContext,
    PathKey,
    RobotPaths,
    RuntimeNotReleasable,
)


class RobotAdapter(ABC):
    # Support state per capability area, declared by the concrete adapter.
    # None: derived from the descriptor (bools + integration state).
    capability_map: ClassVar[Optional[Mapping[str, CapabilitySupport]]] = None

    # Paths bound by attach(); none until then.
    _paths: RobotPaths = NO_PATHS

    # ---- identity ----------------------------------------------------------

    @property
    @abstractmethod
    def descriptor(self) -> RobotDescriptor:
        raise NotImplementedError

    @property
    def robot_id(self) -> RobotId:
        return self.descriptor.id

    @property
    def selectable(self) -> bool:
        return self.descriptor.selectable

    # ---- capabilities ------------------------------------------------------

    def capability_support(self, key: str) -> CapabilitySupport:
        if self.capability_map is None:
            return capability_support(self.descriptor, key)
        check_key(key)
        return self.capability_map[key]

    def capabilities(self) -> list[RobotCapabilityEntry]:
        return [RobotCapabilityEntry(key=key, support=self.capability_support(key)) for key in CAPABILITY_KEYS]

    # ---- paths -------------------------------------------------------------

    @property
    def paths(self) -> RobotPaths:
        return self._paths

    def bind(self, context: AdapterContext) -> None:
        """Receive the command guard and services before any runtime exists (Stage 19).

        Called once per adapter by the runtime manager. A robot whose paths need
        no runtime of their own (e.g. a motions path that can be read and
        simulated without one) builds them here. Default: nothing.
        """

    def attach(self, context: AdapterContext) -> RobotPaths:
        """Bind this robot's runtime and paths in this backend process.

        The default refuses: an adapter without a dashboard runtime has no
        paths, and every path request for it is answered as unavailable.
        """
        raise AdapterAttachError(f"{self.descriptor.name} has no dashboard runtime to attach")

    def availability(self, key: PathKey) -> RobotPathStatus:
        """Whether this robot can serve ``key`` now, and the error if not.

        Order: capability support, integration state, path present, path
        identity. A path of another robot is never reported as available.
        """
        descriptor = self.descriptor

        def blocked(code: ErrorCode, detail: str) -> RobotPathStatus:
            return RobotPathStatus(key=key, available=False, detail=detail, error_code=code)

        support = self.capability_support(key)
        if support == "unsupported":
            return blocked(ErrorCode.CAPABILITY_UNSUPPORTED, f"{descriptor.name} does not support {key}")
        block = integration_block(descriptor)
        if block is not None:
            return blocked(*block)
        if support == "integration_pending":
            return blocked(
                ErrorCode.ROBOT_INTEGRATION_PENDING,
                f"{descriptor.name}: {key} integration is pending",
            )
        path = self._paths.get(key)
        if path is None:
            return blocked(ErrorCode.CAPABILITY_UNAVAILABLE, f"This backend has no {key} path for {descriptor.name}")
        served = getattr(path, "robot_id", None)
        if served != self.robot_id:
            return blocked(
                ErrorCode.CAPABILITY_UNAVAILABLE,
                f"The {key} path bound to {descriptor.name} serves {served!r}; refused",
            )
        source = self.data_source
        return RobotPathStatus(key=key, available=True, detail=f"{source.value} {key} path" if source else f"{key} path")

    # ---- status ------------------------------------------------------------

    @property
    def data_source(self) -> Optional[DataSource]:
        """Source of this robot's data in this backend, None without one."""
        telemetry = self._paths.telemetry
        return telemetry.source if telemetry is not None else None

    @property
    def execution_mode(self) -> Optional[ExecutionMode]:
        """Mode of this robot's command paths, None without one."""
        if self.data_source is None or (self._paths.teleop is None and self._paths.motions is None):
            return None
        return execution_mode_for(self.data_source)

    def runtime_status(self) -> RobotRuntimeStatus:
        attached = self._paths is not NO_PATHS
        return RobotRuntimeStatus(
            loaded=attached,
            attached=attached,
            physical_commands_enabled=False,
            detail="Dashboard paths attached" if attached else "No dashboard runtime in this backend",
            releasable=not attached,
            release_detail="Attached paths are wired into this backend; restart it to change the runtime owner"
            if attached else None,
        )

    # ---- lifecycle (Stage 10) ----------------------------------------------

    def simulated_runtime(self, settings: Any) -> bool:
        """Whether ``load_runtime`` builds a simulation holding no process resources (no
        transport, no vendor stack). Only such a runtime may share a process whose owner is
        a mock feed (dual-robot mock mode); a real runtime always owns the process alone."""
        return False

    def load_runtime(self, context: AdapterContext) -> RobotPaths:
        """Build this robot's runtime in this process; returns its paths.

        Default: ``attach()``. An adapter whose runtime exists without
        dashboard paths overrides it. The returned ``paths.runtime`` (if any)
        is what the manager starts and stops.
        """
        return self.attach(context)

    def release_runtime(self) -> None:
        """Give the runtime up inside this process (after it was stopped).

        Raises ``RuntimeNotReleasable`` when that is impossible; the default
        refuses once paths are attached, because the backend's services are
        bound to them.
        """
        if self._paths is not NO_PATHS:
            raise RuntimeNotReleasable(self.runtime_status().release_detail or "runtime cannot be released")

    def runtime_evidence(self) -> RuntimeEvidence:
        """What this robot's runtime shows now; never creates or connects one."""
        return RuntimeEvidence(connection=ConnectionState.OFFLINE, detail="No runtime in this backend process")

    # ---- sensors (Stage 23) --------------------------------------------------

    def sensor_snapshot(self) -> SensorSnapshot:
        """This robot's sensors in the common model; never creates, connects or starts a runtime.

        Default: no sensor source; every group says why (unsupported, integration
        pending or not reported). Adapters with sensor data override it.
        """
        support = self.capability_support("sensors")
        detail = {
            "unsupported": f"{self.descriptor.name} has no sensors capability in the dashboard",
            "integration_pending": f"{self.descriptor.name}: sensor integration is pending",
        }.get(support, f"{self.descriptor.name} reports no sensor data to the dashboard")
        return placeholder_snapshot(self.robot_id, support, detail)

    # ---- safety (Stage 24) ---------------------------------------------------

    def safety_facts(self) -> list[SafetyFact]:
        """Safety-related state the robot or its application reports; observation only.

        Never creates, connects or starts a runtime. Default: nothing is reported,
        which is UNKNOWN (never "OK").
        """
        return [unknown_fact("robot_safety_state", "Robot-reported safety state",
                             f"{self.descriptor.name} reports no safety state to the dashboard")]

    # ---- perception (Stage 25) --------------------------------------------------

    def perception_snapshot(self) -> PerceptionSnapshot:
        """Outputs of the robot's own perception system; never creates, connects or starts anything.

        Default: no perception source; every section says why. A robot claims
        perception data only when a source actually exists.
        """
        support = self.capability_support("perception")
        detail = {
            "unsupported": f"{self.descriptor.name} has no perception capability in the dashboard",
            "integration_pending": f"{self.descriptor.name}: perception integration is pending",
        }.get(support, f"{self.descriptor.name} publishes no perception outputs to the dashboard")
        return placeholder_perception(self.robot_id, support, {}, detail=detail)

    # ---- navigation (Stage 26) -------------------------------------------------

    def navigation_snapshot(self) -> NavigationSnapshot:
        """Navigation state; never creates, connects or starts anything.

        With an available navigation path: that path's snapshot. Otherwise the
        robot has no navigation interface here: no goal, no navigation stop.
        """
        if self.availability("navigation").available and self._paths.navigation is not None:
            return self._paths.navigation.snapshot()
        support = self.capability_support("navigation")
        detail = {
            "unsupported": f"{self.descriptor.name} has no navigation interface in the dashboard",
            "integration_pending": f"{self.descriptor.name}: navigation integration is pending",
        }.get(support, f"{self.descriptor.name}: no navigation interface reachable in this backend")
        return no_navigation_snapshot(self.robot_id, support, detail)

    # ---- manipulation (Stage 27) ----------------------------------------------

    def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -> ManipulationSnapshot:
        """Manipulation catalog and state; never creates, connects or starts anything.

        ``perception`` is this robot's common perception snapshot (object
        targets); None = read it from ``perception_snapshot()``. Default: the
        dashboard does not use this robot's manipulation; no actions, no requests.
        """
        support = self.capability_support("manipulation")
        detail = {
            "unsupported": f"{self.descriptor.name} has no manipulation interface in the dashboard",
            "integration_pending": f"{self.descriptor.name}: manipulation integration is pending",
        }.get(support, f"{self.descriptor.name}: no manipulation path in this backend")
        return no_manipulation_snapshot(self.robot_id, support, detail,
                                        perception if perception is not None else self.perception_snapshot())

    # ---- replay (Stage 29) -------------------------------------------------------

    def replay_sources(self) -> list[ReplaySource]:
        """Directories of this robot's own recordings (read-only); default: none. Never a runtime."""
        return []

    # ---- native audit (Stage 30) ---------------------------------------------------

    def native_audit(self, limit: int = 200) -> NativeAudit:
        """The robot project's own audit records, read-only; default: none (commands are in the dashboard log)."""
        return NativeAudit(robot_id=self.robot_id, available=False,
                           detail=f"{self.descriptor.name} has no native audit outside the dashboard log")

    # ---- cameras (Teleop camera panels) -------------------------------------------------

    def camera_streams(self) -> CameraList:
        """This robot's camera streams and their state; default: none reach the dashboard. Never starts anything."""
        return CameraList(robot_id=self.robot_id, available=False,
                          detail=f"{self.descriptor.name}: no camera images reach the dashboard")

    def camera_frame(self, key: str) -> Any:
        """The latest frame of one stream as the robot sent it (``CameraFrame``), or None; default: none."""
        return None

    # ---- microphone (Sensors page) ----------------------------------------------------------

    def audio_status(self, monitor: bool = False) -> AudioStatus:
        """This robot's microphone stream and level; ``monitor`` holds a capture session open while it is read.

        Default: no microphone reaches the dashboard.
        """
        return AudioStatus(robot_id=self.robot_id, available=False, state=AudioStreamState.UNAVAILABLE,
                           detail=f"{self.descriptor.name}: no microphone stream reaches the dashboard")

    def audio_source(self) -> Any:
        """The live microphone store (``AudioStore``: lease, chunks, format) for listeners, or None; default: none."""
        return None

    # ---- RTAB-Map mapping (Navigation page) -------------------------------------------------

    def mapping_source(self) -> Any:
        """The live mapping store (``MappingStore``: the graph's camera / IMU topics, RTAB-Map's status
        and grid), or None when this robot cannot be mapped here; default: none."""
        return None

    def mapping_detail(self) -> str:
        """Why ``mapping_source`` is None."""
        return f"{self.descriptor.name}: mapping (RTAB-Map) is set up for the Booster T2's head camera and IMU only"

    # ---- configuration (Stage 31) ------------------------------------------------------

    def config_fields(self) -> list[FieldSpec]:
        """This robot's own configuration fields; default: none. Reading never builds a runtime."""
        return []
