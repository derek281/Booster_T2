"""The hardware backend with injected transports: no ROS, no robot."""

from __future__ import annotations

import pytest

from booster_t2_actions import APPROVED, ActionState, BackendUnavailable, RosRpcActionBackend
from booster_t2_actions.rpc_backend import RpcNoResponse, RpcServiceUnavailable, rclpy_rpc_call, status_update

S = ActionState


@pytest.mark.parametrize("status,state", [
    (0, S.ACKNOWLEDGED), (100, S.UNCONFIRMED), (400, S.REJECTED), (409, S.REJECTED), (429, S.REJECTED),
    (501, S.REJECTED), (502, S.REJECTED), (500, S.FAILED), (-1, S.FAILED), (777, S.FAILED),
])
def test_rpc_status_maps_to_a_truthful_state(status, state):
    update = status_update(status, "Wave Hand")
    assert update.state == state and update.code == status
    assert update.state != S.COMPLETED  # an RPC status never means the motion finished


def test_sends_the_approved_api_id_and_body_only():
    sent = []
    backend = RosRpcActionBackend(lambda api, body, timeout: sent.append((api, body, timeout)) or (0, ""))
    backend.start("r", APPROVED["get_up_walking"], 0.0)
    backend.start("r2", APPROVED["lie_down"], 0.0)
    assert sent == [(2025, '{"mode":2,"version":0}', 1.0), (2007, "", 1.0)]
    assert backend.drain(99.0) == []


def test_unconfigured_or_unreachable_service_sends_nothing():
    with pytest.raises(BackendUnavailable):
        RosRpcActionBackend(None).start("r", APPROVED["wave_hand"], 0.0)

    def down(*a):
        raise RpcServiceUnavailable("service down")

    with pytest.raises(BackendUnavailable):
        RosRpcActionBackend(down).start("r", APPROVED["wave_hand"], 0.0)


def test_no_response_is_unconfirmed_not_failed():
    def silent(*a):
        raise RpcNoResponse("no response")

    assert RosRpcActionBackend(silent).start("r", APPROVED["wave_hand"], 0.0).state == S.UNCONFIRMED


class FakeSrv:
    class Request:
        def __init__(self):
            self.msg = type("Msg", (), {"api_id": 0, "body": ""})()


class FakeFuture:
    def __init__(self, result=None):
        self._result = result
        self.cancelled = False

    def done(self):
        return self._result is not None

    def result(self):
        return self._result

    def cancel(self):
        self.cancelled = True


class FakeClient:
    def __init__(self, ready=True, response=None):
        self.ready, self.response, self.requests = ready, response, []

    def wait_for_service(self, timeout_sec):
        return self.ready

    def call_async(self, request):
        self.requests.append((request.msg.api_id, request.msg.body))
        self.future = FakeFuture(self.response)
        return self.future


class FakeNode:
    def __init__(self, client):
        self.client, self.created = client, []

    def create_client(self, srv, name):
        self.created.append((srv, name))
        return self.client


def test_rclpy_transport_contract_with_fakes():
    response = type("Resp", (), {"msg": type("M", (), {"status": 502, "body": "{}"})()})()
    node = FakeNode(FakeClient(response=response))
    call = rclpy_rpc_call(node, "/booster/rpc", srv_type=FakeSrv)
    assert call(2005, '{"x":1}', 0.1) == (502, "{}")
    assert node.created == [(FakeSrv, "/booster/rpc")] and node.client.requests == [(2005, '{"x":1}')]

    with pytest.raises(RpcServiceUnavailable):
        rclpy_rpc_call(FakeNode(FakeClient(ready=False)), "/booster/rpc", srv_type=FakeSrv)(2005, "", 0.1)
    silent = FakeNode(FakeClient(response=None))
    with pytest.raises(RpcNoResponse):
        rclpy_rpc_call(silent, "/booster/rpc", srv_type=FakeSrv)(2005, "", 0.02)
    assert silent.client.future.cancelled
    with pytest.raises(ValueError):
        rclpy_rpc_call(node, "", srv_type=FakeSrv)  # never guessed
