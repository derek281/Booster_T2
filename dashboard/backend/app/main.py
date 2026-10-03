"""FastAPI entry point.

Run with scripts/start_dashboard.sh, then open http://127.0.0.1:8000.
The backend serves the built UI and the API on 127.0.0.1 only.

Architecture: browser -> REST/WebSocket -> this backend -> ROS 2 -> C++ core
-> Booster SDK. The browser never talks to ROS or the SDK directly.
"""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from pathlib import Path
from typing import AsyncIterator, Optional

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from app import __version__
from app.api.router import api_router
from app.config.settings import Settings, get_settings
from app.local_only import LocalOnlyMiddleware
from app.models.status import Severity
from app.services.command_guard import ActiveRobotSource
from app.services.container import build_services
from app.services.feed import TelemetryFeed
from app.services.log_service import LogServiceHandler
from app.websocket.telemetry import router as ws_router

logger = logging.getLogger("app")

FRONTEND_DIST = Path(__file__).resolve().parents[2] / "frontend" / "dist"


class SpaStaticFiles(StaticFiles):
    """Static files with index.html fallback for client-side routes."""

    async def get_response(self, path, scope):  # type: ignore[no-untyped-def]
        try:
            return await super().get_response(path, scope)
        except StarletteHTTPException as exc:
            if exc.status_code == 404 and not path.startswith(("api", "ws")):
                return await super().get_response("index.html", scope)
            raise


def create_app(
    settings: Optional[Settings] = None,
    feed: Optional[TelemetryFeed] = None,
    run_background: bool = True,
    registry: Optional[ActiveRobotSource] = None,
) -> FastAPI:
    settings = settings or get_settings()
    services = build_services(settings, feed, registry)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        handler = LogServiceHandler(services.logs)
        logging.getLogger("app").addHandler(handler)
        services.logs.add(
            Severity.WARN if settings.mock_mode else Severity.INFO,
            "dashboard",
            f"Backend {__version__} started in {settings.mode} mode"
            + (f" (scenario: {settings.mock_scenario})" if settings.mock_mode else ""),
        )
        await services.feed.start()
        if run_background:
            await services.hub.start()
        else:
            services.hub.tick()
        try:
            yield
        finally:
            await services.hub.stop()
            await services.feed.stop()
            logging.getLogger("app").removeHandler(handler)

    app = FastAPI(title="Booster T2 Dashboard API", version=__version__, lifespan=lifespan)
    app.state.services = services
    # Only this computer may use the dashboard (see app/local_only.py). No CORS
    # middleware: the UI is served from the same origin, so cross-origin
    # browser requests are refused by default.
    app.add_middleware(LocalOnlyMiddleware)

    @app.exception_handler(RequestValidationError)
    async def _validation_error(_: Request, exc: RequestValidationError) -> JSONResponse:
        # The default handler echoes the raw input, which fails to serialize
        # for NaN/inf payloads and would turn a rejection into a 500.
        detail = [
            {"loc": list(err.get("loc", ())), "msg": err.get("msg", ""), "type": err.get("type", "")}
            for err in exc.errors()
        ]
        return JSONResponse(status_code=422, content={"detail": detail})

    app.include_router(api_router)
    app.include_router(ws_router)

    # Serve the built frontend (frontend/dist) from the same local origin.
    if FRONTEND_DIST.is_dir():
        app.mount("/", SpaStaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")
    return app


app = create_app()
