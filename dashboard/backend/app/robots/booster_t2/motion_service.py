"""Booster T2 motion path: catalog, dry-run validation, robot activity.

The dashboard has no execution path for actions (Stage 16 audit): the ROS
bridge exposes no action interface, the C++ wrapper has no bound backend and
the SDK action calls exist only in standalone probe tools; physical execution
is disabled. A dry run is checked against the catalog and the current robot
state and recorded (state VALIDATED or REJECTED), and nothing is sent to the
robot. An execute request is refused. Nothing here is ever "running".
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
    MotionExecution,
    MotionMode,
    MotionRequestRecord,
    MotionState,
    ReportedActions,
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

# Separate facts (Stage 16): validation exists; no software execution path,
# physical execution disabled by policy, no cancel (nothing can be running).
EXECUTION = MotionExecution(
    dry_run=True,
    software_execution=False,
    physical_execution=False,
    cancel=False,
    detail=EXECUTION_PATH_DETAIL,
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
        super().__init__(
            ErrorCode.COMMAND_DISABLED,
            message,
            robot_id=robot_id,
            details={
                "reason": "no_execution_path",
                "software_execution": EXECUTION.software_execution,
                "physical_execution": EXECUTION.physical_execution,
            },
        )


def to_model(action: MotionAction) -> MotionActionModel:
    availability, detail = _AVAILABILITY[action.support]
    return MotionActionModel(
        id=action.id,
        label=action.label,
        category=action.category,
        group=action.group,
        description=action.description,
        availability=availability,
        availability_detail=detail,
        requirement=action.requirement,
        hazard=action.hazard,
        param=action.param,
        extensions={"t2_support": action.support.value, "sdk_call": action.sdk_call, "section": action.section},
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
            execution=EXECUTION,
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

        state = MotionState.VALIDATED if supported and param_ok else MotionState.REJECTED
        if not supported:
            message = f"Rejected: {model.availability_detail}."
        elif not param_ok:
            message = "Rejected: closure must be between 0.0 and 1.0."
        else:
            message = "Validated only. Nothing was sent to the robot."
        label = f"{action.label} ({closure:.2f})" if param_ok and closure is not None else action.label
        now = time.time() * 1000.0
        with self._lock:
            self._seq += 1
            record = MotionRequestRecord(
                robot_id=self.robot_id,
                command="motion_request",
                accepted=state == MotionState.VALIDATED,
                execution_mode=execution_mode_for(snap.source),
                request_id=request_id,
                seq=self._seq,
                requested_at=now,
                # Validation is synchronous: the request is terminal when recorded.
                finished_at=now,
                action_id=action.id,
                label=label,
                category=action.category,
                mode=mode,
                state=state,
                message=message,
                checks=checks,
                source=snap.source,
                closure=closure if param_ok else None,
            )
            self._records.append(record)
        self._logs.add(
            Severity.INFO if state == MotionState.VALIDATED else Severity.WARN,
            "motions",
            f"Dry run {label} ({request_id}): {state.value}",
        )
        return record

    def reported_actions(self) -> Optional[ReportedActions]:
        """What the robot reports doing (/robot_states current_actions); read-only."""
        snap = self._status.snapshot()
        topic = next((t for t in snap.robot_state.topics if t.key == "robot_states"), None)
        if topic is None:
            return None
        received, stale = topic.freshness.received, topic.freshness.stale
        detail = (
            f"{topic.topic}: actions the robot reports running (not requested by the dashboard)"
            if received
            else f"No {topic.topic} received yet"
        )
        return ReportedActions(
            actions=list(snap.robot_state.actions) if received else [], received=received, stale=stale, detail=detail
        )

    def log(self, limit: int = 50) -> list[MotionRequestRecord]:
        with self._lock:
            return list(self._records)[-limit:][::-1]
