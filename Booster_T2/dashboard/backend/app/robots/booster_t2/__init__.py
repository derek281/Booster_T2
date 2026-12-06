"""Booster T2 robot package (Stage 08).

Everything Booster-specific in the dashboard backend lives here, behind
``BoosterT2Adapter``: the feed (mock or ROS 2), the status, teleop and motion
services, the ROS JSON translators, the T2 motion catalog and the ROS bridges.
Common code reaches it only through the adapter contract
(``app.robots.base`` / ``app.robots.paths``). Importing this package loads the
adapter only; services and ROS modules load when the adapter attaches.
"""

from app.robots.booster_t2.adapter import BOOSTER_T2_ID, BOOSTER_T2_SUPPORT, BoosterT2Adapter

__all__ = ["BOOSTER_T2_ID", "BOOSTER_T2_SUPPORT", "BoosterT2Adapter"]
