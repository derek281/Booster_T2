"""Unitree R1 safety-related facts (Stage 24): observation only.

The R1 runtime exposes no robot safety report (no fall or fault state). Its
command session (``R1CommandManager.get_status()``) is application state in
this backend: commands enabled, initialized and armed are presented with the
physical prerequisites; here only the requested posture (never physically
confirmed) and the last command error. Read from an already loaded runtime
only; without one everything is UNKNOWN. Never builds or starts anything.
"""

from __future__ import annotations

from typing import Any, Optional

from app.models.safety import FactSource, FactStatus, SafetyFact, unknown_fact

NO_REPORT = "The R1 runtime exposes no robot safety state (no fall or fault report)"


def unitree_safety_facts(runtime: Optional[Any]) -> list[SafetyFact]:
    reported = unknown_fact("robot_safety_state", "Robot-reported safety state", NO_REPORT)
    if runtime is None:
        return [reported, unknown_fact("r1_session", "R1 command session", "R1Robot runtime not loaded in this backend process")]
    try:
        status = dict(runtime.get_command_status())
    except Exception as exc:  # noqa: BLE001 - unknown, never assumed fine
        return [reported, unknown_fact("r1_session", "R1 command session", f"Status unavailable: {type(exc).__name__}")]
    facts = [reported]
    posture = status.get("accepted_posture")
    facts.append(
        SafetyFact(key="r1_posture", label="Requested posture", source=FactSource.RUNTIME, status=FactStatus.INFO,
                   value=str(posture), detail="R1CommandManager record: requested, not physically confirmed")
        if posture is not None
        else unknown_fact("r1_posture", "Requested posture", "Not recorded by the R1 command session")
    )
    error = status.get("last_error")
    facts.append(SafetyFact(
        key="r1_last_error", label="Last command error", source=FactSource.RUNTIME,
        status=FactStatus.WARNING if error else FactStatus.OK, value=str(error) if error else "none",
        detail=f"R1CommandManager: last command {status.get('last_command') or 'none'}",
    ))
    return facts
