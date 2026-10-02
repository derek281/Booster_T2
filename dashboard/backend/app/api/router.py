"""Aggregates all REST routers under /api. New modules add a router here."""

from fastapi import APIRouter

from app.api import ai, config, health, logs, motions, status, teleop

api_router = APIRouter(prefix="/api")
for module in (health, status, teleop, motions, logs, config, ai):
    api_router.include_router(module.router)
