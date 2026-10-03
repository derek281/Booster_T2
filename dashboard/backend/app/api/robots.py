"""Multi-robot registry endpoints (global: about the registry, not one robot's data).

Robot lookups go through ``services.robots`` (``RobotScope``). Nothing here
creates a robot runtime.
"""

from fastapi import APIRouter, Depends

from app.api.deps import get_services
from app.models.robots import (
    ActiveRobotResponse,
    RobotDescriptor,
)
from app.services.container import Services


router = APIRouter(
    prefix="/robots",
    tags=["robots"],
)


@router.get(
    "",
    response_model=list[RobotDescriptor],
)
def list_robots(services: Services = Depends(get_services)) -> list[RobotDescriptor]:
    return services.registry.list()


@router.get(
    "/active",
    response_model=ActiveRobotResponse,
)
def active_robot(services: Services = Depends(get_services)) -> ActiveRobotResponse:
    return ActiveRobotResponse(
        robot=services.registry.active()
    )


@router.post(
    "/active/{robot_id}",
    response_model=ActiveRobotResponse,
)
def select_robot(
    robot_id: str,
    services: Services = Depends(get_services),
) -> ActiveRobotResponse:
    """Change the active robot (selection metadata only).

    404 ROBOT_NOT_FOUND, or 409 ROBOT_INTEGRATION_PENDING / 503
    ROBOT_UNAVAILABLE for a robot that cannot be selected. The previous
    active robot stays on any error.
    """
    problem = services.robots.integration_problem(services.robots.descriptor(robot_id))
    if problem is not None:
        raise problem
    selected = services.registry.select(
        robot_id
    )

    return ActiveRobotResponse(
        robot=selected
    )


@router.get(
    "/{robot_id}",
    response_model=RobotDescriptor,
)
def robot(
    robot_id: str,
    services: Services = Depends(get_services),
) -> RobotDescriptor:
    """One registered robot's descriptor (``active`` = the selected robot)."""
    return services.robots.descriptor(robot_id, allow_active=True)
