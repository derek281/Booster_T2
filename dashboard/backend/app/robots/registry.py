"""Multi-robot registry.

Only adapters marked selectable may become active.
Booster remains the default during the conversion.
"""

from app.models.robots import RobotDescriptor
from app.robots.base import RobotAdapter
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.unitree_r1 import UnitreeR1Adapter


class RobotRegistry:

    def __init__(self) -> None:
        adapters: list[RobotAdapter] = [
            BoosterT2Adapter(),
            UnitreeR1Adapter(),
        ]

        self._adapters = {
            adapter.descriptor.id: adapter
            for adapter in adapters
        }

        self._active_robot_id = "booster_t2"

    def list(self) -> list[RobotDescriptor]:
        return [
            adapter.descriptor
            for adapter in self._adapters.values()
        ]

    def active(self) -> RobotDescriptor:
        return self._adapters[
            self._active_robot_id
        ].descriptor

    def get(self, robot_id: str) -> RobotDescriptor | None:
        adapter = self._adapters.get(robot_id)

        if adapter is None:
            return None

        return adapter.descriptor

    def select(self, robot_id: str) -> RobotDescriptor:
        adapter = self._adapters.get(robot_id)

        if adapter is None:
            raise KeyError(robot_id)

        if not adapter.selectable:
            raise RuntimeError(
                f"{adapter.descriptor.name} adapter is "
                f"{adapter.descriptor.integration_state}"
            )

        self._active_robot_id = robot_id

        return adapter.descriptor


registry = RobotRegistry()
