"""Unitree R1 robot package (Stage 09).

Dashboard-side integration only: ``UnitreeR1Adapter`` and the runtime
configuration/factory that builds the existing ``R1Robot`` from
``~/robot_project/unitree_r1``. No Unitree runtime or SDK code is copied here,
and importing this package imports neither.
"""

from app.robots.unitree_r1.adapter import UNITREE_R1_SUPPORT, UnitreeR1Adapter
from app.robots.unitree_r1.runtime import (
    UnitreeR1RuntimeConfig,
    UnitreeR1RuntimeFactory,
    UnitreeRuntimeUnavailable,
)

__all__ = [
    "UNITREE_R1_SUPPORT",
    "UnitreeR1Adapter",
    "UnitreeR1RuntimeConfig",
    "UnitreeR1RuntimeFactory",
    "UnitreeRuntimeUnavailable",
]
