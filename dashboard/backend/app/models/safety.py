"""Robot-neutral safety status (Stage 24): observation and policy presentation only.

``GET /api/robots/{robot_id}/safety`` reports what the dashboard's policies
decide and what the backend and the robot report. It is read-only and decides
nothing: the robot's own safety systems remain the authority, the command guard
(Stage 21) and the physical execution policy (Stage 22) keep their own rules.

Every fact names where it comes from (``FactSource``) and what it says
(``FactStatus``); there is no combined safe / unsafe value anywhere. A fact
nobody reports is ``UNKNOWN`` from source ``UNAVAILABLE``, never "OK".
"""

from __future__ import annotations

from enum import Enum
from typing import Literal, Optional

from pydantic import BaseModel, Field, model_validator

from app.models.robots import RobotId
from app.models.status import Freshness, Severity


class FactSource(str, Enum):
    POLICY = "POLICY"  # decided by the dashboard's own policy (command guard, physical policy, protection, acceptance)
    RUNTIME = "RUNTIME"  # observed by this backend (runtime lifecycle, connection, configuration, session state)
    ROBOT = "ROBOT"  # reported by the robot or its own application, not the dashboard
    UNAVAILABLE = "UNAVAILABLE"  # nobody reports it here: unknown


class FactStatus(str, Enum):
    ALLOWED = "ALLOWED"  # a policy permits it
    DENIED = "DENIED"  # a policy refuses it
    MET = "MET"  # a prerequisite holds
    NOT_MET = "NOT_MET"  # a prerequisite does not hold
    OK = "OK"  # a reported condition is normal
    WARNING = "WARNING"  # a reported condition needs attention
    FAULT = "FAULT"  # a reported condition is a fault
    INFO = "INFO"  # descriptive, not a judgement
    UNKNOWN = "UNKNOWN"  # no current value: never read as safe, ready or met


class SafetyFact(BaseModel):
    key: str
    label: str
    source: FactSource
    status: FactStatus
    # The fact's value in words (e.g. "CONNECTED", "NOT_ACCEPTED", "IS_READY"); None when unknown.
    value: Optional[str] = None
    detail: str = ""
    freshness: Optional[Freshness] = None
    # Reported by a simulation (e.g. Booster mock feed), not a robot.
    simulated: bool = False

    @model_validator(mode="after")
    def _unknown_is_unknown(self) -> "SafetyFact":
        if (self.source == FactSource.UNAVAILABLE) != (self.status == FactStatus.UNKNOWN):
            raise ValueError(f"{self.key}: an unavailable source is UNKNOWN, and only an unavailable source is")
        if self.status == FactStatus.UNKNOWN and self.value is not None:
            raise ValueError(f"{self.key}: an unknown fact has no value")
        return self


def unknown_fact(key: str, label: str, detail: str) -> SafetyFact:
    """A fact nobody reports here: UNKNOWN, from no source, with no value."""
    return SafetyFact(key=key, label=label, source=FactSource.UNAVAILABLE, status=FactStatus.UNKNOWN, detail=detail)


class HazardousAction(BaseModel):
    """An action the robot's catalog marks hazardous or protected (Stage 19 classification)."""

    action_id: str
    label: str
    hazard: Optional[str] = None
    # Protected: dry run only until operator protection exists; never enabled from the dashboard.
    protected: bool
    # Modes the robot's motion path offers for it now.
    modes: list[str]
    detail: str = ""


class SafetyIssue(BaseModel):
    severity: Severity
    code: str
    message: str
    subsystem: str
    source: FactSource


class SafetySummary(BaseModel):
    """Separate facts side by side; deliberately no overall "safe" value."""

    movement_commands: FactStatus
    stop_command: FactStatus
    physical_execution: FactStatus
    hardware_acceptance: str
    unknown_facts: int
    warnings: int
    faults: int
    statement: str


class SafetySnapshot(BaseModel):
    # Robot these facts are about (source identity, never the active selection).
    robot_id: RobotId
    server_time: float = Field(description="Epoch milliseconds")
    name: str
    # The dashboard observes and presents; it is not a safety authority.
    observation_only: Literal[True] = True
    summary: SafetySummary
    command_permissions: list[SafetyFact]
    stop: SafetyFact
    connection: list[SafetyFact]
    physical_execution: SafetyFact
    physical_prerequisites: list[SafetyFact]
    hardware_acceptance: SafetyFact
    robot_prerequisites: list[SafetyFact]
    robot_reported: list[SafetyFact]
    hazardous_actions: list[HazardousAction]
    hazardous_actions_detail: str = ""
    issues: list[SafetyIssue]

    def facts(self) -> list[SafetyFact]:
        return [
            *self.command_permissions,
            self.stop,
            *self.connection,
            self.physical_execution,
            *self.physical_prerequisites,
            self.hardware_acceptance,
            *self.robot_prerequisites,
            *self.robot_reported,
        ]
