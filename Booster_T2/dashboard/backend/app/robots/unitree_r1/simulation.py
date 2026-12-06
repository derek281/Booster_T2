"""Unitree R1 command simulation (Stage 19): the REAL command chain, a simulated RPC.

    R1CommandManager.execute(name, **kwargs)      real (unitree_r1/command_manager.py)
      -> R1LocoClient.<command>()                 real: execution gate, posture policy,
                                                  task / FSM catalogs, RPC-code checks
         -> client.SetFsmId / SetTaskId / ...     SIMULATED (SimulatedR1Rpc): the only
                                                  replaced part, where the SDK LocoClient
                                                  would send the RPC to the robot

The manager and client are built from the Unitree workspace on first use
(``R1LocoClient(..., initialize_dds=False)``: no DDS participant, no SDK
LocoClient, no audit file). Importing this module imports nothing from the
Unitree project or its SDK.

Session: the simulated session starts as configured (never as a real robot's
state): ``disabled`` (enable_commands False, as the dashboard's real policy),
``enabled``, ``initialized`` or ``armed``. ``initialized`` emulates
``R1LocoClient.initialize()`` without the SDK (the simulated RPC object is
installed); ``armed`` then calls the real ``arm()``. The accepted posture
starts as configured (default UNKNOWN, as the real client).
"""

from __future__ import annotations

import os
import re
import sys
from dataclasses import dataclass
from enum import Enum
from importlib import import_module
from typing import Any, Optional

from app.models.motions import MotionState

SESSION_ENV = "DASHBOARD_UNITREE_R1_SIM_SESSION"
POSTURE_ENV = "DASHBOARD_UNITREE_R1_SIM_POSTURE"
SESSIONS = ("disabled", "enabled", "initialized", "armed")

# Unitree SDK RPC codes (unitree_sdk2py/rpc/internal.py).
RPC_TIMEOUT = 3104
RPC_BAD_PARAMETER = 3204


class RpcScenario(str, Enum):
    SUCCESS = "success"          # every RPC returns 0
    RPC_ERROR = "rpc_error"      # the robot answers with an error code (3204)
    TIMEOUT = "timeout"          # no answer in time (3104): outcome unknown
    EXCEPTION = "exception"      # the transport raises


@dataclass(frozen=True)
class UnitreeSimulationConfig:
    session: str = "disabled"
    posture: str = "UNKNOWN"
    scenario: RpcScenario = RpcScenario.SUCCESS

    @classmethod
    def from_env(cls) -> "UnitreeSimulationConfig":
        session = os.environ.get(SESSION_ENV, "disabled").strip().lower()
        posture = os.environ.get(POSTURE_ENV, "UNKNOWN").strip().upper() or "UNKNOWN"
        return cls(session=session if session in SESSIONS else "disabled", posture=posture)


class SimulatedR1Rpc:
    """Stands in for the SDK ``LocoClient`` (the RPC to the robot), nothing more."""

    def __init__(self, scenario: RpcScenario = RpcScenario.SUCCESS) -> None:
        self.scenario = RpcScenario(scenario)
        self.calls: list[tuple[str, tuple[Any, ...]]] = []

    def _rpc(self, name: str, *args: Any) -> int:
        self.calls.append((name, args))
        if self.scenario == RpcScenario.EXCEPTION:
            raise OSError("simulated transport failure")
        return {RpcScenario.SUCCESS: 0, RpcScenario.RPC_ERROR: RPC_BAD_PARAMETER, RpcScenario.TIMEOUT: RPC_TIMEOUT}[self.scenario]

    def SetFsmId(self, fsm_id: int) -> int:  # noqa: N802 - SDK method name
        return self._rpc("SetFsmId", fsm_id)

    def SetTaskId(self, task_id: int) -> int:  # noqa: N802
        return self._rpc("SetTaskId", task_id)

    def SetVelocity(self, vx: float, vy: float, omega: float, duration: float = 1.0) -> int:  # noqa: N802
        return self._rpc("SetVelocity", vx, vy, omega, duration)


def load_unitree_module(source_dir: str, name: str) -> Any:
    if source_dir not in sys.path:
        sys.path.insert(0, source_dir)
    return import_module(name)


def build_simulated_manager(source_dir: str, config: UnitreeSimulationConfig, rpc: SimulatedR1Rpc) -> Any:
    """The real R1CommandManager over a real R1LocoClient with a simulated RPC."""
    loco = load_unitree_module(source_dir, "unitree_r1.loco_client")
    manager_module = load_unitree_module(source_dir, "unitree_r1.command_manager")
    posture_policy = load_unitree_module(source_dir, "unitree_r1.posture_policy")
    client = loco.R1LocoClient(
        network_interface="simulation",
        enable_commands=config.session != "disabled",
        initialize_dds=False,
    )
    if config.session in ("initialized", "armed"):
        # R1LocoClient.initialize() without the SDK LocoClient: install the simulated RPC.
        client.client = rpc
        client.initialized = True
    if config.session == "armed":
        client.arm()
    if config.posture != "UNKNOWN":
        client.posture_state = posture_policy.normalize_state(config.posture)
    return manager_module.R1CommandManager(command_client=client)


_RPC_CODE = re.compile(r"Unitree RPC code (-?\d+)")


@dataclass(frozen=True)
class CommandOutcome:
    state: MotionState
    reason: str
    code: Optional[int] = None


def command_outcome(label: str, result: Any = None, error: Optional[BaseException] = None) -> CommandOutcome:
    """What one R1CommandManager.execute call reports, as a lifecycle state.

    The R1 controller acknowledges a request; it reports no completion.
    """
    if error is None:
        return CommandOutcome(MotionState.ACKNOWLEDGED, f"{label} accepted by the R1 controller (completion is not reported)", 0)
    message = str(error)
    if isinstance(error, RuntimeError):
        if message.startswith("Robot command blocked"):
            return CommandOutcome(MotionState.REJECTED, message)
        match = _RPC_CODE.search(message)
        if match:
            code = int(match.group(1))
            if code == RPC_TIMEOUT:
                return CommandOutcome(MotionState.UNCONFIRMED, f"{label}: RPC timeout ({code}), outcome unknown", code)
            return CommandOutcome(MotionState.FAILED, f"{label} failed: Unitree RPC code {code}", code)
    if isinstance(error, ValueError):
        return CommandOutcome(MotionState.REJECTED, f"{label} refused by the R1 policy: {message}")
    return CommandOutcome(MotionState.UNCONFIRMED, f"{label}: {type(error).__name__} during the request, outcome unknown")
