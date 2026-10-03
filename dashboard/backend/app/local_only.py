"""Restrict the dashboard to the computer it runs on.

The dashboard is operated only from the robot workstation itself. Binding to
127.0.0.1 already keeps other machines out; this middleware is a second,
independent check that also covers WebSockets:

* the TCP peer must be a loopback address, and
* the Host header must be localhost / 127.0.0.1 / [::1], which blocks DNS
  rebinding (a web page in the local browser reaching the API via a hostname
  it controls).

Anything else gets 403 (HTTP) or a policy-violation close (WebSocket).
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
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] not in ("http", "websocket"):
            await self.app(scope, receive, send)
            return

        client = scope.get("client")
        headers = dict(scope.get("headers") or [])
        host = headers.get(b"host", b"").decode("latin-1")
        if is_loopback(client[0] if client else None) and host_header_allowed(host):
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
