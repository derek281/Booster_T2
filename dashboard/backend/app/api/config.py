from __future__ import annotations

import os
import socket

from fastapi import APIRouter, Depends

from app import __version__
from app.api.deps import get_services
from app.models.api import DashboardConfig, SystemIdentity, TeleopDefaultsModel, TopicConfig
from app.models.status import LocomotionLimitsModel
from app.services.container import Services

router = APIRouter(tags=["config"])


@router.get("/config", response_model=DashboardConfig)
def config(services: Services = Depends(get_services)) -> DashboardConfig:
    """Read-only view of backend configuration. There is no write endpoint:
    settings cannot alter limits or execution gates from the browser."""
    s = services.settings
    t = s.topics
    return DashboardConfig(
        version=__version__,
        identity=SystemIdentity(
            robot_model="Booster T2",
            robot_variant="T2 · 31 DoF",
            sdk="Booster Robotics",
            # ROS_DISTRO is set when ROS 2 is sourced; Humble is the project target.
            ros_distro=f"ROS 2 {os.environ.get('ROS_DISTRO', 'humble').capitalize()}",
            workstation=socket.gethostname(),
        ),
        mode=services.feed.source,
        mock_scenario=s.mock_scenario if s.mock_mode else None,
        telemetry_hz=s.telemetry_hz,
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
        teleop_defaults=TeleopDefaultsModel(
            vx=s.teleop_defaults.vx, vy=s.teleop_defaults.vy, vyaw=s.teleop_defaults.vyaw
        ),
        teleop_watchdog_ms=s.teleop_watchdog_ms,
        deadman_lease_ms=s.deadman_lease_ms,
        stale_thresholds_ms={
            "bridge_status": s.bridge_stale_ms,
            "bridge_capabilities": s.capabilities_stale_ms,
            "teleop_status": s.teleop_stale_ms,
        },
        log_buffer_size=s.log_buffer_size,
    )
