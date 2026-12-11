"""Aggregates all REST routers under /api. New modules add a router here.

Every /api error response has the common body ``{"detail": ApiErrorBody}``
(Stage 06, ``app.api.errors``); OpenAPI documents it for every route.
"""

from fastapi import APIRouter

from app.api import ai, config, faces, health, logs, motions, replay, robot_scoped, robots, simulation, status, teleop
from app.api.errors import ERROR_RESPONSES

api_router = APIRouter(prefix="/api", responses=ERROR_RESPONSES)
for module in (health, status, teleop, motions, logs, config, ai, replay, faces, simulation):
    api_router.include_router(module.router)

# Multi-robot registry, then the canonical robot-scoped routes. The registry's
# static paths (/robots/active) are registered before /robots/{robot_id}.
api_router.include_router(robots.router)
api_router.include_router(robot_scoped.router)
