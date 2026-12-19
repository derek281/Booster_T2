"""Restrict the dashboard to loopback or one explicitly allowed simulation peer.

The default requires a loopback TCP peer and a loopback Host header. The
simulation launcher can allow one explicitly configured LAN peer and Host.
Both checks apply to HTTP and WebSocket connections.
"""

from __future__ import annotations

import ipaddress
import json
from typing import Any, Awaitable, Callable

from app.models.common import ApiErrorBody, ErrorCode

Scope = dict[str, Any]
Receive = Callable[[], Awaitable[dict[str, Any]]]
Send = Callable[[dict[str, Any]], Awaitable[None]]
ASGIApp = Callable[[Scope, Receive, Send], Awaitable[None]]

ALLOWED_HOSTNAMES = {"localhost", "127.0.0.1", "::1"}

# Common error body (Stage 06), code LOCAL_ONLY.
FORBIDDEN_BODY = json.dumps(
    {"detail": ApiErrorBody(code=ErrorCode.LOCAL_ONLY, message="Dashboard accepts connections from this computer only").model_dump(mode="json")}
).encode()


def is_loopback(address: str | None) -> bool:
    if not address:
        return False
    try:
        return ipaddress.ip_address(address).is_loopback
    except ValueError:
        return False


def host_header_allowed(raw: str | None) -> bool:
    if not raw:
        return False
    host = raw.strip().lower()
    if host.startswith("["):  # [::1]:8000
        host = host[1 : host.find("]")] if "]" in host else host
    else:
        host = host.rsplit(":", 1)[0] if host.count(":") == 1 else host
    return host in ALLOWED_HOSTNAMES


class LocalOnlyMiddleware:
    def __init__(self, app: ASGIApp, lan_host: str | None = None, lan_client: str | None = None) -> None:
        self.app = app
        self.lan_host = lan_host
        self.lan_client = lan_client

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] not in ("http", "websocket"):
            await self.app(scope, receive, send)
            return

        client = scope.get("client")
        headers = dict(scope.get("headers") or [])
        host = headers.get(b"host", b"").decode("latin-1")
        address = client[0] if client else None
        local = is_loopback(address) and host_header_allowed(host)
        # Docker publishes this service on host loopback. Its forwarded peer
        # appears as the container's default gateway on the bridge network.
        try:
            with open("/proc/net/route", encoding="ascii") as routes:
                gateway_hex = next(
                    fields[2] for line in routes if (fields := line.split()) and fields[1] == "00000000"
                )
            gateway = str(ipaddress.IPv4Address(bytes.fromhex(gateway_hex)[::-1]))
        except (OSError, StopIteration, ValueError):
            gateway = None
        if address == gateway and host_header_allowed(host):
            local = True
        origin = headers.get(b"origin")
        lan = (
            self.lan_host and self.lan_client and address == self.lan_client
            and host.split(":", 1)[0] == self.lan_host
            and (origin is None or origin == f"http://{host}".encode("latin-1"))
        )
        if local or lan:
            await self.app(scope, receive, send)
            return

        if scope["type"] == "websocket":
            await send({"type": "websocket.close", "code": 1008})
            return
        body = FORBIDDEN_BODY
        await send(
            {
                "type": "http.response.start",
                "status": 403,
                "headers": [
                    (b"content-type", b"application/json"),
                    (b"content-length", str(len(body)).encode()),
                ],
            }
        )
        await send({"type": "http.response.body", "body": body})
