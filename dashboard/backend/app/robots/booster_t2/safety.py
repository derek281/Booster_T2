"""Booster T2 robot-reported safety facts (Stage 24): observation only.

Only what the Booster robot and its application already publish and the
dashboard already reads (``StatusService.snapshot()``):

    fall state           /fall_down (robot)                               event topic
    robot mode           /robot_states (robot)
    teleop core          /booster_t2/teleop/status (Booster teleop core): stop required,
                         watchdog, limits, deadman, dry-run only
    application / bridge /booster_t2/bridge/status: application state, execution enabled

No emergency-stop or joint-limit state exists in this project's interfaces, so
none is reported. Missing or stale reports are UNKNOWN. Mock-feed facts are
marked simulated.
"""

from __future__ import annotations

from typing import Optional

from app.models.safety import FactSource, FactStatus, SafetyFact, unknown_fact
from app.models.status import ApplicationState, DashboardSnapshot, DataSource, Freshness

_FALL = {"IS_READY": FactStatus.OK, "IS_FALLING": FactStatus.FAULT, "HAS_FALLEN": FactStatus.FAULT}


def _live(f: Freshness) -> bool:
    return f.received and not f.stale


def booster_safety_facts(snap: Optional[DashboardSnapshot]) -> list[SafetyFact]:
    if snap is None:
        return [unknown_fact("robot_safety_state", "Robot-reported safety state", "Booster T2 feed not attached in this backend")]
    sim = snap.source == DataSource.MOCK
    prefix = "Simulated (mock feed): " if sim else ""

    def fact(key: str, label: str, status: FactStatus, value: Optional[str], detail: str, freshness: Optional[Freshness] = None) -> SafetyFact:
        return SafetyFact(key=key, label=label, source=FactSource.ROBOT, status=status, value=value,
                          detail=prefix + detail, freshness=freshness, simulated=sim)

    rs = snap.robot_state
    topics = {t.key: t for t in rs.topics}
    facts: list[SafetyFact] = []

    fall = topics["fall_down"]
    if fall.freshness.received and rs.fall_state:
        facts.append(fact("fall_state", "Fall state", _FALL.get(rs.fall_state, FactStatus.WARNING), rs.fall_state,
                          f"Robot fall detector ({fall.topic})", fall.freshness))
        if rs.recovery_available is not None:
            facts.append(fact("recovery_available", "Recovery available", FactStatus.INFO,
                              "yes" if rs.recovery_available else "no", f"Robot fall detector ({fall.topic})"))
    else:
        facts.append(unknown_fact("fall_state", "Fall state", f"No report on {fall.topic}"))

    states = topics["robot_states"]
    if _live(states.freshness) and rs.mode:
        facts.append(fact("robot_mode", "Robot mode", FactStatus.INFO, rs.mode, f"Robot state ({states.topic})", states.freshness))
    else:
        facts.append(unknown_fact("robot_mode", "Robot mode", f"No current report on {states.topic}"))

    teleop = snap.teleop
    if _live(teleop.freshness):
        core = "Booster teleop core status"

        def flag(key: str, label: str, value: Optional[bool], good: bool, detail: str) -> SafetyFact:
            if value is None:
                return unknown_fact(key, label, f"{core}: not reported")
            return fact(key, label, FactStatus.OK if value == good else FactStatus.WARNING, "yes" if value else "no", detail, teleop.freshness)

        facts += [
            flag("teleop_stop_required", "Teleop stop required", teleop.stop_required, False,
                 f"{core}: {teleop.reason}" if teleop.reason else core),
            flag("teleop_watchdog", "Teleop command watchdog", teleop.watchdog_ok, True, f"{core}: command freshness watchdog"),
            flag("teleop_limits", "Teleop velocity limits", teleop.limits_ok, True, f"{core}: command within limits"),
        ]
        if teleop.deadman is not None:
            facts.append(fact("teleop_deadman", "Deadman held", FactStatus.INFO, "yes" if teleop.deadman else "no", core, teleop.freshness))
        if teleop.dry_run_only is not None:
            facts.append(fact("teleop_dry_run_only", "Teleop core dry run only", FactStatus.INFO,
                              "yes" if teleop.dry_run_only else "no", f"{core}: commands are evaluated, not executed, while yes"))
    else:
        facts.append(unknown_fact("teleop_core", "Teleop core status", "No current teleop core status"))

    bridge = snap.bridge
    if _live(bridge.freshness) and bridge.application_state != ApplicationState.UNKNOWN:
        app_status = {ApplicationState.ERROR: FactStatus.FAULT, ApplicationState.SHUTDOWN: FactStatus.WARNING}.get(
            bridge.application_state, FactStatus.INFO
        )
        facts.append(fact("application_state", "Application state", app_status, bridge.application_state.value,
                          "Booster application state machine (bridge status)", bridge.freshness))
        if bridge.execution_enabled is not None:
            facts.append(fact("bridge_execution_enabled", "Bridge execution enabled", FactStatus.INFO,
                              "yes" if bridge.execution_enabled else "no", "Booster bridge status (reported, not decided here)"))
    else:
        facts.append(unknown_fact("application_state", "Application state", "No current bridge status"))
    return facts
