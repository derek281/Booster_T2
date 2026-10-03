"""Multi-robot registry.

Only adapters marked selectable may become active.
Booster remains the default during the conversion.

Lookups return adapters and descriptors only. They never create a robot
runtime (Stage 01 gap G1 stays open until Stage 09).

Stage 07: there is no module-level registry. Each app builds one in
``build_services`` (``Services.registry``), and attaches the runtime of
exactly one adapter: the default robot's (or the injected feed's robot).
"""

from collections.abc import Sequence

from app.models.robots import RobotDescriptor
from app.robots.base import RobotAdapter
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.unitree_r1 import UnitreeR1Adapter

DEFAULT_ROBOT_ID = "booster_t2"


class RobotRegistry:

    def __init__(self, adapters: Sequence[RobotAdapter] | None = None) -> None:
        if adapters is None:
            adapters = [
                BoosterT2Adapter(),
                UnitreeR1Adapter(),
            ]

        self._adapters = {
            adapter.descriptor.id: adapter
            for adapter in adapters
        }

        if DEFAULT_ROBOT_ID not in self._adapters:
            raise ValueError(f"the registry needs the default robot {DEFAULT_ROBOT_ID}")
        self._active_robot_id = DEFAULT_ROBOT_ID

    @property
    def default_robot_id(self) -> str:
        """Robot whose runtime the backend attaches when none is injected."""
        return DEFAULT_ROBOT_ID

    def list(self) -> list[RobotDescriptor]:
        return [
            adapter.descriptor
            for adapter in self._adapters.values()
        ]

    def active(self) -> RobotDescriptor:
        return self._adapters[
            self._active_robot_id
        ].descriptor

    def adapters(self) -> tuple[RobotAdapter, ...]:
        return tuple(self._adapters.values())

    def adapter(self, robot_id: str) -> RobotAdapter | None:
        return self._adapters.get(robot_id)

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

