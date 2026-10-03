"""Translate raw bridge JSON into stable API models.

All functions are pure (time is passed in) so they are easy to unit test.
Rules:

* A field the bridge did not send stays ``None``; it is never guessed.
* A malformed message produces an ``ERROR`` state with a reason instead of
  raising, so one bad topic cannot take down the status endpoint.
* Freshness is always computed, and stale data is flagged as such.
"""

from __future__ import annotations

import json
from typing import Any, Optional

from app.models.status import (
    ApplicationState,
    BridgeStatus,
    CapabilityState,
    CapabilityStatus,
    Freshness,
    TeleopState,
    TeleopStatus,
    Velocity,
)
from app.robots.booster_t2.ros.topic_cache import CachedMessage


class TranslationError(ValueError):
    pass


def freshness(
    cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float
) -> Freshness:
    if cached is None:
        return Freshness(received=False, stale=True, stale_after_ms=stale_after_ms)
    age_ms = max(0, int((now_mono - cached.received_mono) * 1000))
    return Freshness(
        received=True,
        last_update=cached.received_wall_ms,
        age_ms=age_ms,
        stale=age_ms > stale_after_ms,
        stale_after_ms=stale_after_ms,
    )


def _parse_object(raw: str) -> dict[str, Any]:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise TranslationError(f"invalid JSON: {exc.msg}") from exc
    if not isinstance(data, dict):
        raise TranslationError("expected a JSON object")
    return data


def _bool(data: dict[str, Any], key: str) -> Optional[bool]:
    value = data.get(key)
    return value if isinstance(value, bool) else None


def _number(data: dict[str, Any], key: str) -> Optional[float]:
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return float(value)


def _str(data: dict[str, Any], key: str) -> Optional[str]:
    value = data.get(key)
    return value if isinstance(value, str) else None


# -- /booster_t2/bridge/status ----------------------------------------------


def translate_bridge_status(
    cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float
) -> BridgeStatus:
    fresh = freshness(cached, stale_after_ms, now_mono)
    if cached is None:
        return BridgeStatus(freshness=fresh)
    try:
        data = _parse_object(cached.raw)
    except TranslationError as exc:
        return BridgeStatus(freshness=fresh, error=str(exc))

    state_name = _str(data, "application_state") or "UNKNOWN"
    try:
        app_state = ApplicationState(state_name)
    except ValueError:
        app_state = ApplicationState.UNKNOWN

    count = _number(data, "operation_count")
    missing = [
        key
        for key in ("initialized", "execution_enabled", "application_state")
        if key not in data
    ]
    return BridgeStatus(
        initialized=_bool(data, "initialized"),
        execution_enabled=_bool(data, "execution_enabled"),
        application_state=app_state,
        backend_name=_str(data, "backend_name"),
        operation_count=int(count) if count is not None else None,
        error=f"missing fields: {', '.join(missing)}" if missing else None,
        freshness=fresh,
    )


# -- /booster_t2/teleop/status ----------------------------------------------


def _teleop_state(data: dict[str, Any], stale: bool) -> TeleopState:
    if stale:
        return TeleopState.STALE
    reason = _str(data, "reason") or ""
    if _bool(data, "valid"):
        return TeleopState.DRY_RUN if _bool(data, "dry_run_only") is not False else TeleopState.ACTIVE
    if reason == "NO_COMMAND":
        return TeleopState.IDLE
    if _bool(data, "stop_required") is not False:
        return TeleopState.STOP_REQUIRED
    return TeleopState.ERROR


