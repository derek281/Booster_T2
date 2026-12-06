"""Common dashboard robot identity and capability models."""

from typing import Literal, get_args

from pydantic import BaseModel, computed_field


IntegrationState = Literal[
    "active",
    "available",
    "integration_pending",
    "unavailable",
]

# Only these integration states may become the active robot.
SELECTABLE_STATES: frozenset[str] = frozenset({"active", "available"})


RobotId = Literal[
    "booster_t2",
    "unitree_r1",
]


# The nine capability areas locked in Stage 01 section 9, in page order.
CapabilityKey = Literal[
    "telemetry",
    "teleop",
    "motions",
    "sensors",
    "perception",
    "navigation",
    "manipulation",
    "audio",
    "ai",
]
CAPABILITY_KEYS: tuple[str, ...] = get_args(CapabilityKey)

# Descriptor-level support of one capability (Stage 01 section 9, gap G7).
CapabilitySupport = Literal[
    "supported",
    "unsupported",
    "integration_pending",
    "test_later",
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
    integration_state: IntegrationState
    capabilities: RobotCapabilitySummary

    @computed_field  # type: ignore[prop-decorator]
    @property
    def selectable(self) -> bool:
        """Whether the registry accepts this robot as the active robot.

        Sent to the browser so the selector does not duplicate the rule.
        """
        return self.integration_state in SELECTABLE_STATES


class ActiveRobotResponse(BaseModel):
    robot: RobotDescriptor
