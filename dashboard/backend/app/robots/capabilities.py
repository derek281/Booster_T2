"""Capability support and integration rules (Stages 06–07).

The adapter is the source of capability truth (``RobotAdapter.capability_support``).
A concrete adapter declares one support state per area; its descriptor's
``capabilities`` bools are derived from that map (``summary_from_support``), so
the two cannot disagree. ``capability_support`` below derives a state from a
descriptor alone; it is the fallback for adapters without a map.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Optional

from app.models.common import ErrorCode
from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotCapabilitySummary, RobotDescriptor


def check_key(key: str) -> None:
    if key not in CAPABILITY_KEYS:
        raise ValueError(f"unknown capability {key!r}; expected one of {CAPABILITY_KEYS}")


def capability_support(descriptor: RobotDescriptor, key: str) -> CapabilitySupport:
    """Support state derived from a descriptor (bool + integration state)."""
    check_key(key)
    if not getattr(descriptor.capabilities, key):
        return "unsupported"
    if descriptor.integration_state == "integration_pending":
        return "integration_pending"
    return "supported"


def summary_from_support(support: Mapping[str, CapabilitySupport]) -> RobotCapabilitySummary:
    """Descriptor bools from an adapter's support map: true unless ``unsupported``.

    Requires all nine areas, so a new area cannot be forgotten silently.
    """
    missing = set(CAPABILITY_KEYS) - set(support)
    extra = set(support) - set(CAPABILITY_KEYS)
    if missing or extra:
        raise ValueError(f"capability map must name exactly {CAPABILITY_KEYS} (missing {missing}, extra {extra})")
    return RobotCapabilitySummary(**{key: support[key] != "unsupported" for key in CAPABILITY_KEYS})


def integration_block(descriptor: RobotDescriptor) -> Optional[tuple[ErrorCode, str]]:
    """Why the dashboard cannot use this robot at all (code, message), or None."""
    state = descriptor.integration_state
    if state == "integration_pending":
        return (
            ErrorCode.ROBOT_INTEGRATION_PENDING,
            f"{descriptor.name} is integration_pending: registered, but the dashboard cannot use this robot yet",
        )
    if state == "unavailable":
        return ErrorCode.ROBOT_UNAVAILABLE, f"{descriptor.name} is unavailable"
    return None
