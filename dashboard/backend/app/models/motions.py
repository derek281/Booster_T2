"""Motions page API models."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel

from app.catalog.motion_catalog import T2Support
from app.models.robots import RobotId
from app.models.status import CapabilityState, DataSource


class MotionActionModel(BaseModel):
    id: str
    label: str
    category: str
    group: str
    description: str
    sdk_call: str
    support: T2Support
    availability: CapabilityState
    availability_detail: str
    section: str
    requirement: Optional[str] = None
    hazard: Optional[str] = None
    # Request parameter this action needs (e.g. "closure"), None when none.
    param: Optional[str] = None


class MotionCategory(BaseModel):
    key: str
    label: str
    total: int
    available: int


class MotionCatalogResponse(BaseModel):
    # Robot the catalog belongs to (the catalog owner, Stage 05).
    robot_id: RobotId
    categories: list[MotionCategory]
    actions: list[MotionActionModel]
    execution_path: bool
    execution_path_detail: str


class MotionMode(str, Enum):
    DRY_RUN = "dry_run"
    EXECUTE = "execute"


class MotionRequestBody(BaseModel):
    mode: MotionMode = MotionMode.DRY_RUN
    # Hand closure for actions with param "closure": 0 = open, 1 = closed.
    closure: Optional[float] = None


class MotionResult(str, Enum):
    DRY_RUN_OK = "DRY_RUN_OK"
    REJECTED = "REJECTED"


class MotionCheck(BaseModel):
    name: str
    # True = pass, False = fail, None = information only
    ok: Optional[bool]
    detail: str
    blocking: bool = False


class MotionRequestRecord(BaseModel):
    # Robot whose command path validated the request (Stage 05).
    robot_id: RobotId
    seq: int
    timestamp: float
    action_id: str
    label: str
    category: str
    mode: MotionMode
    result: MotionResult
    message: str
    checks: list[MotionCheck]
    source: DataSource
    closure: Optional[float] = None
