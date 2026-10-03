"""Unitree R1 dashboard adapter identity.

Section 36A registers Unitree R1 but deliberately does not send SDK
commands. The real SDK2 adapter is implemented in Section 36B.
"""

from app.models.robots import (
    RobotCapabilitySummary,
    RobotDescriptor,
)
from app.robots.base import RobotAdapter


class UnitreeR1Adapter(RobotAdapter):

    @property
    def descriptor(self) -> RobotDescriptor:
        return RobotDescriptor(
            id="unitree_r1",
            name="Unitree R1",
            manufacturer="Unitree Robotics",
            model="R1",
            workspace="/home/member1/robot_project/unitree_r1",
            adapter="UnitreeR1Adapter",
            integration_state="integration_pending",
            capabilities=RobotCapabilitySummary(
                telemetry=False,
                teleop=False,
                motions=False,
                sensors=False,
                perception=False,
                navigation=False,
                manipulation=False,
                audio=False,
                ai=False,
            ),
        )
