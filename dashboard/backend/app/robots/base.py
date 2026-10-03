"""Robot adapter contract.

The dashboard frontend and common services must depend on this layer,
not directly on Booster SDK or Unitree SDK2.

The locked architecture, command paths and safety rules for adapters are in
docs/stage01_dashboard_architecture.md (sections 5-7).
"""

from abc import ABC, abstractmethod

from app.models.robots import RobotDescriptor


class RobotAdapter(ABC):

    @property
    @abstractmethod
    def descriptor(self) -> RobotDescriptor:
        raise NotImplementedError

    @property
    def selectable(self) -> bool:
        return self.descriptor.integration_state in {
            "active",
            "available",
        }
