"""FastAPI entry point.

Run with scripts/start_dashboard.sh, then open http://127.0.0.1:8000.
The backend serves the built UI and the API on 127.0.0.1 only.

Architecture: browser -> REST/WebSocket -> this backend -> robot registry ->
robot adapter / runtime -> vendor high-level SDK. The browser never talks to
ROS, DDS or an SDK directly. API conventions: docs/stage06_common_backend_api.md.
"""

from __future__ import annotations

import os
import asyncio

import logging
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, AsyncIterator, Optional

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from app import __version__
from app.api.errors import install_error_handlers
from app.api.router import api_router
from app.config.settings import Settings, get_settings
from app.local_only import LocalOnlyMiddleware
from app.models.status import Severity
from app.robots.registry import RobotRegistry
from app.services.container import build_services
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
    feed: Optional[Any] = None,
    run_background: bool = True,
    registry: Optional[RobotRegistry] = None,
    physical_policy: Optional[Any] = None,
) -> FastAPI:
    """``physical_policy`` is a test-only injection point (Stage 22); production selects the policy for its configured runtime."""
    settings = settings or get_settings()
    services = build_services(settings, feed, registry, physical_policy)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        handler = LogServiceHandler(services.logs)
        logging.getLogger("app").addHandler(handler)
        services.logs.add(
            Severity.WARN if settings.mock_mode else Severity.INFO,
            "dashboard",
            f"Backend {__version__} started in {settings.mode} mode"
            + (f" (scenario: {settings.mock_scenario})" if settings.mock_mode else ""),
            category="backend", code="backend_started",
        )
        # Stage 10: the runtime manager starts the process's one runtime
        # (Booster feed) and records the outcome; a failed start is reported
        # by /api/health instead of preventing the dashboard from serving.
        # Dual-robot mock mode: co-hosted simulations start after the owner.
        await services.runtime_manager.start_all()
        if run_background:
            await services.hub.start()
        else:
            services.hub.tick()
        try:
            yield
        finally:
            await services.hub.stop()
            services.perception_runtime.shutdown()
            # RTAB-Map writes its database when it stops: wait for it (off the event loop).
            await asyncio.to_thread(services.mapping.shutdown)
            await services.runtime_manager.stop_all()
            logging.getLogger("app").removeHandler(handler)

    app = FastAPI(title="Robot Dashboard API", version=__version__, lifespan=lifespan)
    app.state.services = services
    # Simulation can opt into LAN access for one peer. The browser UI uses the same origin.
    lan = services.settings.profile in {"simulation", "simulation_ros"}
    app.add_middleware(LocalOnlyMiddleware,
                       lan_host=os.environ.get("DASHBOARD_BIND_ADDRESS") if lan else None,
                       lan_client=os.environ.get("DASHBOARD_LAN_CLIENT") if lan else None)

    # One error shape for every failure: {"detail": ApiErrorBody} (Stage 06).
    install_error_handlers(app)

    app.include_router(api_router)
    app.include_router(ws_router)

    # Serve the built frontend (frontend/dist) from the same local origin.
    if FRONTEND_DIST.is_dir():
        app.mount("/", SpaStaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")
    return app


app = create_app()
