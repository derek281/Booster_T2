"""Hardware backend: the Booster locomotion RPC service (Stage 17).

The robot's own high-level action service, reached through the official
ROS 2 interface ``booster_interface/srv/RpcService``
(``ros2_ws/src/booster_ros2_interface``; request ``BoosterApiReqMsg{int64
api_id, string body}``, response ``BoosterApiRespMsg{int64 status, string
body}``). This is the same request ``B1LocoClient`` sends: an approved
``LocoApiId`` and the JSON body of its ``*Parameter::ToJson()``.

What the robot reports: an RPC status. Status 0 means the request was
accepted (ACKNOWLEDGED), not that the motion finished; the SDK reports no
completion. No response means the outcome is unknown (UNCONFIRMED).

The transport is injected (``RpcCall``). ``rclpy_rpc_call`` builds the
production one on a host-owned rclpy node; ``rclpy`` and ``booster_interface``
are imported only when it is called, and nothing in this repository calls it
while physical execution is disabled. The service name has no default: the
robot's service name is configuration, never guessed.
"""

from __future__ import annotations

import json
import time
from typing import Any, Callable, Optional

from booster_t2_actions.backends import BackendUnavailable, BackendUpdate
from booster_t2_actions.catalog import RPC_STATUS, ActionSpec
from booster_t2_actions.lifecycle import ActionState

# (api_id, json body, timeout seconds) -> (status, response body)
RpcCall = Callable[[int, str, float], tuple[int, str]]

# SDK default response wait for B1LocoClient requests (rpc_client.hpp: 1000 ms).
DEFAULT_RPC_TIMEOUT_S = 1.0

_REJECTED = {400, 409, 429, 501, 502}


class RpcServiceUnavailable(RuntimeError):
    """The RPC service is not reachable; nothing was sent."""


class RpcNoResponse(RuntimeError):
    """The request was sent and no response arrived in time."""


def encode_body(spec: ActionSpec) -> str:
    return json.dumps(dict(spec.body), separators=(",", ":"), sort_keys=True) if spec.body else ""


def status_update(status: int, label: str) -> BackendUpdate:
    """The lifecycle report for one RPC status (rpc/error.hpp)."""
    name = RPC_STATUS.get(status, "Unknown")
    if status == 0:
        return BackendUpdate(ActionState.ACKNOWLEDGED, f"{label} accepted by the robot (completion is not reported)", 0)
    if status == 100:
        return BackendUpdate(ActionState.UNCONFIRMED, f"{label}: RPC timeout, outcome unknown", status)
    if status in _REJECTED:
        return BackendUpdate(ActionState.REJECTED, f"robot refused {label}: {name} ({status})", status)
    return BackendUpdate(ActionState.FAILED, f"{label} failed: {name} ({status})", status)


class RosRpcActionBackend:
    """Sends approved actions to the robot's RPC service; acknowledgement only."""

    kind = "hardware"

    def __init__(self, call: Optional[RpcCall] = None, *, timeout_s: float = DEFAULT_RPC_TIMEOUT_S, unavailable: Optional[str] = None) -> None:
        self._call = call
        self._timeout_s = timeout_s
        self._unavailable = unavailable

    def unavailable_reason(self) -> Optional[str]:
        if self._call is None:
            return self._unavailable or "no Booster RPC service is configured"
        return None

    def start(self, request_id: str, spec: ActionSpec, now: float) -> BackendUpdate:
        reason = self.unavailable_reason()
        if reason is not None:
            raise BackendUnavailable(reason)
        assert self._call is not None
        try:
            status, response_body = self._call(spec.api_id, encode_body(spec), self._timeout_s)
        except RpcServiceUnavailable as exc:
            raise BackendUnavailable(str(exc)) from exc
        except RpcNoResponse:
            return BackendUpdate(ActionState.UNCONFIRMED, f"{spec.label}: no response from the robot, outcome unknown")
        update = status_update(int(status), spec.label)
        if response_body:
            return BackendUpdate(update.state, update.reason + "; " + response_body, update.code)
        return update

    def drain(self, now: float) -> list[tuple[str, BackendUpdate, float]]:
        return []  # the RPC reports nothing after its response


def rclpy_rpc_call(node: Any, service_name: str, srv_type: Any = None, *, wait_s: float = 0.5) -> RpcCall:
    """The production transport on a host-owned rclpy node (spun by the host).

    Imports ``booster_interface.srv.RpcService`` only here (``srv_type`` is
    injectable for contract tests).
    """
    if not service_name:
        raise ValueError("the Booster RPC service name must be configured")
    if srv_type is None:
        from booster_interface.srv import RpcService as srv_type  # noqa: N813 - lazy, robot-side only
    client = node.create_client(srv_type, service_name)

    def call(api_id: int, body: str, timeout_s: float) -> tuple[int, str]:
        if not client.wait_for_service(timeout_sec=wait_s):
            raise RpcServiceUnavailable(f"{service_name} not available")
        request = srv_type.Request()
        request.msg.api_id = int(api_id)
        request.msg.body = body
        future = client.call_async(request)
        deadline = time.monotonic() + timeout_s
        while not future.done():
            if time.monotonic() >= deadline:
                future.cancel()
                raise RpcNoResponse(f"{service_name}: no response within {timeout_s} s")
            time.sleep(0.005)
        response = future.result()
        return int(response.msg.status), str(response.msg.body)

    return call
