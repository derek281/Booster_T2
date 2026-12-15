# Source atlas · Part 36

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_035.md) · [Next part](part_037.md)

<a id="f-1344d4e65034a9"></a>

#### 10.256 Booster_T2/dashboard/backend/app/local_only.py

- Package and format — · python · dashboard Python service. 86 lines.
- Role Restrict the dashboard to the computer it runs on..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](#f-ce95fbc39a4e86).
- Referenced by [Booster_T2/dashboard/backend/app/main.py](#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/tests/test_local_only.py](part_046.md#f-ac3c5e4f36ed79).
- Definitions is_loopback L36, host_header_allowed L45, LocalOnlyMiddleware L56, __init__ L57, __call__ L60.

**Original source with line numbers**

```python
    1  """Restrict the dashboard to the computer it runs on.
    2  
    3  The dashboard is operated only from the robot workstation itself. Binding to
    4  127.0.0.1 already keeps other machines out; this middleware is a second,
    5  independent check that also covers WebSockets:
    6  
    7  * the TCP peer must be a loopback address, and
    8  * the Host header must be localhost / 127.0.0.1 / [::1], which blocks DNS
    9    rebinding (a web page in the local browser reaching the API via a hostname
   10    it controls).
   11  
   12  Anything else gets 403 (HTTP) or a policy-violation close (WebSocket).
   13  """
   14  
   15  from __future__ import annotations
   16  
   17  import ipaddress
   18  import json
   19  from typing import Any, Awaitable, Callable
   20  
   21  from app.models.common import ApiErrorBody, ErrorCode
   22  
   23  Scope = dict[str, Any]
   24  Receive = Callable[[], Awaitable[dict[str, Any]]]
   25  Send = Callable[[dict[str, Any]], Awaitable[None]]
   26  ASGIApp = Callable[[Scope, Receive, Send], Awaitable[None]]
   27  
   28  ALLOWED_HOSTNAMES = {"localhost", "127.0.0.1", "::1"}
   29  
   30  # Common error body (Stage 06), code LOCAL_ONLY.
   31  FORBIDDEN_BODY = json.dumps(
   32      {"detail": ApiErrorBody(code=ErrorCode.LOCAL_ONLY, message="Dashboard accepts connections from this computer only").model_dump(mode="json")}
   33  ).encode()
   34  
   35  
   36  def is_loopback(address: str | None) -> bool:
   37      if not address:
   38          return False
   39      try:
   40          return ipaddress.ip_address(address).is_loopback
   41      except ValueError:
   42          return False
   43  
   44  
   45  def host_header_allowed(raw: str | None) -> bool:
   46      if not raw:
   47          return False
   48      host = raw.strip().lower()
   49      if host.startswith("["):  # [::1]:8000
   50          host = host[1 : host.find("]")] if "]" in host else host
   51      else:
   52          host = host.rsplit(":", 1)[0] if host.count(":") == 1 else host
   53      return host in ALLOWED_HOSTNAMES
   54  
   55  
   56  class LocalOnlyMiddleware:
   57      def __init__(self, app: ASGIApp) -> None:
   58          self.app = app
   59  
   60      async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
   61          if scope["type"] not in ("http", "websocket"):
   62              await self.app(scope, receive, send)
   63              return
   64  
   65          client = scope.get("client")
   66          headers = dict(scope.get("headers") or [])
   67          host = headers.get(b"host", b"").decode("latin-1")
   68          if is_loopback(client[0] if client else None) and host_header_allowed(host):
   69              await self.app(scope, receive, send)
   70              return
   71  
   72          if scope["type"] == "websocket":
   73              await send({"type": "websocket.close", "code": 1008})
   74              return
   75          body = FORBIDDEN_BODY
   76          await send(
   77              {
   78                  "type": "http.response.start",
   79                  "status": 403,
   80                  "headers": [
   81                      (b"content-type", b"application/json"),
   82                      (b"content-length", str(len(body)).encode()),
   83                  ],
   84              }
   85          )
   86          await send({"type": "http.response.body", "body": body})
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Restrict the dashboard to the computer it runs on. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The dashboard is operated only from the robot workstation itself. Binding to | Statement / continuation | Contributes The dashboard is operated only from the robot workstation itself. Binding to to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | 127.0.0.1 already keeps other machines out; this middleware is a second, | Statement / continuation | Contributes 127.0.0.1 already keeps other machines out; this middleware is a second, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | independent check that also covers WebSockets: | Statement / continuation | Contributes independent check that also covers WebSockets: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | * the TCP peer must be a loopback address, and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * the Host header must be localhost / 127.0.0.1 / [::1], which blocks DNS | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | rebinding (a web page in the local browser reaching the API via a hostname | Statement / continuation | Contributes rebinding (a web page in the local browser reaching the API via a hostname to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | it controls). | Statement / continuation | Contributes it controls). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | Anything else gets 403 (HTTP) or a policy-violation close (WebSocket). | Statement / continuation | Contributes Anything else gets 403 (HTTP) or a policy-violation close (WebSocket). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | import ipaddress | Python import | import ipaddress | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from typing import Any, Awaitable, Callable | Python import | from typing import Any, Awaitable, Callable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from app.models.common import ApiErrorBody, ErrorCode | Python import | from app.models.common import ApiErrorBody, ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | Scope = dict[str, Any] | Assignment / annotation | Updates Scope from dict[str, Any]. | Evaluated in module / file scope; state changes may affect later calls. | Scope |
| 24 | Receive = Callable[[], Awaitable[dict[str, Any]]] | Assignment / annotation | Updates Receive from Callable[[], Awaitable[dict[str, Any]]]. | Evaluated in module / file scope; state changes may affect later calls. | Receive |
| 25 | Send = Callable[[dict[str, Any]], Awaitable[None]] | Assignment / annotation | Updates Send from Callable[[dict[str, Any]], Awaitable[None]]. | Evaluated in module / file scope; state changes may affect later calls. | Send |
| 26 | ASGIApp = Callable[[Scope, Receive, Send], Awaitable[None]] | Assignment / annotation | Updates ASGIApp from Callable[[Scope, Receive, Send], Awaitable[None]]. | Evaluated in module / file scope; state changes may affect later calls. | ASGIApp |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | ALLOWED_HOSTNAMES = {"localhost", "127.0.0.1", "::1"} | Assignment / annotation | Updates ALLOWED_HOSTNAMES from {'localhost', '127.0.0.1', '::1'}. | Evaluated in module / file scope; state changes may affect later calls. | ALLOWED_HOSTNAMES |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | # Common error body (Stage 06), code LOCAL_ONLY. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | FORBIDDEN_BODY = json.dumps( | Assignment / annotation | Updates FORBIDDEN_BODY from json.dumps({'detail': ApiErrorBody(code=ErrorCode.LOCAL_ONLY, message='Dashboard accepts connections from this computer only').model_dump(mode='json')}).encode…. | Evaluated in module / file scope; state changes may affect later calls. | FORBIDDEN_BODY |
| 32 | {"detail": ApiErrorBody(code=ErrorCode.LOCAL_ONLY, message="Dashboard accepts connections from this computer only").model_dump(mode="json")} | Function or method call | Applies ApiErrorBody(code=ErrorCode.LOCAL_ONLY, message='Dashboard accepts connections from this computer only').model_dump to the configured arguments. | Runs when module / file scope reaches the expression. | ApiErrorBody(code=ErrorCode.LOCAL_ONLY, message='Dashboard accepts connections from this computer only').model_dump |
| 33 | ).encode() | Statement / continuation | Contributes ).encode() to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def is_loopback(address: str \| None) -&gt; bool: | Function definition | Binds is_loopback with arguments address: str \| None . | Defines the callable during module or class initialization; body runs on invocation. | is_loopback |
| 37 | if not address: | Conditional | Checks not address. | Only the matching branch executes in is_loopback. | Branch body |
| 38 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 39 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in is_loopback; effects depend on adjacent lines. | Enclosing construct |
| 40 | return ipaddress.ip_address(address).is_loopback | Return | Exits with ipaddress.ip_address(address).is_loopback. | Control and any result return to the caller. | Caller |
| 41 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in is_loopback; effects depend on adjacent lines. | Enclosing construct |
| 42 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def host_header_allowed(raw: str \| None) -&gt; bool: | Function definition | Binds host_header_allowed with arguments raw: str \| None . | Defines the callable during module or class initialization; body runs on invocation. | host_header_allowed |
| 46 | if not raw: | Conditional | Checks not raw. | Only the matching branch executes in host_header_allowed. | Branch body |
| 47 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 48 | host = raw.strip().lower() | Assignment / annotation | Updates host from raw.strip().lower(). | Evaluated in host_header_allowed; state changes may affect later calls. | host |
| 49 | if host.startswith("["):  # [::1]:8000 | Conditional | Checks host.startswith('['). | Only the matching branch executes in host_header_allowed. | Branch body |
| 50 | host = host[1 : host.find("]")] if "]" in host else host | Assignment / annotation | Updates host from host[1:host.find(']')] if ']' in host else host. | Evaluated in host_header_allowed; state changes may affect later calls. | host |
| 51 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in host_header_allowed; effects depend on adjacent lines. | Enclosing construct |
| 52 | host = host.rsplit(":", 1)[0] if host.count(":") == 1 else host | Assignment / annotation | Updates host from host.rsplit(':', 1)[0] if host.count(':') == 1 else host. | Evaluated in host_header_allowed; state changes may affect later calls. | host |
| 53 | return host in ALLOWED_HOSTNAMES | Return | Exits with host in ALLOWED_HOSTNAMES. | Control and any result return to the caller. | Caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | class LocalOnlyMiddleware: | Class definition | Binds LocalOnlyMiddleware with bases object. | Class body is evaluated when the definition is reached. | LocalOnlyMiddleware |
| 57 | def __init__(self, app: ASGIApp) -&gt; None: | Function definition | Binds __init__ with arguments self, app: ASGIApp . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 58 | self.app = app | Assignment / annotation | Updates self.app from app. | Evaluated in LocalOnlyMiddleware.__init__; state changes may affect later calls. | self.app |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | async def __call__(self, scope: Scope, receive: Receive, send: Send) -&gt; None: | Asynchronous function | Binds __call__ with arguments self, scope: Scope, receive: Receive, send: Send . | Body runs when called; await points may yield to the event loop. | __call__ |
| 61 | if scope["type"] not in ("http", "websocket"): | Conditional | Checks scope['type'] not in ('http', 'websocket'). | Only the matching branch executes in LocalOnlyMiddleware.__call__. | Branch body |
| 62 | await self.app(scope, receive, send) | Function or method call | Applies self.app to scope, receive, send. | Runs when LocalOnlyMiddleware.__call__ reaches the expression. | self.app |
| 63 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | client = scope.get("client") | Assignment / annotation | Updates client from scope.get('client'). | Evaluated in LocalOnlyMiddleware.__call__; state changes may affect later calls. | client |
| 66 | headers = dict(scope.get("headers") or []) | Assignment / annotation | Updates headers from dict(scope.get('headers') or []). | Evaluated in LocalOnlyMiddleware.__call__; state changes may affect later calls. | headers |
| 67 | host = headers.get(b"host", b"").decode("latin-1") | Assignment / annotation | Updates host from headers.get(b'host', b'').decode('latin-1'). | Evaluated in LocalOnlyMiddleware.__call__; state changes may affect later calls. | host |
| 68 | if is_loopback(client[0] if client else None) and host_header_allowed(host): | Conditional | Checks is_loopback(client[0] if client else None) and host_header_allowed(host). | Only the matching branch executes in LocalOnlyMiddleware.__call__. | Branch body |
| 69 | await self.app(scope, receive, send) | Function or method call | Applies self.app to scope, receive, send. | Runs when LocalOnlyMiddleware.__call__ reaches the expression. | self.app |
| 70 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | if scope["type"] == "websocket": | Conditional | Checks scope['type'] == 'websocket'. | Only the matching branch executes in LocalOnlyMiddleware.__call__. | Branch body |
| 73 | await send({"type": "websocket.close", "code": 1008}) | Function or method call | Applies send to {'type': 'websocket.close', 'code': 1008}. | Runs when LocalOnlyMiddleware.__call__ reaches the expression. | send |
| 74 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 75 | body = FORBIDDEN_BODY | Assignment / annotation | Updates body from FORBIDDEN_BODY. | Evaluated in LocalOnlyMiddleware.__call__; state changes may affect later calls. | body |
| 76 | await send( | Function or method call | Applies send to {'type': 'http.response.start', 'status': 403, 'headers': [(b'content-type', b'application/json'), (b'content-length', str(len(body)).encode())]}. | Runs when LocalOnlyMiddleware.__call__ reaches the expression. | send |
| 77 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | "type": "http.response.start", | Statement / continuation | Contributes "type": "http.response.start", to the surrounding expression, declaration or configuration. | Interpreted in LocalOnlyMiddleware.__call__; effects depend on adjacent lines. | Enclosing construct |
| 79 | "status": 403, | Statement / continuation | Contributes "status": 403, to the surrounding expression, declaration or configuration. | Interpreted in LocalOnlyMiddleware.__call__; effects depend on adjacent lines. | Enclosing construct |
| 80 | "headers": [ | Statement / continuation | Contributes "headers": [ to the surrounding expression, declaration or configuration. | Interpreted in LocalOnlyMiddleware.__call__; effects depend on adjacent lines. | Enclosing construct |
| 81 | (b"content-type", b"application/json"), | Statement / continuation | Contributes (b"content-type", b"application/json"), to the surrounding expression, declaration or configuration. | Interpreted in LocalOnlyMiddleware.__call__; effects depend on adjacent lines. | Enclosing construct |
| 82 | (b"content-length", str(len(body)).encode()), | Function or method call | Applies str(len(body)).encode to the configured arguments. | Runs when LocalOnlyMiddleware.__call__ reaches the expression. | str(len(body)).encode |
| 83 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | await send({"type": "http.response.body", "body": body}) | Function or method call | Applies send to {'type': 'http.response.body', 'body': body}. | Runs when LocalOnlyMiddleware.__call__ reaches the expression. | send |

<a id="f-d38f9ff942dcd6"></a>

#### 10.257 Booster_T2/dashboard/backend/app/main.py

- Package and format — · python · dashboard Python service. 112 lines.
- Role FastAPI entry point..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/router.py](part_035.md#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/local_only.py](#f-1344d4e65034a9), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/websocket/telemetry.py](part_043.md#f-fadf506236a631).
- Referenced by [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](part_045.md#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_booster_sdk_motion_wiring.py](part_045.md#f-1eac67a6508c79), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_config.py](part_046.md#f-30e2ceb74c04ad), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb), [Booster_T2/dashboard/backend/tests/test_identity_contract.py](part_046.md#f-3b52bfb50b4310), [Booster_T2/dashboard/backend/tests/test_local_only.py](part_046.md#f-ac3c5e4f36ed79), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9), [Booster_T2/dashboard/backend/tests/test_robot_selection.py](part_048.md#f-969482375dd55e), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py](part_002.md#f-f57f23ecd4f5de), [Booster_T2/ros2_ws/src/booster_t2_perception/test/test_copyright.py](part_013.md#f-e1bd7d062ae94c), [Booster_T2/ros2_ws/src/booster_t2_perception/test/test_flake8.py](part_013.md#f-0528caeb96de46), [Booster_T2/ros2_ws/src/booster_t2_perception/test/test_pep257.py](part_013.md#f-a323ee28984ed9).
- Definitions SpaStaticFiles L40, create_app L52, get_response L43, lifespan L64.

**Original source with line numbers**

```python
    1  """FastAPI entry point.
    2  
    3  Run with scripts/start_dashboard.sh, then open http://127.0.0.1:8000.
    4  The backend serves the built UI and the API on 127.0.0.1 only.
    5  
    6  Architecture: browser -> REST/WebSocket -> this backend -> robot registry ->
    7  robot adapter / runtime -> vendor high-level SDK. The browser never talks to
    8  ROS, DDS or an SDK directly. API conventions: docs/stage06_common_backend_api.md.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import asyncio
   14  
   15  import logging
   16  from contextlib import asynccontextmanager
   17  from pathlib import Path
   18  from typing import Any, AsyncIterator, Optional
   19  
   20  from fastapi import FastAPI
   21  from fastapi.staticfiles import StaticFiles
   22  from starlette.exceptions import HTTPException as StarletteHTTPException
   23  
   24  from app import __version__
   25  from app.api.errors import install_error_handlers
   26  from app.api.router import api_router
   27  from app.config.settings import Settings, get_settings
   28  from app.local_only import LocalOnlyMiddleware
   29  from app.models.status import Severity
   30  from app.robots.registry import RobotRegistry
   31  from app.services.container import build_services
   32  from app.services.log_service import LogServiceHandler
   33  from app.websocket.telemetry import router as ws_router
   34  
   35  logger = logging.getLogger("app")
   36  
   37  FRONTEND_DIST = Path(__file__).resolve().parents[2] / "frontend" / "dist"
   38  
   39  
   40  class SpaStaticFiles(StaticFiles):
   41      """Static files with index.html fallback for client-side routes."""
   42  
   43      async def get_response(self, path, scope):  # type: ignore[no-untyped-def]
   44          try:
   45              return await super().get_response(path, scope)
   46          except StarletteHTTPException as exc:
   47              if exc.status_code == 404 and not path.startswith(("api", "ws")):
   48                  return await super().get_response("index.html", scope)
   49              raise
   50  
   51  
   52  def create_app(
   53      settings: Optional[Settings] = None,
   54      feed: Optional[Any] = None,
   55      run_background: bool = True,
   56      registry: Optional[RobotRegistry] = None,
   57      physical_policy: Optional[Any] = None,
   58  ) -> FastAPI:
   59      """``physical_policy`` is a test-only injection point (Stage 22); production selects the policy for its configured runtime."""
   60      settings = settings or get_settings()
   61      services = build_services(settings, feed, registry, physical_policy)
   62  
   63      @asynccontextmanager
   64      async def lifespan(app: FastAPI) -> AsyncIterator[None]:
   65          handler = LogServiceHandler(services.logs)
   66          logging.getLogger("app").addHandler(handler)
   67          services.logs.add(
   68              Severity.WARN if settings.mock_mode else Severity.INFO,
   69              "dashboard",
   70              f"Backend {__version__} started in {settings.mode} mode"
   71              + (f" (scenario: {settings.mock_scenario})" if settings.mock_mode else ""),
   72              category="backend", code="backend_started",
   73          )
   74          # Stage 10: the runtime manager starts the process's one runtime
   75          # (Booster feed) and records the outcome; a failed start is reported
   76          # by /api/health instead of preventing the dashboard from serving.
   77          # Dual-robot mock mode: co-hosted simulations start after the owner.
   78          await services.runtime_manager.start_all()
   79          if run_background:
   80              await services.hub.start()
   81          else:
   82              services.hub.tick()
   83          try:
   84              yield
   85          finally:
   86              await services.hub.stop()
   87              services.perception_runtime.shutdown()
   88              # RTAB-Map writes its database when it stops: wait for it (off the event loop).
   89              await asyncio.to_thread(services.mapping.shutdown)
   90              await services.runtime_manager.stop_all()
   91              logging.getLogger("app").removeHandler(handler)
   92  
   93      app = FastAPI(title="Robot Dashboard API", version=__version__, lifespan=lifespan)
   94      app.state.services = services
   95      # Only this computer may use the dashboard (see app/local_only.py). No CORS
   96      # middleware: the UI is served from the same origin, so cross-origin
   97      # browser requests are refused by default.
   98      app.add_middleware(LocalOnlyMiddleware)
   99  
  100      # One error shape for every failure: {"detail": ApiErrorBody} (Stage 06).
  101      install_error_handlers(app)
  102  
  103      app.include_router(api_router)
  104      app.include_router(ws_router)
  105  
  106      # Serve the built frontend (frontend/dist) from the same local origin.
  107      if FRONTEND_DIST.is_dir():
  108          app.mount("/", SpaStaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")
  109      return app
  110  
  111  
  112  app = create_app()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """FastAPI entry point. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Run with scripts/start_dashboard.sh, then open http://127.0.0.1:8000. | Statement / continuation | Contributes Run with scripts/start_dashboard.sh, then open http://127.0.0.1:8000. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | The backend serves the built UI and the API on 127.0.0.1 only. | Statement / continuation | Contributes The backend serves the built UI and the API on 127.0.0.1 only. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | Architecture: browser -&gt; REST/WebSocket -&gt; this backend -&gt; robot registry -&gt; | Statement / continuation | Contributes Architecture: browser -&gt; REST/WebSocket -&gt; this backend -&gt; robot registry -&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | robot adapter / runtime -&gt; vendor high-level SDK. The browser never talks to | Statement / continuation | Contributes robot adapter / runtime -&gt; vendor high-level SDK. The browser never talks to to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ROS, DDS or an SDK directly. API conventions: docs/stage06_common_backend_api.md. | Statement / continuation | Contributes ROS, DDS or an SDK directly. API conventions: docs/stage06_common_backend_api.md. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from contextlib import asynccontextmanager | Python import | from contextlib import asynccontextmanager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from typing import Any, AsyncIterator, Optional | Python import | from typing import Any, AsyncIterator, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from fastapi import FastAPI | Python import | from fastapi import FastAPI | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from fastapi.staticfiles import StaticFiles | Python import | from fastapi.staticfiles import StaticFiles | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from starlette.exceptions import HTTPException as StarletteHTTPException | Python import | from starlette.exceptions import HTTPException as StarletteHTTPException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from app import __version__ | Python import | from app import __version__ | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.api.errors import install_error_handlers | Python import | from app.api.errors import install_error_handlers | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.api.router import api_router | Python import | from app.api.router import api_router | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.config.settings import Settings, get_settings | Python import | from app.config.settings import Settings, get_settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.local_only import LocalOnlyMiddleware | Python import | from app.local_only import LocalOnlyMiddleware | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.services.container import build_services | Python import | from app.services.container import build_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.services.log_service import LogServiceHandler | Python import | from app.services.log_service import LogServiceHandler | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.websocket.telemetry import router as ws_router | Python import | from app.websocket.telemetry import router as ws_router | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | logger = logging.getLogger("app") | Assignment / annotation | Updates logger from logging.getLogger('app'). | Evaluated in module / file scope; state changes may affect later calls. | logger |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | FRONTEND_DIST = Path(__file__).resolve().parents[2] / "frontend" / "dist" | Assignment / annotation | Updates FRONTEND_DIST from Path(__file__).resolve().parents[2] / 'frontend' / 'dist'. | Evaluated in module / file scope; state changes may affect later calls. | FRONTEND_DIST |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class SpaStaticFiles(StaticFiles): | Class definition | Binds SpaStaticFiles with bases StaticFiles. | Class body is evaluated when the definition is reached. | SpaStaticFiles |
| 41 | """Static files with index.html fallback for client-side routes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | async def get_response(self, path, scope):  # type: ignore[no-untyped-def] | Asynchronous function | Binds get_response with arguments self, path, scope . | Body runs when called; await points may yield to the event loop. | get_response |
| 44 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in SpaStaticFiles.get_response; effects depend on adjacent lines. | Enclosing construct |
| 45 | return await super().get_response(path, scope) | Return | Exits with await super().get_response(path, scope). | Control and any result return to the caller. | Caller |
| 46 | except StarletteHTTPException as exc: | Statement / continuation | Contributes except StarletteHTTPException as exc: to the surrounding expression, declaration or configuration. | Interpreted in SpaStaticFiles.get_response; effects depend on adjacent lines. | Enclosing construct |
| 47 | if exc.status_code == 404 and not path.startswith(("api", "ws")): | Conditional | Checks exc.status_code == 404 and (not path.startswith(('api', 'ws'))). | Only the matching branch executes in SpaStaticFiles.get_response. | Branch body |
| 48 | return await super().get_response("index.html", scope) | Return | Exits with await super().get_response('index.html', scope). | Control and any result return to the caller. | Caller |
| 49 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def create_app( | Function definition | Binds create_app with arguments settings: Optional[Settings]=None, feed: Optional[Any]=None, run_background: bool=True, registry: Optional[RobotRegistry]=None, p… . | Defines the callable during module or class initialization; body runs on invocation. | create_app |
| 53 | settings: Optional[Settings] = None, | Statement / continuation | Contributes settings: Optional[Settings] = None, to the surrounding expression, declaration or configuration. | Interpreted in create_app; effects depend on adjacent lines. | Enclosing construct |
| 54 | feed: Optional[Any] = None, | Statement / continuation | Contributes feed: Optional[Any] = None, to the surrounding expression, declaration or configuration. | Interpreted in create_app; effects depend on adjacent lines. | Enclosing construct |
| 55 | run_background: bool = True, | Statement / continuation | Contributes run_background: bool = True, to the surrounding expression, declaration or configuration. | Interpreted in create_app; effects depend on adjacent lines. | Enclosing construct |
| 56 | registry: Optional[RobotRegistry] = None, | Statement / continuation | Contributes registry: Optional[RobotRegistry] = None, to the surrounding expression, declaration or configuration. | Interpreted in create_app; effects depend on adjacent lines. | Enclosing construct |
| 57 | physical_policy: Optional[Any] = None, | Statement / continuation | Contributes physical_policy: Optional[Any] = None, to the surrounding expression, declaration or configuration. | Interpreted in create_app; effects depend on adjacent lines. | Enclosing construct |
| 58 | ) -&gt; FastAPI: | Statement / continuation | Contributes ) -&gt; FastAPI: to the surrounding expression, declaration or configuration. | Interpreted in create_app; effects depend on adjacent lines. | Enclosing construct |
| 59 | """``physical_policy`` is a test-only injection point (Stage 22); production selects the policy for its configured runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 60 | settings = settings or get_settings() | Assignment / annotation | Updates settings from settings or get_settings(). | Evaluated in create_app; state changes may affect later calls. | settings |
| 61 | services = build_services(settings, feed, registry, physical_policy) | Assignment / annotation | Updates services from build_services(settings, feed, registry, physical_policy). | Evaluated in create_app; state changes may affect later calls. | services |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | @asynccontextmanager | Statement / continuation | Contributes @asynccontextmanager to the surrounding expression, declaration or configuration. | Interpreted in create_app; effects depend on adjacent lines. | Enclosing construct |
| 64 | async def lifespan(app: FastAPI) -&gt; AsyncIterator[None]: | Asynchronous function | Binds lifespan with arguments app: FastAPI . | Body runs when called; await points may yield to the event loop. | lifespan |
| 65 | handler = LogServiceHandler(services.logs) | Assignment / annotation | Updates handler from LogServiceHandler(services.logs). | Evaluated in create_app.lifespan; state changes may affect later calls. | handler |
| 66 | logging.getLogger("app").addHandler(handler) | Function or method call | Applies logging.getLogger('app').addHandler to handler. | Runs when create_app.lifespan reaches the expression. | logging.getLogger('app').addHandler |
| 67 | services.logs.add( | Function or method call | Applies services.logs.add to Severity.WARN if settings.mock_mode else Severity.INFO, 'dashboard', f'Backend {__version__} started in {settings.mode} mode' + (f' (scenario: {…. | Runs when create_app.lifespan reaches the expression. | services.logs.add |
| 68 | Severity.WARN if settings.mock_mode else Severity.INFO, | Statement / continuation | Contributes Severity.WARN if settings.mock_mode else Severity.INFO, to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 69 | "dashboard", | Statement / continuation | Contributes "dashboard", to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 70 | f"Backend {__version__} started in {settings.mode} mode" | Statement / continuation | Contributes f"Backend {__version__} started in {settings.mode} mode" to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 71 | + (f" (scenario: {settings.mock_scenario})" if settings.mock_mode else ""), | Statement / continuation | Contributes + (f" (scenario: {settings.mock_scenario})" if settings.mock_mode else ""), to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 72 | category="backend", code="backend_started", | Statement / continuation | Contributes category="backend", code="backend_started", to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 73 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | # Stage 10: the runtime manager starts the process's one runtime | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | # (Booster feed) and records the outcome; a failed start is reported | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | # by /api/health instead of preventing the dashboard from serving. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | # Dual-robot mock mode: co-hosted simulations start after the owner. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | await services.runtime_manager.start_all() | Function or method call | Applies services.runtime_manager.start_all to the configured arguments. | Runs when create_app.lifespan reaches the expression. | services.runtime_manager.start_all |
| 79 | if run_background: | Conditional | Checks run_background. | Only the matching branch executes in create_app.lifespan. | Branch body |
| 80 | await services.hub.start() | Function or method call | Applies services.hub.start to the configured arguments. | Runs when create_app.lifespan reaches the expression. | services.hub.start |
| 81 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 82 | services.hub.tick() | Function or method call | Applies services.hub.tick to the configured arguments. | Runs when create_app.lifespan reaches the expression. | services.hub.tick |
| 83 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 84 | yield | Statement / continuation | Contributes yield to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 85 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in create_app.lifespan; effects depend on adjacent lines. | Enclosing construct |
| 86 | await services.hub.stop() | Function or method call | Applies services.hub.stop to the configured arguments. | Runs when create_app.lifespan reaches the expression. | services.hub.stop |
| 87 | services.perception_runtime.shutdown() | Function or method call | Applies services.perception_runtime.shutdown to the configured arguments. | Runs when create_app.lifespan reaches the expression. | services.perception_runtime.shutdown |
| 88 | # RTAB-Map writes its database when it stops: wait for it (off the event loop). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | await asyncio.to_thread(services.mapping.shutdown) | Function or method call | Applies asyncio.to_thread to services.mapping.shutdown. | Runs when create_app.lifespan reaches the expression. | asyncio.to_thread |
| 90 | await services.runtime_manager.stop_all() | Function or method call | Applies services.runtime_manager.stop_all to the configured arguments. | Runs when create_app.lifespan reaches the expression. | services.runtime_manager.stop_all |
| 91 | logging.getLogger("app").removeHandler(handler) | Function or method call | Applies logging.getLogger('app').removeHandler to handler. | Runs when create_app.lifespan reaches the expression. | logging.getLogger('app').removeHandler |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | app = FastAPI(title="Robot Dashboard API", version=__version__, lifespan=lifespan) | Assignment / annotation | Updates app from FastAPI(title='Robot Dashboard API', version=__version__, lifespan=lifespan). | Evaluated in create_app; state changes may affect later calls. | app |
| 94 | app.state.services = services | Assignment / annotation | Updates app.state.services from services. | Evaluated in create_app; state changes may affect later calls. | app.state.services |
| 95 | # Only this computer may use the dashboard (see app/local_only.py). No CORS | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | # middleware: the UI is served from the same origin, so cross-origin | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | # browser requests are refused by default. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | app.add_middleware(LocalOnlyMiddleware) | Function or method call | Applies app.add_middleware to LocalOnlyMiddleware. | Runs when create_app reaches the expression. | app.add_middleware |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | # One error shape for every failure: {"detail": ApiErrorBody} (Stage 06). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | install_error_handlers(app) | Function or method call | Applies install_error_handlers to app. | Runs when create_app reaches the expression. | install_error_handlers |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | app.include_router(api_router) | Function or method call | Applies app.include_router to api_router. | Runs when create_app reaches the expression. | app.include_router |
| 104 | app.include_router(ws_router) | Function or method call | Applies app.include_router to ws_router. | Runs when create_app reaches the expression. | app.include_router |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | # Serve the built frontend (frontend/dist) from the same local origin. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | if FRONTEND_DIST.is_dir(): | Conditional | Checks FRONTEND_DIST.is_dir(). | Only the matching branch executes in create_app. | Branch body |
| 108 | app.mount("/", SpaStaticFiles(directory=FRONTEND_DIST, html=True), name="frontend") | Function or method call | Applies app.mount to '/', SpaStaticFiles(directory=FRONTEND_DIST, html=True). | Runs when create_app reaches the expression. | app.mount |
| 109 | return app | Return | Exits with app. | Control and any result return to the caller. | Caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | app = create_app() | Assignment / annotation | Updates app from create_app(). | Evaluated in module / file scope; state changes may affect later calls. | app |

<a id="f-e4c5002628cb59"></a>

#### 10.258 Booster_T2/dashboard/backend/app/models/__init__.py

- Package and format — · python · dashboard Python service. 1 lines.
- Role init — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-4aee6b9d0e4589"></a>

#### 10.259 Booster_T2/dashboard/backend/app/models/ai.py

- Package and format — · python · dashboard Python service. 39 lines.
- Role AI page API models..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/ai.py](part_035.md#f-d3f68ac7172edc), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](part_040.md#f-6bb586a2303358).
- Definitions SubtitleEntryModel L13, AiState L24.

**Original source with line numbers**

```python
    1  """AI page API models."""
    2  
    3  from __future__ import annotations
    4  
    5  from typing import Optional
    6  
    7  from pydantic import BaseModel
    8  
    9  from app.models.robots import RobotId
   10  from app.models.status import DataSource
   11  
   12  
   13  class SubtitleEntryModel(BaseModel):
   14      seq: int
   15      text: str
   16      from_robot: bool
   17      language: str
   18      round_id: int
   19      definite: bool
   20      first_wall_ms: float
   21      last_wall_ms: float
   22  
   23  
   24  class AiState(BaseModel):
   25      """Robot AI conversation as seen on the subtitle topic (read-only).
   26  
   27      The dashboard cannot start or stop the robot's AI chat, ASR or TTS: the
   28      ROS bridge exposes no interface for those SDK calls.
   29      """
   30  
   31      # Robot whose AI service produced the conversation (the feed's robot).
   32      robot_id: RobotId
   33      source: DataSource
   34      subtitle_topic: str
   35      messages: int
   36      last_message_age_s: Optional[float] = None
   37      entries: list[SubtitleEntryModel]
   38      control_available: bool = False
   39      control_detail: str
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """AI page API models.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from pydantic import BaseModel | Python import | from pydantic import BaseModel | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from app.models.status import DataSource | Python import | from app.models.status import DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class SubtitleEntryModel(BaseModel): | Class definition | Binds SubtitleEntryModel with bases BaseModel. | Class body is evaluated when the definition is reached. | SubtitleEntryModel |
| 14 | seq: int | Assignment / annotation | Updates seq from (annotation only). | Evaluated in SubtitleEntryModel; state changes may affect later calls. | seq |
| 15 | text: str | Assignment / annotation | Updates text from (annotation only). | Evaluated in SubtitleEntryModel; state changes may affect later calls. | text |
| 16 | from_robot: bool | Assignment / annotation | Updates from_robot from (annotation only). | Evaluated in SubtitleEntryModel; state changes may affect later calls. | from_robot |
| 17 | language: str | Assignment / annotation | Updates language from (annotation only). | Evaluated in SubtitleEntryModel; state changes may affect later calls. | language |
| 18 | round_id: int | Assignment / annotation | Updates round_id from (annotation only). | Evaluated in SubtitleEntryModel; state changes may affect later calls. | round_id |
| 19 | definite: bool | Assignment / annotation | Updates definite from (annotation only). | Evaluated in SubtitleEntryModel; state changes may affect later calls. | definite |
| 20 | first_wall_ms: float | Assignment / annotation | Updates first_wall_ms from (annotation only). | Evaluated in SubtitleEntryModel; state changes may affect later calls. | first_wall_ms |
| 21 | last_wall_ms: float | Assignment / annotation | Updates last_wall_ms from (annotation only). | Evaluated in SubtitleEntryModel; state changes may affect later calls. | last_wall_ms |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | class AiState(BaseModel): | Class definition | Binds AiState with bases BaseModel. | Class body is evaluated when the definition is reached. | AiState |
| 25 | """Robot AI conversation as seen on the subtitle topic (read-only). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | The dashboard cannot start or stop the robot's AI chat, ASR or TTS: the | Statement / continuation | Contributes The dashboard cannot start or stop the robot's AI chat, ASR or TTS: the to the surrounding expression, declaration or configuration. | Interpreted in AiState; effects depend on adjacent lines. | Enclosing construct |
| 28 | ROS bridge exposes no interface for those SDK calls. | Statement / continuation | Contributes ROS bridge exposes no interface for those SDK calls. to the surrounding expression, declaration or configuration. | Interpreted in AiState; effects depend on adjacent lines. | Enclosing construct |
| 29 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in AiState; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | # Robot whose AI service produced the conversation (the feed's robot). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in AiState; state changes may affect later calls. | robot_id |
| 33 | source: DataSource | Assignment / annotation | Updates source from (annotation only). | Evaluated in AiState; state changes may affect later calls. | source |
| 34 | subtitle_topic: str | Assignment / annotation | Updates subtitle_topic from (annotation only). | Evaluated in AiState; state changes may affect later calls. | subtitle_topic |
| 35 | messages: int | Assignment / annotation | Updates messages from (annotation only). | Evaluated in AiState; state changes may affect later calls. | messages |
| 36 | last_message_age_s: Optional[float] = None | Assignment / annotation | Updates last_message_age_s from None. | Evaluated in AiState; state changes may affect later calls. | last_message_age_s |
| 37 | entries: list[SubtitleEntryModel] | Assignment / annotation | Updates entries from (annotation only). | Evaluated in AiState; state changes may affect later calls. | entries |
| 38 | control_available: bool = False | Assignment / annotation | Updates control_available from False. | Evaluated in AiState; state changes may affect later calls. | control_available |
| 39 | control_detail: str | Assignment / annotation | Updates control_detail from (annotation only). | Evaluated in AiState; state changes may affect later calls. | control_detail |

<a id="f-16e891cef7e7ab"></a>

#### 10.260 Booster_T2/dashboard/backend/app/models/ai_tasks.py

- Package and format — · python · dashboard Python service. 251 lines.
- Role Robot-neutral AI context and task orchestration models (Stage 28)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/navigation.py](#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/services/ai_planner.py](part_041.md#f-f1a18a96cb4c41), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/ai_fakes.py](part_044.md#f-ec5037fc407ad3), [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c).
- Definitions ContextAction L38, ContextSection L50, AiContext L59, TaskStatus L89, StepKind L104, StepStatus L116, AiReason L127, ProposedStep L142, PlanProposal L176, PlanStep L185, Task L199, TaskList L228, TaskProposalRequest L236, _fields_fit_kind L161, _truthful L218.

**Original source with line numbers**

```python
    1  """Robot-neutral AI context and task orchestration models (Stage 28).
    2  
    3  The AI layer reads a robot's common state and proposes tasks made of steps
    4  that each name an approved common capability (inspect state, motion,
    5  manipulation, navigation, wait, report) and, for commands, an action id of
    6  that robot's own common catalog. It is not a command authority: every
    7  command step is dispatched through the common services (and so the Stage 21
    8  command guard and the Stage 22 physical execution policy) of the task's own
    9  robot. No field can carry an SDK method, a vendor message, joints or code.
   10  
   11      GET  /api/robots/{robot_id}/ai/context                 common state the planner may read
   12      GET  /api/robots/{robot_id}/ai/tasks                   that robot's tasks (newest first)
   13      POST /api/robots/{robot_id}/ai/tasks                   propose (explicit robot)
   14      POST /api/robots/{robot_id}/ai/tasks/{task_id}/run     run / resume (explicit robot)
   15      POST /api/robots/{robot_id}/ai/tasks/{task_id}/cancel  cancel (explicit robot)
   16  """
   17  
   18  from __future__ import annotations
   19  
   20  from enum import Enum
   21  from typing import Literal, Optional
   22  
   23  from pydantic import BaseModel, Field, model_validator
   24  
   25  from app.models.common import CommandRequestBase
   26  from app.models.motions import MotionMode, MotionState
   27  from app.models.navigation import Pose
   28  from app.models.robots import CapabilityKey, CapabilitySupport, RobotId
   29  from app.models.sensors import SensorState
   30  
   31  # ---- context ------------------------------------------------------------------------------------------
   32  
   33  ActionDomain = Literal["motion", "manipulation", "navigation"]
   34  InspectTarget = Literal["health", "sensors", "safety", "perception", "navigation", "manipulation"]
   35  WaitCondition = Literal["no_active_motion"]
   36  
   37  
   38  class ContextAction(BaseModel):
   39      """One action the robot's common catalogs offer (the only actions a plan may name)."""
   40  
   41      domain: ActionDomain
   42      action_id: str
   43      label: str
   44      # Modes it may be requested in now (from the robot's own catalog); physical is never offered here.
   45      modes: list[MotionMode] = Field(default_factory=list)
   46      protected: bool = False
   47      hazard: Optional[str] = None
   48  
   49  
   50  class ContextSection(BaseModel):
   51      """A summary of one common read (state + reason), never raw vendor data."""
   52  
   53      key: str
   54      state: str
   55      available: bool
   56      detail: str = ""
   57  
   58  
   59  class AiContext(BaseModel):
   60      """What the AI layer may know about one robot: common snapshots only."""
   61  
   62      robot_id: RobotId
   63      server_time: float = Field(description="Epoch milliseconds")
   64      name: str
   65      selected: bool
   66      capabilities: dict[CapabilityKey, CapabilitySupport]
   67      health: ContextSection
   68      # Stage 21 command policy answers for software commands (dry run / simulate) and movement.
   69      software_commands_allowed: bool
   70      software_commands_reason: Optional[str] = None
   71      # The policy's refusal code (e.g. ROBOT_COMMAND_TARGET_MISMATCH: another robot is selected).
   72      software_commands_code: Optional[str] = None
   73      movement_commands_allowed: bool
   74      # The robot's motion path can simulate now (its action authority's simulation backend), and why not.
   75      simulation_available: bool = False
   76      simulation_detail: str = ""
   77      sections: list[ContextSection] = Field(default_factory=list)
   78      actions: list[ContextAction] = Field(default_factory=list)
   79      # Stage 22: physical execution for this robot (always refused today; the AI layer cannot change it).
   80      physical_execution_allowed: bool
   81      physical_reasons: list[str] = Field(default_factory=list)
   82      issues: list[str] = Field(default_factory=list)
   83      current_task: Optional[str] = None
   84  
   85  
   86  # ---- tasks ----------------------------------------------------------------------------------------------
   87  
   88  
   89  class TaskStatus(str, Enum):
   90      PROPOSED = "PROPOSED"  # the planner's proposal, not yet checked
   91      VALIDATED = "VALIDATED"  # every step resolved against the robot's catalogs and policies
   92      READY = "READY"  # validated and the robot is the active robot: may run
   93      RUNNING = "RUNNING"  # a step's request is in progress on the robot's own path
   94      WAITING = "WAITING"  # stopped before a step until a condition holds (e.g. robot switched back)
   95      COMPLETED = "COMPLETED"
   96      FAILED = "FAILED"
   97      REJECTED = "REJECTED"  # the plan cannot run (invalid, unsupported, protected, physical)
   98      CANCELLED = "CANCELLED"
   99  
  100  
  101  TERMINAL_TASK_STATES = frozenset({TaskStatus.COMPLETED, TaskStatus.FAILED, TaskStatus.REJECTED, TaskStatus.CANCELLED})
  102  
  103  
  104  class StepKind(str, Enum):
  105      INSPECT_STATE = "inspect_state"
  106      MOTION = "motion"
  107      MANIPULATION = "manipulation"
  108      NAVIGATE = "navigate"
  109      WAIT = "wait"
  110      REPORT = "report"
  111  
  112  
  113  COMMAND_KINDS = frozenset({StepKind.MOTION, StepKind.MANIPULATION, StepKind.NAVIGATE})
  114  
  115  
  116  class StepStatus(str, Enum):
  117      PENDING = "PENDING"
  118      VALID = "VALID"
  119      BLOCKED = "BLOCKED"  # refused at validation: never dispatched
  120      RUNNING = "RUNNING"  # dispatched; the robot's path reports it in progress
  121      DONE = "DONE"
  122      FAILED = "FAILED"
  123      SKIPPED = "SKIPPED"
  124      CANCELLED = "CANCELLED"
  125  
  126  
  127  class AiReason(str, Enum):
  128      """Normalized reasons for blocked steps and stopped tasks (common error structure)."""
  129  
  130      UNSUPPORTED_CAPABILITY = "unsupported_capability"
  131      STALE_CONTEXT = "stale_context"
  132      RUNTIME_UNAVAILABLE = "runtime_unavailable"
  133      ACTION_PROTECTED = "action_protected"
  134      PHYSICAL_EXECUTION_DISABLED = "physical_execution_disabled"
  135      INVALID_PLAN = "invalid_plan"
  136      ROBOT_SWITCHED = "robot_switched"
  137      TASK_CONFLICT = "task_conflict"
  138      MODE_NOT_OFFERED = "mode_not_offered"
  139      REQUEST_FAILED = "request_failed"
  140  
  141  
  142  class ProposedStep(BaseModel):
  143      """One step as a planner proposes it. Strict: no field for an SDK method, code, joints or a robot id."""
  144  
  145      model_config = {"extra": "forbid"}
  146  
  147      kind: StepKind
  148      description: str = Field("", max_length=200)
  149      # Command steps: an id of the robot's own common catalog (checked against it before anything runs).
  150      action_id: Optional[str] = Field(None, min_length=1, max_length=64, pattern=r"^[A-Za-z0-9_.:-]+$")
  151      # inspect_state: which common read.
  152      target: Optional[InspectTarget] = None
  153      # navigate: a goal pose for the robot's own navigation.
  154      pose: Optional[Pose] = None
  155      # manipulation actions with param "closure" (validated by the robot's path).
  156      closure: Optional[float] = None
  157      # wait: a condition from a fixed set (no sleep, no code).
  158      condition: Optional[WaitCondition] = None
  159  
  160      @model_validator(mode="after")
  161      def _fields_fit_kind(self) -> "ProposedStep":
  162          needs_action = self.kind in (StepKind.MOTION, StepKind.MANIPULATION)
  163          if needs_action != (self.action_id is not None):
  164              raise ValueError(f"{self.kind.value}: action_id is {'required' if needs_action else 'not allowed'}")
  165          if (self.kind == StepKind.INSPECT_STATE) != (self.target is not None):
  166              raise ValueError("inspect_state needs a target (and only it)")
  167          if (self.kind == StepKind.NAVIGATE) != (self.pose is not None):
  168              raise ValueError("navigate needs a pose (and only it)")
  169          if (self.kind == StepKind.WAIT) != (self.condition is not None):
  170              raise ValueError("wait needs a condition (and only it)")
  171          if self.closure is not None and self.kind != StepKind.MANIPULATION:
  172              raise ValueError("closure is a manipulation parameter")
  173          return self
  174  
  175  
  176  class PlanProposal(BaseModel):
  177      """What a planner returns: steps only. Which robot and mode is the orchestrator's business."""
  178  
  179      model_config = {"extra": "forbid"}
  180  
  181      summary: str = Field("", max_length=300)
  182      steps: list[ProposedStep] = Field(default_factory=list, max_length=12)
  183  
  184  
  185  class PlanStep(ProposedStep):
  186      """A step of a task: the proposal plus what the orchestrator decided and observed."""
  187  
  188      model_config = {"extra": "forbid"}
  189  
  190      index: int
  191      status: StepStatus = StepStatus.PENDING
  192      reason: Optional[AiReason] = None
  193      detail: str = ""
  194      # The common request this step created (motion / manipulation / navigation), if any.
  195      request_id: Optional[str] = None
  196      request_state: Optional[str] = None
  197  
  198  
  199  class Task(BaseModel):
  200      task_id: str
  201      # The robot that owns the task: fixed at creation, never changed by a selection switch.
  202      robot_id: RobotId
  203      intent: str
  204      mode: MotionMode
  205      status: TaskStatus
  206      reason: Optional[AiReason] = None
  207      detail: str = ""
  208      planner: str
  209      summary: str = ""
  210      steps: list[PlanStep]
  211      current_step: Optional[int] = None
  212      created_at: float = Field(description="Epoch milliseconds")
  213      updated_at: float = Field(description="Epoch milliseconds")
  214      # When the context the plan was validated against was read.
  215      context_time: float = Field(description="Epoch milliseconds")
  216  
  217      @model_validator(mode="after")
  218      def _truthful(self) -> "Task":
  219          if self.mode == MotionMode.PHYSICAL and self.status not in (TaskStatus.REJECTED, TaskStatus.PROPOSED):
  220              raise ValueError("a physical task can only be rejected (Stage 22)")
  221          if self.status == TaskStatus.RUNNING and not any(s.status == StepStatus.RUNNING for s in self.steps):
  222              raise ValueError("RUNNING needs a step whose request is in progress")
  223          if self.status == TaskStatus.COMPLETED and any(s.status not in (StepStatus.DONE, StepStatus.SKIPPED) for s in self.steps):
  224              raise ValueError("COMPLETED needs every step done")
  225          return self
  226  
  227  
  228  class TaskList(BaseModel):
  229      robot_id: RobotId
  230      server_time: float = Field(description="Epoch milliseconds")
  231      planner: str
  232      planner_detail: str
  233      tasks: list[Task]
  234  
  235  
  236  class TaskProposalRequest(CommandRequestBase):
  237      """Propose a task for the robot in the URL (never ``active``)."""
  238  
  239      model_config = {"extra": "forbid"}
  240  
  241      intent: str = Field(min_length=1, max_length=300)
  242      # Software modes only are runnable; physical is accepted here only to be rejected by policy.
  243      mode: MotionMode = MotionMode.DRY_RUN
  244  
  245  
  246  # Request states that end a step (the robot path's own lifecycle, Stage 20).
  247  STEP_DONE_STATES = frozenset({MotionState.VALIDATED.value, MotionState.COMPLETED.value, MotionState.ACKNOWLEDGED.value,
  248                                "SUCCEEDED"})
  249  STEP_FAILED_STATES = frozenset({MotionState.REJECTED.value, MotionState.FAILED.value, MotionState.TIMED_OUT.value,
  250                                  MotionState.UNCONFIRMED.value, "CANCELED"})
  251  SECTION_STALE_STATES = frozenset({SensorState.STALE.value, SensorState.NO_DATA.value, SensorState.ERROR.value})
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral AI context and task orchestration models (Stage 28). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The AI layer reads a robot's common state and proposes tasks made of steps | Statement / continuation | Contributes The AI layer reads a robot's common state and proposes tasks made of steps to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | that each name an approved common capability (inspect state, motion, | Statement / continuation | Contributes that each name an approved common capability (inspect state, motion, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | manipulation, navigation, wait, report) and, for commands, an action id of | Statement / continuation | Contributes manipulation, navigation, wait, report) and, for commands, an action id of to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | that robot's own common catalog. It is not a command authority: every | Statement / continuation | Contributes that robot's own common catalog. It is not a command authority: every to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | command step is dispatched through the common services (and so the Stage 21 | Statement / continuation | Contributes command step is dispatched through the common services (and so the Stage 21 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | command guard and the Stage 22 physical execution policy) of the task's own | Statement / continuation | Contributes command guard and the Stage 22 physical execution policy) of the task's own to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | robot. No field can carry an SDK method, a vendor message, joints or code. | Statement / continuation | Contributes robot. No field can carry an SDK method, a vendor message, joints or code. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | GET  /api/robots/{robot_id}/ai/context                 common state the planner may read | Statement / continuation | Contributes GET /api/robots/{robot_id}/ai/context common state the planner may read to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | GET  /api/robots/{robot_id}/ai/tasks                   that robot's tasks (newest first) | Statement / continuation | Contributes GET /api/robots/{robot_id}/ai/tasks that robot's tasks (newest first) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | POST /api/robots/{robot_id}/ai/tasks                   propose (explicit robot) | Statement / continuation | Contributes POST /api/robots/{robot_id}/ai/tasks propose (explicit robot) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | POST /api/robots/{robot_id}/ai/tasks/{task_id}/run     run / resume (explicit robot) | Statement / continuation | Contributes POST /api/robots/{robot_id}/ai/tasks/{task_id}/run run / resume (explicit robot) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | POST /api/robots/{robot_id}/ai/tasks/{task_id}/cancel  cancel (explicit robot) | Statement / continuation | Contributes POST /api/robots/{robot_id}/ai/tasks/{task_id}/cancel cancel (explicit robot) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from typing import Literal, Optional | Python import | from typing import Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from pydantic import BaseModel, Field, model_validator | Python import | from pydantic import BaseModel, Field, model_validator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.common import CommandRequestBase | Python import | from app.models.common import CommandRequestBase | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.motions import MotionMode, MotionState | Python import | from app.models.motions import MotionMode, MotionState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.navigation import Pose | Python import | from app.models.navigation import Pose | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.models.robots import CapabilityKey, CapabilitySupport, RobotId | Python import | from app.models.robots import CapabilityKey, CapabilitySupport, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.sensors import SensorState | Python import | from app.models.sensors import SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | # ---- context ------------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | ActionDomain = Literal["motion", "manipulation", "navigation"] | Assignment / annotation | Updates ActionDomain from Literal['motion', 'manipulation', 'navigation']. | Evaluated in module / file scope; state changes may affect later calls. | ActionDomain |
| 34 | InspectTarget = Literal["health", "sensors", "safety", "perception", "navigation", "manipulation"] | Assignment / annotation | Updates InspectTarget from Literal['health', 'sensors', 'safety', 'perception', 'navigation', 'manipulation']. | Evaluated in module / file scope; state changes may affect later calls. | InspectTarget |
| 35 | WaitCondition = Literal["no_active_motion"] | Assignment / annotation | Updates WaitCondition from Literal['no_active_motion']. | Evaluated in module / file scope; state changes may affect later calls. | WaitCondition |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | class ContextAction(BaseModel): | Class definition | Binds ContextAction with bases BaseModel. | Class body is evaluated when the definition is reached. | ContextAction |
| 39 | """One action the robot's common catalogs offer (the only actions a plan may name).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | domain: ActionDomain | Assignment / annotation | Updates domain from (annotation only). | Evaluated in ContextAction; state changes may affect later calls. | domain |
| 42 | action_id: str | Assignment / annotation | Updates action_id from (annotation only). | Evaluated in ContextAction; state changes may affect later calls. | action_id |
| 43 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in ContextAction; state changes may affect later calls. | label |
| 44 | # Modes it may be requested in now (from the robot's own catalog); physical is never offered here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | modes: list[MotionMode] = Field(default_factory=list) | Assignment / annotation | Updates modes from Field(default_factory=list). | Evaluated in ContextAction; state changes may affect later calls. | modes |
| 46 | protected: bool = False | Assignment / annotation | Updates protected from False. | Evaluated in ContextAction; state changes may affect later calls. | protected |
| 47 | hazard: Optional[str] = None | Assignment / annotation | Updates hazard from None. | Evaluated in ContextAction; state changes may affect later calls. | hazard |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | class ContextSection(BaseModel): | Class definition | Binds ContextSection with bases BaseModel. | Class body is evaluated when the definition is reached. | ContextSection |
| 51 | """A summary of one common read (state + reason), never raw vendor data.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in ContextSection; state changes may affect later calls. | key |
| 54 | state: str | Assignment / annotation | Updates state from (annotation only). | Evaluated in ContextSection; state changes may affect later calls. | state |
| 55 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in ContextSection; state changes may affect later calls. | available |
| 56 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in ContextSection; state changes may affect later calls. | detail |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | class AiContext(BaseModel): | Class definition | Binds AiContext with bases BaseModel. | Class body is evaluated when the definition is reached. | AiContext |
| 60 | """What the AI layer may know about one robot: common snapshots only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in AiContext; state changes may affect later calls. | robot_id |
| 63 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in AiContext; state changes may affect later calls. | server_time |
| 64 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in AiContext; state changes may affect later calls. | name |
| 65 | selected: bool | Assignment / annotation | Updates selected from (annotation only). | Evaluated in AiContext; state changes may affect later calls. | selected |
| 66 | capabilities: dict[CapabilityKey, CapabilitySupport] | Assignment / annotation | Updates capabilities from (annotation only). | Evaluated in AiContext; state changes may affect later calls. | capabilities |
| 67 | health: ContextSection | Assignment / annotation | Updates health from (annotation only). | Evaluated in AiContext; state changes may affect later calls. | health |
| 68 | # Stage 21 command policy answers for software commands (dry run / simulate) and movement. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | software_commands_allowed: bool | Assignment / annotation | Updates software_commands_allowed from (annotation only). | Evaluated in AiContext; state changes may affect later calls. | software_commands_allowed |
| 70 | software_commands_reason: Optional[str] = None | Assignment / annotation | Updates software_commands_reason from None. | Evaluated in AiContext; state changes may affect later calls. | software_commands_reason |
| 71 | # The policy's refusal code (e.g. ROBOT_COMMAND_TARGET_MISMATCH: another robot is selected). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | software_commands_code: Optional[str] = None | Assignment / annotation | Updates software_commands_code from None. | Evaluated in AiContext; state changes may affect later calls. | software_commands_code |
| 73 | movement_commands_allowed: bool | Assignment / annotation | Updates movement_commands_allowed from (annotation only). | Evaluated in AiContext; state changes may affect later calls. | movement_commands_allowed |
| 74 | # The robot's motion path can simulate now (its action authority's simulation backend), and why not. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | simulation_available: bool = False | Assignment / annotation | Updates simulation_available from False. | Evaluated in AiContext; state changes may affect later calls. | simulation_available |
| 76 | simulation_detail: str = "" | Assignment / annotation | Updates simulation_detail from ''. | Evaluated in AiContext; state changes may affect later calls. | simulation_detail |
| 77 | sections: list[ContextSection] = Field(default_factory=list) | Assignment / annotation | Updates sections from Field(default_factory=list). | Evaluated in AiContext; state changes may affect later calls. | sections |
| 78 | actions: list[ContextAction] = Field(default_factory=list) | Assignment / annotation | Updates actions from Field(default_factory=list). | Evaluated in AiContext; state changes may affect later calls. | actions |
| 79 | # Stage 22: physical execution for this robot (always refused today; the AI layer cannot change it). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | physical_execution_allowed: bool | Assignment / annotation | Updates physical_execution_allowed from (annotation only). | Evaluated in AiContext; state changes may affect later calls. | physical_execution_allowed |
| 81 | physical_reasons: list[str] = Field(default_factory=list) | Assignment / annotation | Updates physical_reasons from Field(default_factory=list). | Evaluated in AiContext; state changes may affect later calls. | physical_reasons |
| 82 | issues: list[str] = Field(default_factory=list) | Assignment / annotation | Updates issues from Field(default_factory=list). | Evaluated in AiContext; state changes may affect later calls. | issues |
| 83 | current_task: Optional[str] = None | Assignment / annotation | Updates current_task from None. | Evaluated in AiContext; state changes may affect later calls. | current_task |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | # ---- tasks ---------------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | class TaskStatus(str, Enum): | Class definition | Binds TaskStatus with bases str, Enum. | Class body is evaluated when the definition is reached. | TaskStatus |
| 90 | PROPOSED = "PROPOSED"  # the planner's proposal, not yet checked | Assignment / annotation | Updates PROPOSED from 'PROPOSED'. | Evaluated in TaskStatus; state changes may affect later calls. | PROPOSED |
| 91 | VALIDATED = "VALIDATED"  # every step resolved against the robot's catalogs and policies | Assignment / annotation | Updates VALIDATED from 'VALIDATED'. | Evaluated in TaskStatus; state changes may affect later calls. | VALIDATED |
| 92 | READY = "READY"  # validated and the robot is the active robot: may run | Assignment / annotation | Updates READY from 'READY'. | Evaluated in TaskStatus; state changes may affect later calls. | READY |
| 93 | RUNNING = "RUNNING"  # a step's request is in progress on the robot's own path | Assignment / annotation | Updates RUNNING from 'RUNNING'. | Evaluated in TaskStatus; state changes may affect later calls. | RUNNING |
| 94 | WAITING = "WAITING"  # stopped before a step until a condition holds (e.g. robot switched back) | Assignment / annotation | Updates WAITING from 'WAITING'. | Evaluated in TaskStatus; state changes may affect later calls. | WAITING |
| 95 | COMPLETED = "COMPLETED" | Assignment / annotation | Updates COMPLETED from 'COMPLETED'. | Evaluated in TaskStatus; state changes may affect later calls. | COMPLETED |
| 96 | FAILED = "FAILED" | Assignment / annotation | Updates FAILED from 'FAILED'. | Evaluated in TaskStatus; state changes may affect later calls. | FAILED |
| 97 | REJECTED = "REJECTED"  # the plan cannot run (invalid, unsupported, protected, physical) | Assignment / annotation | Updates REJECTED from 'REJECTED'. | Evaluated in TaskStatus; state changes may affect later calls. | REJECTED |
| 98 | CANCELLED = "CANCELLED" | Assignment / annotation | Updates CANCELLED from 'CANCELLED'. | Evaluated in TaskStatus; state changes may affect later calls. | CANCELLED |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | TERMINAL_TASK_STATES = frozenset({TaskStatus.COMPLETED, TaskStatus.FAILED, TaskStatus.REJECTED, TaskStatus.CANCELLED}) | Assignment / annotation | Updates TERMINAL_TASK_STATES from frozenset({TaskStatus.COMPLETED, TaskStatus.FAILED, TaskStatus.REJECTED, TaskStatus.CANCELLED}). | Evaluated in module / file scope; state changes may affect later calls. | TERMINAL_TASK_STATES |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | class StepKind(str, Enum): | Class definition | Binds StepKind with bases str, Enum. | Class body is evaluated when the definition is reached. | StepKind |
| 105 | INSPECT_STATE = "inspect_state" | Assignment / annotation | Updates INSPECT_STATE from 'inspect_state'. | Evaluated in StepKind; state changes may affect later calls. | INSPECT_STATE |
| 106 | MOTION = "motion" | Assignment / annotation | Updates MOTION from 'motion'. | Evaluated in StepKind; state changes may affect later calls. | MOTION |
| 107 | MANIPULATION = "manipulation" | Assignment / annotation | Updates MANIPULATION from 'manipulation'. | Evaluated in StepKind; state changes may affect later calls. | MANIPULATION |
| 108 | NAVIGATE = "navigate" | Assignment / annotation | Updates NAVIGATE from 'navigate'. | Evaluated in StepKind; state changes may affect later calls. | NAVIGATE |
| 109 | WAIT = "wait" | Assignment / annotation | Updates WAIT from 'wait'. | Evaluated in StepKind; state changes may affect later calls. | WAIT |
| 110 | REPORT = "report" | Assignment / annotation | Updates REPORT from 'report'. | Evaluated in StepKind; state changes may affect later calls. | REPORT |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | COMMAND_KINDS = frozenset({StepKind.MOTION, StepKind.MANIPULATION, StepKind.NAVIGATE}) | Assignment / annotation | Updates COMMAND_KINDS from frozenset({StepKind.MOTION, StepKind.MANIPULATION, StepKind.NAVIGATE}). | Evaluated in module / file scope; state changes may affect later calls. | COMMAND_KINDS |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | class StepStatus(str, Enum): | Class definition | Binds StepStatus with bases str, Enum. | Class body is evaluated when the definition is reached. | StepStatus |
| 117 | PENDING = "PENDING" | Assignment / annotation | Updates PENDING from 'PENDING'. | Evaluated in StepStatus; state changes may affect later calls. | PENDING |
| 118 | VALID = "VALID" | Assignment / annotation | Updates VALID from 'VALID'. | Evaluated in StepStatus; state changes may affect later calls. | VALID |
| 119 | BLOCKED = "BLOCKED"  # refused at validation: never dispatched | Assignment / annotation | Updates BLOCKED from 'BLOCKED'. | Evaluated in StepStatus; state changes may affect later calls. | BLOCKED |
| 120 | RUNNING = "RUNNING"  # dispatched; the robot's path reports it in progress | Assignment / annotation | Updates RUNNING from 'RUNNING'. | Evaluated in StepStatus; state changes may affect later calls. | RUNNING |
| 121 | DONE = "DONE" | Assignment / annotation | Updates DONE from 'DONE'. | Evaluated in StepStatus; state changes may affect later calls. | DONE |
| 122 | FAILED = "FAILED" | Assignment / annotation | Updates FAILED from 'FAILED'. | Evaluated in StepStatus; state changes may affect later calls. | FAILED |
| 123 | SKIPPED = "SKIPPED" | Assignment / annotation | Updates SKIPPED from 'SKIPPED'. | Evaluated in StepStatus; state changes may affect later calls. | SKIPPED |
| 124 | CANCELLED = "CANCELLED" | Assignment / annotation | Updates CANCELLED from 'CANCELLED'. | Evaluated in StepStatus; state changes may affect later calls. | CANCELLED |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | class AiReason(str, Enum): | Class definition | Binds AiReason with bases str, Enum. | Class body is evaluated when the definition is reached. | AiReason |
| 128 | """Normalized reasons for blocked steps and stopped tasks (common error structure).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | UNSUPPORTED_CAPABILITY = "unsupported_capability" | Assignment / annotation | Updates UNSUPPORTED_CAPABILITY from 'unsupported_capability'. | Evaluated in AiReason; state changes may affect later calls. | UNSUPPORTED_CAPABILITY |
| 131 | STALE_CONTEXT = "stale_context" | Assignment / annotation | Updates STALE_CONTEXT from 'stale_context'. | Evaluated in AiReason; state changes may affect later calls. | STALE_CONTEXT |
| 132 | RUNTIME_UNAVAILABLE = "runtime_unavailable" | Assignment / annotation | Updates RUNTIME_UNAVAILABLE from 'runtime_unavailable'. | Evaluated in AiReason; state changes may affect later calls. | RUNTIME_UNAVAILABLE |
| 133 | ACTION_PROTECTED = "action_protected" | Assignment / annotation | Updates ACTION_PROTECTED from 'action_protected'. | Evaluated in AiReason; state changes may affect later calls. | ACTION_PROTECTED |
| 134 | PHYSICAL_EXECUTION_DISABLED = "physical_execution_disabled" | Assignment / annotation | Updates PHYSICAL_EXECUTION_DISABLED from 'physical_execution_disabled'. | Evaluated in AiReason; state changes may affect later calls. | PHYSICAL_EXECUTION_DISABLED |
| 135 | INVALID_PLAN = "invalid_plan" | Assignment / annotation | Updates INVALID_PLAN from 'invalid_plan'. | Evaluated in AiReason; state changes may affect later calls. | INVALID_PLAN |
| 136 | ROBOT_SWITCHED = "robot_switched" | Assignment / annotation | Updates ROBOT_SWITCHED from 'robot_switched'. | Evaluated in AiReason; state changes may affect later calls. | ROBOT_SWITCHED |
| 137 | TASK_CONFLICT = "task_conflict" | Assignment / annotation | Updates TASK_CONFLICT from 'task_conflict'. | Evaluated in AiReason; state changes may affect later calls. | TASK_CONFLICT |
| 138 | MODE_NOT_OFFERED = "mode_not_offered" | Assignment / annotation | Updates MODE_NOT_OFFERED from 'mode_not_offered'. | Evaluated in AiReason; state changes may affect later calls. | MODE_NOT_OFFERED |
| 139 | REQUEST_FAILED = "request_failed" | Assignment / annotation | Updates REQUEST_FAILED from 'request_failed'. | Evaluated in AiReason; state changes may affect later calls. | REQUEST_FAILED |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | class ProposedStep(BaseModel): | Class definition | Binds ProposedStep with bases BaseModel. | Class body is evaluated when the definition is reached. | ProposedStep |
| 143 | """One step as a planner proposes it. Strict: no field for an SDK method, code, joints or a robot id.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in ProposedStep; state changes may affect later calls. | model_config |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | kind: StepKind | Assignment / annotation | Updates kind from (annotation only). | Evaluated in ProposedStep; state changes may affect later calls. | kind |
| 148 | description: str = Field("", max_length=200) | Assignment / annotation | Updates description from Field('', max_length=200). | Evaluated in ProposedStep; state changes may affect later calls. | description |
| 149 | # Command steps: an id of the robot's own common catalog (checked against it before anything runs). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | action_id: Optional[str] = Field(None, min_length=1, max_length=64, pattern=r"^[A-Za-z0-9_.:-]+$") | Assignment / annotation | Updates action_id from Field(None, min_length=1, max_length=64, pattern='^[A-Za-z0-9_.:-]+$'). | Evaluated in ProposedStep; state changes may affect later calls. | action_id |
| 151 | # inspect_state: which common read. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 | target: Optional[InspectTarget] = None | Assignment / annotation | Updates target from None. | Evaluated in ProposedStep; state changes may affect later calls. | target |
| 153 | # navigate: a goal pose for the robot's own navigation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | pose: Optional[Pose] = None | Assignment / annotation | Updates pose from None. | Evaluated in ProposedStep; state changes may affect later calls. | pose |
| 155 | # manipulation actions with param "closure" (validated by the robot's path). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | closure: Optional[float] = None | Assignment / annotation | Updates closure from None. | Evaluated in ProposedStep; state changes may affect later calls. | closure |
| 157 | # wait: a condition from a fixed set (no sleep, no code). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 158 | condition: Optional[WaitCondition] = None | Assignment / annotation | Updates condition from None. | Evaluated in ProposedStep; state changes may affect later calls. | condition |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | @model_validator(mode="after") | Function or method call | Applies model_validator to the configured arguments. | Runs when ProposedStep reaches the expression. | model_validator |
| 161 | def _fields_fit_kind(self) -&gt; "ProposedStep": | Function definition | Binds _fields_fit_kind with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _fields_fit_kind |
| 162 | needs_action = self.kind in (StepKind.MOTION, StepKind.MANIPULATION) | Assignment / annotation | Updates needs_action from self.kind in (StepKind.MOTION, StepKind.MANIPULATION). | Evaluated in ProposedStep._fields_fit_kind; state changes may affect later calls. | needs_action |
| 163 | if needs_action != (self.action_id is not None): | Conditional | Checks needs_action != (self.action_id is not None). | Only the matching branch executes in ProposedStep._fields_fit_kind. | Branch body |
| 164 | raise ValueError(f"{self.kind.value}: action_id is {'required' if needs_action else 'not allowed'}") | Exception | Raises ValueError(f'{self.kind.value}: action_id is {('required' if needs_action else 'not allowed')}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 165 | if (self.kind == StepKind.INSPECT_STATE) != (self.target is not None): | Conditional | Checks (self.kind == StepKind.INSPECT_STATE) != (self.target is not None). | Only the matching branch executes in ProposedStep._fields_fit_kind. | Branch body |
| 166 | raise ValueError("inspect_state needs a target (and only it)") | Exception | Raises ValueError('inspect_state needs a target (and only it)'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 167 | if (self.kind == StepKind.NAVIGATE) != (self.pose is not None): | Conditional | Checks (self.kind == StepKind.NAVIGATE) != (self.pose is not None). | Only the matching branch executes in ProposedStep._fields_fit_kind. | Branch body |
| 168 | raise ValueError("navigate needs a pose (and only it)") | Exception | Raises ValueError('navigate needs a pose (and only it)'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 169 | if (self.kind == StepKind.WAIT) != (self.condition is not None): | Conditional | Checks (self.kind == StepKind.WAIT) != (self.condition is not None). | Only the matching branch executes in ProposedStep._fields_fit_kind. | Branch body |
| 170 | raise ValueError("wait needs a condition (and only it)") | Exception | Raises ValueError('wait needs a condition (and only it)'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 171 | if self.closure is not None and self.kind != StepKind.MANIPULATION: | Conditional | Checks self.closure is not None and self.kind != StepKind.MANIPULATION. | Only the matching branch executes in ProposedStep._fields_fit_kind. | Branch body |
| 172 | raise ValueError("closure is a manipulation parameter") | Exception | Raises ValueError('closure is a manipulation parameter'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 173 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | class PlanProposal(BaseModel): | Class definition | Binds PlanProposal with bases BaseModel. | Class body is evaluated when the definition is reached. | PlanProposal |
| 177 | """What a planner returns: steps only. Which robot and mode is the orchestrator's business.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in PlanProposal; state changes may affect later calls. | model_config |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | summary: str = Field("", max_length=300) | Assignment / annotation | Updates summary from Field('', max_length=300). | Evaluated in PlanProposal; state changes may affect later calls. | summary |
| 182 | steps: list[ProposedStep] = Field(default_factory=list, max_length=12) | Assignment / annotation | Updates steps from Field(default_factory=list, max_length=12). | Evaluated in PlanProposal; state changes may affect later calls. | steps |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | class PlanStep(ProposedStep): | Class definition | Binds PlanStep with bases ProposedStep. | Class body is evaluated when the definition is reached. | PlanStep |
| 186 | """A step of a task: the proposal plus what the orchestrator decided and observed.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in PlanStep; state changes may affect later calls. | model_config |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | index: int | Assignment / annotation | Updates index from (annotation only). | Evaluated in PlanStep; state changes may affect later calls. | index |
| 191 | status: StepStatus = StepStatus.PENDING | Assignment / annotation | Updates status from StepStatus.PENDING. | Evaluated in PlanStep; state changes may affect later calls. | status |
| 192 | reason: Optional[AiReason] = None | Assignment / annotation | Updates reason from None. | Evaluated in PlanStep; state changes may affect later calls. | reason |
| 193 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in PlanStep; state changes may affect later calls. | detail |
| 194 | # The common request this step created (motion / manipulation / navigation), if any. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 195 | request_id: Optional[str] = None | Assignment / annotation | Updates request_id from None. | Evaluated in PlanStep; state changes may affect later calls. | request_id |
| 196 | request_state: Optional[str] = None | Assignment / annotation | Updates request_state from None. | Evaluated in PlanStep; state changes may affect later calls. | request_state |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | class Task(BaseModel): | Class definition | Binds Task with bases BaseModel. | Class body is evaluated when the definition is reached. | Task |
| 200 | task_id: str | Assignment / annotation | Updates task_id from (annotation only). | Evaluated in Task; state changes may affect later calls. | task_id |
| 201 | # The robot that owns the task: fixed at creation, never changed by a selection switch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 202 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in Task; state changes may affect later calls. | robot_id |
| 203 | intent: str | Assignment / annotation | Updates intent from (annotation only). | Evaluated in Task; state changes may affect later calls. | intent |
| 204 | mode: MotionMode | Assignment / annotation | Updates mode from (annotation only). | Evaluated in Task; state changes may affect later calls. | mode |
| 205 | status: TaskStatus | Assignment / annotation | Updates status from (annotation only). | Evaluated in Task; state changes may affect later calls. | status |
| 206 | reason: Optional[AiReason] = None | Assignment / annotation | Updates reason from None. | Evaluated in Task; state changes may affect later calls. | reason |
| 207 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in Task; state changes may affect later calls. | detail |
| 208 | planner: str | Assignment / annotation | Updates planner from (annotation only). | Evaluated in Task; state changes may affect later calls. | planner |
| 209 | summary: str = "" | Assignment / annotation | Updates summary from ''. | Evaluated in Task; state changes may affect later calls. | summary |
| 210 | steps: list[PlanStep] | Assignment / annotation | Updates steps from (annotation only). | Evaluated in Task; state changes may affect later calls. | steps |
| 211 | current_step: Optional[int] = None | Assignment / annotation | Updates current_step from None. | Evaluated in Task; state changes may affect later calls. | current_step |
| 212 | created_at: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates created_at from Field(description='Epoch milliseconds'). | Evaluated in Task; state changes may affect later calls. | created_at |
| 213 | updated_at: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates updated_at from Field(description='Epoch milliseconds'). | Evaluated in Task; state changes may affect later calls. | updated_at |
| 214 | # When the context the plan was validated against was read. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 215 | context_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates context_time from Field(description='Epoch milliseconds'). | Evaluated in Task; state changes may affect later calls. | context_time |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | @model_validator(mode="after") | Function or method call | Applies model_validator to the configured arguments. | Runs when Task reaches the expression. | model_validator |
| 218 | def _truthful(self) -&gt; "Task": | Function definition | Binds _truthful with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _truthful |
| 219 | if self.mode == MotionMode.PHYSICAL and self.status not in (TaskStatus.REJECTED, TaskStatus.PROPOSED): | Conditional | Checks self.mode == MotionMode.PHYSICAL and self.status not in (TaskStatus.REJECTED, TaskStatus.PROPOSED). | Only the matching branch executes in Task._truthful. | Branch body |
| 220 | raise ValueError("a physical task can only be rejected (Stage 22)") | Exception | Raises ValueError('a physical task can only be rejected (Stage 22)'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 221 | if self.status == TaskStatus.RUNNING and not any(s.status == StepStatus.RUNNING for s in self.steps): | Conditional | Checks self.status == TaskStatus.RUNNING and (not any((s.status == StepStatus.RUNNING for s in self.steps))). | Only the matching branch executes in Task._truthful. | Branch body |
| 222 | raise ValueError("RUNNING needs a step whose request is in progress") | Exception | Raises ValueError('RUNNING needs a step whose request is in progress'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 223 | if self.status == TaskStatus.COMPLETED and any(s.status not in (StepStatus.DONE, StepStatus.SKIPPED) for s in self.steps): | Conditional | Checks self.status == TaskStatus.COMPLETED and any((s.status not in (StepStatus.DONE, StepStatus.SKIPPED) for s in self.steps)). | Only the matching branch executes in Task._truthful. | Branch body |
| 224 | raise ValueError("COMPLETED needs every step done") | Exception | Raises ValueError('COMPLETED needs every step done'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 225 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | class TaskList(BaseModel): | Class definition | Binds TaskList with bases BaseModel. | Class body is evaluated when the definition is reached. | TaskList |
| 229 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in TaskList; state changes may affect later calls. | robot_id |
| 230 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in TaskList; state changes may affect later calls. | server_time |
| 231 | planner: str | Assignment / annotation | Updates planner from (annotation only). | Evaluated in TaskList; state changes may affect later calls. | planner |
| 232 | planner_detail: str | Assignment / annotation | Updates planner_detail from (annotation only). | Evaluated in TaskList; state changes may affect later calls. | planner_detail |
| 233 | tasks: list[Task] | Assignment / annotation | Updates tasks from (annotation only). | Evaluated in TaskList; state changes may affect later calls. | tasks |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | class TaskProposalRequest(CommandRequestBase): | Class definition | Binds TaskProposalRequest with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | TaskProposalRequest |
| 237 | """Propose a task for the robot in the URL (never ``active``).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in TaskProposalRequest; state changes may affect later calls. | model_config |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | intent: str = Field(min_length=1, max_length=300) | Assignment / annotation | Updates intent from Field(min_length=1, max_length=300). | Evaluated in TaskProposalRequest; state changes may affect later calls. | intent |
| 242 | # Software modes only are runnable; physical is accepted here only to be rejected by policy. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 243 | mode: MotionMode = MotionMode.DRY_RUN | Assignment / annotation | Updates mode from MotionMode.DRY_RUN. | Evaluated in TaskProposalRequest; state changes may affect later calls. | mode |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | # Request states that end a step (the robot path's own lifecycle, Stage 20). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 247 | STEP_DONE_STATES = frozenset({MotionState.VALIDATED.value, MotionState.COMPLETED.value, MotionState.ACKNOWLEDGED.value, | Assignment / annotation | Updates STEP_DONE_STATES from frozenset({MotionState.VALIDATED.value, MotionState.COMPLETED.value, MotionState.ACKNOWLEDGED.value, 'SUCCEEDED'}). | Evaluated in module / file scope; state changes may affect later calls. | STEP_DONE_STATES |
| 248 | "SUCCEEDED"}) | Statement / continuation | Contributes "SUCCEEDED"}) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | STEP_FAILED_STATES = frozenset({MotionState.REJECTED.value, MotionState.FAILED.value, MotionState.TIMED_OUT.value, | Assignment / annotation | Updates STEP_FAILED_STATES from frozenset({MotionState.REJECTED.value, MotionState.FAILED.value, MotionState.TIMED_OUT.value, MotionState.UNCONFIRMED.value, 'CANCELED'}). | Evaluated in module / file scope; state changes may affect later calls. | STEP_FAILED_STATES |
| 250 | MotionState.UNCONFIRMED.value, "CANCELED"}) | Statement / continuation | Contributes MotionState.UNCONFIRMED.value, "CANCELED"}) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | SECTION_STALE_STATES = frozenset({SensorState.STALE.value, SensorState.NO_DATA.value, SensorState.ERROR.value}) | Assignment / annotation | Updates SECTION_STALE_STATES from frozenset({SensorState.STALE.value, SensorState.NO_DATA.value, SensorState.ERROR.value}). | Evaluated in module / file scope; state changes may affect later calls. | SECTION_STALE_STATES |

<a id="f-6852b624744493"></a>

#### 10.261 Booster_T2/dashboard/backend/app/models/api.py

- Package and format — · python · dashboard Python service. 203 lines.
- Role Request/response models for REST endpoints other than status..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/health.py](#f-96006af9e9ff88), [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/config.py](part_035.md#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/api/health.py](part_035.md#f-52b789ed316865), [Booster_T2/dashboard/backend/app/api/logs.py](part_035.md#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/router.py](part_035.md#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/api/teleop.py](part_035.md#f-0d81e68e754ebd), [Booster_T2/dashboard/backend/app/models/logs.py](#f-3f25d6a8f44163), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/audit.py](part_040.md#f-f4d68c3a0cacf8), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/tests/test_command_target_guard.py](part_045.md#f-14d35e15cdc0cb), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21).
- Definitions HealthResponse L16, LogEntry L49, DeadmanRequest L77, ExecuteRequest L81, StopRequest L85, CmdVelRequest L89, CommandResult L109, TopicConfig L121, RobotTopicConfig L130, NetworkConfig L138, ExecutionConfig L149, TeleopDefaultsModel L157, SystemIdentity L163, DashboardConfig L173, _finite L103.

**Original source with line numbers**

```python
    1  """Request/response models for REST endpoints other than status."""
    2  
    3  from __future__ import annotations
    4  
    5  import math
    6  from typing import Any, Literal, Optional
    7  
    8  from pydantic import BaseModel, Field, field_validator
    9  
   10  from app.models.common import CommandOutcome, CommandRequestBase
   11  from app.models.health import BackendHealth, HealthLevel, RobotHealthSnapshot
   12  from app.models.robots import RobotId
   13  from app.models.status import DataSource, LinkState, LocomotionLimitsModel, Severity
   14  
   15  
   16  class HealthResponse(BaseModel):
   17      """GET /api/health: backend health plus every registered robot's health (Stage 11).
   18  
   19      Global payload: no whole-object ``robot_id``. The shell's rule: show the
   20      backend and the active robot (``active_robot_id``); other robots are
   21      listed for the selector, never merged into the global state.
   22      """
   23  
   24      # Backend process liveness ("ok" while it answers).
   25      status: str
   26      version: str
   27      # Legacy (pre-Stage 11): data source and ROS link of the runtime owner's feed.
   28      mode: DataSource
   29      uptime_s: float
   30      ros_link: LinkState
   31      # Stage 11
   32      server_time: float = Field(description="Unix epoch milliseconds")
   33      backend: BackendHealth
   34      active_robot_id: RobotId
   35      # Robot whose runtime this backend process owns (one per process, Stage 10).
   36      runtime_owner_robot_id: Optional[RobotId]
   37      # The active robot's health level (the global top-bar level).
   38      level: HealthLevel
   39      robots: list[RobotHealthSnapshot]
   40  
   41  
   42  # Stage 30: what a log entry is about (optional; legacy entries may have none).
   43  LogCategory = Literal[
   44      "backend", "runtime", "connection", "health", "teleop", "motion", "manipulation", "sensor", "safety",
   45      "perception", "navigation", "ai", "replay", "configuration", "audit",
   46  ]
   47  
   48  
   49  class LogEntry(BaseModel):
   50      """One dashboard log / audit entry (Stage 30). The first five fields are the original model.
   51  
   52      ``robot_id`` names the robot the entry is about, set explicitly by the code that knows it
   53      (never inferred from the active selection); None = a global / backend entry. Correlation ids
   54      are copied only from the request, task or session that produced the entry. Message and
   55      details are redacted server-side before they are stored.
   56      """
   57  
   58      seq: int
   59      timestamp: float = Field(description="Epoch milliseconds")
   60      severity: Severity
   61      subsystem: str
   62      message: str
   63      robot_id: Optional[RobotId] = None
   64      category: Optional[LogCategory] = None
   65      # A short machine code (e.g. "command_forwarded", "command_refused").
   66      code: Optional[str] = None
   67      request_id: Optional[str] = None
   68      task_id: Optional[str] = None
   69      session_id: Optional[str] = None
   70      # dry_run / simulate / physical (requests), or the data source (MOCK / ROS) for observations.
   71      execution_mode: Optional[str] = None
   72      # Who wrote it: "dashboard", or an external audit (e.g. "unitree_r1_audit").
   73      source: str = "dashboard"
   74      details: dict[str, Any] = Field(default_factory=dict)
   75  
   76  
   77  class DeadmanRequest(CommandRequestBase):
   78      held: bool
   79  
   80  
   81  class ExecuteRequest(CommandRequestBase):
   82      requested: bool
   83  
   84  
   85  class StopRequest(CommandRequestBase):
   86      """Optional body of a STOP request: STOP needs no parameters."""
   87  
   88  
   89  class CmdVelRequest(CommandRequestBase):
   90      """Operator velocity request.
   91  
   92      Only finiteness is checked here; per-axis limits are checked against the
   93      configured limits in the teleop service so the error names the axis.
   94      The ROS teleop core re-validates everything independently.
   95      """
   96  
   97      vx: float = 0.0
   98      vy: float = 0.0
   99      vyaw: float = 0.0
  100  
  101      @field_validator("vx", "vy", "vyaw")
  102      @classmethod
  103      def _finite(cls, value: float) -> float:
  104          if not math.isfinite(value):
  105              raise ValueError("must be a finite number")
  106          return value
  107  
  108  
  109  class CommandResult(CommandOutcome):
  110      """Outcome of forwarding a teleop command to ROS (or the mock feed).
  111  
  112      ``accepted`` / ``forwarded`` only mean the backend checks passed and the
  113      request was published. Whether the teleop core accepted it is reported
  114      in the teleop status.
  115      """
  116  
  117      forwarded: bool
  118      source: DataSource
  119  
  120  
  121  class TopicConfig(BaseModel):
  122      bridge_status: str
  123      bridge_capabilities: str
  124      teleop_status: str
  125      teleop_cmd_vel: str
  126      teleop_deadman: str
  127      teleop_execute_enable: str
  128  
  129  
  130  class RobotTopicConfig(BaseModel):
  131      low_state: str
  132      robot_states: str
  133      odometer: str
  134      fall_down: str
  135      ai_subtitle: str
  136  
  137  
  138  class NetworkConfig(BaseModel):
  139      """Where the dashboard listens and how it reaches ROS 2."""
  140  
  141      host: str
  142      port: int
  143      # Always true: the backend binds loopback only and has no CORS.
  144      local_only: bool
  145      # RMW_IMPLEMENTATION from the environment; None = the ROS distro default.
  146      rmw_implementation: Optional[str]
  147  
  148  
  149  class ExecutionConfig(BaseModel):
  150      """Execution facts (not settings): the dashboard cannot enable motion."""
  151  
  152      physical_execution_enabled: bool
  153      motion_execution_path: bool
  154      detail: str
  155  
  156  
  157  class TeleopDefaultsModel(BaseModel):
  158      vx: float
  159      vy: float
  160      vyaw: float
  161  
  162  
  163  class SystemIdentity(BaseModel):
  164      """Static facts about this installation (configuration, not telemetry)."""
  165  
  166      robot_model: str
  167      robot_variant: str
  168      sdk: str
  169      ros_distro: str
  170      workstation: str
  171  
  172  
  173  class DashboardConfig(BaseModel):
  174      """Read-only backend configuration.
  175  
  176      Mixed scope (Stage 05.01 G25). ``feed_robot_id`` names the robot served by
  177      the configured data feed; these fields describe that robot's feed and
  178      command path: ``identity``, ``topics``, ``robot_topics``, ``limits``,
  179      ``teleop_defaults``, ``teleop_watchdog_ms``, ``deadman_lease_ms``,
  180      ``stale_thresholds_ms``, ``robot_summary_hz``, ``execution``. All other
  181      fields are global dashboard settings. There is deliberately no
  182      whole-object ``robot_id``.
  183      """
  184  
  185      version: str
  186      feed_robot_id: RobotId
  187      identity: SystemIdentity
  188      mode: DataSource
  189      mock_scenario: Optional[str]
  190      telemetry_hz: float
  191      ros_domain_id: int
  192      ros_namespace: str
  193      topics: TopicConfig
  194      limits: LocomotionLimitsModel
  195      teleop_defaults: TeleopDefaultsModel
  196      teleop_watchdog_ms: int
  197      deadman_lease_ms: int
  198      stale_thresholds_ms: dict[str, int]
  199      log_buffer_size: int
  200      robot_topics: RobotTopicConfig
  201      robot_summary_hz: float
  202      network: NetworkConfig
  203      execution: ExecutionConfig
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Request/response models for REST endpoints other than status.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from typing import Any, Literal, Optional | Python import | from typing import Any, Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from pydantic import BaseModel, Field, field_validator | Python import | from pydantic import BaseModel, Field, field_validator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from app.models.common import CommandOutcome, CommandRequestBase | Python import | from app.models.common import CommandOutcome, CommandRequestBase | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from app.models.health import BackendHealth, HealthLevel, RobotHealthSnapshot | Python import | from app.models.health import BackendHealth, HealthLevel, RobotHealthSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.models.status import DataSource, LinkState, LocomotionLimitsModel, Severity | Python import | from app.models.status import DataSource, LinkState, LocomotionLimitsModel, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class HealthResponse(BaseModel): | Class definition | Binds HealthResponse with bases BaseModel. | Class body is evaluated when the definition is reached. | HealthResponse |
| 17 | """GET /api/health: backend health plus every registered robot's health (Stage 11). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | Global payload: no whole-object ``robot_id``. The shell's rule: show the | Statement / continuation | Contributes Global payload: no whole-object ``robot_id``. The shell's rule: show the to the surrounding expression, declaration or configuration. | Interpreted in HealthResponse; effects depend on adjacent lines. | Enclosing construct |
| 20 | backend and the active robot (``active_robot_id``); other robots are | Statement / continuation | Contributes backend and the active robot (``active_robot_id``); other robots are to the surrounding expression, declaration or configuration. | Interpreted in HealthResponse; effects depend on adjacent lines. | Enclosing construct |
| 21 | listed for the selector, never merged into the global state. | Statement / continuation | Contributes listed for the selector, never merged into the global state. to the surrounding expression, declaration or configuration. | Interpreted in HealthResponse; effects depend on adjacent lines. | Enclosing construct |
| 22 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in HealthResponse; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | # Backend process liveness ("ok" while it answers). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | status: str | Assignment / annotation | Updates status from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | status |
| 26 | version: str | Assignment / annotation | Updates version from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | version |
| 27 | # Legacy (pre-Stage 11): data source and ROS link of the runtime owner's feed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | mode: DataSource | Assignment / annotation | Updates mode from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | mode |
| 29 | uptime_s: float | Assignment / annotation | Updates uptime_s from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | uptime_s |
| 30 | ros_link: LinkState | Assignment / annotation | Updates ros_link from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | ros_link |
| 31 | # Stage 11 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | server_time: float = Field(description="Unix epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Unix epoch milliseconds'). | Evaluated in HealthResponse; state changes may affect later calls. | server_time |
| 33 | backend: BackendHealth | Assignment / annotation | Updates backend from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | backend |
| 34 | active_robot_id: RobotId | Assignment / annotation | Updates active_robot_id from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | active_robot_id |
| 35 | # Robot whose runtime this backend process owns (one per process, Stage 10). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | runtime_owner_robot_id: Optional[RobotId] | Assignment / annotation | Updates runtime_owner_robot_id from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | runtime_owner_robot_id |
| 37 | # The active robot's health level (the global top-bar level). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | level: HealthLevel | Assignment / annotation | Updates level from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | level |
| 39 | robots: list[RobotHealthSnapshot] | Assignment / annotation | Updates robots from (annotation only). | Evaluated in HealthResponse; state changes may affect later calls. | robots |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | # Stage 30: what a log entry is about (optional; legacy entries may have none). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | LogCategory = Literal[ | Assignment / annotation | Updates LogCategory from Literal['backend', 'runtime', 'connection', 'health', 'teleop', 'motion', 'manipulation', 'sensor', 'safety', 'perception', 'navigation', 'ai', 'replay', 'conf…. | Evaluated in module / file scope; state changes may affect later calls. | LogCategory |
| 44 | "backend", "runtime", "connection", "health", "teleop", "motion", "manipulation", "sensor", "safety", | Statement / continuation | Contributes "backend", "runtime", "connection", "health", "teleop", "motion", "manipulation", "sensor", "safety", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "perception", "navigation", "ai", "replay", "configuration", "audit", | Statement / continuation | Contributes "perception", "navigation", "ai", "replay", "configuration", "audit", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | class LogEntry(BaseModel): | Class definition | Binds LogEntry with bases BaseModel. | Class body is evaluated when the definition is reached. | LogEntry |
| 50 | """One dashboard log / audit entry (Stage 30). The first five fields are the original model. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | ``robot_id`` names the robot the entry is about, set explicitly by the code that knows it | Statement / continuation | Contributes ``robot_id`` names the robot the entry is about, set explicitly by the code that knows it to the surrounding expression, declaration or configuration. | Interpreted in LogEntry; effects depend on adjacent lines. | Enclosing construct |
| 53 | (never inferred from the active selection); None = a global / backend entry. Correlation ids | Statement / continuation | Contributes (never inferred from the active selection); None = a global / backend entry. Correlation ids to the surrounding expression, declaration or configuration. | Interpreted in LogEntry; effects depend on adjacent lines. | Enclosing construct |
| 54 | are copied only from the request, task or session that produced the entry. Message and | Statement / continuation | Contributes are copied only from the request, task or session that produced the entry. Message and to the surrounding expression, declaration or configuration. | Interpreted in LogEntry; effects depend on adjacent lines. | Enclosing construct |
| 55 | details are redacted server-side before they are stored. | Statement / continuation | Contributes details are redacted server-side before they are stored. to the surrounding expression, declaration or configuration. | Interpreted in LogEntry; effects depend on adjacent lines. | Enclosing construct |
| 56 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in LogEntry; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | seq: int | Assignment / annotation | Updates seq from (annotation only). | Evaluated in LogEntry; state changes may affect later calls. | seq |
| 59 | timestamp: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates timestamp from Field(description='Epoch milliseconds'). | Evaluated in LogEntry; state changes may affect later calls. | timestamp |
| 60 | severity: Severity | Assignment / annotation | Updates severity from (annotation only). | Evaluated in LogEntry; state changes may affect later calls. | severity |
| 61 | subsystem: str | Assignment / annotation | Updates subsystem from (annotation only). | Evaluated in LogEntry; state changes may affect later calls. | subsystem |
| 62 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in LogEntry; state changes may affect later calls. | message |
| 63 | robot_id: Optional[RobotId] = None | Assignment / annotation | Updates robot_id from None. | Evaluated in LogEntry; state changes may affect later calls. | robot_id |
| 64 | category: Optional[LogCategory] = None | Assignment / annotation | Updates category from None. | Evaluated in LogEntry; state changes may affect later calls. | category |
| 65 | # A short machine code (e.g. "command_forwarded", "command_refused"). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | code: Optional[str] = None | Assignment / annotation | Updates code from None. | Evaluated in LogEntry; state changes may affect later calls. | code |
| 67 | request_id: Optional[str] = None | Assignment / annotation | Updates request_id from None. | Evaluated in LogEntry; state changes may affect later calls. | request_id |
| 68 | task_id: Optional[str] = None | Assignment / annotation | Updates task_id from None. | Evaluated in LogEntry; state changes may affect later calls. | task_id |
| 69 | session_id: Optional[str] = None | Assignment / annotation | Updates session_id from None. | Evaluated in LogEntry; state changes may affect later calls. | session_id |
| 70 | # dry_run / simulate / physical (requests), or the data source (MOCK / ROS) for observations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | execution_mode: Optional[str] = None | Assignment / annotation | Updates execution_mode from None. | Evaluated in LogEntry; state changes may affect later calls. | execution_mode |
| 72 | # Who wrote it: "dashboard", or an external audit (e.g. "unitree_r1_audit"). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | source: str = "dashboard" | Assignment / annotation | Updates source from 'dashboard'. | Evaluated in LogEntry; state changes may affect later calls. | source |
| 74 | details: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates details from Field(default_factory=dict). | Evaluated in LogEntry; state changes may affect later calls. | details |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | class DeadmanRequest(CommandRequestBase): | Class definition | Binds DeadmanRequest with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | DeadmanRequest |
| 78 | held: bool | Assignment / annotation | Updates held from (annotation only). | Evaluated in DeadmanRequest; state changes may affect later calls. | held |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | class ExecuteRequest(CommandRequestBase): | Class definition | Binds ExecuteRequest with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | ExecuteRequest |
| 82 | requested: bool | Assignment / annotation | Updates requested from (annotation only). | Evaluated in ExecuteRequest; state changes may affect later calls. | requested |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | class StopRequest(CommandRequestBase): | Class definition | Binds StopRequest with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | StopRequest |
| 86 | """Optional body of a STOP request: STOP needs no parameters.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | class CmdVelRequest(CommandRequestBase): | Class definition | Binds CmdVelRequest with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | CmdVelRequest |
| 90 | """Operator velocity request. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | Only finiteness is checked here; per-axis limits are checked against the | Statement / continuation | Contributes Only finiteness is checked here; per-axis limits are checked against the to the surrounding expression, declaration or configuration. | Interpreted in CmdVelRequest; effects depend on adjacent lines. | Enclosing construct |
| 93 | configured limits in the teleop service so the error names the axis. | Statement / continuation | Contributes configured limits in the teleop service so the error names the axis. to the surrounding expression, declaration or configuration. | Interpreted in CmdVelRequest; effects depend on adjacent lines. | Enclosing construct |
| 94 | The ROS teleop core re-validates everything independently. | Statement / continuation | Contributes The ROS teleop core re-validates everything independently. to the surrounding expression, declaration or configuration. | Interpreted in CmdVelRequest; effects depend on adjacent lines. | Enclosing construct |
| 95 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in CmdVelRequest; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | vx: float = 0.0 | Assignment / annotation | Updates vx from 0.0. | Evaluated in CmdVelRequest; state changes may affect later calls. | vx |
| 98 | vy: float = 0.0 | Assignment / annotation | Updates vy from 0.0. | Evaluated in CmdVelRequest; state changes may affect later calls. | vy |
| 99 | vyaw: float = 0.0 | Assignment / annotation | Updates vyaw from 0.0. | Evaluated in CmdVelRequest; state changes may affect later calls. | vyaw |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | @field_validator("vx", "vy", "vyaw") | Function or method call | Applies field_validator to 'vx', 'vy', 'vyaw'. | Runs when CmdVelRequest reaches the expression. | field_validator |
| 102 | @classmethod | Statement / continuation | Contributes @classmethod to the surrounding expression, declaration or configuration. | Interpreted in CmdVelRequest; effects depend on adjacent lines. | Enclosing construct |
| 103 | def _finite(cls, value: float) -&gt; float: | Function definition | Binds _finite with arguments cls, value: float . | Defines the callable during module or class initialization; body runs on invocation. | _finite |
| 104 | if not math.isfinite(value): | Conditional | Checks not math.isfinite(value). | Only the matching branch executes in CmdVelRequest._finite. | Branch body |
| 105 | raise ValueError("must be a finite number") | Exception | Raises ValueError('must be a finite number'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 106 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | class CommandResult(CommandOutcome): | Class definition | Binds CommandResult with bases CommandOutcome. | Class body is evaluated when the definition is reached. | CommandResult |
| 110 | """Outcome of forwarding a teleop command to ROS (or the mock feed). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | ``accepted`` / ``forwarded`` only mean the backend checks passed and the | Statement / continuation | Contributes ``accepted`` / ``forwarded`` only mean the backend checks passed and the to the surrounding expression, declaration or configuration. | Interpreted in CommandResult; effects depend on adjacent lines. | Enclosing construct |
| 113 | request was published. Whether the teleop core accepted it is reported | Statement / continuation | Contributes request was published. Whether the teleop core accepted it is reported to the surrounding expression, declaration or configuration. | Interpreted in CommandResult; effects depend on adjacent lines. | Enclosing construct |
| 114 | in the teleop status. | Statement / continuation | Contributes in the teleop status. to the surrounding expression, declaration or configuration. | Interpreted in CommandResult; effects depend on adjacent lines. | Enclosing construct |
| 115 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in CommandResult; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | forwarded: bool | Assignment / annotation | Updates forwarded from (annotation only). | Evaluated in CommandResult; state changes may affect later calls. | forwarded |
| 118 | source: DataSource | Assignment / annotation | Updates source from (annotation only). | Evaluated in CommandResult; state changes may affect later calls. | source |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | class TopicConfig(BaseModel): | Class definition | Binds TopicConfig with bases BaseModel. | Class body is evaluated when the definition is reached. | TopicConfig |
| 122 | bridge_status: str | Assignment / annotation | Updates bridge_status from (annotation only). | Evaluated in TopicConfig; state changes may affect later calls. | bridge_status |
| 123 | bridge_capabilities: str | Assignment / annotation | Updates bridge_capabilities from (annotation only). | Evaluated in TopicConfig; state changes may affect later calls. | bridge_capabilities |
| 124 | teleop_status: str | Assignment / annotation | Updates teleop_status from (annotation only). | Evaluated in TopicConfig; state changes may affect later calls. | teleop_status |
| 125 | teleop_cmd_vel: str | Assignment / annotation | Updates teleop_cmd_vel from (annotation only). | Evaluated in TopicConfig; state changes may affect later calls. | teleop_cmd_vel |
| 126 | teleop_deadman: str | Assignment / annotation | Updates teleop_deadman from (annotation only). | Evaluated in TopicConfig; state changes may affect later calls. | teleop_deadman |
| 127 | teleop_execute_enable: str | Assignment / annotation | Updates teleop_execute_enable from (annotation only). | Evaluated in TopicConfig; state changes may affect later calls. | teleop_execute_enable |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | class RobotTopicConfig(BaseModel): | Class definition | Binds RobotTopicConfig with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotTopicConfig |
| 131 | low_state: str | Assignment / annotation | Updates low_state from (annotation only). | Evaluated in RobotTopicConfig; state changes may affect later calls. | low_state |
| 132 | robot_states: str | Assignment / annotation | Updates robot_states from (annotation only). | Evaluated in RobotTopicConfig; state changes may affect later calls. | robot_states |
| 133 | odometer: str | Assignment / annotation | Updates odometer from (annotation only). | Evaluated in RobotTopicConfig; state changes may affect later calls. | odometer |
| 134 | fall_down: str | Assignment / annotation | Updates fall_down from (annotation only). | Evaluated in RobotTopicConfig; state changes may affect later calls. | fall_down |
| 135 | ai_subtitle: str | Assignment / annotation | Updates ai_subtitle from (annotation only). | Evaluated in RobotTopicConfig; state changes may affect later calls. | ai_subtitle |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | class NetworkConfig(BaseModel): | Class definition | Binds NetworkConfig with bases BaseModel. | Class body is evaluated when the definition is reached. | NetworkConfig |
| 139 | """Where the dashboard listens and how it reaches ROS 2.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | host: str | Assignment / annotation | Updates host from (annotation only). | Evaluated in NetworkConfig; state changes may affect later calls. | host |
| 142 | port: int | Assignment / annotation | Updates port from (annotation only). | Evaluated in NetworkConfig; state changes may affect later calls. | port |
| 143 | # Always true: the backend binds loopback only and has no CORS. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | local_only: bool | Assignment / annotation | Updates local_only from (annotation only). | Evaluated in NetworkConfig; state changes may affect later calls. | local_only |
| 145 | # RMW_IMPLEMENTATION from the environment; None = the ROS distro default. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 | rmw_implementation: Optional[str] | Assignment / annotation | Updates rmw_implementation from (annotation only). | Evaluated in NetworkConfig; state changes may affect later calls. | rmw_implementation |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | class ExecutionConfig(BaseModel): | Class definition | Binds ExecutionConfig with bases BaseModel. | Class body is evaluated when the definition is reached. | ExecutionConfig |
| 150 | """Execution facts (not settings): the dashboard cannot enable motion.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | physical_execution_enabled: bool | Assignment / annotation | Updates physical_execution_enabled from (annotation only). | Evaluated in ExecutionConfig; state changes may affect later calls. | physical_execution_enabled |
| 153 | motion_execution_path: bool | Assignment / annotation | Updates motion_execution_path from (annotation only). | Evaluated in ExecutionConfig; state changes may affect later calls. | motion_execution_path |
| 154 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in ExecutionConfig; state changes may affect later calls. | detail |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | class TeleopDefaultsModel(BaseModel): | Class definition | Binds TeleopDefaultsModel with bases BaseModel. | Class body is evaluated when the definition is reached. | TeleopDefaultsModel |
| 158 | vx: float | Assignment / annotation | Updates vx from (annotation only). | Evaluated in TeleopDefaultsModel; state changes may affect later calls. | vx |
| 159 | vy: float | Assignment / annotation | Updates vy from (annotation only). | Evaluated in TeleopDefaultsModel; state changes may affect later calls. | vy |
| 160 | vyaw: float | Assignment / annotation | Updates vyaw from (annotation only). | Evaluated in TeleopDefaultsModel; state changes may affect later calls. | vyaw |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | class SystemIdentity(BaseModel): | Class definition | Binds SystemIdentity with bases BaseModel. | Class body is evaluated when the definition is reached. | SystemIdentity |
| 164 | """Static facts about this installation (configuration, not telemetry).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | robot_model: str | Assignment / annotation | Updates robot_model from (annotation only). | Evaluated in SystemIdentity; state changes may affect later calls. | robot_model |
| 167 | robot_variant: str | Assignment / annotation | Updates robot_variant from (annotation only). | Evaluated in SystemIdentity; state changes may affect later calls. | robot_variant |
| 168 | sdk: str | Assignment / annotation | Updates sdk from (annotation only). | Evaluated in SystemIdentity; state changes may affect later calls. | sdk |
| 169 | ros_distro: str | Assignment / annotation | Updates ros_distro from (annotation only). | Evaluated in SystemIdentity; state changes may affect later calls. | ros_distro |
| 170 | workstation: str | Assignment / annotation | Updates workstation from (annotation only). | Evaluated in SystemIdentity; state changes may affect later calls. | workstation |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | class DashboardConfig(BaseModel): | Class definition | Binds DashboardConfig with bases BaseModel. | Class body is evaluated when the definition is reached. | DashboardConfig |
| 174 | """Read-only backend configuration. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | Mixed scope (Stage 05.01 G25). ``feed_robot_id`` names the robot served by | Statement / continuation | Contributes Mixed scope (Stage 05.01 G25). ``feed_robot_id`` names the robot served by to the surrounding expression, declaration or configuration. | Interpreted in DashboardConfig; effects depend on adjacent lines. | Enclosing construct |
| 177 | the configured data feed; these fields describe that robot's feed and | Statement / continuation | Contributes the configured data feed; these fields describe that robot's feed and to the surrounding expression, declaration or configuration. | Interpreted in DashboardConfig; effects depend on adjacent lines. | Enclosing construct |
| 178 | command path: ``identity``, ``topics``, ``robot_topics``, ``limits``, | Statement / continuation | Contributes command path: ``identity``, ``topics``, ``robot_topics``, ``limits``, to the surrounding expression, declaration or configuration. | Interpreted in DashboardConfig; effects depend on adjacent lines. | Enclosing construct |
| 179 | ``teleop_defaults``, ``teleop_watchdog_ms``, ``deadman_lease_ms``, | Statement / continuation | Contributes ``teleop_defaults``, ``teleop_watchdog_ms``, ``deadman_lease_ms``, to the surrounding expression, declaration or configuration. | Interpreted in DashboardConfig; effects depend on adjacent lines. | Enclosing construct |
| 180 | ``stale_thresholds_ms``, ``robot_summary_hz``, ``execution``. All other | Statement / continuation | Contributes ``stale_thresholds_ms``, ``robot_summary_hz``, ``execution``. All other to the surrounding expression, declaration or configuration. | Interpreted in DashboardConfig; effects depend on adjacent lines. | Enclosing construct |
| 181 | fields are global dashboard settings. There is deliberately no | Statement / continuation | Contributes fields are global dashboard settings. There is deliberately no to the surrounding expression, declaration or configuration. | Interpreted in DashboardConfig; effects depend on adjacent lines. | Enclosing construct |
| 182 | whole-object ``robot_id``. | Statement / continuation | Contributes whole-object ``robot_id``. to the surrounding expression, declaration or configuration. | Interpreted in DashboardConfig; effects depend on adjacent lines. | Enclosing construct |
| 183 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in DashboardConfig; effects depend on adjacent lines. | Enclosing construct |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | version: str | Assignment / annotation | Updates version from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | version |
| 186 | feed_robot_id: RobotId | Assignment / annotation | Updates feed_robot_id from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | feed_robot_id |
| 187 | identity: SystemIdentity | Assignment / annotation | Updates identity from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | identity |
| 188 | mode: DataSource | Assignment / annotation | Updates mode from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | mode |
| 189 | mock_scenario: Optional[str] | Assignment / annotation | Updates mock_scenario from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | mock_scenario |
| 190 | telemetry_hz: float | Assignment / annotation | Updates telemetry_hz from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | telemetry_hz |
| 191 | ros_domain_id: int | Assignment / annotation | Updates ros_domain_id from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | ros_domain_id |
| 192 | ros_namespace: str | Assignment / annotation | Updates ros_namespace from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | ros_namespace |
| 193 | topics: TopicConfig | Assignment / annotation | Updates topics from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | topics |
| 194 | limits: LocomotionLimitsModel | Assignment / annotation | Updates limits from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | limits |
| 195 | teleop_defaults: TeleopDefaultsModel | Assignment / annotation | Updates teleop_defaults from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | teleop_defaults |
| 196 | teleop_watchdog_ms: int | Assignment / annotation | Updates teleop_watchdog_ms from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | teleop_watchdog_ms |
| 197 | deadman_lease_ms: int | Assignment / annotation | Updates deadman_lease_ms from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | deadman_lease_ms |
| 198 | stale_thresholds_ms: dict[str, int] | Assignment / annotation | Updates stale_thresholds_ms from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | stale_thresholds_ms |
| 199 | log_buffer_size: int | Assignment / annotation | Updates log_buffer_size from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | log_buffer_size |
| 200 | robot_topics: RobotTopicConfig | Assignment / annotation | Updates robot_topics from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | robot_topics |
| 201 | robot_summary_hz: float | Assignment / annotation | Updates robot_summary_hz from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | robot_summary_hz |
| 202 | network: NetworkConfig | Assignment / annotation | Updates network from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | network |
| 203 | execution: ExecutionConfig | Assignment / annotation | Updates execution from (annotation only). | Evaluated in DashboardConfig; state changes may affect later calls. | execution |

<a id="f-5b049c67ca26c3"></a>

#### 10.262 Booster_T2/dashboard/backend/app/models/audio.py

- Package and format — · python · dashboard Python service. 63 lines.
- Role A robot's microphone as the dashboard shows it (Sensors page, Microphone panel)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](part_037.md#f-2c0b4738934fe0), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/audio_bridge.py](part_038.md#f-7888c5e1dfb4e6), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions AudioStreamState L22, AudioStatus L36, wav_header L58.

**Original source with line numbers**

```python
    1  """A robot's microphone as the dashboard shows it (Sensors page, Microphone panel).
    2  
    3  ``GET /api/robots/{robot_id}/audio`` is the stream state and its level;
    4  ``.../audio/stream.wav`` is the live PCM as an endless WAV (16-bit) for
    5  listening. Reading either with ``monitor`` holds a capture session on the
    6  robot's audio service (the same protocol as the Booster SDK's
    7  AudioCaptureStream); the session ends a few seconds after the last read.
    8  Nothing is generated: without frames from the robot the stream is not LIVE.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import struct
   14  from enum import Enum
   15  from typing import Optional
   16  
   17  from pydantic import BaseModel
   18  
   19  from app.models.robots import RobotId
   20  
   21  
   22  class AudioStreamState(str, Enum):
   23      # No capture session: nobody is monitoring (sessions are opened on demand).
   24      IDLE = "IDLE"
   25      # Registering / opening the capture session, or waiting for the first frame.
   26      CONNECTING = "CONNECTING"
   27      LIVE = "LIVE"
   28      # Frames arrived but none recently.
   29      STALE = "STALE"
   30      # The robot's audio service is not on the network (or this robot has none).
   31      UNAVAILABLE = "UNAVAILABLE"
   32      # The service refused or failed a call; ``detail`` has its return code.
   33      ERROR = "ERROR"
   34  
   35  
   36  class AudioStatus(BaseModel):
   37      robot_id: RobotId
   38      # Whether this robot's microphone can reach the dashboard at all.
   39      available: bool
   40      state: AudioStreamState
   41      detail: str
   42      # Where the audio comes from: the robot's audio service and the frame topic it named.
   43      service: str = ""
   44      topic: Optional[str] = None
   45      session_id: Optional[int] = None
   46      sample_rate: Optional[int] = None
   47      channels: Optional[int] = None
   48      frames: int = 0
   49      fps: Optional[float] = None
   50      age_ms: Optional[int] = None
   51      # Level of the last ~200 ms in dBFS (-120 = digital silence); None without frames.
   52      level_dbfs: Optional[float] = None
   53      peak_dbfs: Optional[float] = None
   54      # Endless WAV of the live stream (opening it also holds the session); None when unavailable.
   55      stream_url: Optional[str] = None
   56  
   57  
   58  def wav_header(rate: int, channels: int) -> bytes:
   59      """Header of ``stream.wav``: 16-bit PCM with unknown (maximum) length, for an endless stream."""
   60      block = channels * 2
   61      return (b"RIFF" + struct.pack("<I", 0xFFFFFFFF) + b"WAVE"
   62              + b"fmt " + struct.pack("<IHHIIHH", 16, 1, channels, rate, rate * block, block, 16)
   63              + b"data" + struct.pack("<I", 0xFFFFFFFF))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """A robot's microphone as the dashboard shows it (Sensors page, Microphone panel). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``GET /api/robots/{robot_id}/audio`` is the stream state and its level; | Statement / continuation | Contributes ``GET /api/robots/{robot_id}/audio`` is the stream state and its level; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``.../audio/stream.wav`` is the live PCM as an endless WAV (16-bit) for | Statement / continuation | Contributes ``.../audio/stream.wav`` is the live PCM as an endless WAV (16-bit) for to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | listening. Reading either with ``monitor`` holds a capture session on the | Statement / continuation | Contributes listening. Reading either with ``monitor`` holds a capture session on the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | robot's audio service (the same protocol as the Booster SDK's | Statement / continuation | Contributes robot's audio service (the same protocol as the Booster SDK's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | AudioCaptureStream); the session ends a few seconds after the last read. | Statement / continuation | Contributes AudioCaptureStream); the session ends a few seconds after the last read. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | Nothing is generated: without frames from the robot the stream is not LIVE. | Statement / continuation | Contributes Nothing is generated: without frames from the robot the stream is not LIVE. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import struct | Python import | import struct | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from pydantic import BaseModel | Python import | from pydantic import BaseModel | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | class AudioStreamState(str, Enum): | Class definition | Binds AudioStreamState with bases str, Enum. | Class body is evaluated when the definition is reached. | AudioStreamState |
| 23 | # No capture session: nobody is monitoring (sessions are opened on demand). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | IDLE = "IDLE" | Assignment / annotation | Updates IDLE from 'IDLE'. | Evaluated in AudioStreamState; state changes may affect later calls. | IDLE |
| 25 | # Registering / opening the capture session, or waiting for the first frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | CONNECTING = "CONNECTING" | Assignment / annotation | Updates CONNECTING from 'CONNECTING'. | Evaluated in AudioStreamState; state changes may affect later calls. | CONNECTING |
| 27 | LIVE = "LIVE" | Assignment / annotation | Updates LIVE from 'LIVE'. | Evaluated in AudioStreamState; state changes may affect later calls. | LIVE |
| 28 | # Frames arrived but none recently. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | STALE = "STALE" | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in AudioStreamState; state changes may affect later calls. | STALE |
| 30 | # The robot's audio service is not on the network (or this robot has none). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | UNAVAILABLE = "UNAVAILABLE" | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in AudioStreamState; state changes may affect later calls. | UNAVAILABLE |
| 32 | # The service refused or failed a call; ``detail`` has its return code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in AudioStreamState; state changes may affect later calls. | ERROR |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | class AudioStatus(BaseModel): | Class definition | Binds AudioStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | AudioStatus |
| 37 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in AudioStatus; state changes may affect later calls. | robot_id |
| 38 | # Whether this robot's microphone can reach the dashboard at all. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in AudioStatus; state changes may affect later calls. | available |
| 40 | state: AudioStreamState | Assignment / annotation | Updates state from (annotation only). | Evaluated in AudioStatus; state changes may affect later calls. | state |
| 41 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in AudioStatus; state changes may affect later calls. | detail |
| 42 | # Where the audio comes from: the robot's audio service and the frame topic it named. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | service: str = "" | Assignment / annotation | Updates service from ''. | Evaluated in AudioStatus; state changes may affect later calls. | service |
| 44 | topic: Optional[str] = None | Assignment / annotation | Updates topic from None. | Evaluated in AudioStatus; state changes may affect later calls. | topic |
| 45 | session_id: Optional[int] = None | Assignment / annotation | Updates session_id from None. | Evaluated in AudioStatus; state changes may affect later calls. | session_id |
| 46 | sample_rate: Optional[int] = None | Assignment / annotation | Updates sample_rate from None. | Evaluated in AudioStatus; state changes may affect later calls. | sample_rate |
| 47 | channels: Optional[int] = None | Assignment / annotation | Updates channels from None. | Evaluated in AudioStatus; state changes may affect later calls. | channels |
| 48 | frames: int = 0 | Assignment / annotation | Updates frames from 0. | Evaluated in AudioStatus; state changes may affect later calls. | frames |
| 49 | fps: Optional[float] = None | Assignment / annotation | Updates fps from None. | Evaluated in AudioStatus; state changes may affect later calls. | fps |
| 50 | age_ms: Optional[int] = None | Assignment / annotation | Updates age_ms from None. | Evaluated in AudioStatus; state changes may affect later calls. | age_ms |
| 51 | # Level of the last ~200 ms in dBFS (-120 = digital silence); None without frames. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | level_dbfs: Optional[float] = None | Assignment / annotation | Updates level_dbfs from None. | Evaluated in AudioStatus; state changes may affect later calls. | level_dbfs |
| 53 | peak_dbfs: Optional[float] = None | Assignment / annotation | Updates peak_dbfs from None. | Evaluated in AudioStatus; state changes may affect later calls. | peak_dbfs |
| 54 | # Endless WAV of the live stream (opening it also holds the session); None when unavailable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | stream_url: Optional[str] = None | Assignment / annotation | Updates stream_url from None. | Evaluated in AudioStatus; state changes may affect later calls. | stream_url |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def wav_header(rate: int, channels: int) -&gt; bytes: | Function definition | Binds wav_header with arguments rate: int, channels: int . | Defines the callable during module or class initialization; body runs on invocation. | wav_header |
| 59 | """Header of ``stream.wav``: 16-bit PCM with unknown (maximum) length, for an endless stream.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 60 | block = channels * 2 | Assignment / annotation | Updates block from channels * 2. | Evaluated in wav_header; state changes may affect later calls. | block |
| 61 | return (b"RIFF" + struct.pack("&lt;I", 0xFFFFFFFF) + b"WAVE" | Return | Exits with b'RIFF' + struct.pack('&lt;I', 4294967295) + b'WAVE' + b'fmt ' + struct.pack('&lt;IHHIIHH', 16, 1, channels, rate, rate * block, block, 16) + b'data' …. | Control and any result return to the caller. | Caller |
| 62 | + b"fmt " + struct.pack("&lt;IHHIIHH", 16, 1, channels, rate, rate * block, block, 16) | Function or method call | Applies struct.pack to '&lt;IHHIIHH', 16, 1, channels, rate, rate * block, block, 16. | Runs when wav_header reaches the expression. | struct.pack |
| 63 | + b"data" + struct.pack("&lt;I", 0xFFFFFFFF)) | Function or method call | Applies struct.pack to '&lt;I', 4294967295. | Runs when wav_header reaches the expression. | struct.pack |

<a id="f-a7e417b2c9e6ca"></a>

#### 10.263 Booster_T2/dashboard/backend/app/models/cameras.py

- Package and format — · python · dashboard Python service. 65 lines.
- Role A robot's camera streams as the dashboard shows them (Teleop camera panels)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/camera_bridge.py](part_038.md#f-81fde5024c6690), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/tests/test_cameras.py](part_045.md#f-bc3212385b0926), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d), [Booster_T2/dashboard/backend/tests/test_perception_runtime.py](part_047.md#f-324632eb29fb07), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions CameraStreamState L20, CameraFrameMedia L30, CameraStream L37, CameraList L60.

**Original source with line numbers**

```python
    1  """A robot's camera streams as the dashboard shows them (Teleop camera panels).
    2  
    3  ``GET /api/robots/{robot_id}/cameras`` lists the streams and their state;
    4  ``.../cameras/{key}/frame`` is the latest frame as the robot sent it, and
    5  ``.../cameras/{key}/stream.mjpg`` a live MJPEG stream of a compressed stream.
    6  Raw images (depth, raw colour) are relayed as pixel bytes and drawn by the
    7  browser. The backend processes no image and never generates a frame.
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  from enum import Enum
   13  from typing import Optional
   14  
   15  from pydantic import BaseModel, Field
   16  
   17  from app.models.robots import RobotId
   18  
   19  
   20  class CameraStreamState(str, Enum):
   21      LIVE = "LIVE"
   22      # Frames arrived but none recently.
   23      STALE = "STALE"
   24      # Subscribed; no frame has arrived yet.
   25      WAITING = "WAITING"
   26      # The subscription failed or frames cannot be decoded.
   27      ERROR = "ERROR"
   28  
   29  
   30  class CameraFrameMedia(str, Enum):
   31      # JPEG / PNG as sent by the robot: shown directly (MJPEG stream).
   32      COMPRESSED = "COMPRESSED"
   33      # sensor_msgs/Image pixel bytes; ``frame`` headers give width, height, encoding, step, endianness.
   34      RAW = "RAW"
   35  
   36  
   37  class CameraStream(BaseModel):
   38      key: str
   39      label: str
   40      kind: str  # "color" | "depth"
   41      topic: str
   42      # The camera this stream belongs to (from the topic path): id, display name, mount.
   43      camera: str = ""
   44      camera_label: str = ""
   45      position: str = "other"  # "head" | "waist" | "other"
   46      state: CameraStreamState
   47      detail: str
   48      fps: Optional[float] = None
   49      age_ms: Optional[int] = None
   50      width: Optional[int] = None
   51      height: Optional[int] = None
   52      encoding: Optional[str] = None
   53      # How the latest frame is relayed; None until the first frame.
   54      media: Optional[CameraFrameMedia] = None
   55      frame_url: str
   56      # MJPEG stream of a COMPRESSED stream; None for RAW (the browser polls ``frame_url``).
   57      stream_url: Optional[str] = None
   58  
   59  
   60  class CameraList(BaseModel):
   61      robot_id: RobotId
   62      # Whether this robot's camera images reach the dashboard at all.
   63      available: bool
   64      detail: str
   65      cameras: list[CameraStream] = Field(default_factory=list)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """A robot's camera streams as the dashboard shows them (Teleop camera panels). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``GET /api/robots/{robot_id}/cameras`` lists the streams and their state; | Statement / continuation | Contributes ``GET /api/robots/{robot_id}/cameras`` lists the streams and their state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``.../cameras/{key}/frame`` is the latest frame as the robot sent it, and | Statement / continuation | Contributes ``.../cameras/{key}/frame`` is the latest frame as the robot sent it, and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``.../cameras/{key}/stream.mjpg`` a live MJPEG stream of a compressed stream. | Statement / continuation | Contributes ``.../cameras/{key}/stream.mjpg`` a live MJPEG stream of a compressed stream. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Raw images (depth, raw colour) are relayed as pixel bytes and drawn by the | Statement / continuation | Contributes Raw images (depth, raw colour) are relayed as pixel bytes and drawn by the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | browser. The backend processes no image and never generates a frame. | Statement / continuation | Contributes browser. The backend processes no image and never generates a frame. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | class CameraStreamState(str, Enum): | Class definition | Binds CameraStreamState with bases str, Enum. | Class body is evaluated when the definition is reached. | CameraStreamState |
| 21 | LIVE = "LIVE" | Assignment / annotation | Updates LIVE from 'LIVE'. | Evaluated in CameraStreamState; state changes may affect later calls. | LIVE |
| 22 | # Frames arrived but none recently. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | STALE = "STALE" | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in CameraStreamState; state changes may affect later calls. | STALE |
| 24 | # Subscribed; no frame has arrived yet. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | WAITING = "WAITING" | Assignment / annotation | Updates WAITING from 'WAITING'. | Evaluated in CameraStreamState; state changes may affect later calls. | WAITING |
| 26 | # The subscription failed or frames cannot be decoded. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in CameraStreamState; state changes may affect later calls. | ERROR |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | class CameraFrameMedia(str, Enum): | Class definition | Binds CameraFrameMedia with bases str, Enum. | Class body is evaluated when the definition is reached. | CameraFrameMedia |
| 31 | # JPEG / PNG as sent by the robot: shown directly (MJPEG stream). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | COMPRESSED = "COMPRESSED" | Assignment / annotation | Updates COMPRESSED from 'COMPRESSED'. | Evaluated in CameraFrameMedia; state changes may affect later calls. | COMPRESSED |
| 33 | # sensor_msgs/Image pixel bytes; ``frame`` headers give width, height, encoding, step, endianness. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | RAW = "RAW" | Assignment / annotation | Updates RAW from 'RAW'. | Evaluated in CameraFrameMedia; state changes may affect later calls. | RAW |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | class CameraStream(BaseModel): | Class definition | Binds CameraStream with bases BaseModel. | Class body is evaluated when the definition is reached. | CameraStream |
| 38 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in CameraStream; state changes may affect later calls. | key |
| 39 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in CameraStream; state changes may affect later calls. | label |
| 40 | kind: str  # "color" \| "depth" | Assignment / annotation | Updates kind from (annotation only). | Evaluated in CameraStream; state changes may affect later calls. | kind |
| 41 | topic: str | Assignment / annotation | Updates topic from (annotation only). | Evaluated in CameraStream; state changes may affect later calls. | topic |
| 42 | # The camera this stream belongs to (from the topic path): id, display name, mount. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | camera: str = "" | Assignment / annotation | Updates camera from ''. | Evaluated in CameraStream; state changes may affect later calls. | camera |
| 44 | camera_label: str = "" | Assignment / annotation | Updates camera_label from ''. | Evaluated in CameraStream; state changes may affect later calls. | camera_label |
| 45 | position: str = "other"  # "head" \| "waist" \| "other" | Assignment / annotation | Updates position from 'other'. | Evaluated in CameraStream; state changes may affect later calls. | position |
| 46 | state: CameraStreamState | Assignment / annotation | Updates state from (annotation only). | Evaluated in CameraStream; state changes may affect later calls. | state |
| 47 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in CameraStream; state changes may affect later calls. | detail |
| 48 | fps: Optional[float] = None | Assignment / annotation | Updates fps from None. | Evaluated in CameraStream; state changes may affect later calls. | fps |
| 49 | age_ms: Optional[int] = None | Assignment / annotation | Updates age_ms from None. | Evaluated in CameraStream; state changes may affect later calls. | age_ms |
| 50 | width: Optional[int] = None | Assignment / annotation | Updates width from None. | Evaluated in CameraStream; state changes may affect later calls. | width |
| 51 | height: Optional[int] = None | Assignment / annotation | Updates height from None. | Evaluated in CameraStream; state changes may affect later calls. | height |
| 52 | encoding: Optional[str] = None | Assignment / annotation | Updates encoding from None. | Evaluated in CameraStream; state changes may affect later calls. | encoding |
| 53 | # How the latest frame is relayed; None until the first frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | media: Optional[CameraFrameMedia] = None | Assignment / annotation | Updates media from None. | Evaluated in CameraStream; state changes may affect later calls. | media |
| 55 | frame_url: str | Assignment / annotation | Updates frame_url from (annotation only). | Evaluated in CameraStream; state changes may affect later calls. | frame_url |
| 56 | # MJPEG stream of a COMPRESSED stream; None for RAW (the browser polls ``frame_url``). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | stream_url: Optional[str] = None | Assignment / annotation | Updates stream_url from None. | Evaluated in CameraStream; state changes may affect later calls. | stream_url |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | class CameraList(BaseModel): | Class definition | Binds CameraList with bases BaseModel. | Class body is evaluated when the definition is reached. | CameraList |
| 61 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in CameraList; state changes may affect later calls. | robot_id |
| 62 | # Whether this robot's camera images reach the dashboard at all. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in CameraList; state changes may affect later calls. | available |
| 64 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in CameraList; state changes may affect later calls. | detail |
| 65 | cameras: list[CameraStream] = Field(default_factory=list) | Assignment / annotation | Updates cameras from Field(default_factory=list). | Evaluated in CameraList; state changes may affect later calls. | cameras |

<a id="f-ce95fbc39a4e86"></a>

#### 10.264 Booster_T2/dashboard/backend/app/models/common.py

- Package and format — · python · dashboard Python service. 140 lines.
- Role Common API contract (Stage 06): errors, command requests and outcomes..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/logs.py](part_035.md#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/simulation.py](part_035.md#f-06778b3fefcdc5), [Booster_T2/dashboard/backend/app/config/persistence.py](part_035.md#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/local_only.py](#f-1344d4e65034a9), [Booster_T2/dashboard/backend/app/models/ai_tasks.py](#f-16e891cef7e7ab), [Booster_T2/dashboard/backend/app/models/api.py](#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/manipulation.py](#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/motions.py](#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/navigation.py](#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/robot_api.py](#f-34ac90ae905cc3), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/faces_service.py](part_041.md#f-b0fda48646630d), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/app/services/perception_service.py](part_042.md#f-1c413fc1cf3b54), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3).
- Definitions ErrorCode L25, ApiErrorBody L77, ApiErrorResponse L86, ExecutionMode L92, execution_mode_for L105, CommandRequestBase L114, CommandOutcome L126.

**Original source with line numbers**

```python
    1  """Common API contract (Stage 06): errors, command requests and outcomes.
    2  
    3  Conventions (docs/stage06_common_backend_api.md):
    4  
    5  * Success is HTTP 2xx with the resource model itself. A robot-scoped model
    6    carries a required ``robot_id``: the robot that produced the data or owns
    7    the command path, never the active selection.
    8  * Failure is HTTP 4xx/5xx with ``{"detail": ApiErrorBody}``. ``detail`` is
    9    FastAPI's error key, which the frontend already reads.
   10  * Wall-clock timestamps are Unix epoch milliseconds. Durations and ages are
   11    milliseconds with an ``_ms`` suffix.
   12  """
   13  
   14  from __future__ import annotations
   15  
   16  from enum import Enum
   17  from typing import Any, Optional
   18  
   19  from pydantic import BaseModel, Field
   20  
   21  from app.models.robots import RobotId
   22  from app.models.status import DataSource
   23  
   24  
   25  class ErrorCode(str, Enum):
   26      # Request
   27      INVALID_REQUEST = "INVALID_REQUEST"
   28      EXPLICIT_ROBOT_REQUIRED = "EXPLICIT_ROBOT_REQUIRED"
   29      NOT_FOUND = "NOT_FOUND"
   30      METHOD_NOT_ALLOWED = "METHOD_NOT_ALLOWED"
   31      HTTP_ERROR = "HTTP_ERROR"
   32      LOCAL_ONLY = "LOCAL_ONLY"
   33      # Robot
   34      ROBOT_NOT_FOUND = "ROBOT_NOT_FOUND"
   35      ROBOT_INTEGRATION_PENDING = "ROBOT_INTEGRATION_PENDING"
   36      ROBOT_UNAVAILABLE = "ROBOT_UNAVAILABLE"
   37      # Capability
   38      CAPABILITY_UNSUPPORTED = "CAPABILITY_UNSUPPORTED"
   39      CAPABILITY_UNAVAILABLE = "CAPABILITY_UNAVAILABLE"
   40      # Command
   41      COMMAND_DISABLED = "COMMAND_DISABLED"
   42      COMMAND_REJECTED = "COMMAND_REJECTED"
   43      ROBOT_COMMAND_TARGET_MISMATCH = "ROBOT_COMMAND_TARGET_MISMATCH"
   44      RUNTIME_UNAVAILABLE = "RUNTIME_UNAVAILABLE"
   45      # Motions (Stage 18)
   46      MOTION_CONFLICT = "MOTION_CONFLICT"
   47      REQUEST_ID_CONFLICT = "REQUEST_ID_CONFLICT"
   48      # Configuration (Stage 31): the change names an older revision than the current one.
   49      REVISION_CONFLICT = "REVISION_CONFLICT"
   50  
   51  
   52  # One HTTP status per code. HTTP_ERROR is the fallback for other statuses.
   53  ERROR_STATUS: dict[ErrorCode, int] = {
   54      ErrorCode.INVALID_REQUEST: 422,
   55      ErrorCode.EXPLICIT_ROBOT_REQUIRED: 400,
   56      ErrorCode.NOT_FOUND: 404,
   57      ErrorCode.METHOD_NOT_ALLOWED: 405,
   58      ErrorCode.LOCAL_ONLY: 403,
   59      ErrorCode.ROBOT_NOT_FOUND: 404,
   60      ErrorCode.ROBOT_INTEGRATION_PENDING: 409,
   61      ErrorCode.ROBOT_UNAVAILABLE: 503,
   62      ErrorCode.CAPABILITY_UNSUPPORTED: 501,
   63      ErrorCode.CAPABILITY_UNAVAILABLE: 503,
   64      ErrorCode.COMMAND_DISABLED: 409,
   65      ErrorCode.COMMAND_REJECTED: 422,
   66      ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: 409,
   67      ErrorCode.RUNTIME_UNAVAILABLE: 503,
   68      ErrorCode.MOTION_CONFLICT: 409,
   69      ErrorCode.REQUEST_ID_CONFLICT: 409,
   70      ErrorCode.REVISION_CONFLICT: 409,
   71  }
   72  
   73  # Codes where the same request may succeed later without any change.
   74  RETRYABLE_CODES: frozenset[ErrorCode] = frozenset({ErrorCode.ROBOT_UNAVAILABLE, ErrorCode.RUNTIME_UNAVAILABLE})
   75  
   76  
   77  class ApiErrorBody(BaseModel):
   78      code: ErrorCode
   79      message: str = Field(description="Human-readable reason, shown to the operator")
   80      # Robot the error is about, when there is one (never guessed).
   81      robot_id: Optional[RobotId] = None
   82      retryable: bool = False
   83      details: Optional[dict[str, Any]] = None
   84  
   85  
   86  class ApiErrorResponse(BaseModel):
   87      """Body of every API error response."""
   88  
   89      detail: ApiErrorBody
   90  
   91  
   92  class ExecutionMode(str, Enum):
   93      """What happens to an accepted command (decided by the path, never by the request).
   94  
   95      MOCK      handled by the mock feed; no robot involved
   96      DRY_RUN   validated by the robot's path; nothing executes physically
   97      PHYSICAL  dispatched through a configured robot hardware path
   98      """
   99  
  100      MOCK = "MOCK"
  101      DRY_RUN = "DRY_RUN"
  102      PHYSICAL = "PHYSICAL"
  103  
  104  
  105  def execution_mode_for(source: DataSource) -> ExecutionMode:
  106      """Mode of a command path that serves data from ``source``.
  107  
  108      The ROS paths end in the dry-run teleop core and the dashboard's dry-run
  109      motion validator (Stage 01 section 6.1; ``/api/config`` execution facts).
  110      """
  111      return ExecutionMode.MOCK if source == DataSource.MOCK else ExecutionMode.DRY_RUN
  112  
  113  
  114  class CommandRequestBase(BaseModel):
  115      """Fields every command body may carry. The target robot is in the URL."""
  116  
  117      request_id: Optional[str] = Field(
  118          None,
  119          min_length=1,
  120          max_length=64,
  121          pattern=r"^[A-Za-z0-9._:-]+$",
  122          description="Client correlation id, echoed in the command outcome",
  123      )
  124  
  125  
  126  class CommandOutcome(BaseModel):
  127      """Common result of a robot command that passed the backend checks.
  128  
  129      A command the backend refuses is an error response instead, never a 2xx
  130      with ``accepted`` false. ``accepted`` false is reserved for commands whose
  131      evaluation itself is the result (e.g. a motion dry run that fails a check).
  132      """
  133  
  134      # Robot that owns the command path that handled the request.
  135      robot_id: RobotId
  136      command: str
  137      accepted: bool
  138      execution_mode: ExecutionMode
  139      request_id: Optional[str] = None
  140      message: str
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Common API contract (Stage 06): errors, command requests and outcomes. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Conventions (docs/stage06_common_backend_api.md): | Statement / continuation | Contributes Conventions (docs/stage06_common_backend_api.md): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * Success is HTTP 2xx with the resource model itself. A robot-scoped model | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | carries a required ``robot_id``: the robot that produced the data or owns | Statement / continuation | Contributes carries a required ``robot_id``: the robot that produced the data or owns to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | the command path, never the active selection. | Statement / continuation | Contributes the command path, never the active selection. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | * Failure is HTTP 4xx/5xx with ``{"detail": ApiErrorBody}``. ``detail`` is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | FastAPI's error key, which the frontend already reads. | Statement / continuation | Contributes FastAPI's error key, which the frontend already reads. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | * Wall-clock timestamps are Unix epoch milliseconds. Durations and ages are | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | milliseconds with an ``_ms`` suffix. | Statement / continuation | Contributes milliseconds with an ``_ms`` suffix. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.status import DataSource | Python import | from app.models.status import DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | class ErrorCode(str, Enum): | Class definition | Binds ErrorCode with bases str, Enum. | Class body is evaluated when the definition is reached. | ErrorCode |
| 26 | # Request | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | INVALID_REQUEST = "INVALID_REQUEST" | Assignment / annotation | Updates INVALID_REQUEST from 'INVALID_REQUEST'. | Evaluated in ErrorCode; state changes may affect later calls. | INVALID_REQUEST |
| 28 | EXPLICIT_ROBOT_REQUIRED = "EXPLICIT_ROBOT_REQUIRED" | Assignment / annotation | Updates EXPLICIT_ROBOT_REQUIRED from 'EXPLICIT_ROBOT_REQUIRED'. | Evaluated in ErrorCode; state changes may affect later calls. | EXPLICIT_ROBOT_REQUIRED |
| 29 | NOT_FOUND = "NOT_FOUND" | Assignment / annotation | Updates NOT_FOUND from 'NOT_FOUND'. | Evaluated in ErrorCode; state changes may affect later calls. | NOT_FOUND |
| 30 | METHOD_NOT_ALLOWED = "METHOD_NOT_ALLOWED" | Assignment / annotation | Updates METHOD_NOT_ALLOWED from 'METHOD_NOT_ALLOWED'. | Evaluated in ErrorCode; state changes may affect later calls. | METHOD_NOT_ALLOWED |
| 31 | HTTP_ERROR = "HTTP_ERROR" | Assignment / annotation | Updates HTTP_ERROR from 'HTTP_ERROR'. | Evaluated in ErrorCode; state changes may affect later calls. | HTTP_ERROR |
| 32 | LOCAL_ONLY = "LOCAL_ONLY" | Assignment / annotation | Updates LOCAL_ONLY from 'LOCAL_ONLY'. | Evaluated in ErrorCode; state changes may affect later calls. | LOCAL_ONLY |
| 33 | # Robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | ROBOT_NOT_FOUND = "ROBOT_NOT_FOUND" | Assignment / annotation | Updates ROBOT_NOT_FOUND from 'ROBOT_NOT_FOUND'. | Evaluated in ErrorCode; state changes may affect later calls. | ROBOT_NOT_FOUND |
| 35 | ROBOT_INTEGRATION_PENDING = "ROBOT_INTEGRATION_PENDING" | Assignment / annotation | Updates ROBOT_INTEGRATION_PENDING from 'ROBOT_INTEGRATION_PENDING'. | Evaluated in ErrorCode; state changes may affect later calls. | ROBOT_INTEGRATION_PENDING |
| 36 | ROBOT_UNAVAILABLE = "ROBOT_UNAVAILABLE" | Assignment / annotation | Updates ROBOT_UNAVAILABLE from 'ROBOT_UNAVAILABLE'. | Evaluated in ErrorCode; state changes may affect later calls. | ROBOT_UNAVAILABLE |
| 37 | # Capability | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | CAPABILITY_UNSUPPORTED = "CAPABILITY_UNSUPPORTED" | Assignment / annotation | Updates CAPABILITY_UNSUPPORTED from 'CAPABILITY_UNSUPPORTED'. | Evaluated in ErrorCode; state changes may affect later calls. | CAPABILITY_UNSUPPORTED |
| 39 | CAPABILITY_UNAVAILABLE = "CAPABILITY_UNAVAILABLE" | Assignment / annotation | Updates CAPABILITY_UNAVAILABLE from 'CAPABILITY_UNAVAILABLE'. | Evaluated in ErrorCode; state changes may affect later calls. | CAPABILITY_UNAVAILABLE |
| 40 | # Command | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | COMMAND_DISABLED = "COMMAND_DISABLED" | Assignment / annotation | Updates COMMAND_DISABLED from 'COMMAND_DISABLED'. | Evaluated in ErrorCode; state changes may affect later calls. | COMMAND_DISABLED |
| 42 | COMMAND_REJECTED = "COMMAND_REJECTED" | Assignment / annotation | Updates COMMAND_REJECTED from 'COMMAND_REJECTED'. | Evaluated in ErrorCode; state changes may affect later calls. | COMMAND_REJECTED |
| 43 | ROBOT_COMMAND_TARGET_MISMATCH = "ROBOT_COMMAND_TARGET_MISMATCH" | Assignment / annotation | Updates ROBOT_COMMAND_TARGET_MISMATCH from 'ROBOT_COMMAND_TARGET_MISMATCH'. | Evaluated in ErrorCode; state changes may affect later calls. | ROBOT_COMMAND_TARGET_MISMATCH |
| 44 | RUNTIME_UNAVAILABLE = "RUNTIME_UNAVAILABLE" | Assignment / annotation | Updates RUNTIME_UNAVAILABLE from 'RUNTIME_UNAVAILABLE'. | Evaluated in ErrorCode; state changes may affect later calls. | RUNTIME_UNAVAILABLE |
| 45 | # Motions (Stage 18) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | MOTION_CONFLICT = "MOTION_CONFLICT" | Assignment / annotation | Updates MOTION_CONFLICT from 'MOTION_CONFLICT'. | Evaluated in ErrorCode; state changes may affect later calls. | MOTION_CONFLICT |
| 47 | REQUEST_ID_CONFLICT = "REQUEST_ID_CONFLICT" | Assignment / annotation | Updates REQUEST_ID_CONFLICT from 'REQUEST_ID_CONFLICT'. | Evaluated in ErrorCode; state changes may affect later calls. | REQUEST_ID_CONFLICT |
| 48 | # Configuration (Stage 31): the change names an older revision than the current one. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | REVISION_CONFLICT = "REVISION_CONFLICT" | Assignment / annotation | Updates REVISION_CONFLICT from 'REVISION_CONFLICT'. | Evaluated in ErrorCode; state changes may affect later calls. | REVISION_CONFLICT |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | # One HTTP status per code. HTTP_ERROR is the fallback for other statuses. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | ERROR_STATUS: dict[ErrorCode, int] = { | Assignment / annotation | Updates ERROR_STATUS from {ErrorCode.INVALID_REQUEST: 422, ErrorCode.EXPLICIT_ROBOT_REQUIRED: 400, ErrorCode.NOT_FOUND: 404, ErrorCode.METHOD_NOT_ALLOWED: 405, ErrorCode.LOCAL_ONLY: 403…. | Evaluated in module / file scope; state changes may affect later calls. | ERROR_STATUS |
| 54 | ErrorCode.INVALID_REQUEST: 422, | Statement / continuation | Contributes ErrorCode.INVALID_REQUEST: 422, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | ErrorCode.EXPLICIT_ROBOT_REQUIRED: 400, | Statement / continuation | Contributes ErrorCode.EXPLICIT_ROBOT_REQUIRED: 400, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ErrorCode.NOT_FOUND: 404, | Statement / continuation | Contributes ErrorCode.NOT_FOUND: 404, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | ErrorCode.METHOD_NOT_ALLOWED: 405, | Statement / continuation | Contributes ErrorCode.METHOD_NOT_ALLOWED: 405, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | ErrorCode.LOCAL_ONLY: 403, | Statement / continuation | Contributes ErrorCode.LOCAL_ONLY: 403, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ErrorCode.ROBOT_NOT_FOUND: 404, | Statement / continuation | Contributes ErrorCode.ROBOT_NOT_FOUND: 404, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ErrorCode.ROBOT_INTEGRATION_PENDING: 409, | Statement / continuation | Contributes ErrorCode.ROBOT_INTEGRATION_PENDING: 409, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ErrorCode.ROBOT_UNAVAILABLE: 503, | Statement / continuation | Contributes ErrorCode.ROBOT_UNAVAILABLE: 503, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ErrorCode.CAPABILITY_UNSUPPORTED: 501, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNSUPPORTED: 501, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | ErrorCode.CAPABILITY_UNAVAILABLE: 503, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNAVAILABLE: 503, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | ErrorCode.COMMAND_DISABLED: 409, | Statement / continuation | Contributes ErrorCode.COMMAND_DISABLED: 409, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | ErrorCode.COMMAND_REJECTED: 422, | Statement / continuation | Contributes ErrorCode.COMMAND_REJECTED: 422, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: 409, | Statement / continuation | Contributes ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH: 409, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | ErrorCode.RUNTIME_UNAVAILABLE: 503, | Statement / continuation | Contributes ErrorCode.RUNTIME_UNAVAILABLE: 503, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | ErrorCode.MOTION_CONFLICT: 409, | Statement / continuation | Contributes ErrorCode.MOTION_CONFLICT: 409, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | ErrorCode.REQUEST_ID_CONFLICT: 409, | Statement / continuation | Contributes ErrorCode.REQUEST_ID_CONFLICT: 409, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | ErrorCode.REVISION_CONFLICT: 409, | Statement / continuation | Contributes ErrorCode.REVISION_CONFLICT: 409, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | # Codes where the same request may succeed later without any change. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | RETRYABLE_CODES: frozenset[ErrorCode] = frozenset({ErrorCode.ROBOT_UNAVAILABLE, ErrorCode.RUNTIME_UNAVAILABLE}) | Assignment / annotation | Updates RETRYABLE_CODES from frozenset({ErrorCode.ROBOT_UNAVAILABLE, ErrorCode.RUNTIME_UNAVAILABLE}). | Evaluated in module / file scope; state changes may affect later calls. | RETRYABLE_CODES |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | class ApiErrorBody(BaseModel): | Class definition | Binds ApiErrorBody with bases BaseModel. | Class body is evaluated when the definition is reached. | ApiErrorBody |
| 78 | code: ErrorCode | Assignment / annotation | Updates code from (annotation only). | Evaluated in ApiErrorBody; state changes may affect later calls. | code |
| 79 | message: str = Field(description="Human-readable reason, shown to the operator") | Assignment / annotation | Updates message from Field(description='Human-readable reason, shown to the operator'). | Evaluated in ApiErrorBody; state changes may affect later calls. | message |
| 80 | # Robot the error is about, when there is one (never guessed). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | robot_id: Optional[RobotId] = None | Assignment / annotation | Updates robot_id from None. | Evaluated in ApiErrorBody; state changes may affect later calls. | robot_id |
| 82 | retryable: bool = False | Assignment / annotation | Updates retryable from False. | Evaluated in ApiErrorBody; state changes may affect later calls. | retryable |
| 83 | details: Optional[dict[str, Any]] = None | Assignment / annotation | Updates details from None. | Evaluated in ApiErrorBody; state changes may affect later calls. | details |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | class ApiErrorResponse(BaseModel): | Class definition | Binds ApiErrorResponse with bases BaseModel. | Class body is evaluated when the definition is reached. | ApiErrorResponse |
| 87 | """Body of every API error response.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | detail: ApiErrorBody | Assignment / annotation | Updates detail from (annotation only). | Evaluated in ApiErrorResponse; state changes may affect later calls. | detail |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | class ExecutionMode(str, Enum): | Class definition | Binds ExecutionMode with bases str, Enum. | Class body is evaluated when the definition is reached. | ExecutionMode |
| 93 | """What happens to an accepted command (decided by the path, never by the request). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | MOCK      handled by the mock feed; no robot involved | Statement / continuation | Contributes MOCK handled by the mock feed; no robot involved to the surrounding expression, declaration or configuration. | Interpreted in ExecutionMode; effects depend on adjacent lines. | Enclosing construct |
| 96 | DRY_RUN   validated by the robot's path; nothing executes physically | Statement / continuation | Contributes DRY_RUN validated by the robot's path; nothing executes physically to the surrounding expression, declaration or configuration. | Interpreted in ExecutionMode; effects depend on adjacent lines. | Enclosing construct |
| 97 | PHYSICAL  dispatched through a configured robot hardware path | Statement / continuation | Contributes PHYSICAL dispatched through a configured robot hardware path to the surrounding expression, declaration or configuration. | Interpreted in ExecutionMode; effects depend on adjacent lines. | Enclosing construct |
| 98 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in ExecutionMode; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | MOCK = "MOCK" | Assignment / annotation | Updates MOCK from 'MOCK'. | Evaluated in ExecutionMode; state changes may affect later calls. | MOCK |
| 101 | DRY_RUN = "DRY_RUN" | Assignment / annotation | Updates DRY_RUN from 'DRY_RUN'. | Evaluated in ExecutionMode; state changes may affect later calls. | DRY_RUN |
| 102 | PHYSICAL = "PHYSICAL" | Assignment / annotation | Updates PHYSICAL from 'PHYSICAL'. | Evaluated in ExecutionMode; state changes may affect later calls. | PHYSICAL |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def execution_mode_for(source: DataSource) -&gt; ExecutionMode: | Function definition | Binds execution_mode_for with arguments source: DataSource . | Defines the callable during module or class initialization; body runs on invocation. | execution_mode_for |
| 106 | """Mode of a command path that serves data from ``source``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | The ROS paths end in the dry-run teleop core and the dashboard's dry-run | Statement / continuation | Contributes The ROS paths end in the dry-run teleop core and the dashboard's dry-run to the surrounding expression, declaration or configuration. | Interpreted in execution_mode_for; effects depend on adjacent lines. | Enclosing construct |
| 109 | motion validator (Stage 01 section 6.1; ``/api/config`` execution facts). | Statement / continuation | Contributes motion validator (Stage 01 section 6.1; ``/api/config`` execution facts). to the surrounding expression, declaration or configuration. | Interpreted in execution_mode_for; effects depend on adjacent lines. | Enclosing construct |
| 110 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in execution_mode_for; effects depend on adjacent lines. | Enclosing construct |
| 111 | return ExecutionMode.MOCK if source == DataSource.MOCK else ExecutionMode.DRY_RUN | Return | Exits with ExecutionMode.MOCK if source == DataSource.MOCK else ExecutionMode.DRY_RUN. | Control and any result return to the caller. | Caller |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | class CommandRequestBase(BaseModel): | Class definition | Binds CommandRequestBase with bases BaseModel. | Class body is evaluated when the definition is reached. | CommandRequestBase |
| 115 | """Fields every command body may carry. The target robot is in the URL.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | request_id: Optional[str] = Field( | Assignment / annotation | Updates request_id from Field(None, min_length=1, max_length=64, pattern='^[A-Za-z0-9._:-]+$', description='Client correlation id, echoed in the command outcome'). | Evaluated in CommandRequestBase; state changes may affect later calls. | request_id |
| 118 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | min_length=1, | Statement / continuation | Contributes min_length=1, to the surrounding expression, declaration or configuration. | Interpreted in CommandRequestBase; effects depend on adjacent lines. | Enclosing construct |
| 120 | max_length=64, | Statement / continuation | Contributes max_length=64, to the surrounding expression, declaration or configuration. | Interpreted in CommandRequestBase; effects depend on adjacent lines. | Enclosing construct |
| 121 | pattern=r"^[A-Za-z0-9._:-]+$", | Statement / continuation | Contributes pattern=r"^[A-Za-z0-9._:-]+$", to the surrounding expression, declaration or configuration. | Interpreted in CommandRequestBase; effects depend on adjacent lines. | Enclosing construct |
| 122 | description="Client correlation id, echoed in the command outcome", | Statement / continuation | Contributes description="Client correlation id, echoed in the command outcome", to the surrounding expression, declaration or configuration. | Interpreted in CommandRequestBase; effects depend on adjacent lines. | Enclosing construct |
| 123 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | class CommandOutcome(BaseModel): | Class definition | Binds CommandOutcome with bases BaseModel. | Class body is evaluated when the definition is reached. | CommandOutcome |
| 127 | """Common result of a robot command that passed the backend checks. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | A command the backend refuses is an error response instead, never a 2xx | Statement / continuation | Contributes A command the backend refuses is an error response instead, never a 2xx to the surrounding expression, declaration or configuration. | Interpreted in CommandOutcome; effects depend on adjacent lines. | Enclosing construct |
| 130 | with ``accepted`` false. ``accepted`` false is reserved for commands whose | Statement / continuation | Contributes with ``accepted`` false. ``accepted`` false is reserved for commands whose to the surrounding expression, declaration or configuration. | Interpreted in CommandOutcome; effects depend on adjacent lines. | Enclosing construct |
| 131 | evaluation itself is the result (e.g. a motion dry run that fails a check). | Statement / continuation | Contributes evaluation itself is the result (e.g. a motion dry run that fails a check). to the surrounding expression, declaration or configuration. | Interpreted in CommandOutcome; effects depend on adjacent lines. | Enclosing construct |
| 132 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in CommandOutcome; effects depend on adjacent lines. | Enclosing construct |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | # Robot that owns the command path that handled the request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in CommandOutcome; state changes may affect later calls. | robot_id |
| 136 | command: str | Assignment / annotation | Updates command from (annotation only). | Evaluated in CommandOutcome; state changes may affect later calls. | command |
| 137 | accepted: bool | Assignment / annotation | Updates accepted from (annotation only). | Evaluated in CommandOutcome; state changes may affect later calls. | accepted |
| 138 | execution_mode: ExecutionMode | Assignment / annotation | Updates execution_mode from (annotation only). | Evaluated in CommandOutcome; state changes may affect later calls. | execution_mode |
| 139 | request_id: Optional[str] = None | Assignment / annotation | Updates request_id from None. | Evaluated in CommandOutcome; state changes may affect later calls. | request_id |
| 140 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in CommandOutcome; state changes may affect later calls. | message |

<a id="f-6c99e62fb7c914"></a>

#### 10.265 Booster_T2/dashboard/backend/app/models/config.py

- Package and format — · python · dashboard Python service. 170 lines.
- Role Robot-neutral configuration model (Stage 31)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/api/config.py](part_035.md#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/config/persistence.py](part_035.md#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3).
- Definitions ConfigField L35, ConfigSection L65, ConfigIssue L72, PersistenceInfo L78, ConfigView L87, ConfigPatch L98, RejectedValue L105, ConfigChangeResult L111, ConfigExport L126, ConfigImportRequest L135, ConfigImportApply L142, ImportChange L146, ConfigImportPreview L155, ConfigRollback L167.

**Original source with line numbers**

```python
    1  """Robot-neutral configuration model (Stage 31).
    2  
    3  ``GET /api/config/schema`` describes every configuration field the dashboard
    4  knows, grouped by domain:
    5  
    6  * ``dashboard``      generic dashboard / backend settings
    7  * ``common``         policy values genuinely shared by every robot
    8  * ``booster_t2`` /   one robot's own settings, declared by its adapter
    9    ``unitree_r1``     (never shown as common configuration)
   10  * ``protected``      runtime facts and safety state: read-only, never mutable,
   11                       never persisted (active robot, runtime / connection state,
   12                       physical execution permission, hardware acceptance,
   13                       Unitree initialized / armed, DDS ownership)
   14  
   15  Each field says where its value comes from (code default, environment,
   16  persisted configuration, runtime) and whether it may be edited, whether a
   17  change needs a restart, and whether it is sensitive (never returned raw).
   18  """
   19  
   20  from __future__ import annotations
   21  
   22  from typing import Any, Literal, Optional
   23  
   24  from pydantic import BaseModel, Field
   25  
   26  from app.models.robots import RobotId
   27  
   28  ConfigDomain = Literal["dashboard", "common", "booster_t2", "unitree_r1", "protected"]
   29  FieldType = Literal["int", "float", "bool", "str", "enum", "path"]
   30  # Where the effective value comes from (Stage 32 precedence: runtime > environment > persisted > default).
   31  ValueSource = Literal["default", "environment", "persisted", "runtime", "code"]
   32  CONFIG_SCHEMA_VERSION = 1
   33  
   34  
   35  class ConfigField(BaseModel):
   36      key: str
   37      domain: ConfigDomain
   38      robot_id: Optional[RobotId] = None
   39      label: str
   40      description: str = ""
   41      type: FieldType
   42      # What the process uses now.
   43      effective_value: Any = None
   44      # What is configured (persisted or set in this session) when it differs from the effective
   45      # value: a restart-required change pending, or an environment override hiding it.
   46      configured_value: Any = None
   47      default_value: Any = None
   48      source: ValueSource
   49      units: Optional[str] = None
   50      editable: bool = False
   51      restart_required: bool = False
   52      pending_restart: bool = False
   53      persistable: bool = False
   54      sensitive: bool = False
   55      # Environment variable that sets / overrides this field (shown for operators), None = none.
   56      env: Optional[str] = None
   57      enum_values: Optional[list[str]] = None
   58      minimum: Optional[float] = None
   59      maximum: Optional[float] = None
   60      pattern: Optional[str] = None
   61      # Why the field cannot be edited (protected, safety review, environment-owned), empty when editable.
   62      read_only_reason: str = ""
   63  
   64  
   65  class ConfigSection(BaseModel):
   66      domain: ConfigDomain
   67      robot_id: Optional[RobotId] = None
   68      label: str
   69      fields: list[ConfigField]
   70  
   71  
   72  class ConfigIssue(BaseModel):
   73      severity: Literal["info", "warning", "error"]
   74      code: str
   75      message: str
   76  
   77  
   78  class PersistenceInfo(BaseModel):
   79      """Where configuration is persisted (Stage 32); file name only."""
   80  
   81      enabled: bool
   82      location: str = ""
   83      loaded: bool = False
   84      detail: str = ""
   85  
   86  
   87  class ConfigView(BaseModel):
   88      schema_version: int = CONFIG_SCHEMA_VERSION
   89      # Increments on every successful change; a writer must name the revision it changed from.
   90      revision: int
   91      sections: list[ConfigSection]
   92      issues: list[ConfigIssue] = Field(default_factory=list)
   93      persistence: PersistenceInfo
   94      # Settings kept in this browser only (not backend configuration).
   95      browser_local: list[str] = Field(default_factory=lambda: ["ui.theme", "ui.sidebar_collapsed"])
   96  
   97  
   98  class ConfigPatch(BaseModel):
   99      model_config = {"extra": "forbid"}
  100  
  101      expected_revision: int = Field(ge=0)
  102      values: dict[str, Any] = Field(min_length=1, max_length=64)
  103  
  104  
  105  class RejectedValue(BaseModel):
  106      key: str
  107      reason: Literal["unknown", "protected", "read_only", "invalid", "environment_owned"]
  108      detail: str
  109  
  110  
  111  class ConfigChangeResult(BaseModel):
  112      revision: int
  113      # Keys effective now / configured but waiting for a restart.
  114      applied: list[str] = Field(default_factory=list)
  115      pending_restart: list[str] = Field(default_factory=list)
  116      # Configured, but an environment variable keeps the effective value.
  117      environment_overridden: list[str] = Field(default_factory=list)
  118      view: ConfigView
  119  
  120  
  121  # ---- Stage 32: persistence, import / export ----------------------------------------------------------
  122  
  123  MAX_IMPORT_BYTES = 64 * 1024
  124  
  125  
  126  class ConfigExport(BaseModel):
  127      """Safe persisted settings only: no secret, runtime fact, hardware acceptance or physical policy."""
  128  
  129      schema_version: int
  130      revision: int
  131      exported_at: str
  132      values: dict[str, dict[str, Any]]
  133  
  134  
  135  class ConfigImportRequest(BaseModel):
  136      model_config = {"extra": "forbid"}
  137  
  138      # The exported document as text (data only).
  139      content: str = Field(min_length=2, max_length=MAX_IMPORT_BYTES)
  140  
  141  
  142  class ConfigImportApply(ConfigImportRequest):
  143      expected_revision: int = Field(ge=0)
  144  
  145  
  146  class ImportChange(BaseModel):
  147      key: str
  148      current: Any = None
  149      new: Any = None
  150      restart_required: bool = False
  151      # An environment variable keeps the effective value even after the import.
  152      environment_overridden: bool = False
  153  
  154  
  155  class ConfigImportPreview(BaseModel):
  156      """What applying would do. Nothing is changed by a preview."""
  157  
  158      schema_version: int
  159      migrated_from: Optional[int] = None
  160      changes: list[ImportChange] = Field(default_factory=list)
  161      unchanged: list[str] = Field(default_factory=list)
  162      rejected: list[RejectedValue] = Field(default_factory=list)
  163      # All or nothing: an import with any refused entry cannot be applied.
  164      can_apply: bool
  165  
  166  
  167  class ConfigRollback(BaseModel):
  168      model_config = {"extra": "forbid"}
  169  
  170      expected_revision: int = Field(ge=0)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral configuration model (Stage 31). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``GET /api/config/schema`` describes every configuration field the dashboard | Statement / continuation | Contributes ``GET /api/config/schema`` describes every configuration field the dashboard to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | knows, grouped by domain: | Statement / continuation | Contributes knows, grouped by domain: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | * ``dashboard``      generic dashboard / backend settings | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * ``common``         policy values genuinely shared by every robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * ``booster_t2`` /   one robot's own settings, declared by its adapter | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | ``unitree_r1``     (never shown as common configuration) | Statement / continuation | Contributes ``unitree_r1`` (never shown as common configuration) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | * ``protected``      runtime facts and safety state: read-only, never mutable, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | never persisted (active robot, runtime / connection state, | Statement / continuation | Contributes never persisted (active robot, runtime / connection state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | physical execution permission, hardware acceptance, | Statement / continuation | Contributes physical execution permission, hardware acceptance, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | Unitree initialized / armed, DDS ownership) | Statement / continuation | Contributes Unitree initialized / armed, DDS ownership) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Each field says where its value comes from (code default, environment, | Statement / continuation | Contributes Each field says where its value comes from (code default, environment, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | persisted configuration, runtime) and whether it may be edited, whether a | Statement / continuation | Contributes persisted configuration, runtime) and whether it may be edited, whether a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | change needs a restart, and whether it is sensitive (never returned raw). | Statement / continuation | Contributes change needs a restart, and whether it is sensitive (never returned raw). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from typing import Any, Literal, Optional | Python import | from typing import Any, Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | ConfigDomain = Literal["dashboard", "common", "booster_t2", "unitree_r1", "protected"] | Assignment / annotation | Updates ConfigDomain from Literal['dashboard', 'common', 'booster_t2', 'unitree_r1', 'protected']. | Evaluated in module / file scope; state changes may affect later calls. | ConfigDomain |
| 29 | FieldType = Literal["int", "float", "bool", "str", "enum", "path"] | Assignment / annotation | Updates FieldType from Literal['int', 'float', 'bool', 'str', 'enum', 'path']. | Evaluated in module / file scope; state changes may affect later calls. | FieldType |
| 30 | # Where the effective value comes from (Stage 32 precedence: runtime &gt; environment &gt; persisted &gt; default). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | ValueSource = Literal["default", "environment", "persisted", "runtime", "code"] | Assignment / annotation | Updates ValueSource from Literal['default', 'environment', 'persisted', 'runtime', 'code']. | Evaluated in module / file scope; state changes may affect later calls. | ValueSource |
| 32 | CONFIG_SCHEMA_VERSION = 1 | Assignment / annotation | Updates CONFIG_SCHEMA_VERSION from 1. | Evaluated in module / file scope; state changes may affect later calls. | CONFIG_SCHEMA_VERSION |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | class ConfigField(BaseModel): | Class definition | Binds ConfigField with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigField |
| 36 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in ConfigField; state changes may affect later calls. | key |
| 37 | domain: ConfigDomain | Assignment / annotation | Updates domain from (annotation only). | Evaluated in ConfigField; state changes may affect later calls. | domain |
| 38 | robot_id: Optional[RobotId] = None | Assignment / annotation | Updates robot_id from None. | Evaluated in ConfigField; state changes may affect later calls. | robot_id |
| 39 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in ConfigField; state changes may affect later calls. | label |
| 40 | description: str = "" | Assignment / annotation | Updates description from ''. | Evaluated in ConfigField; state changes may affect later calls. | description |
| 41 | type: FieldType | Assignment / annotation | Updates type from (annotation only). | Evaluated in ConfigField; state changes may affect later calls. | type |
| 42 | # What the process uses now. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | effective_value: Any = None | Assignment / annotation | Updates effective_value from None. | Evaluated in ConfigField; state changes may affect later calls. | effective_value |
| 44 | # What is configured (persisted or set in this session) when it differs from the effective | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | # value: a restart-required change pending, or an environment override hiding it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | configured_value: Any = None | Assignment / annotation | Updates configured_value from None. | Evaluated in ConfigField; state changes may affect later calls. | configured_value |
| 47 | default_value: Any = None | Assignment / annotation | Updates default_value from None. | Evaluated in ConfigField; state changes may affect later calls. | default_value |
| 48 | source: ValueSource | Assignment / annotation | Updates source from (annotation only). | Evaluated in ConfigField; state changes may affect later calls. | source |
| 49 | units: Optional[str] = None | Assignment / annotation | Updates units from None. | Evaluated in ConfigField; state changes may affect later calls. | units |
| 50 | editable: bool = False | Assignment / annotation | Updates editable from False. | Evaluated in ConfigField; state changes may affect later calls. | editable |
| 51 | restart_required: bool = False | Assignment / annotation | Updates restart_required from False. | Evaluated in ConfigField; state changes may affect later calls. | restart_required |
| 52 | pending_restart: bool = False | Assignment / annotation | Updates pending_restart from False. | Evaluated in ConfigField; state changes may affect later calls. | pending_restart |
| 53 | persistable: bool = False | Assignment / annotation | Updates persistable from False. | Evaluated in ConfigField; state changes may affect later calls. | persistable |
| 54 | sensitive: bool = False | Assignment / annotation | Updates sensitive from False. | Evaluated in ConfigField; state changes may affect later calls. | sensitive |
| 55 | # Environment variable that sets / overrides this field (shown for operators), None = none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | env: Optional[str] = None | Assignment / annotation | Updates env from None. | Evaluated in ConfigField; state changes may affect later calls. | env |
| 57 | enum_values: Optional[list[str]] = None | Assignment / annotation | Updates enum_values from None. | Evaluated in ConfigField; state changes may affect later calls. | enum_values |
| 58 | minimum: Optional[float] = None | Assignment / annotation | Updates minimum from None. | Evaluated in ConfigField; state changes may affect later calls. | minimum |
| 59 | maximum: Optional[float] = None | Assignment / annotation | Updates maximum from None. | Evaluated in ConfigField; state changes may affect later calls. | maximum |
| 60 | pattern: Optional[str] = None | Assignment / annotation | Updates pattern from None. | Evaluated in ConfigField; state changes may affect later calls. | pattern |
| 61 | # Why the field cannot be edited (protected, safety review, environment-owned), empty when editable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | read_only_reason: str = "" | Assignment / annotation | Updates read_only_reason from ''. | Evaluated in ConfigField; state changes may affect later calls. | read_only_reason |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | class ConfigSection(BaseModel): | Class definition | Binds ConfigSection with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigSection |
| 66 | domain: ConfigDomain | Assignment / annotation | Updates domain from (annotation only). | Evaluated in ConfigSection; state changes may affect later calls. | domain |
| 67 | robot_id: Optional[RobotId] = None | Assignment / annotation | Updates robot_id from None. | Evaluated in ConfigSection; state changes may affect later calls. | robot_id |
| 68 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in ConfigSection; state changes may affect later calls. | label |
| 69 | fields: list[ConfigField] | Assignment / annotation | Updates fields from (annotation only). | Evaluated in ConfigSection; state changes may affect later calls. | fields |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | class ConfigIssue(BaseModel): | Class definition | Binds ConfigIssue with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigIssue |
| 73 | severity: Literal["info", "warning", "error"] | Assignment / annotation | Updates severity from (annotation only). | Evaluated in ConfigIssue; state changes may affect later calls. | severity |
| 74 | code: str | Assignment / annotation | Updates code from (annotation only). | Evaluated in ConfigIssue; state changes may affect later calls. | code |
| 75 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in ConfigIssue; state changes may affect later calls. | message |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | class PersistenceInfo(BaseModel): | Class definition | Binds PersistenceInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | PersistenceInfo |
| 79 | """Where configuration is persisted (Stage 32); file name only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | enabled: bool | Assignment / annotation | Updates enabled from (annotation only). | Evaluated in PersistenceInfo; state changes may affect later calls. | enabled |
| 82 | location: str = "" | Assignment / annotation | Updates location from ''. | Evaluated in PersistenceInfo; state changes may affect later calls. | location |
| 83 | loaded: bool = False | Assignment / annotation | Updates loaded from False. | Evaluated in PersistenceInfo; state changes may affect later calls. | loaded |
| 84 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in PersistenceInfo; state changes may affect later calls. | detail |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | class ConfigView(BaseModel): | Class definition | Binds ConfigView with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigView |
| 88 | schema_version: int = CONFIG_SCHEMA_VERSION | Assignment / annotation | Updates schema_version from CONFIG_SCHEMA_VERSION. | Evaluated in ConfigView; state changes may affect later calls. | schema_version |
| 89 | # Increments on every successful change; a writer must name the revision it changed from. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | revision: int | Assignment / annotation | Updates revision from (annotation only). | Evaluated in ConfigView; state changes may affect later calls. | revision |
| 91 | sections: list[ConfigSection] | Assignment / annotation | Updates sections from (annotation only). | Evaluated in ConfigView; state changes may affect later calls. | sections |
| 92 | issues: list[ConfigIssue] = Field(default_factory=list) | Assignment / annotation | Updates issues from Field(default_factory=list). | Evaluated in ConfigView; state changes may affect later calls. | issues |
| 93 | persistence: PersistenceInfo | Assignment / annotation | Updates persistence from (annotation only). | Evaluated in ConfigView; state changes may affect later calls. | persistence |
| 94 | # Settings kept in this browser only (not backend configuration). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | browser_local: list[str] = Field(default_factory=lambda: ["ui.theme", "ui.sidebar_collapsed"]) | Assignment / annotation | Updates browser_local from Field(default_factory=lambda: ['ui.theme', 'ui.sidebar_collapsed']). | Evaluated in ConfigView; state changes may affect later calls. | browser_local |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | class ConfigPatch(BaseModel): | Class definition | Binds ConfigPatch with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigPatch |
| 99 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in ConfigPatch; state changes may affect later calls. | model_config |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | expected_revision: int = Field(ge=0) | Assignment / annotation | Updates expected_revision from Field(ge=0). | Evaluated in ConfigPatch; state changes may affect later calls. | expected_revision |
| 102 | values: dict[str, Any] = Field(min_length=1, max_length=64) | Assignment / annotation | Updates values from Field(min_length=1, max_length=64). | Evaluated in ConfigPatch; state changes may affect later calls. | values |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | class RejectedValue(BaseModel): | Class definition | Binds RejectedValue with bases BaseModel. | Class body is evaluated when the definition is reached. | RejectedValue |
| 106 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in RejectedValue; state changes may affect later calls. | key |
| 107 | reason: Literal["unknown", "protected", "read_only", "invalid", "environment_owned"] | Assignment / annotation | Updates reason from (annotation only). | Evaluated in RejectedValue; state changes may affect later calls. | reason |
| 108 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in RejectedValue; state changes may affect later calls. | detail |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | class ConfigChangeResult(BaseModel): | Class definition | Binds ConfigChangeResult with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigChangeResult |
| 112 | revision: int | Assignment / annotation | Updates revision from (annotation only). | Evaluated in ConfigChangeResult; state changes may affect later calls. | revision |
| 113 | # Keys effective now / configured but waiting for a restart. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | applied: list[str] = Field(default_factory=list) | Assignment / annotation | Updates applied from Field(default_factory=list). | Evaluated in ConfigChangeResult; state changes may affect later calls. | applied |
| 115 | pending_restart: list[str] = Field(default_factory=list) | Assignment / annotation | Updates pending_restart from Field(default_factory=list). | Evaluated in ConfigChangeResult; state changes may affect later calls. | pending_restart |
| 116 | # Configured, but an environment variable keeps the effective value. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | environment_overridden: list[str] = Field(default_factory=list) | Assignment / annotation | Updates environment_overridden from Field(default_factory=list). | Evaluated in ConfigChangeResult; state changes may affect later calls. | environment_overridden |
| 118 | view: ConfigView | Assignment / annotation | Updates view from (annotation only). | Evaluated in ConfigChangeResult; state changes may affect later calls. | view |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | # ---- Stage 32: persistence, import / export ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | MAX_IMPORT_BYTES = 64 * 1024 | Assignment / annotation | Updates MAX_IMPORT_BYTES from 64 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_IMPORT_BYTES |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | class ConfigExport(BaseModel): | Class definition | Binds ConfigExport with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigExport |
| 127 | """Safe persisted settings only: no secret, runtime fact, hardware acceptance or physical policy.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | schema_version: int | Assignment / annotation | Updates schema_version from (annotation only). | Evaluated in ConfigExport; state changes may affect later calls. | schema_version |
| 130 | revision: int | Assignment / annotation | Updates revision from (annotation only). | Evaluated in ConfigExport; state changes may affect later calls. | revision |
| 131 | exported_at: str | Assignment / annotation | Updates exported_at from (annotation only). | Evaluated in ConfigExport; state changes may affect later calls. | exported_at |
| 132 | values: dict[str, dict[str, Any]] | Assignment / annotation | Updates values from (annotation only). | Evaluated in ConfigExport; state changes may affect later calls. | values |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | class ConfigImportRequest(BaseModel): | Class definition | Binds ConfigImportRequest with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigImportRequest |
| 136 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in ConfigImportRequest; state changes may affect later calls. | model_config |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | # The exported document as text (data only). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | content: str = Field(min_length=2, max_length=MAX_IMPORT_BYTES) | Assignment / annotation | Updates content from Field(min_length=2, max_length=MAX_IMPORT_BYTES). | Evaluated in ConfigImportRequest; state changes may affect later calls. | content |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | class ConfigImportApply(ConfigImportRequest): | Class definition | Binds ConfigImportApply with bases ConfigImportRequest. | Class body is evaluated when the definition is reached. | ConfigImportApply |
| 143 | expected_revision: int = Field(ge=0) | Assignment / annotation | Updates expected_revision from Field(ge=0). | Evaluated in ConfigImportApply; state changes may affect later calls. | expected_revision |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | class ImportChange(BaseModel): | Class definition | Binds ImportChange with bases BaseModel. | Class body is evaluated when the definition is reached. | ImportChange |
| 147 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in ImportChange; state changes may affect later calls. | key |
| 148 | current: Any = None | Assignment / annotation | Updates current from None. | Evaluated in ImportChange; state changes may affect later calls. | current |
| 149 | new: Any = None | Assignment / annotation | Updates new from None. | Evaluated in ImportChange; state changes may affect later calls. | new |
| 150 | restart_required: bool = False | Assignment / annotation | Updates restart_required from False. | Evaluated in ImportChange; state changes may affect later calls. | restart_required |
| 151 | # An environment variable keeps the effective value even after the import. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 | environment_overridden: bool = False | Assignment / annotation | Updates environment_overridden from False. | Evaluated in ImportChange; state changes may affect later calls. | environment_overridden |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | class ConfigImportPreview(BaseModel): | Class definition | Binds ConfigImportPreview with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigImportPreview |
| 156 | """What applying would do. Nothing is changed by a preview.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | schema_version: int | Assignment / annotation | Updates schema_version from (annotation only). | Evaluated in ConfigImportPreview; state changes may affect later calls. | schema_version |
| 159 | migrated_from: Optional[int] = None | Assignment / annotation | Updates migrated_from from None. | Evaluated in ConfigImportPreview; state changes may affect later calls. | migrated_from |
| 160 | changes: list[ImportChange] = Field(default_factory=list) | Assignment / annotation | Updates changes from Field(default_factory=list). | Evaluated in ConfigImportPreview; state changes may affect later calls. | changes |
| 161 | unchanged: list[str] = Field(default_factory=list) | Assignment / annotation | Updates unchanged from Field(default_factory=list). | Evaluated in ConfigImportPreview; state changes may affect later calls. | unchanged |
| 162 | rejected: list[RejectedValue] = Field(default_factory=list) | Assignment / annotation | Updates rejected from Field(default_factory=list). | Evaluated in ConfigImportPreview; state changes may affect later calls. | rejected |
| 163 | # All or nothing: an import with any refused entry cannot be applied. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | can_apply: bool | Assignment / annotation | Updates can_apply from (annotation only). | Evaluated in ConfigImportPreview; state changes may affect later calls. | can_apply |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | class ConfigRollback(BaseModel): | Class definition | Binds ConfigRollback with bases BaseModel. | Class body is evaluated when the definition is reached. | ConfigRollback |
| 168 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in ConfigRollback; state changes may affect later calls. | model_config |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | expected_revision: int = Field(ge=0) | Assignment / annotation | Updates expected_revision from Field(ge=0). | Evaluated in ConfigRollback; state changes may affect later calls. | expected_revision |

<a id="f-af6df02de809e0"></a>

#### 10.266 Booster_T2/dashboard/backend/app/models/faces.py

- Package and format — · python · dashboard Python service. 53 lines.
- Role Known people of face recognition (Face Recognition tab): ``/api/faces``..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/api/faces.py](part_035.md#f-66fdd3a4e85c36), [Booster_T2/dashboard/backend/app/services/faces_service.py](part_041.md#f-b0fda48646630d).
- Definitions FaceSample L15, KnownPerson L23, KnownPeople L35, RenameRequest L44, MergeRequest L48, FaceSettingsRequest L52.

**Original source with line numbers**

```python
    1  """Known people of face recognition (Face Recognition tab): ``/api/faces``.
    2  
    3  The database is the dashboard's own (not a robot's): while Face Names runs on
    4  the Perception page, unknown faces are saved as "Person N"; the tab renames,
    5  merges and deletes them. Sample images are served by URL, never inline.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from typing import Optional
   11  
   12  from pydantic import BaseModel, Field
   13  
   14  
   15  class FaceSample(BaseModel):
   16      id: int
   17      # "auto" (saved while Face Names ran) or "photo" (imported from the faces folder).
   18      source: str
   19      created_at: float = Field(description="Epoch milliseconds")
   20      url: str
   21  
   22  
   23  class KnownPerson(BaseModel):
   24      id: int
   25      name: str
   26      # Still the automatic "Person N" name (never renamed).
   27      auto: bool
   28      created_at: float = Field(description="Epoch milliseconds")
   29      updated_at: float = Field(description="Epoch milliseconds")
   30      last_seen: Optional[float] = Field(default=None, description="Epoch milliseconds")
   31      seen_count: int
   32      samples: list[FaceSample]
   33  
   34  
   35  class KnownPeople(BaseModel):
   36      people: list[KnownPerson]
   37      # Unknown faces are saved as new people (and known people get more samples) while Face Names runs.
   38      auto_save: bool
   39      total_samples: int
   40      faces_dir: str
   41      database: str
   42  
   43  
   44  class RenameRequest(BaseModel):
   45      name: str
   46  
   47  
   48  class MergeRequest(BaseModel):
   49      into: int
   50  
   51  
   52  class FaceSettingsRequest(BaseModel):
   53      auto_save: bool
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Known people of face recognition (Face Recognition tab): ``/api/faces``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The database is the dashboard's own (not a robot's): while Face Names runs on | Statement / continuation | Contributes The database is the dashboard's own (not a robot's): while Face Names runs on to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | the Perception page, unknown faces are saved as "Person N"; the tab renames, | Statement / continuation | Contributes the Perception page, unknown faces are saved as "Person N"; the tab renames, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | merges and deletes them. Sample images are served by URL, never inline. | Statement / continuation | Contributes merges and deletes them. Sample images are served by URL, never inline. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | class FaceSample(BaseModel): | Class definition | Binds FaceSample with bases BaseModel. | Class body is evaluated when the definition is reached. | FaceSample |
| 16 | id: int | Assignment / annotation | Updates id from (annotation only). | Evaluated in FaceSample; state changes may affect later calls. | id |
| 17 | # "auto" (saved while Face Names ran) or "photo" (imported from the faces folder). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | source: str | Assignment / annotation | Updates source from (annotation only). | Evaluated in FaceSample; state changes may affect later calls. | source |
| 19 | created_at: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates created_at from Field(description='Epoch milliseconds'). | Evaluated in FaceSample; state changes may affect later calls. | created_at |
| 20 | url: str | Assignment / annotation | Updates url from (annotation only). | Evaluated in FaceSample; state changes may affect later calls. | url |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | class KnownPerson(BaseModel): | Class definition | Binds KnownPerson with bases BaseModel. | Class body is evaluated when the definition is reached. | KnownPerson |
| 24 | id: int | Assignment / annotation | Updates id from (annotation only). | Evaluated in KnownPerson; state changes may affect later calls. | id |
| 25 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in KnownPerson; state changes may affect later calls. | name |
| 26 | # Still the automatic "Person N" name (never renamed). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | auto: bool | Assignment / annotation | Updates auto from (annotation only). | Evaluated in KnownPerson; state changes may affect later calls. | auto |
| 28 | created_at: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates created_at from Field(description='Epoch milliseconds'). | Evaluated in KnownPerson; state changes may affect later calls. | created_at |
| 29 | updated_at: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates updated_at from Field(description='Epoch milliseconds'). | Evaluated in KnownPerson; state changes may affect later calls. | updated_at |
| 30 | last_seen: Optional[float] = Field(default=None, description="Epoch milliseconds") | Assignment / annotation | Updates last_seen from Field(default=None, description='Epoch milliseconds'). | Evaluated in KnownPerson; state changes may affect later calls. | last_seen |
| 31 | seen_count: int | Assignment / annotation | Updates seen_count from (annotation only). | Evaluated in KnownPerson; state changes may affect later calls. | seen_count |
| 32 | samples: list[FaceSample] | Assignment / annotation | Updates samples from (annotation only). | Evaluated in KnownPerson; state changes may affect later calls. | samples |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | class KnownPeople(BaseModel): | Class definition | Binds KnownPeople with bases BaseModel. | Class body is evaluated when the definition is reached. | KnownPeople |
| 36 | people: list[KnownPerson] | Assignment / annotation | Updates people from (annotation only). | Evaluated in KnownPeople; state changes may affect later calls. | people |
| 37 | # Unknown faces are saved as new people (and known people get more samples) while Face Names runs. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | auto_save: bool | Assignment / annotation | Updates auto_save from (annotation only). | Evaluated in KnownPeople; state changes may affect later calls. | auto_save |
| 39 | total_samples: int | Assignment / annotation | Updates total_samples from (annotation only). | Evaluated in KnownPeople; state changes may affect later calls. | total_samples |
| 40 | faces_dir: str | Assignment / annotation | Updates faces_dir from (annotation only). | Evaluated in KnownPeople; state changes may affect later calls. | faces_dir |
| 41 | database: str | Assignment / annotation | Updates database from (annotation only). | Evaluated in KnownPeople; state changes may affect later calls. | database |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | class RenameRequest(BaseModel): | Class definition | Binds RenameRequest with bases BaseModel. | Class body is evaluated when the definition is reached. | RenameRequest |
| 45 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in RenameRequest; state changes may affect later calls. | name |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | class MergeRequest(BaseModel): | Class definition | Binds MergeRequest with bases BaseModel. | Class body is evaluated when the definition is reached. | MergeRequest |
| 49 | into: int | Assignment / annotation | Updates into from (annotation only). | Evaluated in MergeRequest; state changes may affect later calls. | into |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | class FaceSettingsRequest(BaseModel): | Class definition | Binds FaceSettingsRequest with bases BaseModel. | Class body is evaluated when the definition is reached. | FaceSettingsRequest |
| 53 | auto_save: bool | Assignment / annotation | Updates auto_save from (annotation only). | Evaluated in FaceSettingsRequest; state changes may affect later calls. | auto_save |

<a id="f-96006af9e9ff88"></a>

#### 10.267 Booster_T2/dashboard/backend/app/models/health.py

- Package and format — · python · dashboard Python service. 81 lines.
- Role Robot-neutral health and status (Stage 11)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6).
- Referenced by [Booster_T2/dashboard/backend/app/api/health.py](part_035.md#f-52b789ed316865), [Booster_T2/dashboard/backend/app/models/api.py](#f-6852b624744493), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f).
- Definitions HealthLevel L25, RobotSummaryState L32, CapabilityHealth L44, RobotHealthSnapshot L54, BackendHealth L77.

**Original source with line numbers**

```python
    1  """Robot-neutral health and status (Stage 11).
    2  
    3  Three layers, never merged:
    4  
    5  * runtime state     ``RuntimeState``      lifecycle (Stage 10 manager)
    6  * connection state  ``ConnectionState``   evidence that robot data arrives (Stage 01 section 11)
    7  * health            ``HealthLevel``       a summary of condition, from the two above plus issues
    8  
    9  ``RobotSummaryState`` is the one word the shell shows for a robot: its
   10  connection state, except that integration pending and unavailable robots say
   11  so instead (they are not offline and not in error).
   12  """
   13  
   14  from __future__ import annotations
   15  
   16  from enum import Enum
   17  from typing import Any, Optional
   18  
   19  from pydantic import BaseModel, Field
   20  
   21  from app.models.robots import CapabilityKey, CapabilitySupport, IntegrationState, RobotId
   22  from app.models.runtime import RobotIssue, RobotRuntimeSnapshot
   23  
   24  
   25  class HealthLevel(str, Enum):
   26      HEALTHY = "HEALTHY"  # connected, fresh, no fault
   27      DEGRADED = "DEGRADED"  # working with partial / stale / slow data
   28      UNHEALTHY = "UNHEALTHY"  # a fault: runtime failed, link error, robot fault
   29      UNKNOWN = "UNKNOWN"  # no evidence: offline, not running, integration pending
   30  
   31  
   32  class RobotSummaryState(str, Enum):
   33      CONNECTED = "CONNECTED"
   34      CONNECTING = "CONNECTING"
   35      RECONNECTING = "RECONNECTING"
   36      DEGRADED = "DEGRADED"
   37      STALE = "STALE"
   38      OFFLINE = "OFFLINE"
   39      ERROR = "ERROR"
   40      INTEGRATION_PENDING = "INTEGRATION_PENDING"
   41      UNAVAILABLE = "UNAVAILABLE"
   42  
   43  
   44  class CapabilityHealth(BaseModel):
   45      """One capability area as it affects health (Stage 11 section 10)."""
   46  
   47      key: CapabilityKey
   48      support: CapabilitySupport
   49      # Whether the backend path serves it now; None for areas without a backend path.
   50      available: Optional[bool]
   51      detail: str
   52  
   53  
   54  class RobotHealthSnapshot(BaseModel):
   55      """GET /api/robots/{robot_id}/health: one robot's condition, robot-neutral.
   56  
   57      Robot-specific detail only in ``extensions``. Building it never loads or
   58      connects a runtime.
   59      """
   60  
   61      robot_id: RobotId
   62      server_time: float = Field(description="Unix epoch milliseconds")
   63      name: str
   64      integration_state: IntegrationState
   65      selectable: bool
   66      selected: bool
   67      status: RobotSummaryState
   68      level: HealthLevel
   69      detail: str
   70      runtime: RobotRuntimeSnapshot
   71      capabilities: list[CapabilityHealth]
   72      # Most severe first.
   73      issues: list[RobotIssue]
   74      extensions: dict[str, Any] = Field(default_factory=dict)
   75  
   76  
   77  class BackendHealth(BaseModel):
   78      level: HealthLevel
   79      version: str
   80      uptime_s: float
   81      detail: str
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral health and status (Stage 11). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Three layers, never merged: | Statement / continuation | Contributes Three layers, never merged: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * runtime state     ``RuntimeState``      lifecycle (Stage 10 manager) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * connection state  ``ConnectionState``   evidence that robot data arrives (Stage 01 section 11) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * health            ``HealthLevel``       a summary of condition, from the two above plus issues | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | ``RobotSummaryState`` is the one word the shell shows for a robot: its | Statement / continuation | Contributes ``RobotSummaryState`` is the one word the shell shows for a robot: its to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | connection state, except that integration pending and unavailable robots say | Statement / continuation | Contributes connection state, except that integration pending and unavailable robots say to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | so instead (they are not offline and not in error). | Statement / continuation | Contributes so instead (they are not offline and not in error). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from app.models.robots import CapabilityKey, CapabilitySupport, IntegrationState, RobotId | Python import | from app.models.robots import CapabilityKey, CapabilitySupport, IntegrationState, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.runtime import RobotIssue, RobotRuntimeSnapshot | Python import | from app.models.runtime import RobotIssue, RobotRuntimeSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | class HealthLevel(str, Enum): | Class definition | Binds HealthLevel with bases str, Enum. | Class body is evaluated when the definition is reached. | HealthLevel |
| 26 | HEALTHY = "HEALTHY"  # connected, fresh, no fault | Assignment / annotation | Updates HEALTHY from 'HEALTHY'. | Evaluated in HealthLevel; state changes may affect later calls. | HEALTHY |
| 27 | DEGRADED = "DEGRADED"  # working with partial / stale / slow data | Assignment / annotation | Updates DEGRADED from 'DEGRADED'. | Evaluated in HealthLevel; state changes may affect later calls. | DEGRADED |
| 28 | UNHEALTHY = "UNHEALTHY"  # a fault: runtime failed, link error, robot fault | Assignment / annotation | Updates UNHEALTHY from 'UNHEALTHY'. | Evaluated in HealthLevel; state changes may affect later calls. | UNHEALTHY |
| 29 | UNKNOWN = "UNKNOWN"  # no evidence: offline, not running, integration pending | Assignment / annotation | Updates UNKNOWN from 'UNKNOWN'. | Evaluated in HealthLevel; state changes may affect later calls. | UNKNOWN |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | class RobotSummaryState(str, Enum): | Class definition | Binds RobotSummaryState with bases str, Enum. | Class body is evaluated when the definition is reached. | RobotSummaryState |
| 33 | CONNECTED = "CONNECTED" | Assignment / annotation | Updates CONNECTED from 'CONNECTED'. | Evaluated in RobotSummaryState; state changes may affect later calls. | CONNECTED |
| 34 | CONNECTING = "CONNECTING" | Assignment / annotation | Updates CONNECTING from 'CONNECTING'. | Evaluated in RobotSummaryState; state changes may affect later calls. | CONNECTING |
| 35 | RECONNECTING = "RECONNECTING" | Assignment / annotation | Updates RECONNECTING from 'RECONNECTING'. | Evaluated in RobotSummaryState; state changes may affect later calls. | RECONNECTING |
| 36 | DEGRADED = "DEGRADED" | Assignment / annotation | Updates DEGRADED from 'DEGRADED'. | Evaluated in RobotSummaryState; state changes may affect later calls. | DEGRADED |
| 37 | STALE = "STALE" | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in RobotSummaryState; state changes may affect later calls. | STALE |
| 38 | OFFLINE = "OFFLINE" | Assignment / annotation | Updates OFFLINE from 'OFFLINE'. | Evaluated in RobotSummaryState; state changes may affect later calls. | OFFLINE |
| 39 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in RobotSummaryState; state changes may affect later calls. | ERROR |
| 40 | INTEGRATION_PENDING = "INTEGRATION_PENDING" | Assignment / annotation | Updates INTEGRATION_PENDING from 'INTEGRATION_PENDING'. | Evaluated in RobotSummaryState; state changes may affect later calls. | INTEGRATION_PENDING |
| 41 | UNAVAILABLE = "UNAVAILABLE" | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in RobotSummaryState; state changes may affect later calls. | UNAVAILABLE |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | class CapabilityHealth(BaseModel): | Class definition | Binds CapabilityHealth with bases BaseModel. | Class body is evaluated when the definition is reached. | CapabilityHealth |
| 45 | """One capability area as it affects health (Stage 11 section 10).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | key: CapabilityKey | Assignment / annotation | Updates key from (annotation only). | Evaluated in CapabilityHealth; state changes may affect later calls. | key |
| 48 | support: CapabilitySupport | Assignment / annotation | Updates support from (annotation only). | Evaluated in CapabilityHealth; state changes may affect later calls. | support |
| 49 | # Whether the backend path serves it now; None for areas without a backend path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | available: Optional[bool] | Assignment / annotation | Updates available from (annotation only). | Evaluated in CapabilityHealth; state changes may affect later calls. | available |
| 51 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in CapabilityHealth; state changes may affect later calls. | detail |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | class RobotHealthSnapshot(BaseModel): | Class definition | Binds RobotHealthSnapshot with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotHealthSnapshot |
| 55 | """GET /api/robots/{robot_id}/health: one robot's condition, robot-neutral. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | Robot-specific detail only in ``extensions``. Building it never loads or | Statement / continuation | Contributes Robot-specific detail only in ``extensions``. Building it never loads or to the surrounding expression, declaration or configuration. | Interpreted in RobotHealthSnapshot; effects depend on adjacent lines. | Enclosing construct |
| 58 | connects a runtime. | Statement / continuation | Contributes connects a runtime. to the surrounding expression, declaration or configuration. | Interpreted in RobotHealthSnapshot; effects depend on adjacent lines. | Enclosing construct |
| 59 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotHealthSnapshot; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | robot_id |
| 62 | server_time: float = Field(description="Unix epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Unix epoch milliseconds'). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | server_time |
| 63 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | name |
| 64 | integration_state: IntegrationState | Assignment / annotation | Updates integration_state from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | integration_state |
| 65 | selectable: bool | Assignment / annotation | Updates selectable from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | selectable |
| 66 | selected: bool | Assignment / annotation | Updates selected from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | selected |
| 67 | status: RobotSummaryState | Assignment / annotation | Updates status from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | status |
| 68 | level: HealthLevel | Assignment / annotation | Updates level from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | level |
| 69 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | detail |
| 70 | runtime: RobotRuntimeSnapshot | Assignment / annotation | Updates runtime from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | runtime |
| 71 | capabilities: list[CapabilityHealth] | Assignment / annotation | Updates capabilities from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | capabilities |
| 72 | # Most severe first. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | issues: list[RobotIssue] | Assignment / annotation | Updates issues from (annotation only). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | issues |
| 74 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in RobotHealthSnapshot; state changes may affect later calls. | extensions |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | class BackendHealth(BaseModel): | Class definition | Binds BackendHealth with bases BaseModel. | Class body is evaluated when the definition is reached. | BackendHealth |
| 78 | level: HealthLevel | Assignment / annotation | Updates level from (annotation only). | Evaluated in BackendHealth; state changes may affect later calls. | level |
| 79 | version: str | Assignment / annotation | Updates version from (annotation only). | Evaluated in BackendHealth; state changes may affect later calls. | version |
| 80 | uptime_s: float | Assignment / annotation | Updates uptime_s from (annotation only). | Evaluated in BackendHealth; state changes may affect later calls. | uptime_s |
| 81 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in BackendHealth; state changes may affect later calls. | detail |

<a id="f-3f25d6a8f44163"></a>

#### 10.268 Booster_T2/dashboard/backend/app/models/logs.py

- Package and format — · python · dashboard Python service. 25 lines.
- Role A robot's own (native) audit records, normalized read-only (Stage 30)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/api.py](#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/audit.py](part_040.md#f-f4d68c3a0cacf8).
- Definitions NativeAudit L16.

**Original source with line numbers**

```python
    1  """A robot's own (native) audit records, normalized read-only (Stage 30).
    2  
    3  ``GET /api/robots/{robot_id}/audit``: what the robot's own project recorded
    4  (e.g. the Unitree R1 command audit), as common log entries. The files are
    5  read, never written, moved or copied; reading builds no runtime.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from pydantic import BaseModel, Field
   11  
   12  from app.models.api import LogEntry
   13  from app.models.robots import RobotId
   14  
   15  
   16  class NativeAudit(BaseModel):
   17      robot_id: RobotId
   18      # Whether this robot has a native audit the dashboard can read.
   19      available: bool
   20      detail: str
   21      # Where it is read from (directory name only).
   22      location: str = ""
   23      # Newest last, at most ``limit``; ``seq`` numbers the returned entries only (not the dashboard log).
   24      entries: list[LogEntry] = Field(default_factory=list)
   25      truncated: bool = False
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """A robot's own (native) audit records, normalized read-only (Stage 30). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``GET /api/robots/{robot_id}/audit``: what the robot's own project recorded | Statement / continuation | Contributes ``GET /api/robots/{robot_id}/audit``: what the robot's own project recorded to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | (e.g. the Unitree R1 command audit), as common log entries. The files are | Statement / continuation | Contributes (e.g. the Unitree R1 command audit), as common log entries. The files are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | read, never written, moved or copied; reading builds no runtime. | Statement / continuation | Contributes read, never written, moved or copied; reading builds no runtime. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.models.api import LogEntry | Python import | from app.models.api import LogEntry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class NativeAudit(BaseModel): | Class definition | Binds NativeAudit with bases BaseModel. | Class body is evaluated when the definition is reached. | NativeAudit |
| 17 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in NativeAudit; state changes may affect later calls. | robot_id |
| 18 | # Whether this robot has a native audit the dashboard can read. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in NativeAudit; state changes may affect later calls. | available |
| 20 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in NativeAudit; state changes may affect later calls. | detail |
| 21 | # Where it is read from (directory name only). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | location: str = "" | Assignment / annotation | Updates location from ''. | Evaluated in NativeAudit; state changes may affect later calls. | location |
| 23 | # Newest last, at most ``limit``; ``seq`` numbers the returned entries only (not the dashboard log). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | entries: list[LogEntry] = Field(default_factory=list) | Assignment / annotation | Updates entries from Field(default_factory=list). | Evaluated in NativeAudit; state changes may affect later calls. | entries |
| 25 | truncated: bool = False | Assignment / annotation | Updates truncated from False. | Evaluated in NativeAudit; state changes may affect later calls. | truncated |

<a id="f-acaae012c00999"></a>

#### 10.269 Booster_T2/dashboard/backend/app/models/manipulation.py

- Package and format — · python · dashboard Python service. 214 lines.
- Role Robot-neutral manipulation state and requests (Stage 27)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/navigation.py](#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/perception.py](#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60).
- Definitions ArmValues L47, HandValues L55, ActivityValues L64, ObjectTarget L72, TargetValues L85, ManipulationSection L89, ArmSection L93, HandSection L97, ActivitySection L101, TargetSection L105, ManipulationAction L109, ManipulationCommand L133, PerceptionDependency L141, ManipulationIssue L150, ManipulationSnapshot L156, ManipulationRequest L204, _honest L186.

**Original source with line numbers**

```python
    1  """Robot-neutral manipulation state and requests (Stage 27).
    2  
    3  Read: ``GET /api/robots/{robot_id}/manipulation``: what the robot's own
    4  manipulation interface offers and reports: arm and hand / gripper state (each
    5  a Stage 23 ``DataGroup``: values only for LIVE / STALE data), the robot's
    6  reported manipulation activity, object targets from the robot's perception
    7  outputs (Stage 25 common model only), the high-level action catalog the
    8  robot's adapter exposes, and which request modes it offers.
    9  
   10  Request: ``POST /api/robots/{robot_id}/manipulation/request``: an explicit
   11  robot (never ``active``), an action id from that robot's manipulation catalog
   12  and an explicit mode. A request goes through the robot's existing motion path
   13  (Stage 21 command guard, Stage 22 physical execution policy, the robot's own
   14  validation); the dashboard has no arm controller, IK, trajectory planner,
   15  grasp planner or joint command of its own.
   16  
   17  Robot-specific facts (SDK call names, support classes) travel only in
   18  ``extensions``.
   19  """
   20  
   21  from __future__ import annotations
   22  
   23  from typing import Any, Literal, Optional
   24  
   25  from pydantic import BaseModel, Field, model_validator
   26  
   27  from app.models.common import CommandRequestBase
   28  from app.models.motions import MotionExecution, MotionMode, MotionRequestRecord
   29  from app.models.navigation import Pose
   30  from app.models.perception import BoundingBox
   31  from app.models.robots import RobotId
   32  from app.models.sensors import DataGroup, JointReading, SensorOrigin, SensorState
   33  from app.models.status import CapabilityState
   34  
   35  # What the dashboard can do with a robot's manipulation now (not inferred from the robot having arms):
   36  #   available            the robot's manipulation actions can be requested (in the modes they offer)
   37  #   test_later           implemented against the robot's interface; hardware test later
   38  #   integration_pending  the robot has a manipulation interface the dashboard does not use yet
   39  #   unavailable          supported, but not reachable in this backend now
   40  #   unsupported          no manipulation interface
   41  ManipulationCapability = Literal["available", "test_later", "integration_pending", "unavailable", "unsupported"]
   42  Side = Literal["left", "right", "single"]
   43  Effector = Literal["arm", "gripper", "dexterous_hand", "hand"]
   44  ActionKind = Literal["open", "close", "grasp", "release", "reach_preset", "carry_posture", "arm_preset", "cartesian", "custom", "stop", "other"]
   45  
   46  
   47  class ArmValues(BaseModel):
   48      side: Optional[Side] = None
   49      # Joints as the robot names them; any count (the common UI requires no names or counts).
   50      joints: list[JointReading] = Field(default_factory=list)
   51      # Only when the robot reports one.
   52      end_effector: Optional[Pose] = None
   53  
   54  
   55  class HandValues(BaseModel):
   56      side: Optional[Side] = None
   57      kind: Effector = "hand"
   58      # 0 = open, 1 = closed, as the robot reports it.
   59      closure: Optional[float] = Field(None, ge=0.0, le=1.0)
   60      holding: Optional[bool] = None
   61      action: Optional[str] = None
   62  
   63  
   64  class ActivityValues(BaseModel):
   65      """The manipulation action the robot reports it is running (not a dashboard request)."""
   66  
   67      action: Optional[str] = None
   68      holding: Optional[bool] = None
   69      detail: str = ""
   70  
   71  
   72  class ObjectTarget(BaseModel):
   73      """An object the robot's perception reports, as a manipulation target candidate (no detector internals)."""
   74  
   75      id: str
   76      label: str
   77      source: str
   78      confidence: Optional[float] = Field(None, ge=0.0, le=1.0)
   79      # Only when the perception output carries one; a 2D detection has none.
   80      pose: Optional[Pose] = None
   81      bbox: Optional[BoundingBox] = None
   82      timestamp: Optional[float] = Field(None, description="Epoch milliseconds")
   83  
   84  
   85  class TargetValues(BaseModel):
   86      targets: list[ObjectTarget] = Field(default_factory=list)
   87  
   88  
   89  class ManipulationSection(DataGroup):
   90      side: Optional[Side] = None
   91  
   92  
   93  class ArmSection(ManipulationSection):
   94      values: Optional[ArmValues] = None
   95  
   96  
   97  class HandSection(ManipulationSection):
   98      values: Optional[HandValues] = None
   99  
  100  
  101  class ActivitySection(ManipulationSection):
  102      values: Optional[ActivityValues] = None
  103  
  104  
  105  class TargetSection(ManipulationSection):
  106      values: Optional[TargetValues] = None
  107  
  108  
  109  class ManipulationAction(BaseModel):
  110      """One high-level action of the robot's own manipulation catalog (from its adapter; never invented)."""
  111  
  112      id: str
  113      label: str
  114      kind: ActionKind
  115      effector: Effector
  116      side: Optional[Side] = None
  117      group: str = ""
  118      description: str = ""
  119      availability: CapabilityState
  120      availability_detail: str
  121      # Modes this action may be requested in now; empty = not requestable (shown, no control).
  122      modes: list[MotionMode] = Field(default_factory=list)
  123      mode_detail: Optional[str] = None
  124      # Request parameter this action needs (e.g. "closure"), None = none.
  125      param: Optional[str] = None
  126      requirement: Optional[str] = None
  127      hazard: Optional[str] = None
  128      protected: bool = False
  129      # Robot-specific facts (display only).
  130      extensions: dict[str, Any] = Field(default_factory=dict)
  131  
  132  
  133  class ManipulationCommand(BaseModel):
  134      """Whether manipulation requests are accepted for this robot now, and in which modes."""
  135  
  136      supported: bool
  137      modes: list[MotionMode] = Field(default_factory=list)
  138      detail: str
  139  
  140  
  141  class PerceptionDependency(BaseModel):
  142      """Where object targets come from: the robot's perception outputs (Stage 25), or why there are none."""
  143  
  144      state: SensorState
  145      available: bool
  146      source: Optional[str] = None
  147      reason: str = ""
  148  
  149  
  150  class ManipulationIssue(BaseModel):
  151      code: str
  152      severity: Literal["info", "warning", "error"]
  153      message: str
  154  
  155  
  156  class ManipulationSnapshot(BaseModel):
  157      # Robot whose manipulation this is (source identity, never the active selection).
  158      robot_id: RobotId
  159      server_time: float = Field(description="Epoch milliseconds")
  160      capability: ManipulationCapability
  161      # The robot has a manipulation interface the dashboard uses (available / test_later / unavailable).
  162      supported: bool
  163      # Usable now (available / test_later).
  164      available: bool
  165      origin: SensorOrigin
  166      reason: str = ""
  167      # What the robot's motion path can do (dry run / simulate / physical facts); None = no path here.
  168      execution: Optional[MotionExecution] = None
  169      arms: list[ArmSection] = Field(default_factory=list)
  170      # Why no arm state is listed (empty when arms are listed).
  171      arms_reason: str = ""
  172      hands: list[HandSection] = Field(default_factory=list)
  173      hands_reason: str = ""
  174      activity: ActivitySection
  175      targets: TargetSection
  176      perception: PerceptionDependency
  177      actions: list[ManipulationAction] = Field(default_factory=list)
  178      actions_reason: str = ""
  179      commands: ManipulationCommand
  180      # The robot's latest manipulation request (its own motion log), None = none.
  181      last_request: Optional[MotionRequestRecord] = None
  182      issues: list[ManipulationIssue] = Field(default_factory=list)
  183      extensions: dict[str, Any] = Field(default_factory=dict)
  184  
  185      @model_validator(mode="after")
  186      def _honest(self) -> "ManipulationSnapshot":
  187          """No controls without a request path, no request path without the capability, no foreign request."""
  188          if self.supported != (self.capability in ("available", "test_later", "unavailable")):
  189              raise ValueError(f"supported={self.supported} contradicts capability {self.capability}")
  190          if self.available != (self.capability in ("available", "test_later")):
  191              raise ValueError(f"available={self.available} contradicts capability {self.capability}")
  192          if self.commands.supported and not self.available:
  193              raise ValueError(f"manipulation requests cannot be offered while the capability is {self.capability}")
  194          offered = {m for a in self.actions for m in a.modes}
  195          if not self.commands.supported and offered:
  196              raise ValueError("actions offer modes, but manipulation requests are not supported")
  197          if self.commands.supported and not set(self.commands.modes) <= offered:
  198              raise ValueError("the request modes must be modes of the robot's actions")
  199          if self.last_request is not None and self.last_request.robot_id != self.robot_id:
  200              raise ValueError(f"a request of {self.last_request.robot_id} is not {self.robot_id}'s")
  201          return self
  202  
  203  
  204  class ManipulationRequest(CommandRequestBase):
  205      """A request for one explicitly named robot (the robot is in the URL, never ``active``)."""
  206  
  207      model_config = {"extra": "forbid"}
  208  
  209      # An id of that robot's manipulation catalog; anything else is refused before any dispatch.
  210      action_id: str = Field(min_length=1, max_length=64, pattern=r"^[A-Za-z0-9_.:-]+$")
  211      # Explicit: dry_run, simulate or physical (physical is refused by the Stage 22 policy).
  212      mode: MotionMode
  213      # For actions with param "closure": 0 = open, 1 = closed (validated by the robot's path).
  214      closure: Optional[float] = None
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral manipulation state and requests (Stage 27). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Read: ``GET /api/robots/{robot_id}/manipulation``: what the robot's own | Statement / continuation | Contributes Read: ``GET /api/robots/{robot_id}/manipulation``: what the robot's own to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | manipulation interface offers and reports: arm and hand / gripper state (each | Statement / continuation | Contributes manipulation interface offers and reports: arm and hand / gripper state (each to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | a Stage 23 ``DataGroup``: values only for LIVE / STALE data), the robot's | Statement / continuation | Contributes a Stage 23 ``DataGroup``: values only for LIVE / STALE data), the robot's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | reported manipulation activity, object targets from the robot's perception | Statement / continuation | Contributes reported manipulation activity, object targets from the robot's perception to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | outputs (Stage 25 common model only), the high-level action catalog the | Statement / continuation | Contributes outputs (Stage 25 common model only), the high-level action catalog the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | robot's adapter exposes, and which request modes it offers. | Statement / continuation | Contributes robot's adapter exposes, and which request modes it offers. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | Request: ``POST /api/robots/{robot_id}/manipulation/request``: an explicit | Statement / continuation | Contributes Request: ``POST /api/robots/{robot_id}/manipulation/request``: an explicit to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | robot (never ``active``), an action id from that robot's manipulation catalog | Statement / continuation | Contributes robot (never ``active``), an action id from that robot's manipulation catalog to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | and an explicit mode. A request goes through the robot's existing motion path | Statement / continuation | Contributes and an explicit mode. A request goes through the robot's existing motion path to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | (Stage 21 command guard, Stage 22 physical execution policy, the robot's own | Statement / continuation | Contributes (Stage 21 command guard, Stage 22 physical execution policy, the robot's own to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | validation); the dashboard has no arm controller, IK, trajectory planner, | Statement / continuation | Contributes validation); the dashboard has no arm controller, IK, trajectory planner, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | grasp planner or joint command of its own. | Statement / continuation | Contributes grasp planner or joint command of its own. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | Robot-specific facts (SDK call names, support classes) travel only in | Statement / continuation | Contributes Robot-specific facts (SDK call names, support classes) travel only in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ``extensions``. | Statement / continuation | Contributes ``extensions``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from typing import Any, Literal, Optional | Python import | from typing import Any, Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from pydantic import BaseModel, Field, model_validator | Python import | from pydantic import BaseModel, Field, model_validator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | from app.models.common import CommandRequestBase | Python import | from app.models.common import CommandRequestBase | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.models.motions import MotionExecution, MotionMode, MotionRequestRecord | Python import | from app.models.motions import MotionExecution, MotionMode, MotionRequestRecord | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.navigation import Pose | Python import | from app.models.navigation import Pose | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.models.perception import BoundingBox | Python import | from app.models.perception import BoundingBox | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.models.sensors import DataGroup, JointReading, SensorOrigin, SensorState | Python import | from app.models.sensors import DataGroup, JointReading, SensorOrigin, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.models.status import CapabilityState | Python import | from app.models.status import CapabilityState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | # What the dashboard can do with a robot's manipulation now (not inferred from the robot having arms): | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | #   available            the robot's manipulation actions can be requested (in the modes they offer) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | #   test_later           implemented against the robot's interface; hardware test later | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | #   integration_pending  the robot has a manipulation interface the dashboard does not use yet | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | #   unavailable          supported, but not reachable in this backend now | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | #   unsupported          no manipulation interface | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | ManipulationCapability = Literal["available", "test_later", "integration_pending", "unavailable", "unsupported"] | Assignment / annotation | Updates ManipulationCapability from Literal['available', 'test_later', 'integration_pending', 'unavailable', 'unsupported']. | Evaluated in module / file scope; state changes may affect later calls. | ManipulationCapability |
| 42 | Side = Literal["left", "right", "single"] | Assignment / annotation | Updates Side from Literal['left', 'right', 'single']. | Evaluated in module / file scope; state changes may affect later calls. | Side |
| 43 | Effector = Literal["arm", "gripper", "dexterous_hand", "hand"] | Assignment / annotation | Updates Effector from Literal['arm', 'gripper', 'dexterous_hand', 'hand']. | Evaluated in module / file scope; state changes may affect later calls. | Effector |
| 44 | ActionKind = Literal["open", "close", "grasp", "release", "reach_preset", "carry_posture", "arm_preset", "cartesian", "custom", "stop", "other"] | Assignment / annotation | Updates ActionKind from Literal['open', 'close', 'grasp', 'release', 'reach_preset', 'carry_posture', 'arm_preset', 'cartesian', 'custom', 'stop', 'other']. | Evaluated in module / file scope; state changes may affect later calls. | ActionKind |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | class ArmValues(BaseModel): | Class definition | Binds ArmValues with bases BaseModel. | Class body is evaluated when the definition is reached. | ArmValues |
| 48 | side: Optional[Side] = None | Assignment / annotation | Updates side from None. | Evaluated in ArmValues; state changes may affect later calls. | side |
| 49 | # Joints as the robot names them; any count (the common UI requires no names or counts). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | joints: list[JointReading] = Field(default_factory=list) | Assignment / annotation | Updates joints from Field(default_factory=list). | Evaluated in ArmValues; state changes may affect later calls. | joints |
| 51 | # Only when the robot reports one. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | end_effector: Optional[Pose] = None | Assignment / annotation | Updates end_effector from None. | Evaluated in ArmValues; state changes may affect later calls. | end_effector |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | class HandValues(BaseModel): | Class definition | Binds HandValues with bases BaseModel. | Class body is evaluated when the definition is reached. | HandValues |
| 56 | side: Optional[Side] = None | Assignment / annotation | Updates side from None. | Evaluated in HandValues; state changes may affect later calls. | side |
| 57 | kind: Effector = "hand" | Assignment / annotation | Updates kind from 'hand'. | Evaluated in HandValues; state changes may affect later calls. | kind |
| 58 | # 0 = open, 1 = closed, as the robot reports it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | closure: Optional[float] = Field(None, ge=0.0, le=1.0) | Assignment / annotation | Updates closure from Field(None, ge=0.0, le=1.0). | Evaluated in HandValues; state changes may affect later calls. | closure |
| 60 | holding: Optional[bool] = None | Assignment / annotation | Updates holding from None. | Evaluated in HandValues; state changes may affect later calls. | holding |
| 61 | action: Optional[str] = None | Assignment / annotation | Updates action from None. | Evaluated in HandValues; state changes may affect later calls. | action |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | class ActivityValues(BaseModel): | Class definition | Binds ActivityValues with bases BaseModel. | Class body is evaluated when the definition is reached. | ActivityValues |
| 65 | """The manipulation action the robot reports it is running (not a dashboard request).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | action: Optional[str] = None | Assignment / annotation | Updates action from None. | Evaluated in ActivityValues; state changes may affect later calls. | action |
| 68 | holding: Optional[bool] = None | Assignment / annotation | Updates holding from None. | Evaluated in ActivityValues; state changes may affect later calls. | holding |
| 69 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in ActivityValues; state changes may affect later calls. | detail |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | class ObjectTarget(BaseModel): | Class definition | Binds ObjectTarget with bases BaseModel. | Class body is evaluated when the definition is reached. | ObjectTarget |
| 73 | """An object the robot's perception reports, as a manipulation target candidate (no detector internals).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | id: str | Assignment / annotation | Updates id from (annotation only). | Evaluated in ObjectTarget; state changes may affect later calls. | id |
| 76 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in ObjectTarget; state changes may affect later calls. | label |
| 77 | source: str | Assignment / annotation | Updates source from (annotation only). | Evaluated in ObjectTarget; state changes may affect later calls. | source |
| 78 | confidence: Optional[float] = Field(None, ge=0.0, le=1.0) | Assignment / annotation | Updates confidence from Field(None, ge=0.0, le=1.0). | Evaluated in ObjectTarget; state changes may affect later calls. | confidence |
| 79 | # Only when the perception output carries one; a 2D detection has none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | pose: Optional[Pose] = None | Assignment / annotation | Updates pose from None. | Evaluated in ObjectTarget; state changes may affect later calls. | pose |
| 81 | bbox: Optional[BoundingBox] = None | Assignment / annotation | Updates bbox from None. | Evaluated in ObjectTarget; state changes may affect later calls. | bbox |
| 82 | timestamp: Optional[float] = Field(None, description="Epoch milliseconds") | Assignment / annotation | Updates timestamp from Field(None, description='Epoch milliseconds'). | Evaluated in ObjectTarget; state changes may affect later calls. | timestamp |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | class TargetValues(BaseModel): | Class definition | Binds TargetValues with bases BaseModel. | Class body is evaluated when the definition is reached. | TargetValues |
| 86 | targets: list[ObjectTarget] = Field(default_factory=list) | Assignment / annotation | Updates targets from Field(default_factory=list). | Evaluated in TargetValues; state changes may affect later calls. | targets |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | class ManipulationSection(DataGroup): | Class definition | Binds ManipulationSection with bases DataGroup. | Class body is evaluated when the definition is reached. | ManipulationSection |
| 90 | side: Optional[Side] = None | Assignment / annotation | Updates side from None. | Evaluated in ManipulationSection; state changes may affect later calls. | side |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | class ArmSection(ManipulationSection): | Class definition | Binds ArmSection with bases ManipulationSection. | Class body is evaluated when the definition is reached. | ArmSection |
| 94 | values: Optional[ArmValues] = None | Assignment / annotation | Updates values from None. | Evaluated in ArmSection; state changes may affect later calls. | values |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | class HandSection(ManipulationSection): | Class definition | Binds HandSection with bases ManipulationSection. | Class body is evaluated when the definition is reached. | HandSection |
| 98 | values: Optional[HandValues] = None | Assignment / annotation | Updates values from None. | Evaluated in HandSection; state changes may affect later calls. | values |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | class ActivitySection(ManipulationSection): | Class definition | Binds ActivitySection with bases ManipulationSection. | Class body is evaluated when the definition is reached. | ActivitySection |
| 102 | values: Optional[ActivityValues] = None | Assignment / annotation | Updates values from None. | Evaluated in ActivitySection; state changes may affect later calls. | values |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | class TargetSection(ManipulationSection): | Class definition | Binds TargetSection with bases ManipulationSection. | Class body is evaluated when the definition is reached. | TargetSection |
| 106 | values: Optional[TargetValues] = None | Assignment / annotation | Updates values from None. | Evaluated in TargetSection; state changes may affect later calls. | values |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | class ManipulationAction(BaseModel): | Class definition | Binds ManipulationAction with bases BaseModel. | Class body is evaluated when the definition is reached. | ManipulationAction |
| 110 | """One high-level action of the robot's own manipulation catalog (from its adapter; never invented).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | id: str | Assignment / annotation | Updates id from (annotation only). | Evaluated in ManipulationAction; state changes may affect later calls. | id |
| 113 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in ManipulationAction; state changes may affect later calls. | label |
| 114 | kind: ActionKind | Assignment / annotation | Updates kind from (annotation only). | Evaluated in ManipulationAction; state changes may affect later calls. | kind |
| 115 | effector: Effector | Assignment / annotation | Updates effector from (annotation only). | Evaluated in ManipulationAction; state changes may affect later calls. | effector |
| 116 | side: Optional[Side] = None | Assignment / annotation | Updates side from None. | Evaluated in ManipulationAction; state changes may affect later calls. | side |
| 117 | group: str = "" | Assignment / annotation | Updates group from ''. | Evaluated in ManipulationAction; state changes may affect later calls. | group |
| 118 | description: str = "" | Assignment / annotation | Updates description from ''. | Evaluated in ManipulationAction; state changes may affect later calls. | description |
| 119 | availability: CapabilityState | Assignment / annotation | Updates availability from (annotation only). | Evaluated in ManipulationAction; state changes may affect later calls. | availability |
| 120 | availability_detail: str | Assignment / annotation | Updates availability_detail from (annotation only). | Evaluated in ManipulationAction; state changes may affect later calls. | availability_detail |
| 121 | # Modes this action may be requested in now; empty = not requestable (shown, no control). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | modes: list[MotionMode] = Field(default_factory=list) | Assignment / annotation | Updates modes from Field(default_factory=list). | Evaluated in ManipulationAction; state changes may affect later calls. | modes |
| 123 | mode_detail: Optional[str] = None | Assignment / annotation | Updates mode_detail from None. | Evaluated in ManipulationAction; state changes may affect later calls. | mode_detail |
| 124 | # Request parameter this action needs (e.g. "closure"), None = none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | param: Optional[str] = None | Assignment / annotation | Updates param from None. | Evaluated in ManipulationAction; state changes may affect later calls. | param |
| 126 | requirement: Optional[str] = None | Assignment / annotation | Updates requirement from None. | Evaluated in ManipulationAction; state changes may affect later calls. | requirement |
| 127 | hazard: Optional[str] = None | Assignment / annotation | Updates hazard from None. | Evaluated in ManipulationAction; state changes may affect later calls. | hazard |
| 128 | protected: bool = False | Assignment / annotation | Updates protected from False. | Evaluated in ManipulationAction; state changes may affect later calls. | protected |
| 129 | # Robot-specific facts (display only). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in ManipulationAction; state changes may affect later calls. | extensions |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | class ManipulationCommand(BaseModel): | Class definition | Binds ManipulationCommand with bases BaseModel. | Class body is evaluated when the definition is reached. | ManipulationCommand |
| 134 | """Whether manipulation requests are accepted for this robot now, and in which modes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | supported: bool | Assignment / annotation | Updates supported from (annotation only). | Evaluated in ManipulationCommand; state changes may affect later calls. | supported |
| 137 | modes: list[MotionMode] = Field(default_factory=list) | Assignment / annotation | Updates modes from Field(default_factory=list). | Evaluated in ManipulationCommand; state changes may affect later calls. | modes |
| 138 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in ManipulationCommand; state changes may affect later calls. | detail |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | class PerceptionDependency(BaseModel): | Class definition | Binds PerceptionDependency with bases BaseModel. | Class body is evaluated when the definition is reached. | PerceptionDependency |
| 142 | """Where object targets come from: the robot's perception outputs (Stage 25), or why there are none.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | state: SensorState | Assignment / annotation | Updates state from (annotation only). | Evaluated in PerceptionDependency; state changes may affect later calls. | state |
| 145 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in PerceptionDependency; state changes may affect later calls. | available |
| 146 | source: Optional[str] = None | Assignment / annotation | Updates source from None. | Evaluated in PerceptionDependency; state changes may affect later calls. | source |
| 147 | reason: str = "" | Assignment / annotation | Updates reason from ''. | Evaluated in PerceptionDependency; state changes may affect later calls. | reason |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | class ManipulationIssue(BaseModel): | Class definition | Binds ManipulationIssue with bases BaseModel. | Class body is evaluated when the definition is reached. | ManipulationIssue |
| 151 | code: str | Assignment / annotation | Updates code from (annotation only). | Evaluated in ManipulationIssue; state changes may affect later calls. | code |
| 152 | severity: Literal["info", "warning", "error"] | Assignment / annotation | Updates severity from (annotation only). | Evaluated in ManipulationIssue; state changes may affect later calls. | severity |
| 153 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in ManipulationIssue; state changes may affect later calls. | message |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | class ManipulationSnapshot(BaseModel): | Class definition | Binds ManipulationSnapshot with bases BaseModel. | Class body is evaluated when the definition is reached. | ManipulationSnapshot |
| 157 | # Robot whose manipulation this is (source identity, never the active selection). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 158 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | robot_id |
| 159 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | server_time |
| 160 | capability: ManipulationCapability | Assignment / annotation | Updates capability from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | capability |
| 161 | # The robot has a manipulation interface the dashboard uses (available / test_later / unavailable). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | supported: bool | Assignment / annotation | Updates supported from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | supported |
| 163 | # Usable now (available / test_later). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | available |
| 165 | origin: SensorOrigin | Assignment / annotation | Updates origin from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | origin |
| 166 | reason: str = "" | Assignment / annotation | Updates reason from ''. | Evaluated in ManipulationSnapshot; state changes may affect later calls. | reason |
| 167 | # What the robot's motion path can do (dry run / simulate / physical facts); None = no path here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 168 | execution: Optional[MotionExecution] = None | Assignment / annotation | Updates execution from None. | Evaluated in ManipulationSnapshot; state changes may affect later calls. | execution |
| 169 | arms: list[ArmSection] = Field(default_factory=list) | Assignment / annotation | Updates arms from Field(default_factory=list). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | arms |
| 170 | # Why no arm state is listed (empty when arms are listed). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 171 | arms_reason: str = "" | Assignment / annotation | Updates arms_reason from ''. | Evaluated in ManipulationSnapshot; state changes may affect later calls. | arms_reason |
| 172 | hands: list[HandSection] = Field(default_factory=list) | Assignment / annotation | Updates hands from Field(default_factory=list). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | hands |
| 173 | hands_reason: str = "" | Assignment / annotation | Updates hands_reason from ''. | Evaluated in ManipulationSnapshot; state changes may affect later calls. | hands_reason |
| 174 | activity: ActivitySection | Assignment / annotation | Updates activity from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | activity |
| 175 | targets: TargetSection | Assignment / annotation | Updates targets from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | targets |
| 176 | perception: PerceptionDependency | Assignment / annotation | Updates perception from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | perception |
| 177 | actions: list[ManipulationAction] = Field(default_factory=list) | Assignment / annotation | Updates actions from Field(default_factory=list). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | actions |
| 178 | actions_reason: str = "" | Assignment / annotation | Updates actions_reason from ''. | Evaluated in ManipulationSnapshot; state changes may affect later calls. | actions_reason |
| 179 | commands: ManipulationCommand | Assignment / annotation | Updates commands from (annotation only). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | commands |
| 180 | # The robot's latest manipulation request (its own motion log), None = none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 181 | last_request: Optional[MotionRequestRecord] = None | Assignment / annotation | Updates last_request from None. | Evaluated in ManipulationSnapshot; state changes may affect later calls. | last_request |
| 182 | issues: list[ManipulationIssue] = Field(default_factory=list) | Assignment / annotation | Updates issues from Field(default_factory=list). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | issues |
| 183 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in ManipulationSnapshot; state changes may affect later calls. | extensions |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | @model_validator(mode="after") | Function or method call | Applies model_validator to the configured arguments. | Runs when ManipulationSnapshot reaches the expression. | model_validator |
| 186 | def _honest(self) -&gt; "ManipulationSnapshot": | Function definition | Binds _honest with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _honest |
| 187 | """No controls without a request path, no request path without the capability, no foreign request.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 188 | if self.supported != (self.capability in ("available", "test_later", "unavailable")): | Conditional | Checks self.supported != (self.capability in ('available', 'test_later', 'unavailable')). | Only the matching branch executes in ManipulationSnapshot._honest. | Branch body |
| 189 | raise ValueError(f"supported={self.supported} contradicts capability {self.capability}") | Exception | Raises ValueError(f'supported={self.supported} contradicts capability {self.capability}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 190 | if self.available != (self.capability in ("available", "test_later")): | Conditional | Checks self.available != (self.capability in ('available', 'test_later')). | Only the matching branch executes in ManipulationSnapshot._honest. | Branch body |
| 191 | raise ValueError(f"available={self.available} contradicts capability {self.capability}") | Exception | Raises ValueError(f'available={self.available} contradicts capability {self.capability}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 192 | if self.commands.supported and not self.available: | Conditional | Checks self.commands.supported and (not self.available). | Only the matching branch executes in ManipulationSnapshot._honest. | Branch body |
| 193 | raise ValueError(f"manipulation requests cannot be offered while the capability is {self.capability}") | Exception | Raises ValueError(f'manipulation requests cannot be offered while the capability is {self.capability}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 194 | offered = {m for a in self.actions for m in a.modes} | Assignment / annotation | Updates offered from {m for a in self.actions for m in a.modes}. | Evaluated in ManipulationSnapshot._honest; state changes may affect later calls. | offered |
| 195 | if not self.commands.supported and offered: | Conditional | Checks not self.commands.supported and offered. | Only the matching branch executes in ManipulationSnapshot._honest. | Branch body |
| 196 | raise ValueError("actions offer modes, but manipulation requests are not supported") | Exception | Raises ValueError('actions offer modes, but manipulation requests are not supported'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 197 | if self.commands.supported and not set(self.commands.modes) &lt;= offered: | Conditional | Checks self.commands.supported and (not set(self.commands.modes) &lt;= offered). | Only the matching branch executes in ManipulationSnapshot._honest. | Branch body |
| 198 | raise ValueError("the request modes must be modes of the robot's actions") | Exception | Raises ValueError("the request modes must be modes of the robot's actions"). | Unwinds until a compatible handler catches it. | Exception handlers |
| 199 | if self.last_request is not None and self.last_request.robot_id != self.robot_id: | Conditional | Checks self.last_request is not None and self.last_request.robot_id != self.robot_id. | Only the matching branch executes in ManipulationSnapshot._honest. | Branch body |
| 200 | raise ValueError(f"a request of {self.last_request.robot_id} is not {self.robot_id}'s") | Exception | Raises ValueError(f"a request of {self.last_request.robot_id} is not {self.robot_id}'s"). | Unwinds until a compatible handler catches it. | Exception handlers |
| 201 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | class ManipulationRequest(CommandRequestBase): | Class definition | Binds ManipulationRequest with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | ManipulationRequest |
| 205 | """A request for one explicitly named robot (the robot is in the URL, never ``active``).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in ManipulationRequest; state changes may affect later calls. | model_config |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | # An id of that robot's manipulation catalog; anything else is refused before any dispatch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 210 | action_id: str = Field(min_length=1, max_length=64, pattern=r"^[A-Za-z0-9_.:-]+$") | Assignment / annotation | Updates action_id from Field(min_length=1, max_length=64, pattern='^[A-Za-z0-9_.:-]+$'). | Evaluated in ManipulationRequest; state changes may affect later calls. | action_id |
| 211 | # Explicit: dry_run, simulate or physical (physical is refused by the Stage 22 policy). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 212 | mode: MotionMode | Assignment / annotation | Updates mode from (annotation only). | Evaluated in ManipulationRequest; state changes may affect later calls. | mode |
| 213 | # For actions with param "closure": 0 = open, 1 = closed (validated by the robot's path). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 214 | closure: Optional[float] = None | Assignment / annotation | Updates closure from None. | Evaluated in ManipulationRequest; state changes may affect later calls. | closure |

<a id="f-d7e49394fcacc4"></a>

#### 10.270 Booster_T2/dashboard/backend/app/models/mapping.py

- Package and format — · python · dashboard Python service. 159 lines.
- Role The dashboard's RTAB-Map mapping (Navigation page): head RGB-D camera + IMU..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d).
- Definitions MappingState L29, InputState L38, MappingInput L45, GridInfo L54, MapPose L67, OdometryStatus L75, SlamStatus L84, BodyStatus L94, DatabaseStatus L104, SavedMap L114, MappingStatus L125, MappingRequest L151.

**Original source with line numbers**

```python
    1  """The dashboard's RTAB-Map mapping (Navigation page): head RGB-D camera + IMU.
    2  
    3  Like the perception runtime, this is computed by the dashboard (RTAB-Map runs
    4  on this computer, started on demand), not reported by the robot:
    5  
    6      GET    /api/robots/{robot_id}/navigation/mapping                    status, inputs, SLAM, pose, saved maps
    7      PUT    /api/robots/{robot_id}/navigation/mapping  {run, mode, map}  start / stop mapping (active robot only)
    8      GET    /api/robots/{robot_id}/navigation/mapping/grid?seq=N         the occupancy grid cells (binary)
    9      PUT    /api/robots/{robot_id}/navigation/maps/{name}                save the stopped map under a name
   10      DELETE /api/robots/{robot_id}/navigation/maps/{name}                delete a saved map
   11      GET    /api/robots/{robot_id}/navigation/maps/{name}/grid           a saved map's grid cells (binary)
   12  
   13  Grid cells are one byte each, row 0 at the grid origin (``y`` up): 0 free,
   14  100 occupied, 1-99 the occupancy probability, 255 unknown (ROS OccupancyGrid).
   15  """
   16  
   17  from __future__ import annotations
   18  
   19  from enum import Enum
   20  from typing import Literal, Optional
   21  
   22  from pydantic import BaseModel, Field
   23  
   24  from app.models.robots import RobotId
   25  
   26  MAP_NAME_PATTERN = r"^[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}$"
   27  
   28  
   29  class MappingState(str, Enum):
   30      UNAVAILABLE = "UNAVAILABLE"  # this robot / backend cannot map (reason in detail)
   31      IDLE = "IDLE"  # not running
   32      STARTING = "STARTING"  # RTAB-Map launched, inputs not flowing yet
   33      MAPPING = "MAPPING"  # odometry and the SLAM graph update
   34      STOPPING = "STOPPING"  # RTAB-Map is writing its database
   35      ERROR = "ERROR"  # RTAB-Map exited by itself, or could not start (detail, log)
   36  
   37  
   38  class InputState(str, Enum):
   39      OK = "OK"
   40      WAITING = "WAITING"  # expected, not received yet
   41      WARNING = "WARNING"  # used, with an assumption or a degraded value (detail)
   42      MISSING = "MISSING"  # mapping cannot start / run without it
   43  
   44  
   45  class MappingInput(BaseModel):
   46      key: Literal["color", "depth", "camera_info", "imu", "tf", "clock"]
   47      label: str
   48      state: InputState
   49      source: Optional[str] = None  # topic or frame
   50      value: Optional[str] = None  # e.g. "640×480 · 15 Hz"
   51      detail: str = ""
   52  
   53  
   54  class GridInfo(BaseModel):
   55      seq: int
   56      width: int
   57      height: int
   58      resolution_m: float
   59      origin_x: float
   60      origin_y: float
   61      url: str
   62      age_s: Optional[float] = None
   63      free_m2: float = 0.0
   64      occupied_m2: float = 0.0
   65  
   66  
   67  class MapPose(BaseModel):
   68      frame: str
   69      x: float
   70      y: float
   71      z: Optional[float] = None
   72      yaw: Optional[float] = Field(None, description="radians")
   73  
   74  
   75  class OdometryStatus(BaseModel):
   76      tracking: Literal["OK", "LOST", "WAITING"]
   77      inliers: Optional[int] = None
   78      features: Optional[int] = None
   79      time_ms: Optional[float] = None
   80      rate_hz: Optional[float] = None
   81      lost_events: int = 0
   82  
   83  
   84  class SlamStatus(BaseModel):
   85      nodes: Optional[int] = None
   86      working_memory: Optional[int] = None
   87      loop_closures: int = 0
   88      last_loop_id: Optional[int] = None
   89      time_ms: Optional[float] = None
   90      rate_hz: Optional[float] = None
   91      path_length_m: Optional[float] = None
   92  
   93  
   94  class BodyStatus(BaseModel):
   95      """What the T2 node computed from /low_state: trunk height above the floor, tilt, head angles (radians)."""
   96  
   97      height_m: Optional[float] = None
   98      roll: Optional[float] = None
   99      pitch: Optional[float] = None
  100      head_yaw: Optional[float] = None
  101      head_pitch: Optional[float] = None
  102  
  103  
  104  class DatabaseStatus(BaseModel):
  105      path: str
  106      exists: bool
  107      size_mb: Optional[float] = None
  108      # The working map changed since it was saved or loaded (starting a new map discards it).
  109      unsaved: bool = False
  110      # The saved map the working database was loaded from, if any.
  111      loaded_from: Optional[str] = None
  112  
  113  
  114  class SavedMap(BaseModel):
  115      name: str
  116      created_ms: float
  117      size_mb: float
  118      width: Optional[int] = None
  119      height: Optional[int] = None
  120      resolution_m: Optional[float] = None
  121      nodes: Optional[int] = None
  122      grid_url: Optional[str] = None
  123  
  124  
  125  class MappingStatus(BaseModel):
  126      robot_id: RobotId
  127      server_time: float
  128      available: bool
  129      active: bool
  130      state: MappingState
  131      detail: str
  132      mode: Optional[Literal["new", "continue"]] = None
  133      elapsed_s: Optional[float] = None
  134      pid: Optional[int] = None
  135      cpu_percent: Optional[float] = None
  136      inputs: list[MappingInput] = []
  137      odometry: Optional[OdometryStatus] = None
  138      slam: Optional[SlamStatus] = None
  139      body: Optional[BodyStatus] = None
  140      pose: Optional[MapPose] = None
  141      path: list[tuple[float, float]] = []
  142      grid: Optional[GridInfo] = None
  143      database: Optional[DatabaseStatus] = None
  144      maps: list[SavedMap] = []
  145      log: list[str] = []
  146      can_start: bool = False
  147      can_stop: bool = False
  148      can_save: bool = False
  149  
  150  
  151  class MappingRequest(BaseModel):
  152      """Start (``run``) or stop mapping. ``mode`` "new" starts an empty map; "continue" extends the
  153      working map, or the saved map ``map`` (copied into the working map first)."""
  154  
  155      model_config = {"extra": "forbid"}
  156  
  157      run: bool
  158      mode: Literal["new", "continue"] = "new"
  159      map: Optional[str] = Field(None, pattern=MAP_NAME_PATTERN)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The dashboard's RTAB-Map mapping (Navigation page): head RGB-D camera + IMU. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Like the perception runtime, this is computed by the dashboard (RTAB-Map runs | Statement / continuation | Contributes Like the perception runtime, this is computed by the dashboard (RTAB-Map runs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | on this computer, started on demand), not reported by the robot: | Statement / continuation | Contributes on this computer, started on demand), not reported by the robot: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | GET    /api/robots/{robot_id}/navigation/mapping                    status, inputs, SLAM, pose, saved maps | Statement / continuation | Contributes GET /api/robots/{robot_id}/navigation/mapping status, inputs, SLAM, pose, saved maps to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | PUT    /api/robots/{robot_id}/navigation/mapping  {run, mode, map}  start / stop mapping (active robot only) | Statement / continuation | Contributes PUT /api/robots/{robot_id}/navigation/mapping {run, mode, map} start / stop mapping (active robot only) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | GET    /api/robots/{robot_id}/navigation/mapping/grid?seq=N         the occupancy grid cells (binary) | Statement / continuation | Contributes GET /api/robots/{robot_id}/navigation/mapping/grid?seq=N the occupancy grid cells (binary) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | PUT    /api/robots/{robot_id}/navigation/maps/{name}                save the stopped map under a name | Statement / continuation | Contributes PUT /api/robots/{robot_id}/navigation/maps/{name} save the stopped map under a name to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | DELETE /api/robots/{robot_id}/navigation/maps/{name}                delete a saved map | Statement / continuation | Contributes DELETE /api/robots/{robot_id}/navigation/maps/{name} delete a saved map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | GET    /api/robots/{robot_id}/navigation/maps/{name}/grid           a saved map's grid cells (binary) | Statement / continuation | Contributes GET /api/robots/{robot_id}/navigation/maps/{name}/grid a saved map's grid cells (binary) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | Grid cells are one byte each, row 0 at the grid origin (``y`` up): 0 free, | Statement / continuation | Contributes Grid cells are one byte each, row 0 at the grid origin (``y`` up): 0 free, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | 100 occupied, 1-99 the occupancy probability, 255 unknown (ROS OccupancyGrid). | Statement / continuation | Contributes 100 occupied, 1-99 the occupancy probability, 255 unknown (ROS OccupancyGrid). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from typing import Literal, Optional | Python import | from typing import Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | MAP_NAME_PATTERN = r"^[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}$" | Assignment / annotation | Updates MAP_NAME_PATTERN from '^[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}$'. | Evaluated in module / file scope; state changes may affect later calls. | MAP_NAME_PATTERN |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | class MappingState(str, Enum): | Class definition | Binds MappingState with bases str, Enum. | Class body is evaluated when the definition is reached. | MappingState |
| 30 | UNAVAILABLE = "UNAVAILABLE"  # this robot / backend cannot map (reason in detail) | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in MappingState; state changes may affect later calls. | UNAVAILABLE |
| 31 | IDLE = "IDLE"  # not running | Assignment / annotation | Updates IDLE from 'IDLE'. | Evaluated in MappingState; state changes may affect later calls. | IDLE |
| 32 | STARTING = "STARTING"  # RTAB-Map launched, inputs not flowing yet | Assignment / annotation | Updates STARTING from 'STARTING'. | Evaluated in MappingState; state changes may affect later calls. | STARTING |
| 33 | MAPPING = "MAPPING"  # odometry and the SLAM graph update | Assignment / annotation | Updates MAPPING from 'MAPPING'. | Evaluated in MappingState; state changes may affect later calls. | MAPPING |
| 34 | STOPPING = "STOPPING"  # RTAB-Map is writing its database | Assignment / annotation | Updates STOPPING from 'STOPPING'. | Evaluated in MappingState; state changes may affect later calls. | STOPPING |
| 35 | ERROR = "ERROR"  # RTAB-Map exited by itself, or could not start (detail, log) | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in MappingState; state changes may affect later calls. | ERROR |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | class InputState(str, Enum): | Class definition | Binds InputState with bases str, Enum. | Class body is evaluated when the definition is reached. | InputState |
| 39 | OK = "OK" | Assignment / annotation | Updates OK from 'OK'. | Evaluated in InputState; state changes may affect later calls. | OK |
| 40 | WAITING = "WAITING"  # expected, not received yet | Assignment / annotation | Updates WAITING from 'WAITING'. | Evaluated in InputState; state changes may affect later calls. | WAITING |
| 41 | WARNING = "WARNING"  # used, with an assumption or a degraded value (detail) | Assignment / annotation | Updates WARNING from 'WARNING'. | Evaluated in InputState; state changes may affect later calls. | WARNING |
| 42 | MISSING = "MISSING"  # mapping cannot start / run without it | Assignment / annotation | Updates MISSING from 'MISSING'. | Evaluated in InputState; state changes may affect later calls. | MISSING |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | class MappingInput(BaseModel): | Class definition | Binds MappingInput with bases BaseModel. | Class body is evaluated when the definition is reached. | MappingInput |
| 46 | key: Literal["color", "depth", "camera_info", "imu", "tf", "clock"] | Assignment / annotation | Updates key from (annotation only). | Evaluated in MappingInput; state changes may affect later calls. | key |
| 47 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in MappingInput; state changes may affect later calls. | label |
| 48 | state: InputState | Assignment / annotation | Updates state from (annotation only). | Evaluated in MappingInput; state changes may affect later calls. | state |
| 49 | source: Optional[str] = None  # topic or frame | Assignment / annotation | Updates source from None. | Evaluated in MappingInput; state changes may affect later calls. | source |
| 50 | value: Optional[str] = None  # e.g. "640×480 · 15 Hz" | Assignment / annotation | Updates value from None. | Evaluated in MappingInput; state changes may affect later calls. | value |
| 51 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in MappingInput; state changes may affect later calls. | detail |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | class GridInfo(BaseModel): | Class definition | Binds GridInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | GridInfo |
| 55 | seq: int | Assignment / annotation | Updates seq from (annotation only). | Evaluated in GridInfo; state changes may affect later calls. | seq |
| 56 | width: int | Assignment / annotation | Updates width from (annotation only). | Evaluated in GridInfo; state changes may affect later calls. | width |
| 57 | height: int | Assignment / annotation | Updates height from (annotation only). | Evaluated in GridInfo; state changes may affect later calls. | height |
| 58 | resolution_m: float | Assignment / annotation | Updates resolution_m from (annotation only). | Evaluated in GridInfo; state changes may affect later calls. | resolution_m |
| 59 | origin_x: float | Assignment / annotation | Updates origin_x from (annotation only). | Evaluated in GridInfo; state changes may affect later calls. | origin_x |
| 60 | origin_y: float | Assignment / annotation | Updates origin_y from (annotation only). | Evaluated in GridInfo; state changes may affect later calls. | origin_y |
| 61 | url: str | Assignment / annotation | Updates url from (annotation only). | Evaluated in GridInfo; state changes may affect later calls. | url |
| 62 | age_s: Optional[float] = None | Assignment / annotation | Updates age_s from None. | Evaluated in GridInfo; state changes may affect later calls. | age_s |
| 63 | free_m2: float = 0.0 | Assignment / annotation | Updates free_m2 from 0.0. | Evaluated in GridInfo; state changes may affect later calls. | free_m2 |
| 64 | occupied_m2: float = 0.0 | Assignment / annotation | Updates occupied_m2 from 0.0. | Evaluated in GridInfo; state changes may affect later calls. | occupied_m2 |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | class MapPose(BaseModel): | Class definition | Binds MapPose with bases BaseModel. | Class body is evaluated when the definition is reached. | MapPose |
| 68 | frame: str | Assignment / annotation | Updates frame from (annotation only). | Evaluated in MapPose; state changes may affect later calls. | frame |
| 69 | x: float | Assignment / annotation | Updates x from (annotation only). | Evaluated in MapPose; state changes may affect later calls. | x |
| 70 | y: float | Assignment / annotation | Updates y from (annotation only). | Evaluated in MapPose; state changes may affect later calls. | y |
| 71 | z: Optional[float] = None | Assignment / annotation | Updates z from None. | Evaluated in MapPose; state changes may affect later calls. | z |
| 72 | yaw: Optional[float] = Field(None, description="radians") | Assignment / annotation | Updates yaw from Field(None, description='radians'). | Evaluated in MapPose; state changes may affect later calls. | yaw |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | class OdometryStatus(BaseModel): | Class definition | Binds OdometryStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | OdometryStatus |
| 76 | tracking: Literal["OK", "LOST", "WAITING"] | Assignment / annotation | Updates tracking from (annotation only). | Evaluated in OdometryStatus; state changes may affect later calls. | tracking |
| 77 | inliers: Optional[int] = None | Assignment / annotation | Updates inliers from None. | Evaluated in OdometryStatus; state changes may affect later calls. | inliers |
| 78 | features: Optional[int] = None | Assignment / annotation | Updates features from None. | Evaluated in OdometryStatus; state changes may affect later calls. | features |
| 79 | time_ms: Optional[float] = None | Assignment / annotation | Updates time_ms from None. | Evaluated in OdometryStatus; state changes may affect later calls. | time_ms |
| 80 | rate_hz: Optional[float] = None | Assignment / annotation | Updates rate_hz from None. | Evaluated in OdometryStatus; state changes may affect later calls. | rate_hz |
| 81 | lost_events: int = 0 | Assignment / annotation | Updates lost_events from 0. | Evaluated in OdometryStatus; state changes may affect later calls. | lost_events |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | class SlamStatus(BaseModel): | Class definition | Binds SlamStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | SlamStatus |
| 85 | nodes: Optional[int] = None | Assignment / annotation | Updates nodes from None. | Evaluated in SlamStatus; state changes may affect later calls. | nodes |
| 86 | working_memory: Optional[int] = None | Assignment / annotation | Updates working_memory from None. | Evaluated in SlamStatus; state changes may affect later calls. | working_memory |
| 87 | loop_closures: int = 0 | Assignment / annotation | Updates loop_closures from 0. | Evaluated in SlamStatus; state changes may affect later calls. | loop_closures |
| 88 | last_loop_id: Optional[int] = None | Assignment / annotation | Updates last_loop_id from None. | Evaluated in SlamStatus; state changes may affect later calls. | last_loop_id |
| 89 | time_ms: Optional[float] = None | Assignment / annotation | Updates time_ms from None. | Evaluated in SlamStatus; state changes may affect later calls. | time_ms |
| 90 | rate_hz: Optional[float] = None | Assignment / annotation | Updates rate_hz from None. | Evaluated in SlamStatus; state changes may affect later calls. | rate_hz |
| 91 | path_length_m: Optional[float] = None | Assignment / annotation | Updates path_length_m from None. | Evaluated in SlamStatus; state changes may affect later calls. | path_length_m |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | class BodyStatus(BaseModel): | Class definition | Binds BodyStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | BodyStatus |
| 95 | """What the T2 node computed from /low_state: trunk height above the floor, tilt, head angles (radians).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | height_m: Optional[float] = None | Assignment / annotation | Updates height_m from None. | Evaluated in BodyStatus; state changes may affect later calls. | height_m |
| 98 | roll: Optional[float] = None | Assignment / annotation | Updates roll from None. | Evaluated in BodyStatus; state changes may affect later calls. | roll |
| 99 | pitch: Optional[float] = None | Assignment / annotation | Updates pitch from None. | Evaluated in BodyStatus; state changes may affect later calls. | pitch |
| 100 | head_yaw: Optional[float] = None | Assignment / annotation | Updates head_yaw from None. | Evaluated in BodyStatus; state changes may affect later calls. | head_yaw |
| 101 | head_pitch: Optional[float] = None | Assignment / annotation | Updates head_pitch from None. | Evaluated in BodyStatus; state changes may affect later calls. | head_pitch |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | class DatabaseStatus(BaseModel): | Class definition | Binds DatabaseStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | DatabaseStatus |
| 105 | path: str | Assignment / annotation | Updates path from (annotation only). | Evaluated in DatabaseStatus; state changes may affect later calls. | path |
| 106 | exists: bool | Assignment / annotation | Updates exists from (annotation only). | Evaluated in DatabaseStatus; state changes may affect later calls. | exists |
| 107 | size_mb: Optional[float] = None | Assignment / annotation | Updates size_mb from None. | Evaluated in DatabaseStatus; state changes may affect later calls. | size_mb |
| 108 | # The working map changed since it was saved or loaded (starting a new map discards it). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | unsaved: bool = False | Assignment / annotation | Updates unsaved from False. | Evaluated in DatabaseStatus; state changes may affect later calls. | unsaved |
| 110 | # The saved map the working database was loaded from, if any. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | loaded_from: Optional[str] = None | Assignment / annotation | Updates loaded_from from None. | Evaluated in DatabaseStatus; state changes may affect later calls. | loaded_from |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | class SavedMap(BaseModel): | Class definition | Binds SavedMap with bases BaseModel. | Class body is evaluated when the definition is reached. | SavedMap |
| 115 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in SavedMap; state changes may affect later calls. | name |
| 116 | created_ms: float | Assignment / annotation | Updates created_ms from (annotation only). | Evaluated in SavedMap; state changes may affect later calls. | created_ms |
| 117 | size_mb: float | Assignment / annotation | Updates size_mb from (annotation only). | Evaluated in SavedMap; state changes may affect later calls. | size_mb |
| 118 | width: Optional[int] = None | Assignment / annotation | Updates width from None. | Evaluated in SavedMap; state changes may affect later calls. | width |
| 119 | height: Optional[int] = None | Assignment / annotation | Updates height from None. | Evaluated in SavedMap; state changes may affect later calls. | height |
| 120 | resolution_m: Optional[float] = None | Assignment / annotation | Updates resolution_m from None. | Evaluated in SavedMap; state changes may affect later calls. | resolution_m |
| 121 | nodes: Optional[int] = None | Assignment / annotation | Updates nodes from None. | Evaluated in SavedMap; state changes may affect later calls. | nodes |
| 122 | grid_url: Optional[str] = None | Assignment / annotation | Updates grid_url from None. | Evaluated in SavedMap; state changes may affect later calls. | grid_url |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | class MappingStatus(BaseModel): | Class definition | Binds MappingStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | MappingStatus |
| 126 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in MappingStatus; state changes may affect later calls. | robot_id |
| 127 | server_time: float | Assignment / annotation | Updates server_time from (annotation only). | Evaluated in MappingStatus; state changes may affect later calls. | server_time |
| 128 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in MappingStatus; state changes may affect later calls. | available |
| 129 | active: bool | Assignment / annotation | Updates active from (annotation only). | Evaluated in MappingStatus; state changes may affect later calls. | active |
| 130 | state: MappingState | Assignment / annotation | Updates state from (annotation only). | Evaluated in MappingStatus; state changes may affect later calls. | state |
| 131 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in MappingStatus; state changes may affect later calls. | detail |
| 132 | mode: Optional[Literal["new", "continue"]] = None | Assignment / annotation | Updates mode from None. | Evaluated in MappingStatus; state changes may affect later calls. | mode |
| 133 | elapsed_s: Optional[float] = None | Assignment / annotation | Updates elapsed_s from None. | Evaluated in MappingStatus; state changes may affect later calls. | elapsed_s |
| 134 | pid: Optional[int] = None | Assignment / annotation | Updates pid from None. | Evaluated in MappingStatus; state changes may affect later calls. | pid |
| 135 | cpu_percent: Optional[float] = None | Assignment / annotation | Updates cpu_percent from None. | Evaluated in MappingStatus; state changes may affect later calls. | cpu_percent |
| 136 | inputs: list[MappingInput] = [] | Assignment / annotation | Updates inputs from []. | Evaluated in MappingStatus; state changes may affect later calls. | inputs |
| 137 | odometry: Optional[OdometryStatus] = None | Assignment / annotation | Updates odometry from None. | Evaluated in MappingStatus; state changes may affect later calls. | odometry |
| 138 | slam: Optional[SlamStatus] = None | Assignment / annotation | Updates slam from None. | Evaluated in MappingStatus; state changes may affect later calls. | slam |
| 139 | body: Optional[BodyStatus] = None | Assignment / annotation | Updates body from None. | Evaluated in MappingStatus; state changes may affect later calls. | body |
| 140 | pose: Optional[MapPose] = None | Assignment / annotation | Updates pose from None. | Evaluated in MappingStatus; state changes may affect later calls. | pose |
| 141 | path: list[tuple[float, float]] = [] | Assignment / annotation | Updates path from []. | Evaluated in MappingStatus; state changes may affect later calls. | path |
| 142 | grid: Optional[GridInfo] = None | Assignment / annotation | Updates grid from None. | Evaluated in MappingStatus; state changes may affect later calls. | grid |
| 143 | database: Optional[DatabaseStatus] = None | Assignment / annotation | Updates database from None. | Evaluated in MappingStatus; state changes may affect later calls. | database |
| 144 | maps: list[SavedMap] = [] | Assignment / annotation | Updates maps from []. | Evaluated in MappingStatus; state changes may affect later calls. | maps |
| 145 | log: list[str] = [] | Assignment / annotation | Updates log from []. | Evaluated in MappingStatus; state changes may affect later calls. | log |
| 146 | can_start: bool = False | Assignment / annotation | Updates can_start from False. | Evaluated in MappingStatus; state changes may affect later calls. | can_start |
| 147 | can_stop: bool = False | Assignment / annotation | Updates can_stop from False. | Evaluated in MappingStatus; state changes may affect later calls. | can_stop |
| 148 | can_save: bool = False | Assignment / annotation | Updates can_save from False. | Evaluated in MappingStatus; state changes may affect later calls. | can_save |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | class MappingRequest(BaseModel): | Class definition | Binds MappingRequest with bases BaseModel. | Class body is evaluated when the definition is reached. | MappingRequest |
| 152 | """Start (``run``) or stop mapping. ``mode`` "new" starts an empty map; "continue" extends the | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 153 | working map, or the saved map ``map`` (copied into the working map first).""" | Statement / continuation | Contributes working map, or the saved map ``map`` (copied into the working map first).""" to the surrounding expression, declaration or configuration. | Interpreted in MappingRequest; effects depend on adjacent lines. | Enclosing construct |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in MappingRequest; state changes may affect later calls. | model_config |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | run: bool | Assignment / annotation | Updates run from (annotation only). | Evaluated in MappingRequest; state changes may affect later calls. | run |
| 158 | mode: Literal["new", "continue"] = "new" | Assignment / annotation | Updates mode from 'new'. | Evaluated in MappingRequest; state changes may affect later calls. | mode |
| 159 | map: Optional[str] = Field(None, pattern=MAP_NAME_PATTERN) | Assignment / annotation | Updates map from Field(None, pattern=MAP_NAME_PATTERN). | Evaluated in MappingRequest; state changes may affect later calls. | map |

<a id="f-9142cc8c65d83a"></a>

#### 10.271 Booster_T2/dashboard/backend/app/models/motions.py

- Package and format — · python · dashboard Python service. 276 lines.
- Role Robot-neutral motion API models (Stage 16)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/models/ai_tasks.py](#f-16e891cef7e7ab), [Booster_T2/dashboard/backend/app/models/manipulation.py](#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/navigation.py](#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions MotionMode L20, MotionActionModel L33, MotionCategory L58, MotionExecution L65, MotionCatalogResponse L87, MotionRequestBody L95, MotionState L101, InvalidMotionTransition L142, check_motion_transition L146, MotionEvent L151, MotionCheck L159, MotionRequestRecord L167, ReportedActions L216, MotionPrerequisite L225, PhysicalPrerequisite L234, PhysicalExecutionStatus L243, MotionStatusResponse L261, _lifecycle_is_consistent L199.

**Original source with line numbers**

```python
    1  """Robot-neutral motion API models (Stage 16).
    2  
    3  A robot's motion path reports its catalog, validates requests and reports
    4  what it knows about their lifecycle. Nothing here names a robot, an SDK or a
    5  transport: robot-specific facts travel in ``extensions``.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from enum import Enum
   11  from typing import Any, Optional
   12  
   13  from pydantic import BaseModel, Field, model_validator
   14  
   15  from app.models.common import CommandOutcome, CommandRequestBase
   16  from app.models.robots import RobotId
   17  from app.models.status import CapabilityState, DataSource
   18  
   19  
   20  class MotionMode(str, Enum):
   21      """What a request asks for (Stage 18). Never inferred from each other.
   22  
   23      ``dry_run``: validate only. ``simulate``: run through the robot's action
   24      authority in simulation; nothing reaches the robot. ``physical``: real
   25      robot motion; refused while physical execution is disabled.
   26      """
   27  
   28      DRY_RUN = "dry_run"
   29      SIMULATE = "simulate"
   30      PHYSICAL = "physical"
   31  
   32  
   33  class MotionActionModel(BaseModel):
   34      """One action of a robot's motion catalog."""
   35  
   36      id: str
   37      label: str
   38      category: str
   39      group: str
   40      description: str
   41      availability: CapabilityState
   42      availability_detail: str
   43      requirement: Optional[str] = None
   44      hazard: Optional[str] = None
   45      # Request parameter this action needs (e.g. "closure"), None when none.
   46      param: Optional[str] = None
   47      # Modes this action may be requested in now (Stage 18); dry run is always validation only.
   48      modes: list[MotionMode] = Field(default_factory=lambda: [MotionMode.DRY_RUN])
   49      # Why a mode is not offered for this action (e.g. protected, not approved), None = no restriction.
   50      mode_detail: Optional[str] = None
   51      # The robot's own hazard classification protects this action: dry run only until operator
   52      # protection exists (Stage 19; reported on the Safety page, Stage 24). Never enabled from here.
   53      protected: bool = False
   54      # Robot-specific facts (e.g. Booster: t2_support, sdk_call, section). Optional, display only.
   55      extensions: dict[str, Any] = Field(default_factory=dict)
   56  
   57  
   58  class MotionCategory(BaseModel):
   59      key: str
   60      label: str
   61      total: int
   62      available: int
   63  
   64  
   65  class MotionExecution(BaseModel):
   66      """What a robot's motion path can do, as separate facts (never one flag).
   67  
   68      Whether the robot's runtime accepts commands now is the Stage 10 guard's
   69      answer (health ``runtime.commands_enabled``), not part of this.
   70      """
   71  
   72      # Requests can be validated (dry run): nothing is sent to the robot.
   73      dry_run: bool
   74      # A software path hands actions to the robot's own action authority.
   75      software_execution: bool
   76      # That authority can run actions in simulation (mode "simulate"): nothing reaches the robot.
   77      simulation: bool = False
   78      # A hardware adapter to the robot's own high-level command service is installed.
   79      real_adapter: bool = False
   80      # Physical execution is enabled by policy.
   81      physical_execution: bool
   82      # An active action can be cancelled through that authority.
   83      cancel: bool
   84      detail: str
   85  
   86  
   87  class MotionCatalogResponse(BaseModel):
   88      # Robot the catalog belongs to (the catalog owner, Stage 05).
   89      robot_id: RobotId
   90      categories: list[MotionCategory]
   91      actions: list[MotionActionModel]
   92      execution: MotionExecution
   93  
   94  
   95  class MotionRequestBody(CommandRequestBase):
   96      mode: MotionMode = MotionMode.DRY_RUN
   97      # Hand closure for actions with param "closure": 0 = open, 1 = closed.
   98      closure: Optional[float] = None
   99  
  100  
  101  class MotionState(str, Enum):
  102      """Lifecycle of one motion request: only states a robot path reports.
  103  
  104      Dry run: VALIDATED or REJECTED (validation is synchronous). Execution,
  105      as the robot's action authority reports it: ACCEPTED, RUNNING, then
  106      COMPLETED / FAILED / TIMED_OUT; ACKNOWLEDGED when the robot confirms
  107      acceptance only (no completion is reported); REJECTED when refused;
  108      UNCONFIRMED when the outcome is unknown (no response, contact lost, an
  109      impossible report). There is no VALIDATING (synchronous) and no
  110      CANCELLING / CANCELLED (no robot path has a cancel).
  111      """
  112  
  113      VALIDATED = "VALIDATED"
  114      REJECTED = "REJECTED"
  115      ACCEPTED = "ACCEPTED"
  116      RUNNING = "RUNNING"
  117      COMPLETED = "COMPLETED"
  118      ACKNOWLEDGED = "ACKNOWLEDGED"
  119      FAILED = "FAILED"
  120      TIMED_OUT = "TIMED_OUT"
  121      UNCONFIRMED = "UNCONFIRMED"
  122  
  123  
  124  ACTIVE_STATES = frozenset({MotionState.ACCEPTED, MotionState.RUNNING})
  125  TERMINAL_STATES = frozenset(set(MotionState) - ACTIVE_STATES)
  126  
  127  # States a request may start in: the outcome of validation, or a backend's first report.
  128  INITIAL_STATES = frozenset(set(MotionState) - {MotionState.TIMED_OUT})
  129  
  130  # Allowed state changes after a request's first state; terminal states have none.
  131  MOTION_TRANSITIONS: dict[MotionState, frozenset[MotionState]] = {
  132      MotionState.ACCEPTED: frozenset({
  133          MotionState.RUNNING, MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED,
  134      }),
  135      MotionState.RUNNING: frozenset({
  136          MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED,
  137      }),
  138      **{state: frozenset() for state in TERMINAL_STATES},
  139  }
  140  
  141  
  142  class InvalidMotionTransition(ValueError):
  143      """A lifecycle step the common state machine does not allow (Stage 20)."""
  144  
  145  
  146  def check_motion_transition(old: MotionState, new: MotionState) -> None:
  147      if new not in MOTION_TRANSITIONS[old]:
  148          raise InvalidMotionTransition(f"{old.value} -> {new.value} is not a valid motion transition")
  149  
  150  
  151  class MotionEvent(BaseModel):
  152      """One lifecycle step of a request."""
  153  
  154      state: MotionState
  155      at: float = Field(description="Unix epoch milliseconds")
  156      reason: str
  157  
  158  
  159  class MotionCheck(BaseModel):
  160      name: str
  161      # True = pass, False = fail, None = information only
  162      ok: Optional[bool]
  163      detail: str
  164      blocking: bool = False
  165  
  166  
  167  class MotionRequestRecord(CommandOutcome):
  168      """One motion request (``command`` = "motion_request").
  169  
  170      ``robot_id`` is the robot whose path handled it; ``request_id`` is always
  171      set (the client's, or a robot-scoped one from the backend). ``accepted`` is
  172      true when the request passed validation (state VALIDATED).
  173      """
  174  
  175      seq: int
  176      requested_at: float = Field(description="Unix epoch milliseconds")
  177      # When the robot's action authority took the request (None: it never did).
  178      started_at: Optional[float] = Field(None, description="Unix epoch milliseconds")
  179      # Last lifecycle change.
  180      updated_at: Optional[float] = Field(None, description="Unix epoch milliseconds")
  181      # When the request reached a terminal state (None while it has not).
  182      finished_at: Optional[float] = Field(None, description="Unix epoch milliseconds")
  183      action_id: str
  184      label: str
  185      category: str
  186      mode: MotionMode
  187      state: MotionState
  188      checks: list[MotionCheck]
  189      source: DataSource
  190      closure: Optional[float] = None
  191      # Who decided: "validation" (dry run, or refused by validation), "simulation" or "hardware".
  192      backend: str = "validation"
  193      # Whether the request reached physical hardware (never while physical execution is disabled).
  194      physical: bool = False
  195      # Lifecycle steps, oldest first.
  196      events: list[MotionEvent] = Field(default_factory=list)
  197  
  198      @model_validator(mode="after")
  199      def _lifecycle_is_consistent(self) -> "MotionRequestRecord":
  200          """Stage 20: a record is a valid walk of the state machine ending in its state."""
  201          if not self.events:
  202              return self
  203          if self.events[0].state not in INITIAL_STATES:
  204              raise InvalidMotionTransition(f"a request cannot start {self.events[0].state.value}")
  205          for old, new in zip(self.events, self.events[1:]):
  206              check_motion_transition(old.state, new.state)
  207          if self.events[-1].state != self.state:
  208              raise InvalidMotionTransition(f"last event {self.events[-1].state.value} is not the state {self.state.value}")
  209          if (self.state in TERMINAL_STATES) != (self.finished_at is not None):
  210              raise InvalidMotionTransition(f"{self.state.value}: finished_at must be set exactly for terminal states")
  211          if self.physical and self.backend != "hardware":
  212              raise InvalidMotionTransition("only the hardware backend reaches physical hardware")
  213          return self
  214  
  215  
  216  class ReportedActions(BaseModel):
  217      """What the robot itself reports it is doing (read-only telemetry, not a dashboard request)."""
  218  
  219      actions: list[str]
  220      received: bool
  221      stale: bool
  222      detail: str
  223  
  224  
  225  class MotionPrerequisite(BaseModel):
  226      """One condition a robot's action authority requires before it executes (e.g. an armed session)."""
  227  
  228      name: str
  229      # True met, False not met, None information only.
  230      ok: Optional[bool]
  231      detail: str
  232  
  233  
  234  class PhysicalPrerequisite(BaseModel):
  235      """One prerequisite of physical execution (Stage 22): met (True), not met (False) or unknown (None)."""
  236  
  237      key: str
  238      name: str
  239      ok: Optional[bool]
  240      detail: str = ""
  241  
  242  
  243  class PhysicalExecutionStatus(BaseModel):
  244      """Why physical execution is (not) allowed for one robot now (Stage 22). Separate facts, never one flag."""
  245  
  246      robot_id: RobotId
  247      # Software execution (dry run / simulate) is possible for this robot's motions.
  248      software_execution_ready: bool
  249      # A hardware backend to the robot's own action authority is configured.
  250      physical_backend_configured: bool
  251      # NOT_ACCEPTED until a hardware-acceptance stage (never toggled from the dashboard).
  252      hardware_acceptance: str
  253      physical_policy_enabled: bool
  254      physical_execution_allowed: bool
  255      prerequisites: list[PhysicalPrerequisite]
  256      # Unmet prerequisite keys, in policy order.
  257      reasons: list[str]
  258      detail: str
  259  
  260  
  261  class MotionStatusResponse(BaseModel):
  262      """GET /api/robots/{robot_id}/motions/status: motion lifecycle of one robot."""
  263  
  264      robot_id: RobotId
  265      server_time: float = Field(description="Unix epoch milliseconds")
  266      execution: MotionExecution
  267      # The latest dashboard request that has not reached a terminal state; None = no active motion.
  268      active: Optional[MotionRequestRecord] = None
  269      # The latest dashboard request (any state), None = none yet.
  270      last: Optional[MotionRequestRecord] = None
  271      # The robot's own activity report, None = the robot reports none.
  272      robot_reported: Optional[ReportedActions] = None
  273      # What the robot's action authority requires before it executes (empty: nothing reported).
  274      prerequisites: list[MotionPrerequisite] = Field(default_factory=list)
  275      # The physical execution policy for this robot now (Stage 22).
  276      physical: Optional[PhysicalExecutionStatus] = None
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral motion API models (Stage 16). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | A robot's motion path reports its catalog, validates requests and reports | Statement / continuation | Contributes A robot's motion path reports its catalog, validates requests and reports to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | what it knows about their lifecycle. Nothing here names a robot, an SDK or a | Statement / continuation | Contributes what it knows about their lifecycle. Nothing here names a robot, an SDK or a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | transport: robot-specific facts travel in ``extensions``. | Statement / continuation | Contributes transport: robot-specific facts travel in ``extensions``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from pydantic import BaseModel, Field, model_validator | Python import | from pydantic import BaseModel, Field, model_validator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.models.common import CommandOutcome, CommandRequestBase | Python import | from app.models.common import CommandOutcome, CommandRequestBase | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.models.status import CapabilityState, DataSource | Python import | from app.models.status import CapabilityState, DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | class MotionMode(str, Enum): | Class definition | Binds MotionMode with bases str, Enum. | Class body is evaluated when the definition is reached. | MotionMode |
| 21 | """What a request asks for (Stage 18). Never inferred from each other. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | ``dry_run``: validate only. ``simulate``: run through the robot's action | Statement / continuation | Contributes ``dry_run``: validate only. ``simulate``: run through the robot's action to the surrounding expression, declaration or configuration. | Interpreted in MotionMode; effects depend on adjacent lines. | Enclosing construct |
| 24 | authority in simulation; nothing reaches the robot. ``physical``: real | Statement / continuation | Contributes authority in simulation; nothing reaches the robot. ``physical``: real to the surrounding expression, declaration or configuration. | Interpreted in MotionMode; effects depend on adjacent lines. | Enclosing construct |
| 25 | robot motion; refused while physical execution is disabled. | Statement / continuation | Contributes robot motion; refused while physical execution is disabled. to the surrounding expression, declaration or configuration. | Interpreted in MotionMode; effects depend on adjacent lines. | Enclosing construct |
| 26 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MotionMode; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | DRY_RUN = "dry_run" | Assignment / annotation | Updates DRY_RUN from 'dry_run'. | Evaluated in MotionMode; state changes may affect later calls. | DRY_RUN |
| 29 | SIMULATE = "simulate" | Assignment / annotation | Updates SIMULATE from 'simulate'. | Evaluated in MotionMode; state changes may affect later calls. | SIMULATE |
| 30 | PHYSICAL = "physical" | Assignment / annotation | Updates PHYSICAL from 'physical'. | Evaluated in MotionMode; state changes may affect later calls. | PHYSICAL |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | class MotionActionModel(BaseModel): | Class definition | Binds MotionActionModel with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionActionModel |
| 34 | """One action of a robot's motion catalog.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | id: str | Assignment / annotation | Updates id from (annotation only). | Evaluated in MotionActionModel; state changes may affect later calls. | id |
| 37 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in MotionActionModel; state changes may affect later calls. | label |
| 38 | category: str | Assignment / annotation | Updates category from (annotation only). | Evaluated in MotionActionModel; state changes may affect later calls. | category |
| 39 | group: str | Assignment / annotation | Updates group from (annotation only). | Evaluated in MotionActionModel; state changes may affect later calls. | group |
| 40 | description: str | Assignment / annotation | Updates description from (annotation only). | Evaluated in MotionActionModel; state changes may affect later calls. | description |
| 41 | availability: CapabilityState | Assignment / annotation | Updates availability from (annotation only). | Evaluated in MotionActionModel; state changes may affect later calls. | availability |
| 42 | availability_detail: str | Assignment / annotation | Updates availability_detail from (annotation only). | Evaluated in MotionActionModel; state changes may affect later calls. | availability_detail |
| 43 | requirement: Optional[str] = None | Assignment / annotation | Updates requirement from None. | Evaluated in MotionActionModel; state changes may affect later calls. | requirement |
| 44 | hazard: Optional[str] = None | Assignment / annotation | Updates hazard from None. | Evaluated in MotionActionModel; state changes may affect later calls. | hazard |
| 45 | # Request parameter this action needs (e.g. "closure"), None when none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | param: Optional[str] = None | Assignment / annotation | Updates param from None. | Evaluated in MotionActionModel; state changes may affect later calls. | param |
| 47 | # Modes this action may be requested in now (Stage 18); dry run is always validation only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | modes: list[MotionMode] = Field(default_factory=lambda: [MotionMode.DRY_RUN]) | Assignment / annotation | Updates modes from Field(default_factory=lambda: [MotionMode.DRY_RUN]). | Evaluated in MotionActionModel; state changes may affect later calls. | modes |
| 49 | # Why a mode is not offered for this action (e.g. protected, not approved), None = no restriction. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | mode_detail: Optional[str] = None | Assignment / annotation | Updates mode_detail from None. | Evaluated in MotionActionModel; state changes may affect later calls. | mode_detail |
| 51 | # The robot's own hazard classification protects this action: dry run only until operator | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | # protection exists (Stage 19; reported on the Safety page, Stage 24). Never enabled from here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | protected: bool = False | Assignment / annotation | Updates protected from False. | Evaluated in MotionActionModel; state changes may affect later calls. | protected |
| 54 | # Robot-specific facts (e.g. Booster: t2_support, sdk_call, section). Optional, display only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in MotionActionModel; state changes may affect later calls. | extensions |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | class MotionCategory(BaseModel): | Class definition | Binds MotionCategory with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionCategory |
| 59 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in MotionCategory; state changes may affect later calls. | key |
| 60 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in MotionCategory; state changes may affect later calls. | label |
| 61 | total: int | Assignment / annotation | Updates total from (annotation only). | Evaluated in MotionCategory; state changes may affect later calls. | total |
| 62 | available: int | Assignment / annotation | Updates available from (annotation only). | Evaluated in MotionCategory; state changes may affect later calls. | available |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | class MotionExecution(BaseModel): | Class definition | Binds MotionExecution with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionExecution |
| 66 | """What a robot's motion path can do, as separate facts (never one flag). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | Whether the robot's runtime accepts commands now is the Stage 10 guard's | Statement / continuation | Contributes Whether the robot's runtime accepts commands now is the Stage 10 guard's to the surrounding expression, declaration or configuration. | Interpreted in MotionExecution; effects depend on adjacent lines. | Enclosing construct |
| 69 | answer (health ``runtime.commands_enabled``), not part of this. | Statement / continuation | Contributes answer (health ``runtime.commands_enabled``), not part of this. to the surrounding expression, declaration or configuration. | Interpreted in MotionExecution; effects depend on adjacent lines. | Enclosing construct |
| 70 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MotionExecution; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | # Requests can be validated (dry run): nothing is sent to the robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | dry_run: bool | Assignment / annotation | Updates dry_run from (annotation only). | Evaluated in MotionExecution; state changes may affect later calls. | dry_run |
| 74 | # A software path hands actions to the robot's own action authority. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | software_execution: bool | Assignment / annotation | Updates software_execution from (annotation only). | Evaluated in MotionExecution; state changes may affect later calls. | software_execution |
| 76 | # That authority can run actions in simulation (mode "simulate"): nothing reaches the robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | simulation: bool = False | Assignment / annotation | Updates simulation from False. | Evaluated in MotionExecution; state changes may affect later calls. | simulation |
| 78 | # A hardware adapter to the robot's own high-level command service is installed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | real_adapter: bool = False | Assignment / annotation | Updates real_adapter from False. | Evaluated in MotionExecution; state changes may affect later calls. | real_adapter |
| 80 | # Physical execution is enabled by policy. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | physical_execution: bool | Assignment / annotation | Updates physical_execution from (annotation only). | Evaluated in MotionExecution; state changes may affect later calls. | physical_execution |
| 82 | # An active action can be cancelled through that authority. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | cancel: bool | Assignment / annotation | Updates cancel from (annotation only). | Evaluated in MotionExecution; state changes may affect later calls. | cancel |
| 84 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in MotionExecution; state changes may affect later calls. | detail |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | class MotionCatalogResponse(BaseModel): | Class definition | Binds MotionCatalogResponse with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionCatalogResponse |
| 88 | # Robot the catalog belongs to (the catalog owner, Stage 05). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in MotionCatalogResponse; state changes may affect later calls. | robot_id |
| 90 | categories: list[MotionCategory] | Assignment / annotation | Updates categories from (annotation only). | Evaluated in MotionCatalogResponse; state changes may affect later calls. | categories |
| 91 | actions: list[MotionActionModel] | Assignment / annotation | Updates actions from (annotation only). | Evaluated in MotionCatalogResponse; state changes may affect later calls. | actions |
| 92 | execution: MotionExecution | Assignment / annotation | Updates execution from (annotation only). | Evaluated in MotionCatalogResponse; state changes may affect later calls. | execution |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | class MotionRequestBody(CommandRequestBase): | Class definition | Binds MotionRequestBody with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | MotionRequestBody |
| 96 | mode: MotionMode = MotionMode.DRY_RUN | Assignment / annotation | Updates mode from MotionMode.DRY_RUN. | Evaluated in MotionRequestBody; state changes may affect later calls. | mode |
| 97 | # Hand closure for actions with param "closure": 0 = open, 1 = closed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | closure: Optional[float] = None | Assignment / annotation | Updates closure from None. | Evaluated in MotionRequestBody; state changes may affect later calls. | closure |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | class MotionState(str, Enum): | Class definition | Binds MotionState with bases str, Enum. | Class body is evaluated when the definition is reached. | MotionState |
| 102 | """Lifecycle of one motion request: only states a robot path reports. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | Dry run: VALIDATED or REJECTED (validation is synchronous). Execution, | Statement / continuation | Contributes Dry run: VALIDATED or REJECTED (validation is synchronous). Execution, to the surrounding expression, declaration or configuration. | Interpreted in MotionState; effects depend on adjacent lines. | Enclosing construct |
| 105 | as the robot's action authority reports it: ACCEPTED, RUNNING, then | Statement / continuation | Contributes as the robot's action authority reports it: ACCEPTED, RUNNING, then to the surrounding expression, declaration or configuration. | Interpreted in MotionState; effects depend on adjacent lines. | Enclosing construct |
| 106 | COMPLETED / FAILED / TIMED_OUT; ACKNOWLEDGED when the robot confirms | Statement / continuation | Contributes COMPLETED / FAILED / TIMED_OUT; ACKNOWLEDGED when the robot confirms to the surrounding expression, declaration or configuration. | Interpreted in MotionState; effects depend on adjacent lines. | Enclosing construct |
| 107 | acceptance only (no completion is reported); REJECTED when refused; | Statement / continuation | Contributes acceptance only (no completion is reported); REJECTED when refused; to the surrounding expression, declaration or configuration. | Interpreted in MotionState; effects depend on adjacent lines. | Enclosing construct |
| 108 | UNCONFIRMED when the outcome is unknown (no response, contact lost, an | Statement / continuation | Contributes UNCONFIRMED when the outcome is unknown (no response, contact lost, an to the surrounding expression, declaration or configuration. | Interpreted in MotionState; effects depend on adjacent lines. | Enclosing construct |
| 109 | impossible report). There is no VALIDATING (synchronous) and no | Statement / continuation | Contributes impossible report). There is no VALIDATING (synchronous) and no to the surrounding expression, declaration or configuration. | Interpreted in MotionState; effects depend on adjacent lines. | Enclosing construct |
| 110 | CANCELLING / CANCELLED (no robot path has a cancel). | Statement / continuation | Contributes CANCELLING / CANCELLED (no robot path has a cancel). to the surrounding expression, declaration or configuration. | Interpreted in MotionState; effects depend on adjacent lines. | Enclosing construct |
| 111 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MotionState; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | VALIDATED = "VALIDATED" | Assignment / annotation | Updates VALIDATED from 'VALIDATED'. | Evaluated in MotionState; state changes may affect later calls. | VALIDATED |
| 114 | REJECTED = "REJECTED" | Assignment / annotation | Updates REJECTED from 'REJECTED'. | Evaluated in MotionState; state changes may affect later calls. | REJECTED |
| 115 | ACCEPTED = "ACCEPTED" | Assignment / annotation | Updates ACCEPTED from 'ACCEPTED'. | Evaluated in MotionState; state changes may affect later calls. | ACCEPTED |
| 116 | RUNNING = "RUNNING" | Assignment / annotation | Updates RUNNING from 'RUNNING'. | Evaluated in MotionState; state changes may affect later calls. | RUNNING |
| 117 | COMPLETED = "COMPLETED" | Assignment / annotation | Updates COMPLETED from 'COMPLETED'. | Evaluated in MotionState; state changes may affect later calls. | COMPLETED |
| 118 | ACKNOWLEDGED = "ACKNOWLEDGED" | Assignment / annotation | Updates ACKNOWLEDGED from 'ACKNOWLEDGED'. | Evaluated in MotionState; state changes may affect later calls. | ACKNOWLEDGED |
| 119 | FAILED = "FAILED" | Assignment / annotation | Updates FAILED from 'FAILED'. | Evaluated in MotionState; state changes may affect later calls. | FAILED |
| 120 | TIMED_OUT = "TIMED_OUT" | Assignment / annotation | Updates TIMED_OUT from 'TIMED_OUT'. | Evaluated in MotionState; state changes may affect later calls. | TIMED_OUT |
| 121 | UNCONFIRMED = "UNCONFIRMED" | Assignment / annotation | Updates UNCONFIRMED from 'UNCONFIRMED'. | Evaluated in MotionState; state changes may affect later calls. | UNCONFIRMED |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | ACTIVE_STATES = frozenset({MotionState.ACCEPTED, MotionState.RUNNING}) | Assignment / annotation | Updates ACTIVE_STATES from frozenset({MotionState.ACCEPTED, MotionState.RUNNING}). | Evaluated in module / file scope; state changes may affect later calls. | ACTIVE_STATES |
| 125 | TERMINAL_STATES = frozenset(set(MotionState) - ACTIVE_STATES) | Assignment / annotation | Updates TERMINAL_STATES from frozenset(set(MotionState) - ACTIVE_STATES). | Evaluated in module / file scope; state changes may affect later calls. | TERMINAL_STATES |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | # States a request may start in: the outcome of validation, or a backend's first report. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 128 | INITIAL_STATES = frozenset(set(MotionState) - {MotionState.TIMED_OUT}) | Assignment / annotation | Updates INITIAL_STATES from frozenset(set(MotionState) - {MotionState.TIMED_OUT}). | Evaluated in module / file scope; state changes may affect later calls. | INITIAL_STATES |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | # Allowed state changes after a request's first state; terminal states have none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 | MOTION_TRANSITIONS: dict[MotionState, frozenset[MotionState]] = { | Assignment / annotation | Updates MOTION_TRANSITIONS from {MotionState.ACCEPTED: frozenset({MotionState.RUNNING, MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED}), MotionState…. | Evaluated in module / file scope; state changes may affect later calls. | MOTION_TRANSITIONS |
| 132 | MotionState.ACCEPTED: frozenset({ | Function or method call | Applies frozenset to {MotionState.RUNNING, MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED}. | Runs when module / file scope reaches the expression. | frozenset |
| 133 | MotionState.RUNNING, MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED, | Statement / continuation | Contributes MotionState.RUNNING, MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | MotionState.RUNNING: frozenset({ | Function or method call | Applies frozenset to {MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED}. | Runs when module / file scope reaches the expression. | frozenset |
| 136 | MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED, | Statement / continuation | Contributes MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | **{state: frozenset() for state in TERMINAL_STATES}, | Function or method call | Applies frozenset to the configured arguments. | Runs when module / file scope reaches the expression. | frozenset |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | class InvalidMotionTransition(ValueError): | Class definition | Binds InvalidMotionTransition with bases ValueError. | Class body is evaluated when the definition is reached. | InvalidMotionTransition |
| 143 | """A lifecycle step the common state machine does not allow (Stage 20).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def check_motion_transition(old: MotionState, new: MotionState) -&gt; None: | Function definition | Binds check_motion_transition with arguments old: MotionState, new: MotionState . | Defines the callable during module or class initialization; body runs on invocation. | check_motion_transition |
| 147 | if new not in MOTION_TRANSITIONS[old]: | Conditional | Checks new not in MOTION_TRANSITIONS[old]. | Only the matching branch executes in check_motion_transition. | Branch body |
| 148 | raise InvalidMotionTransition(f"{old.value} -&gt; {new.value} is not a valid motion transition") | Exception | Raises InvalidMotionTransition(f'{old.value} -&gt; {new.value} is not a valid motion transition'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | class MotionEvent(BaseModel): | Class definition | Binds MotionEvent with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionEvent |
| 152 | """One lifecycle step of a request.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | state: MotionState | Assignment / annotation | Updates state from (annotation only). | Evaluated in MotionEvent; state changes may affect later calls. | state |
| 155 | at: float = Field(description="Unix epoch milliseconds") | Assignment / annotation | Updates at from Field(description='Unix epoch milliseconds'). | Evaluated in MotionEvent; state changes may affect later calls. | at |
| 156 | reason: str | Assignment / annotation | Updates reason from (annotation only). | Evaluated in MotionEvent; state changes may affect later calls. | reason |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | class MotionCheck(BaseModel): | Class definition | Binds MotionCheck with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionCheck |
| 160 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in MotionCheck; state changes may affect later calls. | name |
| 161 | # True = pass, False = fail, None = information only | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | ok: Optional[bool] | Assignment / annotation | Updates ok from (annotation only). | Evaluated in MotionCheck; state changes may affect later calls. | ok |
| 163 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in MotionCheck; state changes may affect later calls. | detail |
| 164 | blocking: bool = False | Assignment / annotation | Updates blocking from False. | Evaluated in MotionCheck; state changes may affect later calls. | blocking |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | class MotionRequestRecord(CommandOutcome): | Class definition | Binds MotionRequestRecord with bases CommandOutcome. | Class body is evaluated when the definition is reached. | MotionRequestRecord |
| 168 | """One motion request (``command`` = "motion_request"). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | ``robot_id`` is the robot whose path handled it; ``request_id`` is always | Statement / continuation | Contributes ``robot_id`` is the robot whose path handled it; ``request_id`` is always to the surrounding expression, declaration or configuration. | Interpreted in MotionRequestRecord; effects depend on adjacent lines. | Enclosing construct |
| 171 | set (the client's, or a robot-scoped one from the backend). ``accepted`` is | Statement / continuation | Contributes set (the client's, or a robot-scoped one from the backend). ``accepted`` is to the surrounding expression, declaration or configuration. | Interpreted in MotionRequestRecord; effects depend on adjacent lines. | Enclosing construct |
| 172 | true when the request passed validation (state VALIDATED). | Statement / continuation | Contributes true when the request passed validation (state VALIDATED). to the surrounding expression, declaration or configuration. | Interpreted in MotionRequestRecord; effects depend on adjacent lines. | Enclosing construct |
| 173 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MotionRequestRecord; effects depend on adjacent lines. | Enclosing construct |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | seq: int | Assignment / annotation | Updates seq from (annotation only). | Evaluated in MotionRequestRecord; state changes may affect later calls. | seq |
| 176 | requested_at: float = Field(description="Unix epoch milliseconds") | Assignment / annotation | Updates requested_at from Field(description='Unix epoch milliseconds'). | Evaluated in MotionRequestRecord; state changes may affect later calls. | requested_at |
| 177 | # When the robot's action authority took the request (None: it never did). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | started_at: Optional[float] = Field(None, description="Unix epoch milliseconds") | Assignment / annotation | Updates started_at from Field(None, description='Unix epoch milliseconds'). | Evaluated in MotionRequestRecord; state changes may affect later calls. | started_at |
| 179 | # Last lifecycle change. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | updated_at: Optional[float] = Field(None, description="Unix epoch milliseconds") | Assignment / annotation | Updates updated_at from Field(None, description='Unix epoch milliseconds'). | Evaluated in MotionRequestRecord; state changes may affect later calls. | updated_at |
| 181 | # When the request reached a terminal state (None while it has not). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | finished_at: Optional[float] = Field(None, description="Unix epoch milliseconds") | Assignment / annotation | Updates finished_at from Field(None, description='Unix epoch milliseconds'). | Evaluated in MotionRequestRecord; state changes may affect later calls. | finished_at |
| 183 | action_id: str | Assignment / annotation | Updates action_id from (annotation only). | Evaluated in MotionRequestRecord; state changes may affect later calls. | action_id |
| 184 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in MotionRequestRecord; state changes may affect later calls. | label |
| 185 | category: str | Assignment / annotation | Updates category from (annotation only). | Evaluated in MotionRequestRecord; state changes may affect later calls. | category |
| 186 | mode: MotionMode | Assignment / annotation | Updates mode from (annotation only). | Evaluated in MotionRequestRecord; state changes may affect later calls. | mode |
| 187 | state: MotionState | Assignment / annotation | Updates state from (annotation only). | Evaluated in MotionRequestRecord; state changes may affect later calls. | state |
| 188 | checks: list[MotionCheck] | Assignment / annotation | Updates checks from (annotation only). | Evaluated in MotionRequestRecord; state changes may affect later calls. | checks |
| 189 | source: DataSource | Assignment / annotation | Updates source from (annotation only). | Evaluated in MotionRequestRecord; state changes may affect later calls. | source |
| 190 | closure: Optional[float] = None | Assignment / annotation | Updates closure from None. | Evaluated in MotionRequestRecord; state changes may affect later calls. | closure |
| 191 | # Who decided: "validation" (dry run, or refused by validation), "simulation" or "hardware". | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | backend: str = "validation" | Assignment / annotation | Updates backend from 'validation'. | Evaluated in MotionRequestRecord; state changes may affect later calls. | backend |
| 193 | # Whether the request reached physical hardware (never while physical execution is disabled). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 194 | physical: bool = False | Assignment / annotation | Updates physical from False. | Evaluated in MotionRequestRecord; state changes may affect later calls. | physical |
| 195 | # Lifecycle steps, oldest first. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 196 | events: list[MotionEvent] = Field(default_factory=list) | Assignment / annotation | Updates events from Field(default_factory=list). | Evaluated in MotionRequestRecord; state changes may affect later calls. | events |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | @model_validator(mode="after") | Function or method call | Applies model_validator to the configured arguments. | Runs when MotionRequestRecord reaches the expression. | model_validator |
| 199 | def _lifecycle_is_consistent(self) -&gt; "MotionRequestRecord": | Function definition | Binds _lifecycle_is_consistent with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _lifecycle_is_consistent |
| 200 | """Stage 20: a record is a valid walk of the state machine ending in its state.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 201 | if not self.events: | Conditional | Checks not self.events. | Only the matching branch executes in MotionRequestRecord._lifecycle_is_consistent. | Branch body |
| 202 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 203 | if self.events[0].state not in INITIAL_STATES: | Conditional | Checks self.events[0].state not in INITIAL_STATES. | Only the matching branch executes in MotionRequestRecord._lifecycle_is_consistent. | Branch body |
| 204 | raise InvalidMotionTransition(f"a request cannot start {self.events[0].state.value}") | Exception | Raises InvalidMotionTransition(f'a request cannot start {self.events[0].state.value}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 205 | for old, new in zip(self.events, self.events[1:]): | Iteration | Binds (old, new) for members of zip(self.events, self.events[1:]). | Repeats the enclosed operations in MotionRequestRecord._lifecycle_is_consistent. | Loop body |
| 206 | check_motion_transition(old.state, new.state) | Function or method call | Applies check_motion_transition to old.state, new.state. | Runs when MotionRequestRecord._lifecycle_is_consistent reaches the expression. | check_motion_transition |
| 207 | if self.events[-1].state != self.state: | Conditional | Checks self.events[-1].state != self.state. | Only the matching branch executes in MotionRequestRecord._lifecycle_is_consistent. | Branch body |
| 208 | raise InvalidMotionTransition(f"last event {self.events[-1].state.value} is not the state {self.state.value}") | Exception | Raises InvalidMotionTransition(f'last event {self.events[-1].state.value} is not the state {self.state.value}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 209 | if (self.state in TERMINAL_STATES) != (self.finished_at is not None): | Conditional | Checks (self.state in TERMINAL_STATES) != (self.finished_at is not None). | Only the matching branch executes in MotionRequestRecord._lifecycle_is_consistent. | Branch body |
| 210 | raise InvalidMotionTransition(f"{self.state.value}: finished_at must be set exactly for terminal states") | Exception | Raises InvalidMotionTransition(f'{self.state.value}: finished_at must be set exactly for terminal states'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 211 | if self.physical and self.backend != "hardware": | Conditional | Checks self.physical and self.backend != 'hardware'. | Only the matching branch executes in MotionRequestRecord._lifecycle_is_consistent. | Branch body |
| 212 | raise InvalidMotionTransition("only the hardware backend reaches physical hardware") | Exception | Raises InvalidMotionTransition('only the hardware backend reaches physical hardware'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 213 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | class ReportedActions(BaseModel): | Class definition | Binds ReportedActions with bases BaseModel. | Class body is evaluated when the definition is reached. | ReportedActions |
| 217 | """What the robot itself reports it is doing (read-only telemetry, not a dashboard request).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | actions: list[str] | Assignment / annotation | Updates actions from (annotation only). | Evaluated in ReportedActions; state changes may affect later calls. | actions |
| 220 | received: bool | Assignment / annotation | Updates received from (annotation only). | Evaluated in ReportedActions; state changes may affect later calls. | received |
| 221 | stale: bool | Assignment / annotation | Updates stale from (annotation only). | Evaluated in ReportedActions; state changes may affect later calls. | stale |
| 222 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in ReportedActions; state changes may affect later calls. | detail |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | class MotionPrerequisite(BaseModel): | Class definition | Binds MotionPrerequisite with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionPrerequisite |
| 226 | """One condition a robot's action authority requires before it executes (e.g. an armed session).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in MotionPrerequisite; state changes may affect later calls. | name |
| 229 | # True met, False not met, None information only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 230 | ok: Optional[bool] | Assignment / annotation | Updates ok from (annotation only). | Evaluated in MotionPrerequisite; state changes may affect later calls. | ok |
| 231 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in MotionPrerequisite; state changes may affect later calls. | detail |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | class PhysicalPrerequisite(BaseModel): | Class definition | Binds PhysicalPrerequisite with bases BaseModel. | Class body is evaluated when the definition is reached. | PhysicalPrerequisite |
| 235 | """One prerequisite of physical execution (Stage 22): met (True), not met (False) or unknown (None).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in PhysicalPrerequisite; state changes may affect later calls. | key |
| 238 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in PhysicalPrerequisite; state changes may affect later calls. | name |
| 239 | ok: Optional[bool] | Assignment / annotation | Updates ok from (annotation only). | Evaluated in PhysicalPrerequisite; state changes may affect later calls. | ok |
| 240 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in PhysicalPrerequisite; state changes may affect later calls. | detail |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | class PhysicalExecutionStatus(BaseModel): | Class definition | Binds PhysicalExecutionStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | PhysicalExecutionStatus |
| 244 | """Why physical execution is (not) allowed for one robot now (Stage 22). Separate facts, never one flag.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | robot_id |
| 247 | # Software execution (dry run / simulate) is possible for this robot's motions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | software_execution_ready: bool | Assignment / annotation | Updates software_execution_ready from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | software_execution_ready |
| 249 | # A hardware backend to the robot's own action authority is configured. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | physical_backend_configured: bool | Assignment / annotation | Updates physical_backend_configured from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | physical_backend_configured |
| 251 | # NOT_ACCEPTED until a hardware-acceptance stage (never toggled from the dashboard). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | hardware_acceptance: str | Assignment / annotation | Updates hardware_acceptance from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | hardware_acceptance |
| 253 | physical_policy_enabled: bool | Assignment / annotation | Updates physical_policy_enabled from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | physical_policy_enabled |
| 254 | physical_execution_allowed: bool | Assignment / annotation | Updates physical_execution_allowed from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | physical_execution_allowed |
| 255 | prerequisites: list[PhysicalPrerequisite] | Assignment / annotation | Updates prerequisites from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | prerequisites |
| 256 | # Unmet prerequisite keys, in policy order. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 257 | reasons: list[str] | Assignment / annotation | Updates reasons from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | reasons |
| 258 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in PhysicalExecutionStatus; state changes may affect later calls. | detail |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | class MotionStatusResponse(BaseModel): | Class definition | Binds MotionStatusResponse with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionStatusResponse |
| 262 | """GET /api/robots/{robot_id}/motions/status: motion lifecycle of one robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in MotionStatusResponse; state changes may affect later calls. | robot_id |
| 265 | server_time: float = Field(description="Unix epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Unix epoch milliseconds'). | Evaluated in MotionStatusResponse; state changes may affect later calls. | server_time |
| 266 | execution: MotionExecution | Assignment / annotation | Updates execution from (annotation only). | Evaluated in MotionStatusResponse; state changes may affect later calls. | execution |
| 267 | # The latest dashboard request that has not reached a terminal state; None = no active motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 268 | active: Optional[MotionRequestRecord] = None | Assignment / annotation | Updates active from None. | Evaluated in MotionStatusResponse; state changes may affect later calls. | active |
| 269 | # The latest dashboard request (any state), None = none yet. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 | last: Optional[MotionRequestRecord] = None | Assignment / annotation | Updates last from None. | Evaluated in MotionStatusResponse; state changes may affect later calls. | last |
| 271 | # The robot's own activity report, None = the robot reports none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | robot_reported: Optional[ReportedActions] = None | Assignment / annotation | Updates robot_reported from None. | Evaluated in MotionStatusResponse; state changes may affect later calls. | robot_reported |
| 273 | # What the robot's action authority requires before it executes (empty: nothing reported). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 274 | prerequisites: list[MotionPrerequisite] = Field(default_factory=list) | Assignment / annotation | Updates prerequisites from Field(default_factory=list). | Evaluated in MotionStatusResponse; state changes may affect later calls. | prerequisites |
| 275 | # The physical execution policy for this robot now (Stage 22). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 | physical: Optional[PhysicalExecutionStatus] = None | Assignment / annotation | Updates physical from None. | Evaluated in MotionStatusResponse; state changes may affect later calls. | physical |

<a id="f-2e5efa3e558c27"></a>

#### 10.272 Booster_T2/dashboard/backend/app/models/navigation.py

- Package and format — · python · dashboard Python service. 179 lines.
- Role Robot-neutral navigation state and commands (Stage 26)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/models/ai_tasks.py](#f-16e891cef7e7ab), [Booster_T2/dashboard/backend/app/models/manipulation.py](#f-acaae012c00999), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c).
- Definitions Pose L31, MapInfo L48, LocalizationInfo L55, PathInfo L61, NavigationSection L67, MapSection L71, LocalizationSection L75, PoseSection L79, PathSection L83, NavigationState L93, NavigationGoalState L104, NavigationGoalRequest L114, NavigationCancelRequest L123, NavigationGoalRecord L130, NavigationCommand L145, NavigationCommands L153, NavigationSnapshot L159, _finite L42, sections L178.

**Original source with line numbers**

```python
    1  """Robot-neutral navigation state and commands (Stage 26).
    2  
    3  Read: ``GET /api/robots/{robot_id}/navigation``: map, localization, pose,
    4  path (each a Stage 23 ``DataGroup``), the current goal, the navigation state,
    5  and which navigation commands the robot's own navigation interface offers.
    6  
    7  Commands: ``POST /api/robots/{robot_id}/navigation/goal`` and ``/cancel``,
    8  explicit robot id only, through the Stage 21 command guard and, for physical
    9  goals, the Stage 22 physical execution policy, to the robot's navigation
   10  path. The dashboard has no planner, localization, path follower or velocity
   11  controller: a robot without a navigation interface refuses every navigation
   12  command (capability unsupported) and its "stop" is not the teleop STOP.
   13  """
   14  
   15  from __future__ import annotations
   16  
   17  import math
   18  from enum import Enum
   19  from typing import Literal, Optional
   20  
   21  from pydantic import BaseModel, Field, field_validator
   22  
   23  from app.models.common import CommandRequestBase
   24  from app.models.motions import MotionMode
   25  from app.models.robots import CapabilitySupport, RobotId
   26  from app.models.sensors import DataGroup, SensorOrigin, SensorSource
   27  
   28  NavigationKey = Literal["map", "localization", "pose", "path"]
   29  
   30  
   31  class Pose(BaseModel):
   32      """A planar pose in a named frame (robot-neutral; no ROS names required)."""
   33  
   34      frame: str = Field(min_length=1, max_length=64)
   35      x: float
   36      y: float
   37      z: Optional[float] = None
   38      yaw: Optional[float] = Field(None, description="radians")
   39  
   40      @field_validator("x", "y", "z", "yaw")
   41      @classmethod
   42      def _finite(cls, value: Optional[float]) -> Optional[float]:
   43          if value is not None and not math.isfinite(value):
   44              raise ValueError("pose values must be finite")
   45          return value
   46  
   47  
   48  class MapInfo(BaseModel):
   49      frame: str
   50      width_m: Optional[float] = None
   51      height_m: Optional[float] = None
   52      resolution_m: Optional[float] = None
   53  
   54  
   55  class LocalizationInfo(BaseModel):
   56      frame: str
   57      # Robot-reported quality / covariance summary, if any.
   58      quality: Optional[str] = None
   59  
   60  
   61  class PathInfo(BaseModel):
   62      frame: str
   63      waypoints: int = 0
   64      length_m: Optional[float] = None
   65  
   66  
   67  class NavigationSection(DataGroup):
   68      key: NavigationKey
   69  
   70  
   71  class MapSection(NavigationSection):
   72      values: Optional[MapInfo] = None
   73  
   74  
   75  class LocalizationSection(NavigationSection):
   76      values: Optional[LocalizationInfo] = None
   77  
   78  
   79  class PoseSection(NavigationSection):
   80      values: Optional[Pose] = None
   81  
   82  
   83  class PathSection(NavigationSection):
   84      values: Optional[PathInfo] = None
   85  
   86  
   87  SECTION_LABELS = {"map": "Map", "localization": "Localization", "pose": "Pose", "path": "Path"}
   88  SECTION_MODELS: dict[str, type[NavigationSection]] = {
   89      "map": MapSection, "localization": LocalizationSection, "pose": PoseSection, "path": PathSection,
   90  }
   91  
   92  
   93  class NavigationState(str, Enum):
   94      UNSUPPORTED = "UNSUPPORTED"  # the robot has no navigation interface
   95      UNAVAILABLE = "UNAVAILABLE"  # it has one, not reachable now
   96      IDLE = "IDLE"
   97      ACTIVE = "ACTIVE"  # a goal is being pursued by the robot's navigation
   98      SUCCEEDED = "SUCCEEDED"
   99      CANCELED = "CANCELED"
  100      FAILED = "FAILED"
  101      UNKNOWN = "UNKNOWN"
  102  
  103  
  104  class NavigationGoalState(str, Enum):
  105      VALIDATED = "VALIDATED"  # dry run: checked, nothing sent
  106      ACCEPTED = "ACCEPTED"  # the robot's navigation accepted it
  107      ACTIVE = "ACTIVE"
  108      SUCCEEDED = "SUCCEEDED"
  109      CANCELED = "CANCELED"
  110      FAILED = "FAILED"
  111      REJECTED = "REJECTED"
  112  
  113  
  114  class NavigationGoalRequest(CommandRequestBase):
  115      """A goal for one explicitly named robot (the robot is in the URL, never ``active``)."""
  116  
  117      model_config = {"extra": "forbid"}
  118  
  119      pose: Pose
  120      mode: MotionMode = MotionMode.DRY_RUN
  121  
  122  
  123  class NavigationCancelRequest(CommandRequestBase):
  124      model_config = {"extra": "forbid"}
  125  
  126      # The goal to cancel; None = the robot's current goal.
  127      goal_id: Optional[str] = Field(None, min_length=1, max_length=64)
  128  
  129  
  130  class NavigationGoalRecord(BaseModel):
  131      # Robot whose navigation handled the goal; a goal is never moved to another robot.
  132      robot_id: RobotId
  133      goal_id: str
  134      request_id: Optional[str] = None
  135      mode: MotionMode
  136      pose: Pose
  137      state: NavigationGoalState
  138      requested_at: float = Field(description="Epoch milliseconds")
  139      updated_at: float = Field(description="Epoch milliseconds")
  140      detail: str = ""
  141      # Which backend handled it ("validation", "simulation", or the robot's interface).
  142      backend: str
  143  
  144  
  145  class NavigationCommand(BaseModel):
  146      """Whether the robot's navigation interface offers a command, and in which modes."""
  147  
  148      supported: bool
  149      modes: list[MotionMode] = Field(default_factory=list)
  150      detail: str
  151  
  152  
  153  class NavigationCommands(BaseModel):
  154      goal: NavigationCommand
  155      # Navigation stop = cancel of the robot's navigation goal; never the teleop STOP.
  156      cancel: NavigationCommand
  157  
  158  
  159  class NavigationSnapshot(BaseModel):
  160      # Robot whose navigation this is (source identity, never the active selection).
  161      robot_id: RobotId
  162      server_time: float = Field(description="Epoch milliseconds")
  163      capability: CapabilitySupport
  164      supported: bool
  165      available: bool
  166      state: NavigationState
  167      origin: SensorOrigin
  168      reason: str = ""
  169      map: MapSection
  170      localization: LocalizationSection
  171      pose: PoseSection
  172      path: PathSection
  173      goal: Optional[NavigationGoalRecord] = None
  174      commands: NavigationCommands
  175      sources: list[SensorSource] = Field(default_factory=list)
  176      extensions: dict[str, object] = Field(default_factory=dict)
  177  
  178      def sections(self) -> list[NavigationSection]:
  179          return [getattr(self, key) for key in SECTION_MODELS]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral navigation state and commands (Stage 26). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Read: ``GET /api/robots/{robot_id}/navigation``: map, localization, pose, | Statement / continuation | Contributes Read: ``GET /api/robots/{robot_id}/navigation``: map, localization, pose, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | path (each a Stage 23 ``DataGroup``), the current goal, the navigation state, | Statement / continuation | Contributes path (each a Stage 23 ``DataGroup``), the current goal, the navigation state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | and which navigation commands the robot's own navigation interface offers. | Statement / continuation | Contributes and which navigation commands the robot's own navigation interface offers. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Commands: ``POST /api/robots/{robot_id}/navigation/goal`` and ``/cancel``, | Statement / continuation | Contributes Commands: ``POST /api/robots/{robot_id}/navigation/goal`` and ``/cancel``, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | explicit robot id only, through the Stage 21 command guard and, for physical | Statement / continuation | Contributes explicit robot id only, through the Stage 21 command guard and, for physical to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | goals, the Stage 22 physical execution policy, to the robot's navigation | Statement / continuation | Contributes goals, the Stage 22 physical execution policy, to the robot's navigation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | path. The dashboard has no planner, localization, path follower or velocity | Statement / continuation | Contributes path. The dashboard has no planner, localization, path follower or velocity to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | controller: a robot without a navigation interface refuses every navigation | Statement / continuation | Contributes controller: a robot without a navigation interface refuses every navigation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | command (capability unsupported) and its "stop" is not the teleop STOP. | Statement / continuation | Contributes command (capability unsupported) and its "stop" is not the teleop STOP. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from typing import Literal, Optional | Python import | from typing import Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from pydantic import BaseModel, Field, field_validator | Python import | from pydantic import BaseModel, Field, field_validator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from app.models.common import CommandRequestBase | Python import | from app.models.common import CommandRequestBase | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.motions import MotionMode | Python import | from app.models.motions import MotionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.models.robots import CapabilitySupport, RobotId | Python import | from app.models.robots import CapabilitySupport, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.sensors import DataGroup, SensorOrigin, SensorSource | Python import | from app.models.sensors import DataGroup, SensorOrigin, SensorSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | NavigationKey = Literal["map", "localization", "pose", "path"] | Assignment / annotation | Updates NavigationKey from Literal['map', 'localization', 'pose', 'path']. | Evaluated in module / file scope; state changes may affect later calls. | NavigationKey |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | class Pose(BaseModel): | Class definition | Binds Pose with bases BaseModel. | Class body is evaluated when the definition is reached. | Pose |
| 32 | """A planar pose in a named frame (robot-neutral; no ROS names required).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | frame: str = Field(min_length=1, max_length=64) | Assignment / annotation | Updates frame from Field(min_length=1, max_length=64). | Evaluated in Pose; state changes may affect later calls. | frame |
| 35 | x: float | Assignment / annotation | Updates x from (annotation only). | Evaluated in Pose; state changes may affect later calls. | x |
| 36 | y: float | Assignment / annotation | Updates y from (annotation only). | Evaluated in Pose; state changes may affect later calls. | y |
| 37 | z: Optional[float] = None | Assignment / annotation | Updates z from None. | Evaluated in Pose; state changes may affect later calls. | z |
| 38 | yaw: Optional[float] = Field(None, description="radians") | Assignment / annotation | Updates yaw from Field(None, description='radians'). | Evaluated in Pose; state changes may affect later calls. | yaw |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | @field_validator("x", "y", "z", "yaw") | Function or method call | Applies field_validator to 'x', 'y', 'z', 'yaw'. | Runs when Pose reaches the expression. | field_validator |
| 41 | @classmethod | Statement / continuation | Contributes @classmethod to the surrounding expression, declaration or configuration. | Interpreted in Pose; effects depend on adjacent lines. | Enclosing construct |
| 42 | def _finite(cls, value: Optional[float]) -&gt; Optional[float]: | Function definition | Binds _finite with arguments cls, value: Optional[float] . | Defines the callable during module or class initialization; body runs on invocation. | _finite |
| 43 | if value is not None and not math.isfinite(value): | Conditional | Checks value is not None and (not math.isfinite(value)). | Only the matching branch executes in Pose._finite. | Branch body |
| 44 | raise ValueError("pose values must be finite") | Exception | Raises ValueError('pose values must be finite'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 45 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | class MapInfo(BaseModel): | Class definition | Binds MapInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | MapInfo |
| 49 | frame: str | Assignment / annotation | Updates frame from (annotation only). | Evaluated in MapInfo; state changes may affect later calls. | frame |
| 50 | width_m: Optional[float] = None | Assignment / annotation | Updates width_m from None. | Evaluated in MapInfo; state changes may affect later calls. | width_m |
| 51 | height_m: Optional[float] = None | Assignment / annotation | Updates height_m from None. | Evaluated in MapInfo; state changes may affect later calls. | height_m |
| 52 | resolution_m: Optional[float] = None | Assignment / annotation | Updates resolution_m from None. | Evaluated in MapInfo; state changes may affect later calls. | resolution_m |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | class LocalizationInfo(BaseModel): | Class definition | Binds LocalizationInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | LocalizationInfo |
| 56 | frame: str | Assignment / annotation | Updates frame from (annotation only). | Evaluated in LocalizationInfo; state changes may affect later calls. | frame |
| 57 | # Robot-reported quality / covariance summary, if any. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | quality: Optional[str] = None | Assignment / annotation | Updates quality from None. | Evaluated in LocalizationInfo; state changes may affect later calls. | quality |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | class PathInfo(BaseModel): | Class definition | Binds PathInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | PathInfo |
| 62 | frame: str | Assignment / annotation | Updates frame from (annotation only). | Evaluated in PathInfo; state changes may affect later calls. | frame |
| 63 | waypoints: int = 0 | Assignment / annotation | Updates waypoints from 0. | Evaluated in PathInfo; state changes may affect later calls. | waypoints |
| 64 | length_m: Optional[float] = None | Assignment / annotation | Updates length_m from None. | Evaluated in PathInfo; state changes may affect later calls. | length_m |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | class NavigationSection(DataGroup): | Class definition | Binds NavigationSection with bases DataGroup. | Class body is evaluated when the definition is reached. | NavigationSection |
| 68 | key: NavigationKey | Assignment / annotation | Updates key from (annotation only). | Evaluated in NavigationSection; state changes may affect later calls. | key |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | class MapSection(NavigationSection): | Class definition | Binds MapSection with bases NavigationSection. | Class body is evaluated when the definition is reached. | MapSection |
| 72 | values: Optional[MapInfo] = None | Assignment / annotation | Updates values from None. | Evaluated in MapSection; state changes may affect later calls. | values |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | class LocalizationSection(NavigationSection): | Class definition | Binds LocalizationSection with bases NavigationSection. | Class body is evaluated when the definition is reached. | LocalizationSection |
| 76 | values: Optional[LocalizationInfo] = None | Assignment / annotation | Updates values from None. | Evaluated in LocalizationSection; state changes may affect later calls. | values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | class PoseSection(NavigationSection): | Class definition | Binds PoseSection with bases NavigationSection. | Class body is evaluated when the definition is reached. | PoseSection |
| 80 | values: Optional[Pose] = None | Assignment / annotation | Updates values from None. | Evaluated in PoseSection; state changes may affect later calls. | values |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | class PathSection(NavigationSection): | Class definition | Binds PathSection with bases NavigationSection. | Class body is evaluated when the definition is reached. | PathSection |
| 84 | values: Optional[PathInfo] = None | Assignment / annotation | Updates values from None. | Evaluated in PathSection; state changes may affect later calls. | values |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | SECTION_LABELS = {"map": "Map", "localization": "Localization", "pose": "Pose", "path": "Path"} | Assignment / annotation | Updates SECTION_LABELS from {'map': 'Map', 'localization': 'Localization', 'pose': 'Pose', 'path': 'Path'}. | Evaluated in module / file scope; state changes may affect later calls. | SECTION_LABELS |
| 88 | SECTION_MODELS: dict[str, type[NavigationSection]] = { | Assignment / annotation | Updates SECTION_MODELS from {'map': MapSection, 'localization': LocalizationSection, 'pose': PoseSection, 'path': PathSection}. | Evaluated in module / file scope; state changes may affect later calls. | SECTION_MODELS |
| 89 | "map": MapSection, "localization": LocalizationSection, "pose": PoseSection, "path": PathSection, | Statement / continuation | Contributes "map": MapSection, "localization": LocalizationSection, "pose": PoseSection, "path": PathSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | class NavigationState(str, Enum): | Class definition | Binds NavigationState with bases str, Enum. | Class body is evaluated when the definition is reached. | NavigationState |
| 94 | UNSUPPORTED = "UNSUPPORTED"  # the robot has no navigation interface | Assignment / annotation | Updates UNSUPPORTED from 'UNSUPPORTED'. | Evaluated in NavigationState; state changes may affect later calls. | UNSUPPORTED |
| 95 | UNAVAILABLE = "UNAVAILABLE"  # it has one, not reachable now | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in NavigationState; state changes may affect later calls. | UNAVAILABLE |
| 96 | IDLE = "IDLE" | Assignment / annotation | Updates IDLE from 'IDLE'. | Evaluated in NavigationState; state changes may affect later calls. | IDLE |
| 97 | ACTIVE = "ACTIVE"  # a goal is being pursued by the robot's navigation | Assignment / annotation | Updates ACTIVE from 'ACTIVE'. | Evaluated in NavigationState; state changes may affect later calls. | ACTIVE |
| 98 | SUCCEEDED = "SUCCEEDED" | Assignment / annotation | Updates SUCCEEDED from 'SUCCEEDED'. | Evaluated in NavigationState; state changes may affect later calls. | SUCCEEDED |
| 99 | CANCELED = "CANCELED" | Assignment / annotation | Updates CANCELED from 'CANCELED'. | Evaluated in NavigationState; state changes may affect later calls. | CANCELED |
| 100 | FAILED = "FAILED" | Assignment / annotation | Updates FAILED from 'FAILED'. | Evaluated in NavigationState; state changes may affect later calls. | FAILED |
| 101 | UNKNOWN = "UNKNOWN" | Assignment / annotation | Updates UNKNOWN from 'UNKNOWN'. | Evaluated in NavigationState; state changes may affect later calls. | UNKNOWN |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | class NavigationGoalState(str, Enum): | Class definition | Binds NavigationGoalState with bases str, Enum. | Class body is evaluated when the definition is reached. | NavigationGoalState |
| 105 | VALIDATED = "VALIDATED"  # dry run: checked, nothing sent | Assignment / annotation | Updates VALIDATED from 'VALIDATED'. | Evaluated in NavigationGoalState; state changes may affect later calls. | VALIDATED |
| 106 | ACCEPTED = "ACCEPTED"  # the robot's navigation accepted it | Assignment / annotation | Updates ACCEPTED from 'ACCEPTED'. | Evaluated in NavigationGoalState; state changes may affect later calls. | ACCEPTED |
| 107 | ACTIVE = "ACTIVE" | Assignment / annotation | Updates ACTIVE from 'ACTIVE'. | Evaluated in NavigationGoalState; state changes may affect later calls. | ACTIVE |
| 108 | SUCCEEDED = "SUCCEEDED" | Assignment / annotation | Updates SUCCEEDED from 'SUCCEEDED'. | Evaluated in NavigationGoalState; state changes may affect later calls. | SUCCEEDED |
| 109 | CANCELED = "CANCELED" | Assignment / annotation | Updates CANCELED from 'CANCELED'. | Evaluated in NavigationGoalState; state changes may affect later calls. | CANCELED |
| 110 | FAILED = "FAILED" | Assignment / annotation | Updates FAILED from 'FAILED'. | Evaluated in NavigationGoalState; state changes may affect later calls. | FAILED |
| 111 | REJECTED = "REJECTED" | Assignment / annotation | Updates REJECTED from 'REJECTED'. | Evaluated in NavigationGoalState; state changes may affect later calls. | REJECTED |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | class NavigationGoalRequest(CommandRequestBase): | Class definition | Binds NavigationGoalRequest with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | NavigationGoalRequest |
| 115 | """A goal for one explicitly named robot (the robot is in the URL, never ``active``).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in NavigationGoalRequest; state changes may affect later calls. | model_config |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | pose: Pose | Assignment / annotation | Updates pose from (annotation only). | Evaluated in NavigationGoalRequest; state changes may affect later calls. | pose |
| 120 | mode: MotionMode = MotionMode.DRY_RUN | Assignment / annotation | Updates mode from MotionMode.DRY_RUN. | Evaluated in NavigationGoalRequest; state changes may affect later calls. | mode |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | class NavigationCancelRequest(CommandRequestBase): | Class definition | Binds NavigationCancelRequest with bases CommandRequestBase. | Class body is evaluated when the definition is reached. | NavigationCancelRequest |
| 124 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in NavigationCancelRequest; state changes may affect later calls. | model_config |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | # The goal to cancel; None = the robot's current goal. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | goal_id: Optional[str] = Field(None, min_length=1, max_length=64) | Assignment / annotation | Updates goal_id from Field(None, min_length=1, max_length=64). | Evaluated in NavigationCancelRequest; state changes may affect later calls. | goal_id |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | class NavigationGoalRecord(BaseModel): | Class definition | Binds NavigationGoalRecord with bases BaseModel. | Class body is evaluated when the definition is reached. | NavigationGoalRecord |
| 131 | # Robot whose navigation handled the goal; a goal is never moved to another robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in NavigationGoalRecord; state changes may affect later calls. | robot_id |
| 133 | goal_id: str | Assignment / annotation | Updates goal_id from (annotation only). | Evaluated in NavigationGoalRecord; state changes may affect later calls. | goal_id |
| 134 | request_id: Optional[str] = None | Assignment / annotation | Updates request_id from None. | Evaluated in NavigationGoalRecord; state changes may affect later calls. | request_id |
| 135 | mode: MotionMode | Assignment / annotation | Updates mode from (annotation only). | Evaluated in NavigationGoalRecord; state changes may affect later calls. | mode |
| 136 | pose: Pose | Assignment / annotation | Updates pose from (annotation only). | Evaluated in NavigationGoalRecord; state changes may affect later calls. | pose |
| 137 | state: NavigationGoalState | Assignment / annotation | Updates state from (annotation only). | Evaluated in NavigationGoalRecord; state changes may affect later calls. | state |
| 138 | requested_at: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates requested_at from Field(description='Epoch milliseconds'). | Evaluated in NavigationGoalRecord; state changes may affect later calls. | requested_at |
| 139 | updated_at: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates updated_at from Field(description='Epoch milliseconds'). | Evaluated in NavigationGoalRecord; state changes may affect later calls. | updated_at |
| 140 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in NavigationGoalRecord; state changes may affect later calls. | detail |
| 141 | # Which backend handled it ("validation", "simulation", or the robot's interface). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | backend: str | Assignment / annotation | Updates backend from (annotation only). | Evaluated in NavigationGoalRecord; state changes may affect later calls. | backend |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | class NavigationCommand(BaseModel): | Class definition | Binds NavigationCommand with bases BaseModel. | Class body is evaluated when the definition is reached. | NavigationCommand |
| 146 | """Whether the robot's navigation interface offers a command, and in which modes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | supported: bool | Assignment / annotation | Updates supported from (annotation only). | Evaluated in NavigationCommand; state changes may affect later calls. | supported |
| 149 | modes: list[MotionMode] = Field(default_factory=list) | Assignment / annotation | Updates modes from Field(default_factory=list). | Evaluated in NavigationCommand; state changes may affect later calls. | modes |
| 150 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in NavigationCommand; state changes may affect later calls. | detail |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | class NavigationCommands(BaseModel): | Class definition | Binds NavigationCommands with bases BaseModel. | Class body is evaluated when the definition is reached. | NavigationCommands |
| 154 | goal: NavigationCommand | Assignment / annotation | Updates goal from (annotation only). | Evaluated in NavigationCommands; state changes may affect later calls. | goal |
| 155 | # Navigation stop = cancel of the robot's navigation goal; never the teleop STOP. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | cancel: NavigationCommand | Assignment / annotation | Updates cancel from (annotation only). | Evaluated in NavigationCommands; state changes may affect later calls. | cancel |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | class NavigationSnapshot(BaseModel): | Class definition | Binds NavigationSnapshot with bases BaseModel. | Class body is evaluated when the definition is reached. | NavigationSnapshot |
| 160 | # Robot whose navigation this is (source identity, never the active selection). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | robot_id |
| 162 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in NavigationSnapshot; state changes may affect later calls. | server_time |
| 163 | capability: CapabilitySupport | Assignment / annotation | Updates capability from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | capability |
| 164 | supported: bool | Assignment / annotation | Updates supported from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | supported |
| 165 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | available |
| 166 | state: NavigationState | Assignment / annotation | Updates state from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | state |
| 167 | origin: SensorOrigin | Assignment / annotation | Updates origin from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | origin |
| 168 | reason: str = "" | Assignment / annotation | Updates reason from ''. | Evaluated in NavigationSnapshot; state changes may affect later calls. | reason |
| 169 | map: MapSection | Assignment / annotation | Updates map from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | map |
| 170 | localization: LocalizationSection | Assignment / annotation | Updates localization from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | localization |
| 171 | pose: PoseSection | Assignment / annotation | Updates pose from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | pose |
| 172 | path: PathSection | Assignment / annotation | Updates path from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | path |
| 173 | goal: Optional[NavigationGoalRecord] = None | Assignment / annotation | Updates goal from None. | Evaluated in NavigationSnapshot; state changes may affect later calls. | goal |
| 174 | commands: NavigationCommands | Assignment / annotation | Updates commands from (annotation only). | Evaluated in NavigationSnapshot; state changes may affect later calls. | commands |
| 175 | sources: list[SensorSource] = Field(default_factory=list) | Assignment / annotation | Updates sources from Field(default_factory=list). | Evaluated in NavigationSnapshot; state changes may affect later calls. | sources |
| 176 | extensions: dict[str, object] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in NavigationSnapshot; state changes may affect later calls. | extensions |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | def sections(self) -&gt; list[NavigationSection]: | Function definition | Binds sections with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sections |
| 179 | return [getattr(self, key) for key in SECTION_MODELS] | Return | Exits with [getattr(self, key) for key in SECTION_MODELS]. | Control and any result return to the caller. | Caller |

<a id="f-a79f79f80fa5cc"></a>

#### 10.273 Booster_T2/dashboard/backend/app/models/perception.py

- Package and format — · python · dashboard Python service. 163 lines.
- Role Robot-neutral perception snapshot (Stage 25)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/models/manipulation.py](#f-acaae012c00999), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/services/perception_service.py](part_042.md#f-1c413fc1cf3b54), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316).
- Definitions BoundingBox L34, Detection L43, CameraFrame L54, DepthInfo L64, DetectionValues L72, SegmentationInfo L77, PointCloudInfo L83, TrackedObject L88, TrackedValues L95, PerceptionSection L99, CameraSection L103, DepthSection L107, DetectionSection L111, SegmentationSection L115, PointCloudSection L119, TrackedSection L123, PerceptionSnapshot L146, sections L162.

**Original source with line numbers**

```python
    1  """Robot-neutral perception snapshot (Stage 25).
    2  
    3  ``GET /api/robots/{robot_id}/perception``: the outputs a robot's own
    4  perception system produces, as the dashboard shows them. The dashboard has no
    5  perception stack: it displays what a robot or application publishes, and says
    6  so when nothing is published.
    7  
    8  Sections (each a ``DataGroup`` with the Stage 23 state rules: values only for
    9  LIVE / STALE data, never made up):
   10  
   11      camera            the primary camera frame's metadata (no image transport here; Stage 40)
   12      depth             depth stream metadata
   13      detections        2D detections: label, confidence, bounding box, optional track id
   14      segmentation      segmentation metadata (classes)
   15      point_cloud       point-cloud metadata
   16      tracked_objects   objects tracked across frames
   17  
   18  Detector-specific fields (e.g. a YOLO class index) are kept per detection
   19  under ``extensions`` and are never required.
   20  """
   21  
   22  from __future__ import annotations
   23  
   24  from typing import Any, Literal, Optional
   25  
   26  from pydantic import BaseModel, Field
   27  
   28  from app.models.robots import CapabilitySupport, RobotId
   29  from app.models.sensors import DataGroup, SensorOrigin, SensorSource
   30  
   31  PerceptionKey = Literal["camera", "depth", "detections", "segmentation", "point_cloud", "tracked_objects"]
   32  
   33  
   34  class BoundingBox(BaseModel):
   35      x: float
   36      y: float
   37      width: float
   38      height: float
   39      # "px" in the camera's image, or "normalized" (0..1).
   40      unit: Literal["px", "normalized"] = "px"
   41  
   42  
   43  class Detection(BaseModel):
   44      label: str
   45      confidence: Optional[float] = Field(None, ge=0.0, le=1.0)
   46      bbox: Optional[BoundingBox] = None
   47      track_id: Optional[str] = None
   48      timestamp: Optional[float] = Field(None, description="Epoch milliseconds")
   49      source_camera: Optional[str] = None
   50      # Detector-specific detail (never required by the dashboard).
   51      extensions: dict[str, Any] = Field(default_factory=dict)
   52  
   53  
   54  class CameraFrame(BaseModel):
   55      camera: str
   56      sequence: Optional[int] = None
   57      width: Optional[int] = None
   58      height: Optional[int] = None
   59      encoding: Optional[str] = None
   60      # No image bytes reach the dashboard (image transport is Stage 40).
   61      image_available: bool = False
   62  
   63  
   64  class DepthInfo(BaseModel):
   65      camera: Optional[str] = None
   66      width: Optional[int] = None
   67      height: Optional[int] = None
   68      min_range_m: Optional[float] = None
   69      max_range_m: Optional[float] = None
   70  
   71  
   72  class DetectionValues(BaseModel):
   73      detections: list[Detection] = Field(default_factory=list)
   74      frame_sequence: Optional[int] = None
   75  
   76  
   77  class SegmentationInfo(BaseModel):
   78      classes: list[str] = Field(default_factory=list)
   79      width: Optional[int] = None
   80      height: Optional[int] = None
   81  
   82  
   83  class PointCloudInfo(BaseModel):
   84      points: Optional[int] = None
   85      frame: Optional[str] = None
   86  
   87  
   88  class TrackedObject(BaseModel):
   89      track_id: str
   90      label: str
   91      confidence: Optional[float] = Field(None, ge=0.0, le=1.0)
   92      last_seen: Optional[float] = Field(None, description="Epoch milliseconds")
   93  
   94  
   95  class TrackedValues(BaseModel):
   96      objects: list[TrackedObject] = Field(default_factory=list)
   97  
   98  
   99  class PerceptionSection(DataGroup):
  100      key: PerceptionKey
  101  
  102  
  103  class CameraSection(PerceptionSection):
  104      values: Optional[CameraFrame] = None
  105  
  106  
  107  class DepthSection(PerceptionSection):
  108      values: Optional[DepthInfo] = None
  109  
  110  
  111  class DetectionSection(PerceptionSection):
  112      values: Optional[DetectionValues] = None
  113  
  114  
  115  class SegmentationSection(PerceptionSection):
  116      values: Optional[SegmentationInfo] = None
  117  
  118  
  119  class PointCloudSection(PerceptionSection):
  120      values: Optional[PointCloudInfo] = None
  121  
  122  
  123  class TrackedSection(PerceptionSection):
  124      values: Optional[TrackedValues] = None
  125  
  126  
  127  SECTION_LABELS: dict[str, str] = {
  128      "camera": "Camera",
  129      "depth": "Depth",
  130      "detections": "Detections",
  131      "segmentation": "Segmentation",
  132      "point_cloud": "Point cloud",
  133      "tracked_objects": "Tracked objects",
  134  }
  135  
  136  SECTION_MODELS: dict[str, type[PerceptionSection]] = {
  137      "camera": CameraSection,
  138      "depth": DepthSection,
  139      "detections": DetectionSection,
  140      "segmentation": SegmentationSection,
  141      "point_cloud": PointCloudSection,
  142      "tracked_objects": TrackedSection,
  143  }
  144  
  145  
  146  class PerceptionSnapshot(BaseModel):
  147      # Robot whose perception outputs these are (source identity, never the active selection).
  148      robot_id: RobotId
  149      server_time: float = Field(description="Epoch milliseconds")
  150      capability: CapabilitySupport
  151      origin: SensorOrigin
  152      detail: str = ""
  153      camera: CameraSection
  154      depth: DepthSection
  155      detections: DetectionSection
  156      segmentation: SegmentationSection
  157      point_cloud: PointCloudSection
  158      tracked_objects: TrackedSection
  159      sources: list[SensorSource] = Field(default_factory=list)
  160      extensions: dict[str, Any] = Field(default_factory=dict)
  161  
  162      def sections(self) -> list[PerceptionSection]:
  163          return [getattr(self, key) for key in SECTION_MODELS]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral perception snapshot (Stage 25). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``GET /api/robots/{robot_id}/perception``: the outputs a robot's own | Statement / continuation | Contributes ``GET /api/robots/{robot_id}/perception``: the outputs a robot's own to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | perception system produces, as the dashboard shows them. The dashboard has no | Statement / continuation | Contributes perception system produces, as the dashboard shows them. The dashboard has no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | perception stack: it displays what a robot or application publishes, and says | Statement / continuation | Contributes perception stack: it displays what a robot or application publishes, and says to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | so when nothing is published. | Statement / continuation | Contributes so when nothing is published. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | Sections (each a ``DataGroup`` with the Stage 23 state rules: values only for | Statement / continuation | Contributes Sections (each a ``DataGroup`` with the Stage 23 state rules: values only for to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | LIVE / STALE data, never made up): | Statement / continuation | Contributes LIVE / STALE data, never made up): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | camera            the primary camera frame's metadata (no image transport here; Stage 40) | Statement / continuation | Contributes camera the primary camera frame's metadata (no image transport here; Stage 40) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | depth             depth stream metadata | Statement / continuation | Contributes depth depth stream metadata to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | detections        2D detections: label, confidence, bounding box, optional track id | Statement / continuation | Contributes detections 2D detections: label, confidence, bounding box, optional track id to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | segmentation      segmentation metadata (classes) | Statement / continuation | Contributes segmentation segmentation metadata (classes) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | point_cloud       point-cloud metadata | Statement / continuation | Contributes point_cloud point-cloud metadata to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | tracked_objects   objects tracked across frames | Statement / continuation | Contributes tracked_objects objects tracked across frames to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | Detector-specific fields (e.g. a YOLO class index) are kept per detection | Statement / continuation | Contributes Detector-specific fields (e.g. a YOLO class index) are kept per detection to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | under ``extensions`` and are never required. | Statement / continuation | Contributes under ``extensions`` and are never required. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from typing import Any, Literal, Optional | Python import | from typing import Any, Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | from app.models.robots import CapabilitySupport, RobotId | Python import | from app.models.robots import CapabilitySupport, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.sensors import DataGroup, SensorOrigin, SensorSource | Python import | from app.models.sensors import DataGroup, SensorOrigin, SensorSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | PerceptionKey = Literal["camera", "depth", "detections", "segmentation", "point_cloud", "tracked_objects"] | Assignment / annotation | Updates PerceptionKey from Literal['camera', 'depth', 'detections', 'segmentation', 'point_cloud', 'tracked_objects']. | Evaluated in module / file scope; state changes may affect later calls. | PerceptionKey |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | class BoundingBox(BaseModel): | Class definition | Binds BoundingBox with bases BaseModel. | Class body is evaluated when the definition is reached. | BoundingBox |
| 35 | x: float | Assignment / annotation | Updates x from (annotation only). | Evaluated in BoundingBox; state changes may affect later calls. | x |
| 36 | y: float | Assignment / annotation | Updates y from (annotation only). | Evaluated in BoundingBox; state changes may affect later calls. | y |
| 37 | width: float | Assignment / annotation | Updates width from (annotation only). | Evaluated in BoundingBox; state changes may affect later calls. | width |
| 38 | height: float | Assignment / annotation | Updates height from (annotation only). | Evaluated in BoundingBox; state changes may affect later calls. | height |
| 39 | # "px" in the camera's image, or "normalized" (0..1). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | unit: Literal["px", "normalized"] = "px" | Assignment / annotation | Updates unit from 'px'. | Evaluated in BoundingBox; state changes may affect later calls. | unit |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | class Detection(BaseModel): | Class definition | Binds Detection with bases BaseModel. | Class body is evaluated when the definition is reached. | Detection |
| 44 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in Detection; state changes may affect later calls. | label |
| 45 | confidence: Optional[float] = Field(None, ge=0.0, le=1.0) | Assignment / annotation | Updates confidence from Field(None, ge=0.0, le=1.0). | Evaluated in Detection; state changes may affect later calls. | confidence |
| 46 | bbox: Optional[BoundingBox] = None | Assignment / annotation | Updates bbox from None. | Evaluated in Detection; state changes may affect later calls. | bbox |
| 47 | track_id: Optional[str] = None | Assignment / annotation | Updates track_id from None. | Evaluated in Detection; state changes may affect later calls. | track_id |
| 48 | timestamp: Optional[float] = Field(None, description="Epoch milliseconds") | Assignment / annotation | Updates timestamp from Field(None, description='Epoch milliseconds'). | Evaluated in Detection; state changes may affect later calls. | timestamp |
| 49 | source_camera: Optional[str] = None | Assignment / annotation | Updates source_camera from None. | Evaluated in Detection; state changes may affect later calls. | source_camera |
| 50 | # Detector-specific detail (never required by the dashboard). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in Detection; state changes may affect later calls. | extensions |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | class CameraFrame(BaseModel): | Class definition | Binds CameraFrame with bases BaseModel. | Class body is evaluated when the definition is reached. | CameraFrame |
| 55 | camera: str | Assignment / annotation | Updates camera from (annotation only). | Evaluated in CameraFrame; state changes may affect later calls. | camera |
| 56 | sequence: Optional[int] = None | Assignment / annotation | Updates sequence from None. | Evaluated in CameraFrame; state changes may affect later calls. | sequence |
| 57 | width: Optional[int] = None | Assignment / annotation | Updates width from None. | Evaluated in CameraFrame; state changes may affect later calls. | width |
| 58 | height: Optional[int] = None | Assignment / annotation | Updates height from None. | Evaluated in CameraFrame; state changes may affect later calls. | height |
| 59 | encoding: Optional[str] = None | Assignment / annotation | Updates encoding from None. | Evaluated in CameraFrame; state changes may affect later calls. | encoding |
| 60 | # No image bytes reach the dashboard (image transport is Stage 40). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | image_available: bool = False | Assignment / annotation | Updates image_available from False. | Evaluated in CameraFrame; state changes may affect later calls. | image_available |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | class DepthInfo(BaseModel): | Class definition | Binds DepthInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | DepthInfo |
| 65 | camera: Optional[str] = None | Assignment / annotation | Updates camera from None. | Evaluated in DepthInfo; state changes may affect later calls. | camera |
| 66 | width: Optional[int] = None | Assignment / annotation | Updates width from None. | Evaluated in DepthInfo; state changes may affect later calls. | width |
| 67 | height: Optional[int] = None | Assignment / annotation | Updates height from None. | Evaluated in DepthInfo; state changes may affect later calls. | height |
| 68 | min_range_m: Optional[float] = None | Assignment / annotation | Updates min_range_m from None. | Evaluated in DepthInfo; state changes may affect later calls. | min_range_m |
| 69 | max_range_m: Optional[float] = None | Assignment / annotation | Updates max_range_m from None. | Evaluated in DepthInfo; state changes may affect later calls. | max_range_m |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | class DetectionValues(BaseModel): | Class definition | Binds DetectionValues with bases BaseModel. | Class body is evaluated when the definition is reached. | DetectionValues |
| 73 | detections: list[Detection] = Field(default_factory=list) | Assignment / annotation | Updates detections from Field(default_factory=list). | Evaluated in DetectionValues; state changes may affect later calls. | detections |
| 74 | frame_sequence: Optional[int] = None | Assignment / annotation | Updates frame_sequence from None. | Evaluated in DetectionValues; state changes may affect later calls. | frame_sequence |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | class SegmentationInfo(BaseModel): | Class definition | Binds SegmentationInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | SegmentationInfo |
| 78 | classes: list[str] = Field(default_factory=list) | Assignment / annotation | Updates classes from Field(default_factory=list). | Evaluated in SegmentationInfo; state changes may affect later calls. | classes |
| 79 | width: Optional[int] = None | Assignment / annotation | Updates width from None. | Evaluated in SegmentationInfo; state changes may affect later calls. | width |
| 80 | height: Optional[int] = None | Assignment / annotation | Updates height from None. | Evaluated in SegmentationInfo; state changes may affect later calls. | height |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | class PointCloudInfo(BaseModel): | Class definition | Binds PointCloudInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | PointCloudInfo |
| 84 | points: Optional[int] = None | Assignment / annotation | Updates points from None. | Evaluated in PointCloudInfo; state changes may affect later calls. | points |
| 85 | frame: Optional[str] = None | Assignment / annotation | Updates frame from None. | Evaluated in PointCloudInfo; state changes may affect later calls. | frame |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | class TrackedObject(BaseModel): | Class definition | Binds TrackedObject with bases BaseModel. | Class body is evaluated when the definition is reached. | TrackedObject |
| 89 | track_id: str | Assignment / annotation | Updates track_id from (annotation only). | Evaluated in TrackedObject; state changes may affect later calls. | track_id |
| 90 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in TrackedObject; state changes may affect later calls. | label |
| 91 | confidence: Optional[float] = Field(None, ge=0.0, le=1.0) | Assignment / annotation | Updates confidence from Field(None, ge=0.0, le=1.0). | Evaluated in TrackedObject; state changes may affect later calls. | confidence |
| 92 | last_seen: Optional[float] = Field(None, description="Epoch milliseconds") | Assignment / annotation | Updates last_seen from Field(None, description='Epoch milliseconds'). | Evaluated in TrackedObject; state changes may affect later calls. | last_seen |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | class TrackedValues(BaseModel): | Class definition | Binds TrackedValues with bases BaseModel. | Class body is evaluated when the definition is reached. | TrackedValues |
| 96 | objects: list[TrackedObject] = Field(default_factory=list) | Assignment / annotation | Updates objects from Field(default_factory=list). | Evaluated in TrackedValues; state changes may affect later calls. | objects |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | class PerceptionSection(DataGroup): | Class definition | Binds PerceptionSection with bases DataGroup. | Class body is evaluated when the definition is reached. | PerceptionSection |
| 100 | key: PerceptionKey | Assignment / annotation | Updates key from (annotation only). | Evaluated in PerceptionSection; state changes may affect later calls. | key |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | class CameraSection(PerceptionSection): | Class definition | Binds CameraSection with bases PerceptionSection. | Class body is evaluated when the definition is reached. | CameraSection |
| 104 | values: Optional[CameraFrame] = None | Assignment / annotation | Updates values from None. | Evaluated in CameraSection; state changes may affect later calls. | values |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | class DepthSection(PerceptionSection): | Class definition | Binds DepthSection with bases PerceptionSection. | Class body is evaluated when the definition is reached. | DepthSection |
| 108 | values: Optional[DepthInfo] = None | Assignment / annotation | Updates values from None. | Evaluated in DepthSection; state changes may affect later calls. | values |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | class DetectionSection(PerceptionSection): | Class definition | Binds DetectionSection with bases PerceptionSection. | Class body is evaluated when the definition is reached. | DetectionSection |
| 112 | values: Optional[DetectionValues] = None | Assignment / annotation | Updates values from None. | Evaluated in DetectionSection; state changes may affect later calls. | values |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | class SegmentationSection(PerceptionSection): | Class definition | Binds SegmentationSection with bases PerceptionSection. | Class body is evaluated when the definition is reached. | SegmentationSection |
| 116 | values: Optional[SegmentationInfo] = None | Assignment / annotation | Updates values from None. | Evaluated in SegmentationSection; state changes may affect later calls. | values |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | class PointCloudSection(PerceptionSection): | Class definition | Binds PointCloudSection with bases PerceptionSection. | Class body is evaluated when the definition is reached. | PointCloudSection |
| 120 | values: Optional[PointCloudInfo] = None | Assignment / annotation | Updates values from None. | Evaluated in PointCloudSection; state changes may affect later calls. | values |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | class TrackedSection(PerceptionSection): | Class definition | Binds TrackedSection with bases PerceptionSection. | Class body is evaluated when the definition is reached. | TrackedSection |
| 124 | values: Optional[TrackedValues] = None | Assignment / annotation | Updates values from None. | Evaluated in TrackedSection; state changes may affect later calls. | values |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | SECTION_LABELS: dict[str, str] = { | Assignment / annotation | Updates SECTION_LABELS from {'camera': 'Camera', 'depth': 'Depth', 'detections': 'Detections', 'segmentation': 'Segmentation', 'point_cloud': 'Point cloud', 'tracked_objects': 'Tracked ob…. | Evaluated in module / file scope; state changes may affect later calls. | SECTION_LABELS |
| 128 | "camera": "Camera", | Statement / continuation | Contributes "camera": "Camera", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | "depth": "Depth", | Statement / continuation | Contributes "depth": "Depth", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | "detections": "Detections", | Statement / continuation | Contributes "detections": "Detections", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | "segmentation": "Segmentation", | Statement / continuation | Contributes "segmentation": "Segmentation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | "point_cloud": "Point cloud", | Statement / continuation | Contributes "point_cloud": "Point cloud", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | "tracked_objects": "Tracked objects", | Statement / continuation | Contributes "tracked_objects": "Tracked objects", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | SECTION_MODELS: dict[str, type[PerceptionSection]] = { | Assignment / annotation | Updates SECTION_MODELS from {'camera': CameraSection, 'depth': DepthSection, 'detections': DetectionSection, 'segmentation': SegmentationSection, 'point_cloud': PointCloudSection, 'tracke…. | Evaluated in module / file scope; state changes may affect later calls. | SECTION_MODELS |
| 137 | "camera": CameraSection, | Statement / continuation | Contributes "camera": CameraSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | "depth": DepthSection, | Statement / continuation | Contributes "depth": DepthSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | "detections": DetectionSection, | Statement / continuation | Contributes "detections": DetectionSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | "segmentation": SegmentationSection, | Statement / continuation | Contributes "segmentation": SegmentationSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | "point_cloud": PointCloudSection, | Statement / continuation | Contributes "point_cloud": PointCloudSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | "tracked_objects": TrackedSection, | Statement / continuation | Contributes "tracked_objects": TrackedSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | class PerceptionSnapshot(BaseModel): | Class definition | Binds PerceptionSnapshot with bases BaseModel. | Class body is evaluated when the definition is reached. | PerceptionSnapshot |
| 147 | # Robot whose perception outputs these are (source identity, never the active selection). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | robot_id |
| 149 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | server_time |
| 150 | capability: CapabilitySupport | Assignment / annotation | Updates capability from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | capability |
| 151 | origin: SensorOrigin | Assignment / annotation | Updates origin from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | origin |
| 152 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in PerceptionSnapshot; state changes may affect later calls. | detail |
| 153 | camera: CameraSection | Assignment / annotation | Updates camera from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | camera |
| 154 | depth: DepthSection | Assignment / annotation | Updates depth from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | depth |
| 155 | detections: DetectionSection | Assignment / annotation | Updates detections from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | detections |
| 156 | segmentation: SegmentationSection | Assignment / annotation | Updates segmentation from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | segmentation |
| 157 | point_cloud: PointCloudSection | Assignment / annotation | Updates point_cloud from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | point_cloud |
| 158 | tracked_objects: TrackedSection | Assignment / annotation | Updates tracked_objects from (annotation only). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | tracked_objects |
| 159 | sources: list[SensorSource] = Field(default_factory=list) | Assignment / annotation | Updates sources from Field(default_factory=list). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | sources |
| 160 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in PerceptionSnapshot; state changes may affect later calls. | extensions |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | def sections(self) -&gt; list[PerceptionSection]: | Function definition | Binds sections with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sections |
| 163 | return [getattr(self, key) for key in SECTION_MODELS] | Return | Exits with [getattr(self, key) for key in SECTION_MODELS]. | Control and any result return to the caller. | Caller |

<a id="f-5142c13f19ad63"></a>

#### 10.274 Booster_T2/dashboard/backend/app/models/perception_runtime.py

- Package and format — · python · dashboard Python service. 176 lines.
- Role The dashboard's own perception runtime (Perception page)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/tests/test_perception_runtime.py](part_047.md#f-324632eb29fb07).
- Definitions FunctionState L32, PerceptionFunctionStatus L40, Box L51, DetectedObject L58, RecognizedFace L64, Keypoint L78, TrackedPose L84, Obstacle L92, ObstacleSummary L100, StreamUse L108, ProcessedFrame L117, PerceptionResults L124, WorkerStatus L138, DepthZones L148, PerceptionRuntimeStatus L155, PerceptionFunctionsRequest L173.

**Original source with line numbers**

```python
    1  """The dashboard's own perception runtime (Perception page).
    2  
    3  Unlike ``PerceptionSnapshot`` (what a robot's own perception system
    4  publishes), these are results the dashboard computes itself, in its
    5  perception worker process, from the active robot's camera frames. Each
    6  function runs only while it is switched on:
    7  
    8      GET /api/robots/{robot_id}/perception/runtime                       status + latest results
    9      PUT /api/robots/{robot_id}/perception/runtime  {functions: {...}}   switch functions on / off
   10      GET /api/robots/{robot_id}/perception/runtime/frames/{color|depth}?seq=N   the processed frame (JPEG)
   11  
   12  Boxes and keypoints are pixels of the processed frame (``ProcessedFrame``).
   13  """
   14  
   15  from __future__ import annotations
   16  
   17  from enum import Enum
   18  from typing import Literal, Optional
   19  
   20  from pydantic import BaseModel, Field
   21  
   22  PerceptionFunctionKey = Literal["detections", "faces", "poses", "obstacles"]
   23  FUNCTION_KEYS: tuple[PerceptionFunctionKey, ...] = ("detections", "faces", "poses", "obstacles")
   24  FUNCTION_LABELS: dict[str, str] = {
   25      "detections": "YOLO Detection",
   26      "faces": "Face Recognition",
   27      "poses": "Pose Estimation",
   28      "obstacles": "Obstacle Detection",
   29  }
   30  
   31  
   32  class FunctionState(str, Enum):
   33      OFF = "OFF"  # switched off: not loaded, not run
   34      STARTING = "STARTING"  # switched on, model loading
   35      WAITING = "WAITING"  # loaded, but no frame to run on (reason in detail)
   36      RUNNING = "RUNNING"
   37      ERROR = "ERROR"  # model / library missing, or the last run failed
   38  
   39  
   40  class PerceptionFunctionStatus(BaseModel):
   41      key: PerceptionFunctionKey
   42      label: str
   43      enabled: bool
   44      state: FunctionState
   45      detail: str = ""
   46      model: Optional[str] = None
   47      last_ms: Optional[float] = None
   48      avg_ms: Optional[float] = None
   49  
   50  
   51  class Box(BaseModel):
   52      x: float
   53      y: float
   54      width: float
   55      height: float
   56  
   57  
   58  class DetectedObject(BaseModel):
   59      label: str
   60      confidence: float
   61      box: Box
   62  
   63  
   64  class RecognizedFace(BaseModel):
   65      # None = no known person matched ("Unknown").
   66      name: Optional[str] = None
   67      # The known person (Face Recognition tab), None when unknown.
   68      person_id: Optional[int] = None
   69      # True on the frame where this face was saved as a new person ("Person N").
   70      new: bool = False
   71      # Cosine similarity to the best gallery face (None without a gallery).
   72      similarity: Optional[float] = None
   73      confidence: float
   74      box: Box
   75      thumbnail: Optional[str] = Field(default=None, description="data: URL of a small JPEG crop")
   76  
   77  
   78  class Keypoint(BaseModel):
   79      x: float
   80      y: float
   81      confidence: float
   82  
   83  
   84  class TrackedPose(BaseModel):
   85      track_id: int
   86      confidence: float
   87      box: Box
   88      # COCO-17 order (nose, eyes, ears, shoulders, elbows, wrists, hips, knees, ankles).
   89      keypoints: list[Keypoint] = []
   90  
   91  
   92  class Obstacle(BaseModel):
   93      id: int
   94      type: str
   95      distance_m: float
   96      zone: Literal["warning", "caution", "safe"]
   97      box: Box
   98  
   99  
  100  class ObstacleSummary(BaseModel):
  101      obstacles: list[Obstacle] = []
  102      warning: int = 0
  103      caution: int = 0
  104      safe: int = 0
  105      closest_m: Optional[float] = None
  106  
  107  
  108  class StreamUse(BaseModel):
  109      """The camera stream a function reads."""
  110  
  111      key: str
  112      label: str
  113      topic: str
  114      kind: str
  115  
  116  
  117  class ProcessedFrame(BaseModel):
  118      stream: str
  119      width: int
  120      height: int
  121      url: str
  122  
  123  
  124  class PerceptionResults(BaseModel):
  125      seq: int
  126      processed_at: float = Field(description="Epoch milliseconds")
  127      color: Optional[ProcessedFrame] = None
  128      depth: Optional[ProcessedFrame] = None
  129      # None = that function did not run on this frame (off, or no frame for it).
  130      detections: Optional[list[DetectedObject]] = None
  131      faces: Optional[list[RecognizedFace]] = None
  132      poses: Optional[list[TrackedPose]] = None
  133      obstacles: Optional[ObstacleSummary] = None
  134      timings_ms: dict[str, float] = {}
  135      total_ms: float = 0.0
  136  
  137  
  138  class WorkerStatus(BaseModel):
  139      running: bool
  140      pid: Optional[int] = None
  141      # Share of one CPU core over the last sample (100 = one full core).
  142      cpu_percent: Optional[float] = None
  143      rss_mb: Optional[float] = None
  144      threads: int
  145      detail: str = ""
  146  
  147  
  148  class DepthZones(BaseModel):
  149      warning_m: float
  150      caution_m: float
  151      min_m: float
  152      max_m: float
  153  
  154  
  155  class PerceptionRuntimeStatus(BaseModel):
  156      robot_id: str
  157      server_time: float = Field(description="Epoch milliseconds")
  158      # Only the active robot's cameras are processed.
  159      active: bool
  160      detail: str = ""
  161      functions: list[PerceptionFunctionStatus]
  162      worker: WorkerStatus
  163      color_source: Optional[StreamUse] = None
  164      depth_source: Optional[StreamUse] = None
  165      results: Optional[PerceptionResults] = None
  166      # Processed frames per second over the last few seconds.
  167      fps: Optional[float] = None
  168      faces_dir: str
  169      gallery_people: Optional[int] = None
  170      zones: DepthZones
  171  
  172  
  173  class PerceptionFunctionsRequest(BaseModel):
  174      """Functions to switch on (true) or off (false); keys left out keep their state."""
  175  
  176      functions: dict[PerceptionFunctionKey, bool]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The dashboard's own perception runtime (Perception page). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Unlike ``PerceptionSnapshot`` (what a robot's own perception system | Statement / continuation | Contributes Unlike ``PerceptionSnapshot`` (what a robot's own perception system to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | publishes), these are results the dashboard computes itself, in its | Statement / continuation | Contributes publishes), these are results the dashboard computes itself, in its to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | perception worker process, from the active robot's camera frames. Each | Statement / continuation | Contributes perception worker process, from the active robot's camera frames. Each to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | function runs only while it is switched on: | Statement / continuation | Contributes function runs only while it is switched on: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | GET /api/robots/{robot_id}/perception/runtime                       status + latest results | Statement / continuation | Contributes GET /api/robots/{robot_id}/perception/runtime status + latest results to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | PUT /api/robots/{robot_id}/perception/runtime  {functions: {...}}   switch functions on / off | Statement / continuation | Contributes PUT /api/robots/{robot_id}/perception/runtime {functions: {...}} switch functions on / off to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | GET /api/robots/{robot_id}/perception/runtime/frames/{color\|depth}?seq=N   the processed frame (JPEG) | Statement / continuation | Contributes GET /api/robots/{robot_id}/perception/runtime/frames/{color\|depth}?seq=N the processed frame (JPEG) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | Boxes and keypoints are pixels of the processed frame (``ProcessedFrame``). | Statement / continuation | Contributes Boxes and keypoints are pixels of the processed frame (``ProcessedFrame``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from typing import Literal, Optional | Python import | from typing import Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | PerceptionFunctionKey = Literal["detections", "faces", "poses", "obstacles"] | Assignment / annotation | Updates PerceptionFunctionKey from Literal['detections', 'faces', 'poses', 'obstacles']. | Evaluated in module / file scope; state changes may affect later calls. | PerceptionFunctionKey |
| 23 | FUNCTION_KEYS: tuple[PerceptionFunctionKey, ...] = ("detections", "faces", "poses", "obstacles") | Assignment / annotation | Updates FUNCTION_KEYS from ('detections', 'faces', 'poses', 'obstacles'). | Evaluated in module / file scope; state changes may affect later calls. | FUNCTION_KEYS |
| 24 | FUNCTION_LABELS: dict[str, str] = { | Assignment / annotation | Updates FUNCTION_LABELS from {'detections': 'YOLO Detection', 'faces': 'Face Recognition', 'poses': 'Pose Estimation', 'obstacles': 'Obstacle Detection'}. | Evaluated in module / file scope; state changes may affect later calls. | FUNCTION_LABELS |
| 25 | "detections": "YOLO Detection", | Statement / continuation | Contributes "detections": "YOLO Detection", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | "faces": "Face Recognition", | Statement / continuation | Contributes "faces": "Face Recognition", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | "poses": "Pose Estimation", | Statement / continuation | Contributes "poses": "Pose Estimation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | "obstacles": "Obstacle Detection", | Statement / continuation | Contributes "obstacles": "Obstacle Detection", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | class FunctionState(str, Enum): | Class definition | Binds FunctionState with bases str, Enum. | Class body is evaluated when the definition is reached. | FunctionState |
| 33 | OFF = "OFF"  # switched off: not loaded, not run | Assignment / annotation | Updates OFF from 'OFF'. | Evaluated in FunctionState; state changes may affect later calls. | OFF |
| 34 | STARTING = "STARTING"  # switched on, model loading | Assignment / annotation | Updates STARTING from 'STARTING'. | Evaluated in FunctionState; state changes may affect later calls. | STARTING |
| 35 | WAITING = "WAITING"  # loaded, but no frame to run on (reason in detail) | Assignment / annotation | Updates WAITING from 'WAITING'. | Evaluated in FunctionState; state changes may affect later calls. | WAITING |
| 36 | RUNNING = "RUNNING" | Assignment / annotation | Updates RUNNING from 'RUNNING'. | Evaluated in FunctionState; state changes may affect later calls. | RUNNING |
| 37 | ERROR = "ERROR"  # model / library missing, or the last run failed | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in FunctionState; state changes may affect later calls. | ERROR |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class PerceptionFunctionStatus(BaseModel): | Class definition | Binds PerceptionFunctionStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | PerceptionFunctionStatus |
| 41 | key: PerceptionFunctionKey | Assignment / annotation | Updates key from (annotation only). | Evaluated in PerceptionFunctionStatus; state changes may affect later calls. | key |
| 42 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in PerceptionFunctionStatus; state changes may affect later calls. | label |
| 43 | enabled: bool | Assignment / annotation | Updates enabled from (annotation only). | Evaluated in PerceptionFunctionStatus; state changes may affect later calls. | enabled |
| 44 | state: FunctionState | Assignment / annotation | Updates state from (annotation only). | Evaluated in PerceptionFunctionStatus; state changes may affect later calls. | state |
| 45 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in PerceptionFunctionStatus; state changes may affect later calls. | detail |
| 46 | model: Optional[str] = None | Assignment / annotation | Updates model from None. | Evaluated in PerceptionFunctionStatus; state changes may affect later calls. | model |
| 47 | last_ms: Optional[float] = None | Assignment / annotation | Updates last_ms from None. | Evaluated in PerceptionFunctionStatus; state changes may affect later calls. | last_ms |
| 48 | avg_ms: Optional[float] = None | Assignment / annotation | Updates avg_ms from None. | Evaluated in PerceptionFunctionStatus; state changes may affect later calls. | avg_ms |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | class Box(BaseModel): | Class definition | Binds Box with bases BaseModel. | Class body is evaluated when the definition is reached. | Box |
| 52 | x: float | Assignment / annotation | Updates x from (annotation only). | Evaluated in Box; state changes may affect later calls. | x |
| 53 | y: float | Assignment / annotation | Updates y from (annotation only). | Evaluated in Box; state changes may affect later calls. | y |
| 54 | width: float | Assignment / annotation | Updates width from (annotation only). | Evaluated in Box; state changes may affect later calls. | width |
| 55 | height: float | Assignment / annotation | Updates height from (annotation only). | Evaluated in Box; state changes may affect later calls. | height |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | class DetectedObject(BaseModel): | Class definition | Binds DetectedObject with bases BaseModel. | Class body is evaluated when the definition is reached. | DetectedObject |
| 59 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in DetectedObject; state changes may affect later calls. | label |
| 60 | confidence: float | Assignment / annotation | Updates confidence from (annotation only). | Evaluated in DetectedObject; state changes may affect later calls. | confidence |
| 61 | box: Box | Assignment / annotation | Updates box from (annotation only). | Evaluated in DetectedObject; state changes may affect later calls. | box |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | class RecognizedFace(BaseModel): | Class definition | Binds RecognizedFace with bases BaseModel. | Class body is evaluated when the definition is reached. | RecognizedFace |
| 65 | # None = no known person matched ("Unknown"). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | name: Optional[str] = None | Assignment / annotation | Updates name from None. | Evaluated in RecognizedFace; state changes may affect later calls. | name |
| 67 | # The known person (Face Recognition tab), None when unknown. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | person_id: Optional[int] = None | Assignment / annotation | Updates person_id from None. | Evaluated in RecognizedFace; state changes may affect later calls. | person_id |
| 69 | # True on the frame where this face was saved as a new person ("Person N"). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | new: bool = False | Assignment / annotation | Updates new from False. | Evaluated in RecognizedFace; state changes may affect later calls. | new |
| 71 | # Cosine similarity to the best gallery face (None without a gallery). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | similarity: Optional[float] = None | Assignment / annotation | Updates similarity from None. | Evaluated in RecognizedFace; state changes may affect later calls. | similarity |
| 73 | confidence: float | Assignment / annotation | Updates confidence from (annotation only). | Evaluated in RecognizedFace; state changes may affect later calls. | confidence |
| 74 | box: Box | Assignment / annotation | Updates box from (annotation only). | Evaluated in RecognizedFace; state changes may affect later calls. | box |
| 75 | thumbnail: Optional[str] = Field(default=None, description="data: URL of a small JPEG crop") | Assignment / annotation | Updates thumbnail from Field(default=None, description='data: URL of a small JPEG crop'). | Evaluated in RecognizedFace; state changes may affect later calls. | thumbnail |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | class Keypoint(BaseModel): | Class definition | Binds Keypoint with bases BaseModel. | Class body is evaluated when the definition is reached. | Keypoint |
| 79 | x: float | Assignment / annotation | Updates x from (annotation only). | Evaluated in Keypoint; state changes may affect later calls. | x |
| 80 | y: float | Assignment / annotation | Updates y from (annotation only). | Evaluated in Keypoint; state changes may affect later calls. | y |
| 81 | confidence: float | Assignment / annotation | Updates confidence from (annotation only). | Evaluated in Keypoint; state changes may affect later calls. | confidence |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | class TrackedPose(BaseModel): | Class definition | Binds TrackedPose with bases BaseModel. | Class body is evaluated when the definition is reached. | TrackedPose |
| 85 | track_id: int | Assignment / annotation | Updates track_id from (annotation only). | Evaluated in TrackedPose; state changes may affect later calls. | track_id |
| 86 | confidence: float | Assignment / annotation | Updates confidence from (annotation only). | Evaluated in TrackedPose; state changes may affect later calls. | confidence |
| 87 | box: Box | Assignment / annotation | Updates box from (annotation only). | Evaluated in TrackedPose; state changes may affect later calls. | box |
| 88 | # COCO-17 order (nose, eyes, ears, shoulders, elbows, wrists, hips, knees, ankles). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | keypoints: list[Keypoint] = [] | Assignment / annotation | Updates keypoints from []. | Evaluated in TrackedPose; state changes may affect later calls. | keypoints |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | class Obstacle(BaseModel): | Class definition | Binds Obstacle with bases BaseModel. | Class body is evaluated when the definition is reached. | Obstacle |
| 93 | id: int | Assignment / annotation | Updates id from (annotation only). | Evaluated in Obstacle; state changes may affect later calls. | id |
| 94 | type: str | Assignment / annotation | Updates type from (annotation only). | Evaluated in Obstacle; state changes may affect later calls. | type |
| 95 | distance_m: float | Assignment / annotation | Updates distance_m from (annotation only). | Evaluated in Obstacle; state changes may affect later calls. | distance_m |
| 96 | zone: Literal["warning", "caution", "safe"] | Assignment / annotation | Updates zone from (annotation only). | Evaluated in Obstacle; state changes may affect later calls. | zone |
| 97 | box: Box | Assignment / annotation | Updates box from (annotation only). | Evaluated in Obstacle; state changes may affect later calls. | box |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | class ObstacleSummary(BaseModel): | Class definition | Binds ObstacleSummary with bases BaseModel. | Class body is evaluated when the definition is reached. | ObstacleSummary |
| 101 | obstacles: list[Obstacle] = [] | Assignment / annotation | Updates obstacles from []. | Evaluated in ObstacleSummary; state changes may affect later calls. | obstacles |
| 102 | warning: int = 0 | Assignment / annotation | Updates warning from 0. | Evaluated in ObstacleSummary; state changes may affect later calls. | warning |
| 103 | caution: int = 0 | Assignment / annotation | Updates caution from 0. | Evaluated in ObstacleSummary; state changes may affect later calls. | caution |
| 104 | safe: int = 0 | Assignment / annotation | Updates safe from 0. | Evaluated in ObstacleSummary; state changes may affect later calls. | safe |
| 105 | closest_m: Optional[float] = None | Assignment / annotation | Updates closest_m from None. | Evaluated in ObstacleSummary; state changes may affect later calls. | closest_m |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | class StreamUse(BaseModel): | Class definition | Binds StreamUse with bases BaseModel. | Class body is evaluated when the definition is reached. | StreamUse |
| 109 | """The camera stream a function reads.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in StreamUse; state changes may affect later calls. | key |
| 112 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in StreamUse; state changes may affect later calls. | label |
| 113 | topic: str | Assignment / annotation | Updates topic from (annotation only). | Evaluated in StreamUse; state changes may affect later calls. | topic |
| 114 | kind: str | Assignment / annotation | Updates kind from (annotation only). | Evaluated in StreamUse; state changes may affect later calls. | kind |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | class ProcessedFrame(BaseModel): | Class definition | Binds ProcessedFrame with bases BaseModel. | Class body is evaluated when the definition is reached. | ProcessedFrame |
| 118 | stream: str | Assignment / annotation | Updates stream from (annotation only). | Evaluated in ProcessedFrame; state changes may affect later calls. | stream |
| 119 | width: int | Assignment / annotation | Updates width from (annotation only). | Evaluated in ProcessedFrame; state changes may affect later calls. | width |
| 120 | height: int | Assignment / annotation | Updates height from (annotation only). | Evaluated in ProcessedFrame; state changes may affect later calls. | height |
| 121 | url: str | Assignment / annotation | Updates url from (annotation only). | Evaluated in ProcessedFrame; state changes may affect later calls. | url |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | class PerceptionResults(BaseModel): | Class definition | Binds PerceptionResults with bases BaseModel. | Class body is evaluated when the definition is reached. | PerceptionResults |
| 125 | seq: int | Assignment / annotation | Updates seq from (annotation only). | Evaluated in PerceptionResults; state changes may affect later calls. | seq |
| 126 | processed_at: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates processed_at from Field(description='Epoch milliseconds'). | Evaluated in PerceptionResults; state changes may affect later calls. | processed_at |
| 127 | color: Optional[ProcessedFrame] = None | Assignment / annotation | Updates color from None. | Evaluated in PerceptionResults; state changes may affect later calls. | color |
| 128 | depth: Optional[ProcessedFrame] = None | Assignment / annotation | Updates depth from None. | Evaluated in PerceptionResults; state changes may affect later calls. | depth |
| 129 | # None = that function did not run on this frame (off, or no frame for it). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | detections: Optional[list[DetectedObject]] = None | Assignment / annotation | Updates detections from None. | Evaluated in PerceptionResults; state changes may affect later calls. | detections |
| 131 | faces: Optional[list[RecognizedFace]] = None | Assignment / annotation | Updates faces from None. | Evaluated in PerceptionResults; state changes may affect later calls. | faces |
| 132 | poses: Optional[list[TrackedPose]] = None | Assignment / annotation | Updates poses from None. | Evaluated in PerceptionResults; state changes may affect later calls. | poses |
| 133 | obstacles: Optional[ObstacleSummary] = None | Assignment / annotation | Updates obstacles from None. | Evaluated in PerceptionResults; state changes may affect later calls. | obstacles |
| 134 | timings_ms: dict[str, float] = {} | Assignment / annotation | Updates timings_ms from {}. | Evaluated in PerceptionResults; state changes may affect later calls. | timings_ms |
| 135 | total_ms: float = 0.0 | Assignment / annotation | Updates total_ms from 0.0. | Evaluated in PerceptionResults; state changes may affect later calls. | total_ms |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | class WorkerStatus(BaseModel): | Class definition | Binds WorkerStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | WorkerStatus |
| 139 | running: bool | Assignment / annotation | Updates running from (annotation only). | Evaluated in WorkerStatus; state changes may affect later calls. | running |
| 140 | pid: Optional[int] = None | Assignment / annotation | Updates pid from None. | Evaluated in WorkerStatus; state changes may affect later calls. | pid |
| 141 | # Share of one CPU core over the last sample (100 = one full core). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | cpu_percent: Optional[float] = None | Assignment / annotation | Updates cpu_percent from None. | Evaluated in WorkerStatus; state changes may affect later calls. | cpu_percent |
| 143 | rss_mb: Optional[float] = None | Assignment / annotation | Updates rss_mb from None. | Evaluated in WorkerStatus; state changes may affect later calls. | rss_mb |
| 144 | threads: int | Assignment / annotation | Updates threads from (annotation only). | Evaluated in WorkerStatus; state changes may affect later calls. | threads |
| 145 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in WorkerStatus; state changes may affect later calls. | detail |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | class DepthZones(BaseModel): | Class definition | Binds DepthZones with bases BaseModel. | Class body is evaluated when the definition is reached. | DepthZones |
| 149 | warning_m: float | Assignment / annotation | Updates warning_m from (annotation only). | Evaluated in DepthZones; state changes may affect later calls. | warning_m |
| 150 | caution_m: float | Assignment / annotation | Updates caution_m from (annotation only). | Evaluated in DepthZones; state changes may affect later calls. | caution_m |
| 151 | min_m: float | Assignment / annotation | Updates min_m from (annotation only). | Evaluated in DepthZones; state changes may affect later calls. | min_m |
| 152 | max_m: float | Assignment / annotation | Updates max_m from (annotation only). | Evaluated in DepthZones; state changes may affect later calls. | max_m |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | class PerceptionRuntimeStatus(BaseModel): | Class definition | Binds PerceptionRuntimeStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | PerceptionRuntimeStatus |
| 156 | robot_id: str | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | robot_id |
| 157 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | server_time |
| 158 | # Only the active robot's cameras are processed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | active: bool | Assignment / annotation | Updates active from (annotation only). | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | active |
| 160 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | detail |
| 161 | functions: list[PerceptionFunctionStatus] | Assignment / annotation | Updates functions from (annotation only). | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | functions |
| 162 | worker: WorkerStatus | Assignment / annotation | Updates worker from (annotation only). | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | worker |
| 163 | color_source: Optional[StreamUse] = None | Assignment / annotation | Updates color_source from None. | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | color_source |
| 164 | depth_source: Optional[StreamUse] = None | Assignment / annotation | Updates depth_source from None. | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | depth_source |
| 165 | results: Optional[PerceptionResults] = None | Assignment / annotation | Updates results from None. | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | results |
| 166 | # Processed frames per second over the last few seconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 167 | fps: Optional[float] = None | Assignment / annotation | Updates fps from None. | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | fps |
| 168 | faces_dir: str | Assignment / annotation | Updates faces_dir from (annotation only). | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | faces_dir |
| 169 | gallery_people: Optional[int] = None | Assignment / annotation | Updates gallery_people from None. | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | gallery_people |
| 170 | zones: DepthZones | Assignment / annotation | Updates zones from (annotation only). | Evaluated in PerceptionRuntimeStatus; state changes may affect later calls. | zones |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | class PerceptionFunctionsRequest(BaseModel): | Class definition | Binds PerceptionFunctionsRequest with bases BaseModel. | Class body is evaluated when the definition is reached. | PerceptionFunctionsRequest |
| 174 | """Functions to switch on (true) or off (false); keys left out keep their state.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | functions: dict[PerceptionFunctionKey, bool] | Assignment / annotation | Updates functions from (annotation only). | Evaluated in PerceptionFunctionsRequest; state changes may affect later calls. | functions |

<a id="f-9fa64d75644311"></a>

#### 10.275 Booster_T2/dashboard/backend/app/models/replay.py

- Package and format — · python · dashboard Python service. 167 lines.
- Role Robot-neutral recorded-session replay models (Stage 29)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/api/replay.py](part_035.md#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/replay/reader.py](part_037.md#f-6068ce11884110), [Booster_T2/dashboard/backend/app/replay/source.py](part_037.md#f-c9a7b69d8159ff), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9).
- Definitions stream_kind L48, ReplayIssue L58, StreamInfo L65, ReplaySessionInfo L71, ReplaySessionList L101, ReplayFrame L109, ReplayFramePage L123, ReplayState L133, ReplayImportRequest L153, ReplayImportResult L164, _owned L93.

**Original source with line numbers**

```python
    1  """Robot-neutral recorded-session replay models (Stage 29).
    2  
    3  Replay is observational: recorded frames are data, shown as the robot's past.
    4  Every replay response carries ``source = "REPLAY"`` (never LIVE / MOCK / ROS)
    5  and the robot that recorded the session; the active robot selection never
    6  changes it. Recorded command events (teleop, motion, manipulation,
    7  navigation, AI tasks) are displayed and never re-issued.
    8  
    9      GET  /api/replay/sessions                          discovered sessions (metadata only)
   10      GET  /api/replay/sessions/{session_id}             one session's metadata and issues
   11      GET  /api/replay/sessions/{session_id}/frames      bounded page of frames (cursor: after_sequence)
   12      GET  /api/replay/sessions/{session_id}/state       replay-visible state at a timestamp (seek)
   13      POST /api/replay/import                            validate and store a session file (data only)
   14  """
   15  
   16  from __future__ import annotations
   17  
   18  from typing import Any, Literal, Optional
   19  
   20  from pydantic import BaseModel, Field, model_validator
   21  
   22  from app.models.robots import RobotId
   23  
   24  REPLAY_SOURCE = "REPLAY"
   25  # Dashboard replay format versions this backend reads; anything newer is refused, never guessed.
   26  SUPPORTED_SCHEMA_VERSIONS = (1,)
   27  CURRENT_SCHEMA_VERSION = 1
   28  SESSION_ID_PATTERN = r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,95}$"
   29  STREAM_PATTERN = r"^[a-z][a-z0-9_.-]{0,63}$"
   30  
   31  # How a stream is shown. Command events are history: displayed, never dispatched.
   32  StreamKind = Literal["telemetry", "command_event", "log", "unknown"]
   33  SessionStatus = Literal["valid", "invalid", "empty", "unsupported_schema"]
   34  SourceType = Literal["booster_section30", "dashboard"]
   35  
   36  TELEMETRY_STREAMS = frozenset({
   37      "imu", "odometry", "low_level_state", "posture_state", "arm_state", "head_state", "battery_state",
   38      "system_health", "mode_status", "locomotion_supervisor", "sensors", "health", "safety", "perception",
   39      "navigation_state", "manipulation_state", "joint_state", "robot_state",
   40  })
   41  COMMAND_EVENT_STREAMS = frozenset({
   42      "keyboard_teleop", "gamepad_teleop", "remote_controller", "action_validation", "action_sequence",
   43      "trained_trajectory", "teleop", "motion", "manipulation", "navigation", "ai_task",
   44  })
   45  LOG_STREAMS = frozenset({"log", "logs"})
   46  
   47  
   48  def stream_kind(stream: str) -> StreamKind:
   49      if stream in TELEMETRY_STREAMS:
   50          return "telemetry"
   51      if stream in COMMAND_EVENT_STREAMS:
   52          return "command_event"
   53      if stream in LOG_STREAMS:
   54          return "log"
   55      return "unknown"
   56  
   57  
   58  class ReplayIssue(BaseModel):
   59      severity: Literal["info", "warning", "error"]
   60      code: str
   61      message: str
   62      line: Optional[int] = None
   63  
   64  
   65  class StreamInfo(BaseModel):
   66      name: str
   67      kind: StreamKind
   68      frames: int
   69  
   70  
   71  class ReplaySessionInfo(BaseModel):
   72      session_id: str
   73      # The robot that recorded the session (from the file or its root), never the active robot.
   74      # None only for a file whose header never named a registered robot (status not valid / empty).
   75      robot_id: Optional[RobotId]
   76      robot_display_name: Optional[str] = None
   77      robot_model: Optional[str] = None
   78      schema_version: int
   79      source_type: SourceType
   80      source: Literal["REPLAY"] = REPLAY_SOURCE
   81      file_name: str
   82      status: SessionStatus
   83      started_at_ns: Optional[int] = None
   84      ended_at_ns: Optional[int] = None
   85      duration_ns: Optional[int] = None
   86      frame_count: int = 0
   87      available_streams: list[StreamInfo] = Field(default_factory=list)
   88      created_at: Optional[float] = Field(None, description="Epoch milliseconds (file modification time)")
   89      notes: Optional[str] = None
   90      issues: list[ReplayIssue] = Field(default_factory=list)
   91  
   92      @model_validator(mode="after")
   93      def _owned(self) -> "ReplaySessionInfo":
   94          if self.robot_id is None and self.status in ("valid", "empty"):
   95              raise ValueError("a readable session belongs to a robot")
   96          if self.status != "valid" and self.frame_count:
   97              raise ValueError("only a valid session has frames")
   98          return self
   99  
  100  
  101  class ReplaySessionList(BaseModel):
  102      source: Literal["REPLAY"] = REPLAY_SOURCE
  103      sessions: list[ReplaySessionInfo]
  104      # Where sessions are looked for (names only), and why a root was skipped.
  105      roots: list[str] = Field(default_factory=list)
  106      issues: list[ReplayIssue] = Field(default_factory=list)
  107  
  108  
  109  class ReplayFrame(BaseModel):
  110      """One recorded frame. ``payload`` is data only: never evaluated, executed or dispatched."""
  111  
  112      sequence: int
  113      timestamp_ns: int
  114      # timestamp_ns minus the session start: small enough for exact browser numbers (absolute ns exceed 2^53).
  115      offset_ns: int = 0
  116      robot_id: RobotId
  117      stream: str
  118      kind: StreamKind
  119      payload: dict[str, Any]
  120      source: Literal["REPLAY"] = REPLAY_SOURCE
  121  
  122  
  123  class ReplayFramePage(BaseModel):
  124      session_id: str
  125      robot_id: RobotId
  126      source: Literal["REPLAY"] = REPLAY_SOURCE
  127      frames: list[ReplayFrame]
  128      total: int
  129      # Cursor for the next page (pass as after_sequence), None at the end.
  130      next_after_sequence: Optional[int] = None
  131  
  132  
  133  class ReplayState(BaseModel):
  134      """What the replay shows at one instant: the latest recorded frame of each stream at or before
  135      ``at_ns`` (nothing after it, nothing interpolated) and the recorded events up to it."""
  136  
  137      session_id: str
  138      robot_id: RobotId
  139      source: Literal["REPLAY"] = REPLAY_SOURCE
  140      at_ns: int
  141      offset_ns: int
  142      started_at_ns: int
  143      ended_at_ns: int
  144      duration_ns: int
  145      # Index (0-based) of the last frame at or before at_ns; None before the first frame.
  146      frame_index: Optional[int] = None
  147      frames_seen: int = 0
  148      streams: list[ReplayFrame] = Field(default_factory=list)
  149      # The most recent command / log events at or before at_ns, oldest first (bounded).
  150      events: list[ReplayFrame] = Field(default_factory=list)
  151  
  152  
  153  class ReplayImportRequest(BaseModel):
  154      """A replay file as data. The name is a plain file name (no directories); nothing is executed."""
  155  
  156      model_config = {"extra": "forbid"}
  157  
  158      file_name: str = Field(min_length=1, max_length=80, pattern=r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}(\.[A-Za-z0-9]{1,12}){0,2}$")
  159      content: str = Field(min_length=1)
  160      # Needed for a header-less Section 30 file; a dashboard file names its robot itself.
  161      robot_id: Optional[RobotId] = None
  162  
  163  
  164  class ReplayImportResult(BaseModel):
  165      source: Literal["REPLAY"] = REPLAY_SOURCE
  166      session: ReplaySessionInfo
  167      stored_as: str
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral recorded-session replay models (Stage 29). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Replay is observational: recorded frames are data, shown as the robot's past. | Statement / continuation | Contributes Replay is observational: recorded frames are data, shown as the robot's past. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Every replay response carries ``source = "REPLAY"`` (never LIVE / MOCK / ROS) | Statement / continuation | Contributes Every replay response carries ``source = "REPLAY"`` (never LIVE / MOCK / ROS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | and the robot that recorded the session; the active robot selection never | Statement / continuation | Contributes and the robot that recorded the session; the active robot selection never to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | changes it. Recorded command events (teleop, motion, manipulation, | Statement / continuation | Contributes changes it. Recorded command events (teleop, motion, manipulation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | navigation, AI tasks) are displayed and never re-issued. | Statement / continuation | Contributes navigation, AI tasks) are displayed and never re-issued. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | GET  /api/replay/sessions                          discovered sessions (metadata only) | Statement / continuation | Contributes GET /api/replay/sessions discovered sessions (metadata only) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | GET  /api/replay/sessions/{session_id}             one session's metadata and issues | Statement / continuation | Contributes GET /api/replay/sessions/{session_id} one session's metadata and issues to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | GET  /api/replay/sessions/{session_id}/frames      bounded page of frames (cursor: after_sequence) | Statement / continuation | Contributes GET /api/replay/sessions/{session_id}/frames bounded page of frames (cursor: after_sequence) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | GET  /api/replay/sessions/{session_id}/state       replay-visible state at a timestamp (seek) | Statement / continuation | Contributes GET /api/replay/sessions/{session_id}/state replay-visible state at a timestamp (seek) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | POST /api/replay/import                            validate and store a session file (data only) | Statement / continuation | Contributes POST /api/replay/import validate and store a session file (data only) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from typing import Any, Literal, Optional | Python import | from typing import Any, Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from pydantic import BaseModel, Field, model_validator | Python import | from pydantic import BaseModel, Field, model_validator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | REPLAY_SOURCE = "REPLAY" | Assignment / annotation | Updates REPLAY_SOURCE from 'REPLAY'. | Evaluated in module / file scope; state changes may affect later calls. | REPLAY_SOURCE |
| 25 | # Dashboard replay format versions this backend reads; anything newer is refused, never guessed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | SUPPORTED_SCHEMA_VERSIONS = (1,) | Assignment / annotation | Updates SUPPORTED_SCHEMA_VERSIONS from (1,). | Evaluated in module / file scope; state changes may affect later calls. | SUPPORTED_SCHEMA_VERSIONS |
| 27 | CURRENT_SCHEMA_VERSION = 1 | Assignment / annotation | Updates CURRENT_SCHEMA_VERSION from 1. | Evaluated in module / file scope; state changes may affect later calls. | CURRENT_SCHEMA_VERSION |
| 28 | SESSION_ID_PATTERN = r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,95}$" | Assignment / annotation | Updates SESSION_ID_PATTERN from '^[A-Za-z0-9][A-Za-z0-9_.:-]{0,95}$'. | Evaluated in module / file scope; state changes may affect later calls. | SESSION_ID_PATTERN |
| 29 | STREAM_PATTERN = r"^[a-z][a-z0-9_.-]{0,63}$" | Assignment / annotation | Updates STREAM_PATTERN from '^[a-z][a-z0-9_.-]{0,63}$'. | Evaluated in module / file scope; state changes may affect later calls. | STREAM_PATTERN |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | # How a stream is shown. Command events are history: displayed, never dispatched. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | StreamKind = Literal["telemetry", "command_event", "log", "unknown"] | Assignment / annotation | Updates StreamKind from Literal['telemetry', 'command_event', 'log', 'unknown']. | Evaluated in module / file scope; state changes may affect later calls. | StreamKind |
| 33 | SessionStatus = Literal["valid", "invalid", "empty", "unsupported_schema"] | Assignment / annotation | Updates SessionStatus from Literal['valid', 'invalid', 'empty', 'unsupported_schema']. | Evaluated in module / file scope; state changes may affect later calls. | SessionStatus |
| 34 | SourceType = Literal["booster_section30", "dashboard"] | Assignment / annotation | Updates SourceType from Literal['booster_section30', 'dashboard']. | Evaluated in module / file scope; state changes may affect later calls. | SourceType |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | TELEMETRY_STREAMS = frozenset({ | Assignment / annotation | Updates TELEMETRY_STREAMS from frozenset({'imu', 'odometry', 'low_level_state', 'posture_state', 'arm_state', 'head_state', 'battery_state', 'system_health', 'mode_status', 'locomotion_super…. | Evaluated in module / file scope; state changes may affect later calls. | TELEMETRY_STREAMS |
| 37 | "imu", "odometry", "low_level_state", "posture_state", "arm_state", "head_state", "battery_state", | Statement / continuation | Contributes "imu", "odometry", "low_level_state", "posture_state", "arm_state", "head_state", "battery_state", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "system_health", "mode_status", "locomotion_supervisor", "sensors", "health", "safety", "perception", | Statement / continuation | Contributes "system_health", "mode_status", "locomotion_supervisor", "sensors", "health", "safety", "perception", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "navigation_state", "manipulation_state", "joint_state", "robot_state", | Statement / continuation | Contributes "navigation_state", "manipulation_state", "joint_state", "robot_state", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | COMMAND_EVENT_STREAMS = frozenset({ | Assignment / annotation | Updates COMMAND_EVENT_STREAMS from frozenset({'keyboard_teleop', 'gamepad_teleop', 'remote_controller', 'action_validation', 'action_sequence', 'trained_trajectory', 'teleop', 'motion', 'manipul…. | Evaluated in module / file scope; state changes may affect later calls. | COMMAND_EVENT_STREAMS |
| 42 | "keyboard_teleop", "gamepad_teleop", "remote_controller", "action_validation", "action_sequence", | Statement / continuation | Contributes "keyboard_teleop", "gamepad_teleop", "remote_controller", "action_validation", "action_sequence", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "trained_trajectory", "teleop", "motion", "manipulation", "navigation", "ai_task", | Statement / continuation | Contributes "trained_trajectory", "teleop", "motion", "manipulation", "navigation", "ai_task", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | LOG_STREAMS = frozenset({"log", "logs"}) | Assignment / annotation | Updates LOG_STREAMS from frozenset({'log', 'logs'}). | Evaluated in module / file scope; state changes may affect later calls. | LOG_STREAMS |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def stream_kind(stream: str) -&gt; StreamKind: | Function definition | Binds stream_kind with arguments stream: str . | Defines the callable during module or class initialization; body runs on invocation. | stream_kind |
| 49 | if stream in TELEMETRY_STREAMS: | Conditional | Checks stream in TELEMETRY_STREAMS. | Only the matching branch executes in stream_kind. | Branch body |
| 50 | return "telemetry" | Return | Exits with 'telemetry'. | Control and any result return to the caller. | Caller |
| 51 | if stream in COMMAND_EVENT_STREAMS: | Conditional | Checks stream in COMMAND_EVENT_STREAMS. | Only the matching branch executes in stream_kind. | Branch body |
| 52 | return "command_event" | Return | Exits with 'command_event'. | Control and any result return to the caller. | Caller |
| 53 | if stream in LOG_STREAMS: | Conditional | Checks stream in LOG_STREAMS. | Only the matching branch executes in stream_kind. | Branch body |
| 54 | return "log" | Return | Exits with 'log'. | Control and any result return to the caller. | Caller |
| 55 | return "unknown" | Return | Exits with 'unknown'. | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | class ReplayIssue(BaseModel): | Class definition | Binds ReplayIssue with bases BaseModel. | Class body is evaluated when the definition is reached. | ReplayIssue |
| 59 | severity: Literal["info", "warning", "error"] | Assignment / annotation | Updates severity from (annotation only). | Evaluated in ReplayIssue; state changes may affect later calls. | severity |
| 60 | code: str | Assignment / annotation | Updates code from (annotation only). | Evaluated in ReplayIssue; state changes may affect later calls. | code |
| 61 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in ReplayIssue; state changes may affect later calls. | message |
| 62 | line: Optional[int] = None | Assignment / annotation | Updates line from None. | Evaluated in ReplayIssue; state changes may affect later calls. | line |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | class StreamInfo(BaseModel): | Class definition | Binds StreamInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | StreamInfo |
| 66 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in StreamInfo; state changes may affect later calls. | name |
| 67 | kind: StreamKind | Assignment / annotation | Updates kind from (annotation only). | Evaluated in StreamInfo; state changes may affect later calls. | kind |
| 68 | frames: int | Assignment / annotation | Updates frames from (annotation only). | Evaluated in StreamInfo; state changes may affect later calls. | frames |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | class ReplaySessionInfo(BaseModel): | Class definition | Binds ReplaySessionInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | ReplaySessionInfo |
| 72 | session_id: str | Assignment / annotation | Updates session_id from (annotation only). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | session_id |
| 73 | # The robot that recorded the session (from the file or its root), never the active robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | # None only for a file whose header never named a registered robot (status not valid / empty). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | robot_id: Optional[RobotId] | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | robot_id |
| 76 | robot_display_name: Optional[str] = None | Assignment / annotation | Updates robot_display_name from None. | Evaluated in ReplaySessionInfo; state changes may affect later calls. | robot_display_name |
| 77 | robot_model: Optional[str] = None | Assignment / annotation | Updates robot_model from None. | Evaluated in ReplaySessionInfo; state changes may affect later calls. | robot_model |
| 78 | schema_version: int | Assignment / annotation | Updates schema_version from (annotation only). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | schema_version |
| 79 | source_type: SourceType | Assignment / annotation | Updates source_type from (annotation only). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | source_type |
| 80 | source: Literal["REPLAY"] = REPLAY_SOURCE | Assignment / annotation | Updates source from REPLAY_SOURCE. | Evaluated in ReplaySessionInfo; state changes may affect later calls. | source |
| 81 | file_name: str | Assignment / annotation | Updates file_name from (annotation only). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | file_name |
| 82 | status: SessionStatus | Assignment / annotation | Updates status from (annotation only). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | status |
| 83 | started_at_ns: Optional[int] = None | Assignment / annotation | Updates started_at_ns from None. | Evaluated in ReplaySessionInfo; state changes may affect later calls. | started_at_ns |
| 84 | ended_at_ns: Optional[int] = None | Assignment / annotation | Updates ended_at_ns from None. | Evaluated in ReplaySessionInfo; state changes may affect later calls. | ended_at_ns |
| 85 | duration_ns: Optional[int] = None | Assignment / annotation | Updates duration_ns from None. | Evaluated in ReplaySessionInfo; state changes may affect later calls. | duration_ns |
| 86 | frame_count: int = 0 | Assignment / annotation | Updates frame_count from 0. | Evaluated in ReplaySessionInfo; state changes may affect later calls. | frame_count |
| 87 | available_streams: list[StreamInfo] = Field(default_factory=list) | Assignment / annotation | Updates available_streams from Field(default_factory=list). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | available_streams |
| 88 | created_at: Optional[float] = Field(None, description="Epoch milliseconds (file modification time)") | Assignment / annotation | Updates created_at from Field(None, description='Epoch milliseconds (file modification time)'). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | created_at |
| 89 | notes: Optional[str] = None | Assignment / annotation | Updates notes from None. | Evaluated in ReplaySessionInfo; state changes may affect later calls. | notes |
| 90 | issues: list[ReplayIssue] = Field(default_factory=list) | Assignment / annotation | Updates issues from Field(default_factory=list). | Evaluated in ReplaySessionInfo; state changes may affect later calls. | issues |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | @model_validator(mode="after") | Function or method call | Applies model_validator to the configured arguments. | Runs when ReplaySessionInfo reaches the expression. | model_validator |
| 93 | def _owned(self) -&gt; "ReplaySessionInfo": | Function definition | Binds _owned with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _owned |
| 94 | if self.robot_id is None and self.status in ("valid", "empty"): | Conditional | Checks self.robot_id is None and self.status in ('valid', 'empty'). | Only the matching branch executes in ReplaySessionInfo._owned. | Branch body |
| 95 | raise ValueError("a readable session belongs to a robot") | Exception | Raises ValueError('a readable session belongs to a robot'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 96 | if self.status != "valid" and self.frame_count: | Conditional | Checks self.status != 'valid' and self.frame_count. | Only the matching branch executes in ReplaySessionInfo._owned. | Branch body |
| 97 | raise ValueError("only a valid session has frames") | Exception | Raises ValueError('only a valid session has frames'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 98 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | class ReplaySessionList(BaseModel): | Class definition | Binds ReplaySessionList with bases BaseModel. | Class body is evaluated when the definition is reached. | ReplaySessionList |
| 102 | source: Literal["REPLAY"] = REPLAY_SOURCE | Assignment / annotation | Updates source from REPLAY_SOURCE. | Evaluated in ReplaySessionList; state changes may affect later calls. | source |
| 103 | sessions: list[ReplaySessionInfo] | Assignment / annotation | Updates sessions from (annotation only). | Evaluated in ReplaySessionList; state changes may affect later calls. | sessions |
| 104 | # Where sessions are looked for (names only), and why a root was skipped. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | roots: list[str] = Field(default_factory=list) | Assignment / annotation | Updates roots from Field(default_factory=list). | Evaluated in ReplaySessionList; state changes may affect later calls. | roots |
| 106 | issues: list[ReplayIssue] = Field(default_factory=list) | Assignment / annotation | Updates issues from Field(default_factory=list). | Evaluated in ReplaySessionList; state changes may affect later calls. | issues |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | class ReplayFrame(BaseModel): | Class definition | Binds ReplayFrame with bases BaseModel. | Class body is evaluated when the definition is reached. | ReplayFrame |
| 110 | """One recorded frame. ``payload`` is data only: never evaluated, executed or dispatched.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | sequence: int | Assignment / annotation | Updates sequence from (annotation only). | Evaluated in ReplayFrame; state changes may affect later calls. | sequence |
| 113 | timestamp_ns: int | Assignment / annotation | Updates timestamp_ns from (annotation only). | Evaluated in ReplayFrame; state changes may affect later calls. | timestamp_ns |
| 114 | # timestamp_ns minus the session start: small enough for exact browser numbers (absolute ns exceed 2^53). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | offset_ns: int = 0 | Assignment / annotation | Updates offset_ns from 0. | Evaluated in ReplayFrame; state changes may affect later calls. | offset_ns |
| 116 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in ReplayFrame; state changes may affect later calls. | robot_id |
| 117 | stream: str | Assignment / annotation | Updates stream from (annotation only). | Evaluated in ReplayFrame; state changes may affect later calls. | stream |
| 118 | kind: StreamKind | Assignment / annotation | Updates kind from (annotation only). | Evaluated in ReplayFrame; state changes may affect later calls. | kind |
| 119 | payload: dict[str, Any] | Assignment / annotation | Updates payload from (annotation only). | Evaluated in ReplayFrame; state changes may affect later calls. | payload |
| 120 | source: Literal["REPLAY"] = REPLAY_SOURCE | Assignment / annotation | Updates source from REPLAY_SOURCE. | Evaluated in ReplayFrame; state changes may affect later calls. | source |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | class ReplayFramePage(BaseModel): | Class definition | Binds ReplayFramePage with bases BaseModel. | Class body is evaluated when the definition is reached. | ReplayFramePage |
| 124 | session_id: str | Assignment / annotation | Updates session_id from (annotation only). | Evaluated in ReplayFramePage; state changes may affect later calls. | session_id |
| 125 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in ReplayFramePage; state changes may affect later calls. | robot_id |
| 126 | source: Literal["REPLAY"] = REPLAY_SOURCE | Assignment / annotation | Updates source from REPLAY_SOURCE. | Evaluated in ReplayFramePage; state changes may affect later calls. | source |
| 127 | frames: list[ReplayFrame] | Assignment / annotation | Updates frames from (annotation only). | Evaluated in ReplayFramePage; state changes may affect later calls. | frames |
| 128 | total: int | Assignment / annotation | Updates total from (annotation only). | Evaluated in ReplayFramePage; state changes may affect later calls. | total |
| 129 | # Cursor for the next page (pass as after_sequence), None at the end. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | next_after_sequence: Optional[int] = None | Assignment / annotation | Updates next_after_sequence from None. | Evaluated in ReplayFramePage; state changes may affect later calls. | next_after_sequence |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | class ReplayState(BaseModel): | Class definition | Binds ReplayState with bases BaseModel. | Class body is evaluated when the definition is reached. | ReplayState |
| 134 | """What the replay shows at one instant: the latest recorded frame of each stream at or before | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 135 | ``at_ns`` (nothing after it, nothing interpolated) and the recorded events up to it.""" | Statement / continuation | Contributes ``at_ns`` (nothing after it, nothing interpolated) and the recorded events up to it.""" to the surrounding expression, declaration or configuration. | Interpreted in ReplayState; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | session_id: str | Assignment / annotation | Updates session_id from (annotation only). | Evaluated in ReplayState; state changes may affect later calls. | session_id |
| 138 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in ReplayState; state changes may affect later calls. | robot_id |
| 139 | source: Literal["REPLAY"] = REPLAY_SOURCE | Assignment / annotation | Updates source from REPLAY_SOURCE. | Evaluated in ReplayState; state changes may affect later calls. | source |
| 140 | at_ns: int | Assignment / annotation | Updates at_ns from (annotation only). | Evaluated in ReplayState; state changes may affect later calls. | at_ns |
| 141 | offset_ns: int | Assignment / annotation | Updates offset_ns from (annotation only). | Evaluated in ReplayState; state changes may affect later calls. | offset_ns |
| 142 | started_at_ns: int | Assignment / annotation | Updates started_at_ns from (annotation only). | Evaluated in ReplayState; state changes may affect later calls. | started_at_ns |
| 143 | ended_at_ns: int | Assignment / annotation | Updates ended_at_ns from (annotation only). | Evaluated in ReplayState; state changes may affect later calls. | ended_at_ns |
| 144 | duration_ns: int | Assignment / annotation | Updates duration_ns from (annotation only). | Evaluated in ReplayState; state changes may affect later calls. | duration_ns |
| 145 | # Index (0-based) of the last frame at or before at_ns; None before the first frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 | frame_index: Optional[int] = None | Assignment / annotation | Updates frame_index from None. | Evaluated in ReplayState; state changes may affect later calls. | frame_index |
| 147 | frames_seen: int = 0 | Assignment / annotation | Updates frames_seen from 0. | Evaluated in ReplayState; state changes may affect later calls. | frames_seen |
| 148 | streams: list[ReplayFrame] = Field(default_factory=list) | Assignment / annotation | Updates streams from Field(default_factory=list). | Evaluated in ReplayState; state changes may affect later calls. | streams |
| 149 | # The most recent command / log events at or before at_ns, oldest first (bounded). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | events: list[ReplayFrame] = Field(default_factory=list) | Assignment / annotation | Updates events from Field(default_factory=list). | Evaluated in ReplayState; state changes may affect later calls. | events |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | class ReplayImportRequest(BaseModel): | Class definition | Binds ReplayImportRequest with bases BaseModel. | Class body is evaluated when the definition is reached. | ReplayImportRequest |
| 154 | """A replay file as data. The name is a plain file name (no directories); nothing is executed.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | model_config = {"extra": "forbid"} | Assignment / annotation | Updates model_config from {'extra': 'forbid'}. | Evaluated in ReplayImportRequest; state changes may affect later calls. | model_config |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | file_name: str = Field(min_length=1, max_length=80, pattern=r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}(\\.[A-Za-z0-9]{1,12}){0,2}$") | Assignment / annotation | Updates file_name from Field(min_length=1, max_length=80, pattern='^[A-Za-z0-9][A-Za-z0-9_-]{0,63}(\\\\.[A-Za-z0-9]{1,12}){0,2}$'). | Evaluated in ReplayImportRequest; state changes may affect later calls. | file_name |
| 159 | content: str = Field(min_length=1) | Assignment / annotation | Updates content from Field(min_length=1). | Evaluated in ReplayImportRequest; state changes may affect later calls. | content |
| 160 | # Needed for a header-less Section 30 file; a dashboard file names its robot itself. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | robot_id: Optional[RobotId] = None | Assignment / annotation | Updates robot_id from None. | Evaluated in ReplayImportRequest; state changes may affect later calls. | robot_id |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | class ReplayImportResult(BaseModel): | Class definition | Binds ReplayImportResult with bases BaseModel. | Class body is evaluated when the definition is reached. | ReplayImportResult |
| 165 | source: Literal["REPLAY"] = REPLAY_SOURCE | Assignment / annotation | Updates source from REPLAY_SOURCE. | Evaluated in ReplayImportResult; state changes may affect later calls. | source |
| 166 | session: ReplaySessionInfo | Assignment / annotation | Updates session from (annotation only). | Evaluated in ReplayImportResult; state changes may affect later calls. | session |
| 167 | stored_as: str | Assignment / annotation | Updates stored_as from (annotation only). | Evaluated in ReplayImportResult; state changes may affect later calls. | stored_as |

<a id="f-34ac90ae905cc3"></a>

#### 10.276 Booster_T2/dashboard/backend/app/models/robot_api.py

- Package and format — · python · dashboard Python service. 94 lines.
- Role Models of the canonical robot-scoped routes ``/api/robots/{robot_id}/...`` (Stage 06)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/robots.py](#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43).
- Definitions RobotPathStatus L18, RobotRuntimeStatus L28, RobotStatusResponse L52, RobotCapabilityEntry L76, RobotCapabilitiesResponse L81.

**Original source with line numbers**

```python
    1  """Models of the canonical robot-scoped routes ``/api/robots/{robot_id}/...`` (Stage 06).
    2  
    3  Every model names its robot in a required ``robot_id``: the robot in the
    4  request path after resolution, i.e. the robot the data is about.
    5  """
    6  
    7  from __future__ import annotations
    8  
    9  from typing import Optional
   10  
   11  from pydantic import BaseModel, Field
   12  
   13  from app.models.common import ErrorCode, ExecutionMode
   14  from app.models.robots import CapabilityKey, CapabilitySupport, IntegrationState, RobotId
   15  from app.models.status import CapabilityStatus, DataSource
   16  
   17  
   18  class RobotPathStatus(BaseModel):
   19      """Whether this backend can serve one capability for the robot now."""
   20  
   21      key: CapabilityKey
   22      available: bool
   23      detail: str
   24      # Error a request on this path would get; None when available.
   25      error_code: Optional[ErrorCode] = None
   26  
   27  
   28  class RobotRuntimeStatus(BaseModel):
   29      """Lightweight runtime summary from the robot's adapter (Stage 07).
   30  
   31      Answering it never creates a runtime, connects or opens a transport.
   32      Lifecycle and connection: ``RobotRuntimeSnapshot`` (Stage 10); health:
   33      ``RobotHealthSnapshot`` (Stage 11).
   34      """
   35  
   36      # A runtime or data source for this robot exists in this backend process.
   37      loaded: bool
   38      # The adapter's dashboard paths (telemetry / teleop / motions) are bound to it.
   39      attached: bool
   40      # Whether any path of this robot can command physical motion. False for
   41      # every robot until Stage 43.
   42      physical_commands_enabled: bool
   43      detail: str
   44      # Stage 10 lifecycle facts. Can this process give the runtime up (stop
   45      # and unload) without exiting, and if not, why.
   46      releasable: bool = True
   47      release_detail: Optional[str] = None
   48      # Why the runtime cannot be loaded here (e.g. missing configuration), or None.
   49      unavailable_reason: Optional[str] = None
   50  
   51  
   52  class RobotStatusResponse(BaseModel):
   53      """GET /api/robots/{robot_id}/status: what the dashboard can do with this robot.
   54  
   55      Metadata only. Answering it never loads a robot runtime. Connection and
   56      health states are Stages 10 and 11.
   57      """
   58  
   59      robot_id: RobotId
   60      server_time: float = Field(description="Unix epoch milliseconds")
   61      name: str
   62      integration_state: IntegrationState
   63      selectable: bool
   64      # Whether the operator has selected this robot. Selection only: it does
   65      # not grant command authority and says nothing about the data source.
   66      selected: bool
   67      # Source of this robot's data in this backend; None when it has none.
   68      source: Optional[DataSource]
   69      # Mode of this robot's command paths; None when it has none.
   70      execution_mode: Optional[ExecutionMode]
   71      # Backend paths that exist today: telemetry, teleop, motions.
   72      paths: list[RobotPathStatus]
   73      runtime: RobotRuntimeStatus
   74  
   75  
   76  class RobotCapabilityEntry(BaseModel):
   77      key: CapabilityKey
   78      support: CapabilitySupport
   79  
   80  
   81  class RobotCapabilitiesResponse(BaseModel):
   82      """GET /api/robots/{robot_id}/capabilities.
   83  
   84      ``capabilities``: descriptor level, all nine areas, always present.
   85      ``runtime``: the runtime capability states reported by this robot's data
   86      source (vocabulary of that runtime), None when the backend has no data
   87      source for the robot.
   88      """
   89  
   90      robot_id: RobotId
   91      server_time: float = Field(description="Unix epoch milliseconds")
   92      integration_state: IntegrationState
   93      capabilities: list[RobotCapabilityEntry]
   94      runtime: Optional[list[CapabilityStatus]]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Models of the canonical robot-scoped routes ``/api/robots/{robot_id}/...`` (Stage 06). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Every model names its robot in a required ``robot_id``: the robot in the | Statement / continuation | Contributes Every model names its robot in a required ``robot_id``: the robot in the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | request path after resolution, i.e. the robot the data is about. | Statement / continuation | Contributes request path after resolution, i.e. the robot the data is about. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.models.common import ErrorCode, ExecutionMode | Python import | from app.models.common import ErrorCode, ExecutionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.models.robots import CapabilityKey, CapabilitySupport, IntegrationState, RobotId | Python import | from app.models.robots import CapabilityKey, CapabilitySupport, IntegrationState, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.status import CapabilityStatus, DataSource | Python import | from app.models.status import CapabilityStatus, DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | class RobotPathStatus(BaseModel): | Class definition | Binds RobotPathStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotPathStatus |
| 19 | """Whether this backend can serve one capability for the robot now.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | key: CapabilityKey | Assignment / annotation | Updates key from (annotation only). | Evaluated in RobotPathStatus; state changes may affect later calls. | key |
| 22 | available: bool | Assignment / annotation | Updates available from (annotation only). | Evaluated in RobotPathStatus; state changes may affect later calls. | available |
| 23 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in RobotPathStatus; state changes may affect later calls. | detail |
| 24 | # Error a request on this path would get; None when available. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | error_code: Optional[ErrorCode] = None | Assignment / annotation | Updates error_code from None. | Evaluated in RobotPathStatus; state changes may affect later calls. | error_code |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | class RobotRuntimeStatus(BaseModel): | Class definition | Binds RobotRuntimeStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotRuntimeStatus |
| 29 | """Lightweight runtime summary from the robot's adapter (Stage 07). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | Answering it never creates a runtime, connects or opens a transport. | Statement / continuation | Contributes Answering it never creates a runtime, connects or opens a transport. to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeStatus; effects depend on adjacent lines. | Enclosing construct |
| 32 | Lifecycle and connection: ``RobotRuntimeSnapshot`` (Stage 10); health: | Statement / continuation | Contributes Lifecycle and connection: ``RobotRuntimeSnapshot`` (Stage 10); health: to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeStatus; effects depend on adjacent lines. | Enclosing construct |
| 33 | ``RobotHealthSnapshot`` (Stage 11). | Statement / continuation | Contributes ``RobotHealthSnapshot`` (Stage 11). to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeStatus; effects depend on adjacent lines. | Enclosing construct |
| 34 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeStatus; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | # A runtime or data source for this robot exists in this backend process. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | loaded: bool | Assignment / annotation | Updates loaded from (annotation only). | Evaluated in RobotRuntimeStatus; state changes may affect later calls. | loaded |
| 38 | # The adapter's dashboard paths (telemetry / teleop / motions) are bound to it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | attached: bool | Assignment / annotation | Updates attached from (annotation only). | Evaluated in RobotRuntimeStatus; state changes may affect later calls. | attached |
| 40 | # Whether any path of this robot can command physical motion. False for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | # every robot until Stage 43. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | physical_commands_enabled: bool | Assignment / annotation | Updates physical_commands_enabled from (annotation only). | Evaluated in RobotRuntimeStatus; state changes may affect later calls. | physical_commands_enabled |
| 43 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in RobotRuntimeStatus; state changes may affect later calls. | detail |
| 44 | # Stage 10 lifecycle facts. Can this process give the runtime up (stop | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | # and unload) without exiting, and if not, why. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | releasable: bool = True | Assignment / annotation | Updates releasable from True. | Evaluated in RobotRuntimeStatus; state changes may affect later calls. | releasable |
| 47 | release_detail: Optional[str] = None | Assignment / annotation | Updates release_detail from None. | Evaluated in RobotRuntimeStatus; state changes may affect later calls. | release_detail |
| 48 | # Why the runtime cannot be loaded here (e.g. missing configuration), or None. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | unavailable_reason: Optional[str] = None | Assignment / annotation | Updates unavailable_reason from None. | Evaluated in RobotRuntimeStatus; state changes may affect later calls. | unavailable_reason |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | class RobotStatusResponse(BaseModel): | Class definition | Binds RobotStatusResponse with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotStatusResponse |
| 53 | """GET /api/robots/{robot_id}/status: what the dashboard can do with this robot. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | Metadata only. Answering it never loads a robot runtime. Connection and | Statement / continuation | Contributes Metadata only. Answering it never loads a robot runtime. Connection and to the surrounding expression, declaration or configuration. | Interpreted in RobotStatusResponse; effects depend on adjacent lines. | Enclosing construct |
| 56 | health states are Stages 10 and 11. | Statement / continuation | Contributes health states are Stages 10 and 11. to the surrounding expression, declaration or configuration. | Interpreted in RobotStatusResponse; effects depend on adjacent lines. | Enclosing construct |
| 57 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotStatusResponse; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | robot_id |
| 60 | server_time: float = Field(description="Unix epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Unix epoch milliseconds'). | Evaluated in RobotStatusResponse; state changes may affect later calls. | server_time |
| 61 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | name |
| 62 | integration_state: IntegrationState | Assignment / annotation | Updates integration_state from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | integration_state |
| 63 | selectable: bool | Assignment / annotation | Updates selectable from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | selectable |
| 64 | # Whether the operator has selected this robot. Selection only: it does | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | # not grant command authority and says nothing about the data source. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | selected: bool | Assignment / annotation | Updates selected from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | selected |
| 67 | # Source of this robot's data in this backend; None when it has none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | source: Optional[DataSource] | Assignment / annotation | Updates source from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | source |
| 69 | # Mode of this robot's command paths; None when it has none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | execution_mode: Optional[ExecutionMode] | Assignment / annotation | Updates execution_mode from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | execution_mode |
| 71 | # Backend paths that exist today: telemetry, teleop, motions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | paths: list[RobotPathStatus] | Assignment / annotation | Updates paths from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | paths |
| 73 | runtime: RobotRuntimeStatus | Assignment / annotation | Updates runtime from (annotation only). | Evaluated in RobotStatusResponse; state changes may affect later calls. | runtime |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | class RobotCapabilityEntry(BaseModel): | Class definition | Binds RobotCapabilityEntry with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotCapabilityEntry |
| 77 | key: CapabilityKey | Assignment / annotation | Updates key from (annotation only). | Evaluated in RobotCapabilityEntry; state changes may affect later calls. | key |
| 78 | support: CapabilitySupport | Assignment / annotation | Updates support from (annotation only). | Evaluated in RobotCapabilityEntry; state changes may affect later calls. | support |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | class RobotCapabilitiesResponse(BaseModel): | Class definition | Binds RobotCapabilitiesResponse with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotCapabilitiesResponse |
| 82 | """GET /api/robots/{robot_id}/capabilities. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | ``capabilities``: descriptor level, all nine areas, always present. | Statement / continuation | Contributes ``capabilities``: descriptor level, all nine areas, always present. to the surrounding expression, declaration or configuration. | Interpreted in RobotCapabilitiesResponse; effects depend on adjacent lines. | Enclosing construct |
| 85 | ``runtime``: the runtime capability states reported by this robot's data | Statement / continuation | Contributes ``runtime``: the runtime capability states reported by this robot's data to the surrounding expression, declaration or configuration. | Interpreted in RobotCapabilitiesResponse; effects depend on adjacent lines. | Enclosing construct |
| 86 | source (vocabulary of that runtime), None when the backend has no data | Statement / continuation | Contributes source (vocabulary of that runtime), None when the backend has no data to the surrounding expression, declaration or configuration. | Interpreted in RobotCapabilitiesResponse; effects depend on adjacent lines. | Enclosing construct |
| 87 | source for the robot. | Statement / continuation | Contributes source for the robot. to the surrounding expression, declaration or configuration. | Interpreted in RobotCapabilitiesResponse; effects depend on adjacent lines. | Enclosing construct |
| 88 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotCapabilitiesResponse; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in RobotCapabilitiesResponse; state changes may affect later calls. | robot_id |
| 91 | server_time: float = Field(description="Unix epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Unix epoch milliseconds'). | Evaluated in RobotCapabilitiesResponse; state changes may affect later calls. | server_time |
| 92 | integration_state: IntegrationState | Assignment / annotation | Updates integration_state from (annotation only). | Evaluated in RobotCapabilitiesResponse; state changes may affect later calls. | integration_state |
| 93 | capabilities: list[RobotCapabilityEntry] | Assignment / annotation | Updates capabilities from (annotation only). | Evaluated in RobotCapabilitiesResponse; state changes may affect later calls. | capabilities |
| 94 | runtime: Optional[list[CapabilityStatus]] | Assignment / annotation | Updates runtime from (annotation only). | Evaluated in RobotCapabilitiesResponse; state changes may affect later calls. | runtime |

<a id="f-7b82d3f2e3b9d7"></a>

#### 10.277 Booster_T2/dashboard/backend/app/models/robots.py

- Package and format — · python · dashboard Python service. 81 lines.
- Role Common dashboard robot identity and capability models..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/models/ai.py](#f-4aee6b9d0e4589), [Booster_T2/dashboard/backend/app/models/ai_tasks.py](#f-16e891cef7e7ab), [Booster_T2/dashboard/backend/app/models/api.py](#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/audio.py](#f-5b049c67ca26c3), [Booster_T2/dashboard/backend/app/models/cameras.py](#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/common.py](#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/config.py](#f-6c99e62fb7c914), [Booster_T2/dashboard/backend/app/models/health.py](#f-96006af9e9ff88), [Booster_T2/dashboard/backend/app/models/logs.py](#f-3f25d6a8f44163), [Booster_T2/dashboard/backend/app/models/manipulation.py](#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/mapping.py](#f-d7e49394fcacc4), [Booster_T2/dashboard/backend/app/models/motions.py](#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/navigation.py](#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/perception.py](#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/replay.py](#f-9fa64d75644311), [Booster_T2/dashboard/backend/app/models/robot_api.py](#f-34ac90ae905cc3), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/safety.py](part_037.md#f-916c41d8ee1cb6), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py](part_038.md#f-c4b402bfd10788), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/identity.py](part_039.md#f-89fd41027f1ac1), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](part_040.md#f-6bb586a2303358), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions RobotCapabilitySummary L48, RobotDescriptor L60, ActiveRobotResponse L80, selectable L72.

**Original source with line numbers**

```python
    1  """Common dashboard robot identity and capability models."""
    2  
    3  from typing import Literal, get_args
    4  
    5  from pydantic import BaseModel, computed_field
    6  
    7  
    8  IntegrationState = Literal[
    9      "active",
   10      "available",
   11      "integration_pending",
   12      "unavailable",
   13  ]
   14  
   15  # Only these integration states may become the active robot.
   16  SELECTABLE_STATES: frozenset[str] = frozenset({"active", "available"})
   17  
   18  
   19  RobotId = Literal[
   20      "booster_t2",
   21      "unitree_r1",
   22  ]
   23  
   24  
   25  # The nine capability areas locked in Stage 01 section 9, in page order.
   26  CapabilityKey = Literal[
   27      "telemetry",
   28      "teleop",
   29      "motions",
   30      "sensors",
   31      "perception",
   32      "navigation",
   33      "manipulation",
   34      "audio",
   35      "ai",
   36  ]
   37  CAPABILITY_KEYS: tuple[str, ...] = get_args(CapabilityKey)
   38  
   39  # Descriptor-level support of one capability (Stage 01 section 9, gap G7).
   40  CapabilitySupport = Literal[
   41      "supported",
   42      "unsupported",
   43      "integration_pending",
   44      "test_later",
   45  ]
   46  
   47  
   48  class RobotCapabilitySummary(BaseModel):
   49      telemetry: bool = False
   50      teleop: bool = False
   51      motions: bool = False
   52      sensors: bool = False
   53      perception: bool = False
   54      navigation: bool = False
   55      manipulation: bool = False
   56      audio: bool = False
   57      ai: bool = False
   58  
   59  
   60  class RobotDescriptor(BaseModel):
   61      id: RobotId
   62      name: str
   63      manufacturer: str
   64      model: str
   65      workspace: str
   66      adapter: str
   67      integration_state: IntegrationState
   68      capabilities: RobotCapabilitySummary
   69  
   70      @computed_field  # type: ignore[prop-decorator]
   71      @property
   72      def selectable(self) -> bool:
   73          """Whether the registry accepts this robot as the active robot.
   74  
   75          Sent to the browser so the selector does not duplicate the rule.
   76          """
   77          return self.integration_state in SELECTABLE_STATES
   78  
   79  
   80  class ActiveRobotResponse(BaseModel):
   81      robot: RobotDescriptor
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Common dashboard robot identity and capability models.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from typing import Literal, get_args | Python import | from typing import Literal, get_args | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from pydantic import BaseModel, computed_field | Python import | from pydantic import BaseModel, computed_field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | IntegrationState = Literal[ | Assignment / annotation | Updates IntegrationState from Literal['active', 'available', 'integration_pending', 'unavailable']. | Evaluated in module / file scope; state changes may affect later calls. | IntegrationState |
| 9 | "active", | Statement / continuation | Contributes "active", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | "available", | Statement / continuation | Contributes "available", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | "integration_pending", | Statement / continuation | Contributes "integration_pending", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | "unavailable", | Statement / continuation | Contributes "unavailable", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | # Only these integration states may become the active robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | SELECTABLE_STATES: frozenset[str] = frozenset({"active", "available"}) | Assignment / annotation | Updates SELECTABLE_STATES from frozenset({'active', 'available'}). | Evaluated in module / file scope; state changes may affect later calls. | SELECTABLE_STATES |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | RobotId = Literal[ | Assignment / annotation | Updates RobotId from Literal['booster_t2', 'unitree_r1']. | Evaluated in module / file scope; state changes may affect later calls. | RobotId |
| 20 | "booster_t2", | Statement / continuation | Contributes "booster_t2", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | "unitree_r1", | Statement / continuation | Contributes "unitree_r1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | # The nine capability areas locked in Stage 01 section 9, in page order. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | CapabilityKey = Literal[ | Assignment / annotation | Updates CapabilityKey from Literal['telemetry', 'teleop', 'motions', 'sensors', 'perception', 'navigation', 'manipulation', 'audio', 'ai']. | Evaluated in module / file scope; state changes may affect later calls. | CapabilityKey |
| 27 | "telemetry", | Statement / continuation | Contributes "telemetry", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | "teleop", | Statement / continuation | Contributes "teleop", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | "motions", | Statement / continuation | Contributes "motions", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | "sensors", | Statement / continuation | Contributes "sensors", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "perception", | Statement / continuation | Contributes "perception", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | "navigation", | Statement / continuation | Contributes "navigation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | "manipulation", | Statement / continuation | Contributes "manipulation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | "audio", | Statement / continuation | Contributes "audio", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | "ai", | Statement / continuation | Contributes "ai", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | CAPABILITY_KEYS: tuple[str, ...] = get_args(CapabilityKey) | Assignment / annotation | Updates CAPABILITY_KEYS from get_args(CapabilityKey). | Evaluated in module / file scope; state changes may affect later calls. | CAPABILITY_KEYS |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | # Descriptor-level support of one capability (Stage 01 section 9, gap G7). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | CapabilitySupport = Literal[ | Assignment / annotation | Updates CapabilitySupport from Literal['supported', 'unsupported', 'integration_pending', 'test_later']. | Evaluated in module / file scope; state changes may affect later calls. | CapabilitySupport |
| 41 | "supported", | Statement / continuation | Contributes "supported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "unsupported", | Statement / continuation | Contributes "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "integration_pending", | Statement / continuation | Contributes "integration_pending", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "test_later", | Statement / continuation | Contributes "test_later", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | class RobotCapabilitySummary(BaseModel): | Class definition | Binds RobotCapabilitySummary with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotCapabilitySummary |
| 49 | telemetry: bool = False | Assignment / annotation | Updates telemetry from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | telemetry |
| 50 | teleop: bool = False | Assignment / annotation | Updates teleop from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | teleop |
| 51 | motions: bool = False | Assignment / annotation | Updates motions from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | motions |
| 52 | sensors: bool = False | Assignment / annotation | Updates sensors from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | sensors |
| 53 | perception: bool = False | Assignment / annotation | Updates perception from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | perception |
| 54 | navigation: bool = False | Assignment / annotation | Updates navigation from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | navigation |
| 55 | manipulation: bool = False | Assignment / annotation | Updates manipulation from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | manipulation |
| 56 | audio: bool = False | Assignment / annotation | Updates audio from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | audio |
| 57 | ai: bool = False | Assignment / annotation | Updates ai from False. | Evaluated in RobotCapabilitySummary; state changes may affect later calls. | ai |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | class RobotDescriptor(BaseModel): | Class definition | Binds RobotDescriptor with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotDescriptor |
| 61 | id: RobotId | Assignment / annotation | Updates id from (annotation only). | Evaluated in RobotDescriptor; state changes may affect later calls. | id |
| 62 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in RobotDescriptor; state changes may affect later calls. | name |
| 63 | manufacturer: str | Assignment / annotation | Updates manufacturer from (annotation only). | Evaluated in RobotDescriptor; state changes may affect later calls. | manufacturer |
| 64 | model: str | Assignment / annotation | Updates model from (annotation only). | Evaluated in RobotDescriptor; state changes may affect later calls. | model |
| 65 | workspace: str | Assignment / annotation | Updates workspace from (annotation only). | Evaluated in RobotDescriptor; state changes may affect later calls. | workspace |
| 66 | adapter: str | Assignment / annotation | Updates adapter from (annotation only). | Evaluated in RobotDescriptor; state changes may affect later calls. | adapter |
| 67 | integration_state: IntegrationState | Assignment / annotation | Updates integration_state from (annotation only). | Evaluated in RobotDescriptor; state changes may affect later calls. | integration_state |
| 68 | capabilities: RobotCapabilitySummary | Assignment / annotation | Updates capabilities from (annotation only). | Evaluated in RobotDescriptor; state changes may affect later calls. | capabilities |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | @computed_field  # type: ignore[prop-decorator] | Statement / continuation | Contributes @computed_field # type: ignore[prop-decorator] to the surrounding expression, declaration or configuration. | Interpreted in RobotDescriptor; effects depend on adjacent lines. | Enclosing construct |
| 71 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotDescriptor; effects depend on adjacent lines. | Enclosing construct |
| 72 | def selectable(self) -&gt; bool: | Function definition | Binds selectable with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | selectable |
| 73 | """Whether the registry accepts this robot as the active robot. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | Sent to the browser so the selector does not duplicate the rule. | Statement / continuation | Contributes Sent to the browser so the selector does not duplicate the rule. to the surrounding expression, declaration or configuration. | Interpreted in RobotDescriptor.selectable; effects depend on adjacent lines. | Enclosing construct |
| 76 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotDescriptor.selectable; effects depend on adjacent lines. | Enclosing construct |
| 77 | return self.integration_state in SELECTABLE_STATES | Return | Exits with self.integration_state in SELECTABLE_STATES. | Control and any result return to the caller. | Caller |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | class ActiveRobotResponse(BaseModel): | Class definition | Binds ActiveRobotResponse with bases BaseModel. | Class body is evaluated when the definition is reached. | ActiveRobotResponse |
| 81 | robot: RobotDescriptor | Assignment / annotation | Updates robot from (annotation only). | Evaluated in ActiveRobotResponse; state changes may affect later calls. | robot |

