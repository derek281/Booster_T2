"""Dry-run validation of motion requests.

The dashboard has no execution path for actions: the ROS bridge exposes no
action interface and physical execution is disabled. A request is therefore
checked against the catalog and the current robot state and recorded, and
nothing is sent to the robot. The result is never "running" or "completed".
"""

from __future__ import annotations

import math
import threading
import time
from typing import Optional
from collections import deque

from app.robots.booster_t2.motion_catalog import BY_ID, CATALOG_ROBOT_ID, CATEGORIES, MOTION_CATALOG, MotionAction, T2Support
from app.models.motions import (
    MotionActionModel,
    MotionCatalogResponse,
    MotionCategory,
    MotionCheck,
    MotionMode,
    MotionRequestRecord,
    MotionResult,
)
from app.models.common import ErrorCode, execution_mode_for
from app.models.status import CapabilityState, LinkState, Severity
from app.robots.identity import RobotIdentityError
from app.services.command_guard import ActiveRobotSource, ensure_command_target
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from app.robots.booster_t2.status_service import StatusService

EXECUTION_PATH_DETAIL = (
    "No action execution interface to the robot yet (the ROS bridge exposes "
    "none) and physical execution is disabled. Requests are dry-run only."
)

_AVAILABILITY = {
    T2Support.SUPPORTED: (CapabilityState.DRY_RUN, "T2-supported: dry-run validation only"),
    T2Support.CONFIGURATION_DEPENDENT: (CapabilityState.TEST_LATER, "Depends on robot configuration: test later"),
    T2Support.REQUIRES_ARTIFACT: (CapabilityState.NOT_CONFIGURED, "Needs a trained trajectory artifact"),
    T2Support.NOT_T2_SUPPORTED: (CapabilityState.UNAVAILABLE, "Not supported on T2 (SDK 1.7.3)"),
    T2Support.EXCLUDED_BY_POLICY: (CapabilityState.UNAVAILABLE, "Excluded by project policy"),
}


class UnknownMotion(ApiProblem, KeyError):
    """HTTP 404 ``NOT_FOUND``: the action is not in this robot's catalog."""

    def __init__(self, action_id: str, robot_id: str) -> None:
        super().__init__(
            ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=robot_id, details={"action_id": action_id}
        )

    def __str__(self) -> str:  # KeyError would quote the message
        return self.message


class ExecutionUnavailable(ApiProblem, RuntimeError):
    """HTTP 409 ``COMMAND_DISABLED``: execution is not available from the dashboard."""

    def __init__(self, message: str, robot_id: str) -> None:
        super().__init__(ErrorCode.COMMAND_DISABLED, message, robot_id=robot_id)


def to_model(action: MotionAction) -> MotionActionModel:
    availability, detail = _AVAILABILITY[action.support]
    return MotionActionModel(
        id=action.id,
        label=action.label,
        category=action.category,
        group=action.group,
        description=action.description,
        sdk_call=action.sdk_call,
        support=action.support,
        availability=availability,
        availability_detail=detail,
        section=action.section,
        requirement=action.requirement,
        hazard=action.hazard,
        param=action.param,
    )


