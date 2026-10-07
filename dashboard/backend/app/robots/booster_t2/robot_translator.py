"""Translate cached robot-topic dicts into RobotLiveState.

Pure function (time passed in). Unknown enum codes are reported as
UNKNOWN(<code>) instead of being guessed; malformed payloads become a
per-topic error rather than an exception.
"""

from __future__ import annotations

import json
from typing import Any, Optional

from app.config.settings import Settings
from app.models.status import (
    BatterySummary,
    DataSource,
    Freshness,
    ImuSummary,
    JointState,
    Link,
    LinkState,
    MotorSummary,
    OdometrySummary,
    RobotLiveState,
    RobotTopicStatus,
)
from app.robots.booster_t2.ros import robot_msg_convert as conv
from app.robots.booster_t2.ros.topic_cache import CachedMessage, TopicCache
from app.robots.booster_t2.translator import freshness


def _event_freshness(cached: Optional[CachedMessage], now_mono: float) -> Freshness:
    """Freshness for event topics: age is reported, but never stale."""
    f = freshness(cached, 0, now_mono)
    return f.model_copy(update={"stale": not f.received})


def _load(cached: Optional[CachedMessage]) -> tuple[Optional[dict[str, Any]], Optional[str]]:
    if cached is None:
        return None, None
    try:
        data = json.loads(cached.raw)
    except json.JSONDecodeError as exc:
        return None, f"invalid JSON: {exc.msg}"
    if not isinstance(data, dict):
        return None, "expected a JSON object"
    if "error" in data:
        return None, str(data["error"])
    return data, None


def _name(table: dict[int, str], code: Any) -> tuple[Optional[str], Optional[int]]:
    if not isinstance(code, int) or isinstance(code, bool):
        return None, None
    return table.get(code, f"UNKNOWN({code})"), code


def _num(value: Any) -> Optional[float]:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def translate_robot_state(
    cache: TopicCache,
    settings: Settings,
    feed_link: Link,
    source: DataSource,
    now_mono: float,
) -> RobotLiveState:
    t = settings.robot_topics
    entries = {
        "low_state": (t.low_state, cache.get(t.low_state), settings.robot_stale_ms),
        "robot_states": (t.robot_states, cache.get(t.robot_states), settings.robot_states_stale_ms),
        "odometer": (t.odometer, cache.get(t.odometer), settings.robot_stale_ms),
        "fall_down": (t.fall_down, cache.get(t.fall_down), 0),
        "battery": (t.battery, cache.get(t.battery), settings.battery_stale_ms),
    }

    topics: list[RobotTopicStatus] = []
    data: dict[str, Optional[dict[str, Any]]] = {}
    for key, (topic, cached, stale_ms) in entries.items():
        payload, error = _load(cached)
        fresh = _event_freshness(cached, now_mono) if stale_ms == 0 else freshness(cached, stale_ms, now_mono)
        data[key] = payload
        topics.append(
            RobotTopicStatus(
                key=key,
                topic=topic,
                # A stale topic has no current rate; never show the last one as live.
                rate_hz=_num(payload.get("rx_rate_hz")) if payload and not fresh.stale else None,
                error=error,
                freshness=fresh,
            )
        )
    by_key = {tp.key: tp for tp in topics}

    state = RobotLiveState(link=_robot_link(feed_link, source, by_key), topics=topics)

    if (rs := data["robot_states"]) is not None:
        state.mode, state.mode_code = _name(conv.ROBOT_MODES, rs.get("current_mode"))
        state.body_control, state.body_control_code = _name(conv.BODY_CONTROLS, rs.get("current_body_control"))
        actions = rs.get("current_actions") or []
        state.actions = [_name(conv.ACTIONS, a)[0] or "UNKNOWN" for a in actions if isinstance(a, int)]

    if (fd := data["fall_down"]) is not None:
        state.fall_state, _ = _name(conv.FALL_STATES, fd.get("fall_down_state"))
        rec = fd.get("is_recovery_available")
        state.recovery_available = rec if isinstance(rec, bool) else None

    if (ls := data["low_state"]) is not None:
        imu = ls.get("imu") or {}
        rpy = imu.get("rpy") or [None, None, None]
        state.imu = ImuSummary(
            roll=_num(rpy[0]) if len(rpy) > 0 else None,
            pitch=_num(rpy[1]) if len(rpy) > 1 else None,
            yaw=_num(rpy[2]) if len(rpy) > 2 else None,
            gyro=[_num(v) for v in imu.get("gyro") or []],
            acc=[_num(v) for v in imu.get("acc") or []],
        )
        m = ls.get("motors") or {}
        state.motors = MotorSummary(
            count=int(m.get("count") or 0),
            max_temp_c=_num(m.get("max_temp_c")),
            mean_temp_c=_num(m.get("mean_temp_c")),
            hottest_index=m.get("hottest_index") if isinstance(m.get("hottest_index"), int) else None,
            lost_total=m.get("lost_total") if isinstance(m.get("lost_total"), int) else None,
        )
        joints = [j for j in ls.get("joints") or [] if isinstance(j, dict)]
        names = conv.T2_JOINT_NAMES if len(joints) == len(conv.T2_JOINT_NAMES) else None
        state.joint_layout = "T2 (SDK JointIndexWith7DofArm)" if names else None
        state.joints = [
            JointState(
                index=i,
                name=names[i] if names else None,
                q=_num(j.get("q")),
                dq=_num(j.get("dq")),
                tau=_num(j.get("tau")),
                temp_c=_num(j.get("temp")),
                lost=j.get("lost") if isinstance(j.get("lost"), int) else None,
            )
            for i, j in enumerate(joints)
        ]

    if (od := data["odometer"]) is not None:
        state.odometry = OdometrySummary(x=_num(od.get("x")), y=_num(od.get("y")), theta=_num(od.get("theta")))

    if (bt := data["battery"]) is not None:
        charging = bt.get("charging")
        state.battery = BatterySummary(
            percent=_num(bt.get("percent")),
            voltage_v=_num(bt.get("voltage")),
            current_a=_num(bt.get("current")),
            temperature_c=_num(bt.get("temperature")),
            charging=charging if isinstance(charging, bool) else None,
        )

    return state


def _robot_link(feed_link: Link, source: DataSource, topics: dict[str, RobotTopicStatus]) -> Link:
    if source == DataSource.MOCK or feed_link.state in (LinkState.MOCK, LinkState.ERROR):
        return feed_link
    low = topics["low_state"]
    states = topics["robot_states"]
    live = [tp for tp in (low, states) if tp.freshness.received and not tp.freshness.stale]
    if live:
        first = live[0]
        detail = f"Receiving {first.topic}" + (f" at {first.rate_hz:.0f} Hz" if first.rate_hz else "")
        if len(live) == 1:
            missing = states if first is low else low
            return Link(state=LinkState.DEGRADED, detail=f"{detail}; no fresh {missing.topic}")
        return Link(state=LinkState.CONNECTED, detail=detail)
    if low.freshness.received:
        return Link(
            state=LinkState.DISCONNECTED,
            detail=f"Robot data stopped {(low.freshness.age_ms or 0) / 1000:.1f} s ago",
        )
    return Link(
        state=LinkState.DISCONNECTED,
        detail=f"No data on {low.topic}: robot not reachable on this network?",
    )
