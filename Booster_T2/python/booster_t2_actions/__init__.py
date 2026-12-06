"""Booster T2 application-level action interface (Stage 17).

The one authority through which software may request the robot's EXISTING
built-in high-level actions (``BoosterActionPort``): an allowlist of approved
actions (``catalog``), a deterministic simulation backend, an unavailable
backend, and the hardware backend for the robot's own locomotion RPC service.
No gait, balance, joint or motor control exists here.

Importing this package imports neither ROS 2 nor any Booster SDK module.
"""

from __future__ import annotations

from typing import Callable, Optional

from booster_t2_actions.backends import (
    ActionBackend,
    BackendUnavailable,
    BackendUpdate,
    MockActionBackend,
    Scenario,
    UnavailableBackend,
)
from booster_t2_actions.catalog import APPROVED, ActionSpec, Hazard
from booster_t2_actions.lifecycle import TERMINAL, TRANSITIONS, ActionState, InvalidTransition, check_transition
from booster_t2_actions.port import (
    ActionBusy,
    ActionEvent,
    ActionInterfaceUnavailable,
    ActionNotApproved,
    ActionPortError,
    ActionProtected,
    ActionRecord,
    BoosterActionPort,
    CancelNotSupported,
    PhysicalExecutionDisabled,
    PortFacts,
    RequestIdConflict,
)
from booster_t2_actions.rpc_backend import RosRpcActionBackend, RpcCall

HARDWARE_NOT_CONFIGURED = (
    "no Booster RPC service is configured for this process"
)


def create_port(
    *,
    simulation: Optional[ActionBackend] = None,
    rpc_call: Optional[RpcCall] = None,
    clock: Optional[Callable[[], float]] = None,
    physical_enabled: bool = False,
) -> BoosterActionPort:
    """The port as a host process uses it: simulation available, the hardware
    adapter installed but unconfigured unless ``rpc_call`` is given, and
    physical execution enabled only with an explicit switch and an RPC transport."""
    kwargs = {} if clock is None else {"clock": clock}
    return BoosterActionPort(
        simulation=simulation if simulation is not None else MockActionBackend(),
        hardware=RosRpcActionBackend(rpc_call, unavailable=HARDWARE_NOT_CONFIGURED),
        physical_enabled=physical_enabled and rpc_call is not None,
        **kwargs,
    )


__all__ = [
    "APPROVED", "TERMINAL", "TRANSITIONS", "ActionBackend", "ActionBusy", "ActionEvent", "ActionInterfaceUnavailable",
    "ActionNotApproved", "ActionPortError", "ActionProtected", "ActionRecord", "ActionSpec", "ActionState",
    "BackendUnavailable", "BackendUpdate", "BoosterActionPort", "CancelNotSupported", "Hazard", "InvalidTransition",
    "MockActionBackend", "PhysicalExecutionDisabled", "PortFacts", "RequestIdConflict", "RosRpcActionBackend",
    "RpcCall", "Scenario", "UnavailableBackend", "check_transition", "create_port",
]
