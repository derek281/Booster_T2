"""The dashboard must only be usable from this computer."""

import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from app.config.settings import Settings
from app.local_only import host_header_allowed, is_loopback
from app.main import create_app


def make_client(**kwargs) -> TestClient:
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
    return TestClient(app, **kwargs)


def test_local_browser_allowed():
    with make_client(base_url="http://localhost:8000", client=("127.0.0.1", 1)) as c:
        assert c.get("/api/health").status_code == 200


@pytest.mark.parametrize("peer", ["192.168.1.50", "10.0.0.7", "172.29.250.1"])
def test_other_computers_rejected(peer):
    with make_client(base_url="http://127.0.0.1:8000", client=(peer, 1)) as c:
        assert c.get("/api/health").status_code == 403
        assert c.post("/api/teleop/stop").status_code == 403
        with pytest.raises(WebSocketDisconnect):
            with c.websocket_connect("ws://127.0.0.1:8000/ws/telemetry") as ws:
                ws.receive_json()


def test_dns_rebinding_host_rejected():
    with make_client(base_url="http://evil.example.com:8000", client=("127.0.0.1", 1)) as c:
        assert c.get("/api/status").status_code == 403


def test_cross_origin_preflight_not_allowed():
    with make_client(base_url="http://127.0.0.1:8000", client=("127.0.0.1", 1)) as c:
        r = c.options(
            "/api/teleop/cmd-vel",
            headers={"Origin": "http://evil.example.com", "Access-Control-Request-Method": "POST"},
        )
        assert "access-control-allow-origin" not in r.headers


def test_helpers():
    assert is_loopback("127.0.0.1") and is_loopback("::1") and not is_loopback("192.168.0.2")
    assert not is_loopback(None) and not is_loopback("testclient")
    for ok in ("localhost:8000", "127.0.0.1", "[::1]:8000", "LOCALHOST"):
        assert host_header_allowed(ok)
    for bad in ("evil.com", "192.168.0.2:8000", "", None, "localhost.evil.com"):
        assert not host_header_allowed(bad)