def translate_teleop_status(
    cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float
) -> TeleopStatus:
    fresh = freshness(cached, stale_after_ms, now_mono)
    if cached is None:
        return TeleopStatus(state=TeleopState.UNAVAILABLE, freshness=fresh)
    try:
        data = _parse_object(cached.raw)
    except TranslationError as exc:
        return TeleopStatus(state=TeleopState.ERROR, error=str(exc), freshness=fresh)

    command: Optional[Velocity] = None
    raw_cmd = data.get("command")
    if isinstance(raw_cmd, dict):
        values = [_number(raw_cmd, k) for k in ("vx", "vy", "vyaw")]
        if all(v is not None for v in values):
            command = Velocity(vx=values[0], vy=values[1], vyaw=values[2])

    error = None
    if "reason" not in data or "stop_required" not in data:
        error = "missing fields: reason/stop_required"

    return TeleopStatus(
        state=TeleopState.ERROR if error else _teleop_state(data, fresh.stale),
        valid=_bool(data, "valid"),
        deadman=_bool(data, "deadman"),
        execute_requested=_bool(data, "execute_requested"),
        watchdog_ok=_bool(data, "watchdog_ok"),
        limits_ok=_bool(data, "limits_ok"),
        finite=_bool(data, "finite"),
        stop_required=_bool(data, "stop_required"),
        dry_run_only=_bool(data, "dry_run_only"),
        command=command,
        reason=_str(data, "reason"),
        error=error,
        freshness=fresh,
    )


# -- /booster_t2/bridge/capabilities -------------------------------------------

# (key, label, bridge field or None when the bridge does not expose it yet,
#  detail used when not exposed)
CAPABILITY_CATALOG: tuple[tuple[str, str, Optional[str], str], ...] = (
    ("locomotion", "Locomotion", "locomotion", ""),
    ("posture", "Posture", "posture", ""),
    ("builtin_action", "Built-in actions", "builtin_action", ""),
    ("head", "Head", "head", ""),
    ("arms", "Arms", None, "Arm state exists in core; not exposed over ROS 2"),
    ("gripper", "Gripper", "gripper", ""),
    ("dexterous_hand", "Dexterous hand", "dexterous_hand", ""),
    ("perception", "Perception", None, "Module not integrated yet"),
    ("navigation", "Navigation", None, "Module not integrated yet"),
    ("voice", "Voice", None, "Module not integrated yet"),
    ("ai", "AI", None, "Module not integrated yet"),
)


def translate_capabilities(
    cached: Optional[CachedMessage],
    teleop: TeleopStatus,
    stale_after_ms: int,
    now_mono: float,
) -> list[CapabilityStatus]:
    fresh = freshness(cached, stale_after_ms, now_mono)
    data: Optional[dict[str, Any]] = None
    parse_error: Optional[str] = None
    if cached is not None:
        try:
            data = _parse_object(cached.raw)
        except TranslationError as exc:
            parse_error = str(exc)

    teleop_live = teleop.freshness.received and not teleop.freshness.stale
    result: list[CapabilityStatus] = []
    for key, label, field, not_exposed in CAPABILITY_CATALOG:
        if field is None:
            result.append(
                CapabilityStatus(
                    key=key, label=label,
                    state=CapabilityState.NOT_CONFIGURED, detail=not_exposed,
                )
            )
            continue

        # Locomotion is reachable through the Section 35 teleop node even
        # though the read-only bridge reports no locomotion authority.
        if key == "locomotion" and teleop_live:
            if teleop.dry_run_only is False:
                state, detail = CapabilityState.ACTIVE, "Teleop node reports live execution"
            else:
                state, detail = CapabilityState.DRY_RUN, "Teleop node, dry-run only"
            result.append(CapabilityStatus(key=key, label=label, state=state, detail=detail))
            continue

        if parse_error:
            state, detail = CapabilityState.ERROR, parse_error
        elif data is None:
            state, detail = CapabilityState.UNAVAILABLE, "No capability data received"
        elif fresh.stale:
            state, detail = CapabilityState.STALE, "Capability data is stale"
        else:
            flag = _bool(data, field)
            if flag is None:
                state, detail = CapabilityState.UNAVAILABLE, "Not reported by bridge"
            elif flag:
                state, detail = CapabilityState.AVAILABLE, "Exposed by ROS bridge"
            else:
                state, detail = CapabilityState.UNAVAILABLE, "Not exposed by ROS bridge"
        result.append(CapabilityStatus(key=key, label=label, state=state, detail=detail))
    return result
