"""Multi-robot dashboard endpoints."""

from fastapi import APIRouter, HTTPException

from app.models.robots import (
    ActiveRobotResponse,
    RobotDescriptor,
)
from app.robots.registry import registry


router = APIRouter(
    prefix="/robots",
    tags=["robots"],
)


@router.get(
    "",
    response_model=list[RobotDescriptor],
)
def list_robots() -> list[RobotDescriptor]:
    return registry.list()


@router.get(
    "/active",
    response_model=ActiveRobotResponse,
)
def active_robot() -> ActiveRobotResponse:
    return ActiveRobotResponse(
        robot=registry.active()
    )


@router.post(
    "/active/{robot_id}",
    response_model=ActiveRobotResponse,
)
def select_robot(
    robot_id: str,
) -> ActiveRobotResponse:

    try:
        selected = registry.select(
            robot_id
        )

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail=f"Unknown robot: {robot_id}",
        )

    except RuntimeError as exc:
        raise HTTPException(
            status_code=409,
            detail=str(exc),
        )

    return ActiveRobotResponse(
        robot=selected
    )