class MotionService:
    def __init__(
        self, status: StatusService, logs: LogService, registry: ActiveRobotSource, history: int = 200
    ) -> None:
        # The catalog belongs to one robot and is checked against that robot's
        # live state: refuse to pair it with another robot's feed.
        if status.robot_id != CATALOG_ROBOT_ID:
            raise RobotIdentityError(
                f"motion catalog is for {CATALOG_ROBOT_ID}, but the telemetry feed serves {status.robot_id}"
            )
        self.robot_id = CATALOG_ROBOT_ID
        self._status = status
        self._logs = logs
        self._registry = registry
        self._lock = threading.Lock()
        self._records: deque[MotionRequestRecord] = deque(maxlen=history)
        self._seq = 0

    def catalog(self) -> MotionCatalogResponse:
        actions = [to_model(a) for a in MOTION_CATALOG]
        categories = [
            MotionCategory(
                key=key,
                label=label,
                total=sum(1 for a in actions if a.category == key),
                available=sum(1 for a in actions if a.category == key and a.availability == CapabilityState.DRY_RUN),
            )
            for key, label in CATEGORIES
        ]
        return MotionCatalogResponse(
            robot_id=self.robot_id,
            categories=categories,
            actions=actions,
            execution_path=False,
            execution_path_detail=EXECUTION_PATH_DETAIL,
        )

    def request(
        self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None
    ) -> MotionRequestRecord:
        try:
            ensure_command_target(self._registry, self.robot_id, f"motion request {action_id}")
        except Exception as exc:
            self._logs.add(Severity.WARN, "motions", f"Motion request refused: {exc}")
            raise
        action = BY_ID.get(action_id)
        if action is None:
            raise UnknownMotion(action_id, self.robot_id)
        if mode == MotionMode.EXECUTE:
            self._logs.add(Severity.WARN, "motions", f"Execute request refused for {action.label}: no execution path")
            raise ExecutionUnavailable(EXECUTION_PATH_DETAIL, self.robot_id)

        snap = self._status.snapshot()
        model = to_model(action)
        supported = action.support == T2Support.SUPPORTED
        checks = [
            MotionCheck(
                name="T2 support",
                ok=supported,
                detail=f"{model.availability_detail} ({action.section}, {action.sdk_call})",
                blocking=True,
            )
        ]
        param_ok = True
        if action.param == "closure":
            param_ok = closure is not None and math.isfinite(closure) and 0.0 <= closure <= 1.0
            checks.append(
                MotionCheck(
                    name="Closure",
                    ok=param_ok,
                    detail=(
                        f"{closure:.2f} (0 open, 1 closed)"
                        if param_ok
                        else "A closure between 0.0 (open) and 1.0 (closed) is required"
                    ),
                    blocking=True,
                )
            )
        else:
            closure = None
        if action.requirement:
            checks.append(MotionCheck(name="Requirement", ok=None, detail=f"{action.requirement}; not verified by the dashboard"))
        if action.hazard:
            checks.append(MotionCheck(name="Hazard", ok=None, detail=action.hazard))

        link = snap.robot_state.link
        checks.append(
            MotionCheck(
                name="Robot link",
                ok=link.state in (LinkState.CONNECTED, LinkState.MOCK),
                detail=f"{link.state.value}: {link.detail}",
            )
        )
        mode_topic = next(t for t in snap.robot_state.topics if t.key == "robot_states")
        mode_live = mode_topic.freshness.received and not mode_topic.freshness.stale
        checks.append(
            MotionCheck(
                name="Robot mode",
                ok=None,
                detail=(
                    f"{snap.robot_state.mode} (body control {snap.robot_state.body_control}); "
                    "mode acceptability is decided by the core action validator"
                    if mode_live
                    else "Unknown: no fresh /robot_states"
                ),
            )
        )
        checks.append(MotionCheck(name="Execution path", ok=None, detail=EXECUTION_PATH_DETAIL))

        result = MotionResult.DRY_RUN_OK if supported and param_ok else MotionResult.REJECTED
        if not supported:
            message = f"Rejected: {model.availability_detail}."
        elif not param_ok:
            message = "Rejected: closure must be between 0.0 and 1.0."
        else:
            message = "Validated only. Nothing was sent to the robot."
        label = f"{action.label} ({closure:.2f})" if param_ok and closure is not None else action.label
        with self._lock:
            self._seq += 1
            record = MotionRequestRecord(
                robot_id=self.robot_id,
                command="motion_request",
                accepted=result == MotionResult.DRY_RUN_OK,
                execution_mode=execution_mode_for(snap.source),
                request_id=request_id,
                seq=self._seq,
                timestamp=time.time() * 1000.0,
                action_id=action.id,
                label=label,
                category=action.category,
                mode=mode,
                result=result,
                message=message,
                checks=checks,
                source=snap.source,
                closure=closure if param_ok else None,
            )
            self._records.append(record)
        self._logs.add(
            Severity.INFO if result == MotionResult.DRY_RUN_OK else Severity.WARN,
            "motions",
            f"Dry run {label}: {result.value}",
        )
        return record

    def log(self, limit: int = 50) -> list[MotionRequestRecord]:
        with self._lock:
            return list(self._records)[-limit:][::-1]
