"""Motions page API models."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from app.models.common import CommandOutcome, CommandRequestBase
from app.models.robots import RobotId
from app.models.status import CapabilityState, DataSource


class T2Support(str, Enum):
    """T2 support class of a catalog action (Booster T2 motion catalog)."""

    SUPPORTED = "SUPPORTED"
    NOT_T2_SUPPORTED = "NOT_T2_SUPPORTED"
    CONFIGURATION_DEPENDENT = "CONFIGURATION_DEPENDENT"
    REQUIRES_ARTIFACT = "REQUIRES_ARTIFACT"
    EXCLUDED_BY_POLICY = "EXCLUDED_BY_POLICY"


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


class MotionRequestBody(CommandRequestBase):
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


class MotionRequestRecord(CommandOutcome):
    """One motion request (``command`` = "motion_request").

    ``robot_id`` is the robot whose catalog validated it. ``accepted`` is true
    when the dry run passed (``result`` DRY_RUN_OK).
    """

    seq: int
    timestamp: float = Field(description="Unix epoch milliseconds")
    action_id: str
    label: str
    category: str
    mode: MotionMode
    result: MotionResult
    checks: list[MotionCheck]
    source: DataSource
    closure: Optional[float] = None
