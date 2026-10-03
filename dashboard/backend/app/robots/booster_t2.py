"""Booster T2 dashboard adapter identity.

Existing Booster ROS/backend services remain authoritative.
This adapter does not replace existing Booster control code.
"""

from app.models.robots import (
    RobotCapabilitySummary,
    RobotDescriptor,
)
from app.robots.base import RobotAdapter


class BoosterT2Adapter(RobotAdapter):

    @property
    def descriptor(self) -> RobotDescriptor:
        return RobotDescriptor(
            id="booster_t2",
            name="Booster T2",
            manufacturer="Booster Robotics",
            model="T2",
            workspace="/home/member1/robot_project/booster_t2",
            adapter="BoosterT2Adapter",
            integration_state="active",
            capabilities=RobotCapabilitySummary(
                telemetry=True,
                teleop=True,
                motions=True,
                sensors=True,
                perception=False,
                navigation=False,
                manipulation=True,
                audio=False,
                ai=False,
            ),
        )
