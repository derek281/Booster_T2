"""Descriptor-level capability support (Stage 06, gap G7).

``RobotDescriptor.capabilities`` stays a bool per area for compatibility:
true means the robot and its runtime support the area. Combined with the
robot's integration state, that gives the Stage 01 section 9 support state.
"""

from __future__ import annotations

from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotDescriptor


def capability_support(descriptor: RobotDescriptor, key: str) -> CapabilitySupport:
    if key not in CAPABILITY_KEYS:
        raise ValueError(f"unknown capability {key!r}; expected one of {CAPABILITY_KEYS}")
    if not getattr(descriptor.capabilities, key):
        return "unsupported"
    if descriptor.integration_state == "integration_pending":
        return "integration_pending"
    # "test_later" needs runtime facts no adapter reports yet (Stage 07).
    return "supported"
