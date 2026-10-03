"""Common dashboard robot identity and capability models."""

from typing import Literal

from pydantic import BaseModel


RobotId = Literal[
    "booster_t2",
    "unitree_r1",
]


class RobotCapabilitySummary(BaseModel):
    telemetry: bool = False
    teleop: bool = False
    motions: bool = False
    sensors: bool = False
    perception: bool = False
    navigation: bool = False
    manipulation: bool = False
    audio: bool = False
    ai: bool = False


class RobotDescriptor(BaseModel):
    id: RobotId
    name: str
    manufacturer: str
    model: str
    workspace: str
    adapter: str
    integration_state: Literal[
        "active",
        "available",
        "integration_pending",
        "unavailable",
    ]
    capabilities: RobotCapabilitySummary


class ActiveRobotResponse(BaseModel):
    robot: RobotDescriptor
