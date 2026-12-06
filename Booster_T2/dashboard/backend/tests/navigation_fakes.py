"""Test-only navigation double (Stage 26).

No robot in this project has a navigation interface. ``FakeNavigationPath``
stands in for a robot-side one (an adapter double, software only) so the
common robot-scoped command flow can be tested: guard, physical policy,
offered modes, cancel support, identity. It plans and moves nothing.
"""

from __future__ import annotations

import itertools
import time
from dataclasses import replace
from typing import Optional

from app.models.motions import MotionMode
from app.models.navigation import (
    LocalizationInfo,
    MapInfo,
    NavigationCommand,
    NavigationCommands,
    NavigationGoalRecord,
    NavigationGoalState,
    NavigationSnapshot,
    NavigationState,
    PathInfo,
    Pose,
)
from app.models.sensors import SensorOrigin, SensorState
from app.models.status import Freshness
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.adapter import BOOSTER_T2_SUPPORT
from app.robots.navigation import nav_section
from app.services.physical_policy import PhysicalFacts


class FakeNavigationPath:
    def __init__(self, robot_id: str = "booster_t2", modes=(MotionMode.DRY_RUN, MotionMode.SIMULATE), can_cancel: bool = True,
                 pose_age_s: float = 0.0, map_state: SensorState = SensorState.LIVE) -> None:
        self.robot_id = robot_id
        self.modes = list(modes)
        self.can_cancel = can_cancel
        self.pose_age_s = pose_age_s
        self.map_state = map_state
        self.goals: list[NavigationGoalRecord] = []
        self.cancels: list[Optional[str]] = []
        self.report_robot: Optional[str] = None  # to inject a foreign result
        self._ids = itertools.count(1)

    def _fresh(self, age_s: float) -> Freshness:
        age = int(age_s * 1000)
        return Freshness(received=True, last_update=time.time() * 1000 - age, age_ms=age, stale=age > 1000, stale_after_ms=1000)

    def snapshot(self) -> NavigationSnapshot:
        current = self.goals[-1] if self.goals else None
        live = SensorOrigin.MOCK
        pose_fresh = self._fresh(self.pose_age_s)
        pose_state = SensorState.STALE if pose_fresh.stale else SensorState.LIVE
        active = current is not None and current.state in (NavigationGoalState.ACCEPTED, NavigationGoalState.ACTIVE)
        return NavigationSnapshot(
            robot_id=self.robot_id, server_time=time.time() * 1000, capability="test_later", supported=True, available=True,
            state=NavigationState.ACTIVE if active else NavigationState.IDLE, origin=live,
            map=nav_section("map", self.map_state, values=MapInfo(frame="map", width_m=10, height_m=8, resolution_m=0.05),
                            freshness=self._fresh(0), source="fake:/map", origin=live,
                            reason="" if self.map_state == SensorState.LIVE else "no map published"),
            localization=nav_section("localization", SensorState.LIVE, values=LocalizationInfo(frame="map", quality="good"),
                                     freshness=self._fresh(0), source="fake:/localization", origin=live),
            pose=nav_section("pose", pose_state, values=Pose(frame="map", x=1.5, y=-0.5, yaw=0.3), freshness=pose_fresh,
                             source="fake:/pose", origin=live, reason="" if pose_state == SensorState.LIVE else "pose stale"),
            path=nav_section("path", SensorState.LIVE if active else SensorState.NO_DATA,
                             values=PathInfo(frame="map", waypoints=5, length_m=2.4) if active else None,
                             source="fake:/plan", origin=live, reason="" if active else "no active goal"),
            goal=current,
            commands=NavigationCommands(
                goal=NavigationCommand(supported=True, modes=self.modes, detail="fake navigation interface (software only)"),
                cancel=NavigationCommand(supported=self.can_cancel, modes=[], detail="cancel offered" if self.can_cancel else "no cancel interface"),
            ),
        )

    def goal(self, pose: Pose, mode: MotionMode, request_id: Optional[str] = None) -> NavigationGoalRecord:
        now = time.time() * 1000
        record = NavigationGoalRecord(
            robot_id=self.report_robot or self.robot_id, goal_id=f"{self.robot_id}-nav-{next(self._ids)}", request_id=request_id,
            mode=mode, pose=pose,
            state=NavigationGoalState.VALIDATED if mode == MotionMode.DRY_RUN else NavigationGoalState.ACCEPTED,
            requested_at=now, updated_at=now, backend="validation" if mode == MotionMode.DRY_RUN else "simulation",
        )
        self.goals.append(record)
        return record

    def cancel(self, goal_id: Optional[str] = None, request_id: Optional[str] = None) -> NavigationGoalRecord:
        self.cancels.append(goal_id)
        target = next((g for g in reversed(self.goals) if goal_id in (None, g.goal_id)), None)
        now = time.time() * 1000
        if target is None:
            target = NavigationGoalRecord(robot_id=self.robot_id, goal_id=goal_id or "none", mode=MotionMode.DRY_RUN,
                                          pose=Pose(frame="map", x=0, y=0), state=NavigationGoalState.REJECTED,
                                          requested_at=now, updated_at=now, detail="no goal", backend="validation")
            return target
        canceled = target.model_copy(update={"state": NavigationGoalState.CANCELED, "updated_at": now, "request_id": request_id})
        self.goals.append(canceled)
        return canceled

    def physical_facts(self) -> PhysicalFacts:
        return PhysicalFacts(supports_physical=False, backend_configured=False, backend_detail="fake navigation: no hardware")


class NavigatingBooster(BoosterT2Adapter):
    """Test-only Booster with a navigation path double (navigation declared test_later here only)."""

    capability_map = {**BOOSTER_T2_SUPPORT, "navigation": "test_later"}

    def __init__(self, navigation: FakeNavigationPath, **kwargs) -> None:
        super().__init__(**kwargs)
        self.fake_navigation = navigation

    def attach(self, context):  # type: ignore[no-untyped-def]
        self._paths = replace(super().attach(context), navigation=self.fake_navigation)
        return self._paths
