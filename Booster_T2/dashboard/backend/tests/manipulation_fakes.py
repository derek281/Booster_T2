"""Test-only manipulation double (Stage 27).

No robot here offers simulated manipulation: Booster hand / gripper actions
are dry-run only (not approved in its action port), the R1's arm actions are
integration pending. ``FakeManipulatorPath`` stands in for a robot motion
path whose action authority simulates hand actions (an adapter double,
software only), so the common manipulation flow can be tested end to end:
explicit robot, catalog membership, offered modes, the Stage 21 guard and the
Stage 22 policy (run by the path, as every real motion path does), identity.
It moves nothing and holds no controller.
"""

from __future__ import annotations

import itertools
import time
from dataclasses import replace
from typing import Optional

from app.models.common import ExecutionMode
from app.models.motions import (
    MotionActionModel,
    MotionCatalogResponse,
    MotionCategory,
    MotionEvent,
    MotionExecution,
    MotionMode,
    MotionRequestRecord,
    MotionState,
)
from app.models.status import CapabilityState, DataSource
from app.robots.booster_t2 import BoosterT2Adapter
from app.services.command_guard import ensure_command_target
from app.services.command_policy import command_kind
from app.services.errors import ApiProblem
from app.models.common import ErrorCode
from app.services.physical_policy import PhysicalFacts, deny_all

HAND_ACTIONS = ("hand_open_left", "hand_close_left", "hand_grasp_left")


class FakeManipulatorPath:
    """A motion path whose (fake) action authority simulates hand actions."""

    def __init__(self, robot_id: str = "booster_t2") -> None:
        self.robot_id = robot_id
        self.active = None  # bound at attach (the registry: Stage 21 guard source)
        self.physical = deny_all()
        self.records: list[MotionRequestRecord] = []
        self.dispatched: list[tuple[str, MotionMode]] = []
        self.report_robot: Optional[str] = None  # to inject a foreign result
        self._seq = itertools.count(1)

    def catalog(self) -> MotionCatalogResponse:
        actions = [
            MotionActionModel(id=a, label=a.replace("_", " ").title(), category="dexterous_hand", group="Dexterous Hand",
                              description="fake hand action", availability=CapabilityState.DRY_RUN, availability_detail="fake",
                              param="closure" if "grasp" in a else None, modes=[MotionMode.DRY_RUN, MotionMode.SIMULATE])
            for a in HAND_ACTIONS
        ] + [
            MotionActionModel(id="mode_damping", label="Damping", category="posture", group="Robot Modes", description="not manipulation",
                              availability=CapabilityState.DRY_RUN, availability_detail="fake", modes=[MotionMode.DRY_RUN]),
        ]
        return MotionCatalogResponse(
            robot_id=self.robot_id,
            categories=[MotionCategory(key="dexterous_hand", label="Dexterous Hand", total=3, available=3)],
            actions=actions,
            execution=MotionExecution(dry_run=True, software_execution=True, simulation=True, physical_execution=False, cancel=False,
                                      detail="fake action authority (simulation only)"),
        )

    def request(self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None) -> MotionRequestRecord:
        ensure_command_target(self.active, self.robot_id, f"motion request {action_id}", command_kind(mode))
        if action_id not in {a.id for a in self.catalog().actions}:
            raise ApiProblem(ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=self.robot_id)
        if mode == MotionMode.PHYSICAL:
            self.physical.require(self.robot_id, self.physical_facts())
        now = time.time() * 1000
        state = MotionState.VALIDATED if mode == MotionMode.DRY_RUN else MotionState.ACCEPTED
        if mode != MotionMode.DRY_RUN:
            self.dispatched.append((action_id, mode))
        record = MotionRequestRecord(
            robot_id=self.report_robot or self.robot_id, command="motion_request", accepted=True, execution_mode=ExecutionMode.MOCK,
            request_id=request_id, message="fake", seq=next(self._seq), requested_at=now, updated_at=now,
            finished_at=now if state == MotionState.VALIDATED else None, action_id=action_id, label=action_id, category="dexterous_hand",
            mode=mode, state=state, checks=[], source=DataSource.MOCK, closure=closure,
            backend="validation" if mode == MotionMode.DRY_RUN else "simulation",
            events=[MotionEvent(state=state, at=now, reason="fake")],
        )
        self.records.insert(0, record)
        return record

    def log(self, limit: int = 50) -> list[MotionRequestRecord]:
        return self.records[:limit]

    def get(self, request_id: str) -> Optional[MotionRequestRecord]:
        return next((r for r in self.records if r.request_id == request_id), None)

    def reported_actions(self):  # type: ignore[no-untyped-def]
        return None

    def prerequisites(self):  # type: ignore[no-untyped-def]
        return []

    def physical_facts(self) -> PhysicalFacts:
        return PhysicalFacts(supports_physical=False, backend_configured=False, backend_detail="fake manipulator: no hardware")


class ManipulatingBooster(BoosterT2Adapter):
    """Test-only Booster whose motion path is the manipulation double."""

    def __init__(self, path: FakeManipulatorPath, **kwargs) -> None:
        super().__init__(**kwargs)
        self.fake_path = path

    def attach(self, context):  # type: ignore[no-untyped-def]
        paths = super().attach(context)
        self.fake_path.active = context.active
        if context.physical is not None:
            self.fake_path.physical = context.physical
        self._paths = replace(paths, motions=self.fake_path)
        return self._paths
