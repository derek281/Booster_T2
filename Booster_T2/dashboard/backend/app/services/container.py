"""Wires settings, the robot registry and the attached robot's paths for one app.

Robot-neutral (Stages 07–10): the container builds the registry and the
runtime manager, has the manager load one robot's runtime (the process
runtime owner, Stage 10 policy), and wires the common services (logs, hub,
robot lookup) to the paths it returns. It imports no robot package and
constructs no robot object; which classes implement the paths is the
adapter's business.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Optional

from app.config.settings import Settings
from app.models.robots import RobotId
from app.robots.identity import RobotIdentityError, source_robot_id
from app.robots.paths import AdapterAttachError, MotionPath, RuntimeUnavailable, TelemetryPath, TeleopPath
from app.robots.registry import RobotRegistry
from app.services.health_service import HealthService
from app.services.log_service import LogService
import os

from app.services.ai_planner import MockPlanner
from pathlib import Path

from app.config.persistence import FileConfigStore
from app.services.config_service import ConfigService, MemoryConfigStore, apply_startup, collect_specs, load_persisted
from app.services.manipulation_service import ManipulationService
from app.services.motion_requests import MotionRequests
from app.services.physical_policy import BOOSTER_SDK_POLICY, PRODUCTION_POLICY, PhysicalExecutionPolicy, PhysicalExecutionService
from app.services.navigation_service import NavigationService
from app.services.faces_service import FacesService
from app.services.host_stats import HostStats
from app.services.mapping_runtime import MappingConfig, MappingRuntime
from app.services.perception_runtime import PerceptionRuntime, RuntimeConfig
from app.services.perception_service import PerceptionService
from app.services.replay_service import ReplayService
from app.services.robot_scope import RobotScope
from app.services.safety_service import SafetyService
from app.services.sensor_service import SensorService
from app.services.runtime_manager import RobotRuntimeManager
from app.services.task_service import TaskService
from app.services.telemetry_hub import TelemetryHub


@dataclass
class Services:
    settings: Settings
    logs: LogService
    # The robot registry (one per app): robot lookup and the active robot.
    registry: RobotRegistry
    # robot_id -> adapter -> availability -> the robot's own path.
    robots: RobotScope
    # Every motion read and request (Stage 16): robot-scoped, through `robots`.
    motion_requests: MotionRequests
    # The physical execution policy gate (Stage 22).
    physical: PhysicalExecutionService
    # Robot-neutral sensor snapshots (Stage 23), through `robots`.
    sensors: SensorService
    # Robot-neutral safety status (Stage 24): observation and policy presentation only.
    safety: SafetyService
    # Robot-neutral perception outputs (Stage 25): display only, no perception stack.
    perception: PerceptionService
    # The dashboard's own perception functions (Perception page): only those switched on run, in a worker process.
    perception_runtime: PerceptionRuntime
    # Known people of face recognition (Face Recognition tab); the worker saves unknown faces into the same database.
    faces: FacesService
    # Robot-scoped navigation state and commands (Stage 26), through the guard and physical policy.
    navigation: NavigationService
    # The dashboard's own RTAB-Map mapping (Navigation page): runs only while the page maps.
    mapping: MappingRuntime
    # Robot-scoped manipulation state and requests (Stage 27), through the robot's motion path.
    manipulation: ManipulationService
    # AI task orchestration (Stage 28): plans validated against common catalogs, run through the services above.
    tasks: TaskService
    # Recorded-session replay (Stage 29): files only, isolated from every live store and command path.
    replay: ReplayService
    # Robot-neutral configuration schema and validated changes (Stage 31).
    config: ConfigService
    # Robot whose runtime this backend attached (legacy routes serve it).
    feed_robot_id: RobotId
    # Owner of every runtime lifecycle and of selection switching (Stage 10);
    # the app lifespan starts and stops the owned runtime through it.
    runtime_manager: RobotRuntimeManager
    # Robot-neutral health built on the manager (Stage 11).
    health: HealthService
    # Paths the hub streams. Routes reach robot paths only through `robots`.
    status: TelemetryPath
    teleop: Optional[TeleopPath]
    motions: Optional[MotionPath]
    hub: TelemetryHub
    # Backend process start (monotonic), for /api/health uptime.
    started: float = field(default_factory=time.monotonic)

    @property
    def uptime_s(self) -> float:
        return time.monotonic() - self.started


def build_services(
    settings: Settings,
    feed: Any = None,
    registry: RobotRegistry | None = None,
    physical_policy: Optional[PhysicalExecutionPolicy] = None,
) -> Services:
    """Build one app's services and attach exactly one robot.

    ``feed`` injects a data source (tests); it must declare its robot
    (``robot_id``), and that robot's adapter attaches it. Otherwise the
    registry's default robot attaches its own runtime.
    """
    registry = registry if registry is not None else RobotRegistry()
    # Stage 32: persisted configuration (the dashboard's own data directory, never a robot project),
    # applied before anything reads the settings; environment variables keep precedence.
    specs = collect_specs(registry)
    store = (FileConfigStore(Path(settings.data_dir) / "config", tuple(Path(d.workspace) for d in registry.list()))
             if settings.data_dir else MemoryConfigStore())
    persisted, config_issues = load_persisted(store, specs, settings)
    settings, startup_keys = apply_startup(settings, specs, persisted, os.environ)
    logs = LogService(settings.log_buffer_size)
    attached_id = source_robot_id(feed, "injected feed") if feed is not None else registry.default_robot_id
    owner = registry.adapter(attached_id)
    if owner is None:
        raise RobotIdentityError(f"no adapter registered for {attached_id}")
    # ROS Booster SDK runtime enables its own policy; mock/unconfigured feeds retain denial.
    policy = physical_policy or PRODUCTION_POLICY
    if physical_policy is None and not settings.mock_mode and not settings.monitoring_only and (feed is None or hasattr(feed, "motion_rpc")):
        # The user's ROS launcher enables the Booster SDK action path only.
        # Unitree remains governed by its existing acceptance policy.
        policy = BOOSTER_SDK_POLICY
    manager = RobotRuntimeManager(registry, settings, logs, policy)
    # The manager hands itself to the adapter as the command guard's
    # active-robot source, so commands also pass its lifecycle check.
    paths = manager.load(owner.robot_id, feed=feed)
    if paths.telemetry is None or paths.runtime is None:
        raise RobotIdentityError(f"{owner.descriptor.name} attached without a telemetry path and runtime")
    # Dual-robot mock mode: other robots' simulated runtimes beside the mock owner (the manager
    # refuses anything else; a refusal is recorded and reported by health, never fatal).
    for other in registry.adapters():
        if other.robot_id != owner.robot_id and other.simulated_runtime(settings):
            try:
                manager.load(other.robot_id)
            except (RuntimeUnavailable, AdapterAttachError):
                pass
    scope = RobotScope(registry)
    health = HealthService(registry, manager)
    motion_requests = MotionRequests(scope, manager.physical)
    perception = PerceptionService(scope)
    runtime_config = RuntimeConfig.from_environment(settings.data_dir)
    if settings.profile == "simulation_ros" and os.environ.get("BOOSTER_DASHBOARD_SIM_DIR"):
        runtime_config.cart_socket = os.path.join(os.environ["BOOSTER_DASHBOARD_SIM_DIR"], "perception.sock")
    if settings.profile == "guarded_control" and os.environ.get("BOOSTER_DASHBOARD_PHYSICAL_DIR"):
        runtime_config.cart_socket = os.path.join(os.environ["BOOSTER_DASHBOARD_PHYSICAL_DIR"], "perception.sock")
    faces = FacesService(runtime_config.faces_db, runtime_config.faces_dir, logs)
    perception_runtime = PerceptionRuntime(registry, scope, logs, runtime_config, people=faces.count)
    # Compute on the Sensors page: the dashboard computer's load (robots do not report their own).
    sensors = SensorService(scope, HostStats(perception_cpu=perception_runtime.worker_cpu_percent) if settings.host_stats else None)
    navigation = NavigationService(scope, manager, manager.physical, logs)
    mapping = MappingRuntime(registry, scope, logs, MappingConfig.from_settings(settings))
    manipulation = ManipulationService(scope, motion_requests, perception, logs)
    config = ConfigService(settings, registry, health, motion_requests, store, os.environ, logs, specs=specs,
                           startup_persisted=startup_keys, issues=config_issues, initial_values=persisted)
    def co_hosted_telemetry() -> list[TelemetryPath]:
        found = []
        for rid in manager.hosted_robot_ids:
            telemetry = registry.adapter(rid).paths.telemetry if rid != owner.robot_id else None
            if telemetry is not None:
                found.append(telemetry)
        return found

    # The live stream follows the selected robot when it has a telemetry path here.
    hub = TelemetryHub(paths.telemetry, paths.teleop, logs, settings.telemetry_hz,
                       others=co_hosted_telemetry, active=lambda: registry.active().id)
    config.on_change("dashboard.telemetry_hz", hub.set_rate)
    return Services(
        settings=settings,
        logs=logs,
        registry=registry,
        robots=scope,
        motion_requests=motion_requests,
        physical=manager.physical,
        sensors=sensors,
        safety=SafetyService(scope, manager, health, manager.physical),
        perception=perception,
        perception_runtime=perception_runtime,
        faces=faces,
        navigation=navigation,
        mapping=mapping,
        manipulation=manipulation,
        replay=ReplayService(registry, settings.data_dir, logs),
        tasks=TaskService(scope, health, sensors, perception, navigation, manipulation, motion_requests, MockPlanner(), logs=logs),
        feed_robot_id=owner.robot_id,
        runtime_manager=manager,
        health=health,
        status=paths.telemetry,
        teleop=paths.teleop,
        motions=paths.motions,
        hub=hub,
        config=config,
    )
