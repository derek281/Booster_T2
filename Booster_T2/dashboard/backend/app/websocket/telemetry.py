"""/ws/telemetry: pushes snapshots and new log entries.

Message envelope (JSON):
    {"type": "hello",    "data": {"schema_version": int, "source": str, "robot_id": str}}
    {"type": "snapshot", "data": DashboardSnapshot}
    {"type": "logs",     "data": [LogEntry, ...]}

Snapshots arrive at the configured telemetry rate and double as a heartbeat.
"""

from __future__ import annotations

import asyncio
import logging

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.models.status import SCHEMA_VERSION
from app.services.container import Services

logger = logging.getLogger(__name__)
router = APIRouter()

# Initial log backfill sent to a newly connected client.
LOG_BACKFILL = 200


@router.websocket("/ws/telemetry")
async def telemetry(websocket: WebSocket) -> None:
    services: Services = websocket.app.state.services
    await websocket.accept()
    queue = services.hub.subscribe()
    try:
        await websocket.send_json(
            {"type": "hello",
             "data": {
                 "schema_version": SCHEMA_VERSION,
                 "source": services.status.source.value,
                 # Robot the feed serves (source identity), not the active selection.
                 "robot_id": services.status.robot_id,
             }}
        )
        backfill = services.logs.query(limit=LOG_BACKFILL)
        last_seq = services.logs.last_seq
        if backfill:
            await websocket.send_json(
                {"type": "logs", "data": [e.model_dump(mode="json") for e in backfill]}
            )
        while True:
            snap = await queue.get()
            await websocket.send_json({"type": "snapshot", "data": snap.model_dump(mode="json")})
            new_logs = services.logs.query(limit=500, after_seq=last_seq)
            if new_logs:
                last_seq = new_logs[-1].seq
                await websocket.send_json(
                    {"type": "logs", "data": [e.model_dump(mode="json") for e in new_logs]}
                )
    except (WebSocketDisconnect, asyncio.CancelledError):
        pass
    except Exception:  # noqa: BLE001 - one bad client must not affect others
        logger.exception("Telemetry WebSocket error")
    finally:
        services.hub.unsubscribe(queue)
