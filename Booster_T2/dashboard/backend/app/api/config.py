from __future__ import annotations

import os
import socket

from fastapi import APIRouter, Depends

from app import __version__
from app.api.deps import get_services
from app.models.api import (
    DashboardConfig,
    ExecutionConfig,
    NetworkConfig,
    RobotTopicConfig,
    SystemIdentity,
    TeleopDefaultsModel,
    TopicConfig,
)
from app.models.config import (
    ConfigChangeResult,
    ConfigExport,
    ConfigImportApply,
    ConfigImportPreview,
    ConfigImportRequest,
    ConfigPatch,
    ConfigRollback,
    ConfigView,
)
from app.models.status import LocomotionLimitsModel
from app.services.container import Services

router = APIRouter(tags=["config"])


@router.get("/config", response_model=DashboardConfig)
def config(services: Services = Depends(get_services)) -> DashboardConfig:
    """Legacy read-only view (Stage 03 / 05; mixed scope, G25). The robot-neutral model is
    ``GET /api/config/schema`` (Stage 31); limits and execution gates are never writable."""
    s = services.settings
    t = s.topics
    # Robot-specific facts come from the attached robot's adapter and paths.
    # The topic, limit and variant fields below are still the Booster feed's
    # settings (mixed scope, gap G25: split per robot in Stage 39).
    adapter = services.robots.resolve(services.feed_robot_id)
    descriptor = adapter.descriptor
    catalog = services.robots.motions(services.feed_robot_id).catalog()
    return DashboardConfig(
        version=__version__,
        # Robot of the configured feed: scopes the robot-specific fields only.
        feed_robot_id=services.status.robot_id,
        identity=SystemIdentity(
            robot_model=descriptor.name,
            robot_variant="T2 · 31 DoF",
            sdk=descriptor.manufacturer,
            # ROS_DISTRO is set when ROS 2 is sourced; Humble is the project target.
            ros_distro=f"ROS 2 {os.environ.get('ROS_DISTRO', 'humble').capitalize()}",
            workstation=socket.gethostname(),
        ),
        mode=services.status.source,
        mock_scenario=s.mock_scenario if s.mock_mode else None,
        telemetry_hz=services.config.effective("dashboard.telemetry_hz"),
        ros_domain_id=s.ros_domain_id,
        ros_namespace=s.ros_namespace,
        topics=TopicConfig(
            bridge_status=t.bridge_status,
            bridge_capabilities=t.bridge_capabilities,
            teleop_status=t.teleop_status,
            teleop_cmd_vel=t.teleop_cmd_vel,
            teleop_deadman=t.teleop_deadman,
            teleop_execute_enable=t.teleop_execute_enable,
        ),
        limits=LocomotionLimitsModel(
            vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max
        ),
        # Live-editable Booster teleop step defaults (Stage 31): the effective values.
        teleop_defaults=TeleopDefaultsModel(**{a: services.config.effective(f"{services.feed_robot_id}.teleop_defaults.{a}")
                                               for a in ("vx", "vy", "vyaw")}),
        teleop_watchdog_ms=s.teleop_watchdog_ms,
        deadman_lease_ms=s.deadman_lease_ms,
        stale_thresholds_ms={
            "bridge_status": s.bridge_stale_ms,
            "bridge_capabilities": s.capabilities_stale_ms,
            "teleop_status": s.teleop_stale_ms,
            "robot_state": s.robot_stale_ms,
            "robot_states": s.robot_states_stale_ms,
        },
        log_buffer_size=s.log_buffer_size,
        robot_topics=RobotTopicConfig(
            low_state=s.robot_topics.low_state,
            robot_states=s.robot_topics.robot_states,
            odometer=s.robot_topics.odometer,
            fall_down=s.robot_topics.fall_down,
            ai_subtitle=s.robot_topics.ai_subtitle,
        ),
        robot_summary_hz=s.robot_summary_hz,
        network=NetworkConfig(
            host=s.host,
            port=s.port,
            local_only=s.host in {"127.0.0.1", "::1", "localhost"},
            rmw_implementation=os.environ.get("RMW_IMPLEMENTATION") or None,
        ),
        execution=ExecutionConfig(
            physical_execution_enabled=adapter.runtime_status().physical_commands_enabled,
            motion_execution_path=catalog.execution.software_execution,
            detail=catalog.execution.detail,
        ),
    )


@router.get("/config/schema", response_model=ConfigView)
def config_schema(services: Services = Depends(get_services)) -> ConfigView:
    """Every configuration field by domain (dashboard, common, each robot, protected) with source and mutability."""
    return services.config.view()


@router.patch("/config/values", response_model=ConfigChangeResult)
def config_change(body: ConfigPatch, services: Services = Depends(get_services)) -> ConfigChangeResult:
    """Change editable fields from a named revision; all or nothing; protected facts are never accepted."""
    return services.config.patch(body)


@router.get("/config/export", response_model=ConfigExport)
def config_export(services: Services = Depends(get_services)) -> ConfigExport:
    """Persisted settings that are safe to move (no secret, runtime fact or safety state)."""
    return services.config.export()


@router.post("/config/import/preview", response_model=ConfigImportPreview)
def config_import_preview(body: ConfigImportRequest, services: Services = Depends(get_services)) -> ConfigImportPreview:
    """What an import would change, and what it refuses. Changes nothing."""
    return services.config.import_preview(body)


@router.post("/config/import/apply", response_model=ConfigChangeResult)
def config_import_apply(body: ConfigImportApply, services: Services = Depends(get_services)) -> ConfigChangeResult:
    """Apply a previewed import from a named revision: all or nothing."""
    return services.config.import_apply(body)


@router.post("/config/rollback", response_model=ConfigChangeResult)
def config_rollback(body: ConfigRollback, services: Services = Depends(get_services)) -> ConfigChangeResult:
    """Restore the previous persisted configuration (validated) from a named revision."""
    return services.config.rollback(body)
