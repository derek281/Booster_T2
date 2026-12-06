"""Robot topic conversion, translation and status derivation."""

import json
import time
from types import SimpleNamespace as NS

import pytest

from app.config.settings import Settings
from app.models.status import DataSource, Link, LinkState, Severity, SubsystemState
from app.robots.booster_t2.ros import robot_msg_convert as conv
from app.robots.booster_t2.ros.robot_state_bridge import _Throttle
from app.robots.booster_t2.ros.topic_cache import CachedMessage, TopicCache
from app.robots.booster_t2.robot_translator import translate_robot_state
from app.robots.booster_t2.status_service import derive_alerts, derive_health

SETTINGS = Settings(mock_mode=False)
T = SETTINGS.robot_topics
WAITING = Link(state=LinkState.UNKNOWN, detail="Waiting for robot topics")


def motor(temp, lost=0):
    return NS(mode=0, q=0.0, dq=0.0, ddq=0.0, tau_est=0.0, temperature=temp, lost=lost, reserve=[0, 0])


def low_state(temps=(40, 45, 41), serial=True):
    motors = [motor(t, 1) for t in temps]
    return NS(
        imu_state=NS(rpy=[0.1, -0.2, float("nan")], gyro=[0, 0, 0], acc=[0, 0, 9.8]),
        motor_state_serial=motors if serial else [],
        motor_state_parallel=[] if serial else motors,
    )


# -- converters ------------------------------------------------------------


def test_low_state_summary():
    d = conv.low_state_to_dict(low_state())
    assert d["motors"] == {"count": 3, "max_temp_c": 45, "mean_temp_c": 42.0, "hottest_index": 1, "lost_total": 3}
    assert d["imu"]["rpy"] == [0.1, -0.2, None]  # NaN never passes through


def test_low_state_per_joint_values():
    d = conv.low_state_to_dict(low_state())
    assert d["joints"][1] == {"q": 0.0, "dq": 0.0, "tau": 0.0, "temp": 45, "lost": 1}


def test_joint_names_only_for_the_sdk_t2_layout():
    def joints(n):
        cache = TopicCache()
        put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * n)))
        st = translate_robot_state(cache, SETTINGS, WAITING, DataSource.ROS, time.monotonic())
        return st.joints, st.joint_layout

    named, layout = joints(29)
    assert [j.name for j in named[:3]] == ["head_yaw", "head_pitch", "left_shoulder_pitch"]
    assert layout is not None
    unnamed, layout = joints(31)  # unknown layout: never guess names
    assert len(unnamed) == 31 and all(j.name is None for j in unnamed) and layout is None


def test_low_state_falls_back_to_parallel_motors():
    assert conv.low_state_to_dict(low_state(serial=False))["motors"]["count"] == 3


def test_robot_states_and_fall_down():
    rs = conv.robot_states_to_dict(NS(current_mode=2, current_body_control=3, current_actions=[2]))
    assert rs == {"current_mode": 2, "current_body_control": 3, "current_actions": [2]}
    fd = conv.fall_down_to_dict(NS(fall_down_state=2, is_recovery_available=True))
    assert fd == {"fall_down_state": 2, "is_recovery_available": True}


def test_throttle_counts_all_but_emits_at_period():
    cache = TopicCache()
    th = _Throttle("/low_state", cache, lambda m: {"v": m}, period_s=10.0)
    for i in range(100):
        th(i)
    assert cache.get("/low_state").count == 1
    assert th.window_count == 100 or th.rate_hz is not None


def test_throttle_survives_bad_message():
    cache = TopicCache()
    _Throttle("/x", cache, lambda m: 1 / 0, 0.0)(None)
    assert "conversion failed" in json.loads(cache.get("/x").raw)["error"]


# -- translator ------------------------------------------------------------


def put(cache, topic, data, age_s=0.0):
    now = time.monotonic()
    cache._entries[topic] = CachedMessage(
        raw=json.dumps(data), received_mono=now - age_s, received_wall_ms=1.0, count=1, rate_hz=None
    )


def full_cache(age_s=0.0, mode=2, fall=0):
    c = TopicCache()
    put(c, T.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 500.0}, age_s)
    put(c, T.robot_states, {"current_mode": mode, "current_body_control": 3, "current_actions": [1]}, age_s)
    put(c, T.odometer, {"x": 1.0, "y": 2.0, "theta": 0.5}, age_s)
    put(c, T.fall_down, {"fall_down_state": fall, "is_recovery_available": False}, age_s)
    return c


def tr(cache, link=WAITING, source=DataSource.ROS):
    return translate_robot_state(cache, SETTINGS, link, source, time.monotonic())


def test_no_robot_data_is_disconnected_not_guessed():
    state = tr(TopicCache())
    assert state.link.state == LinkState.DISCONNECTED
    assert "No data on /low_state" in state.link.detail
    assert state.mode is None and state.imu is None and state.fall_state is None


def test_fresh_robot_data_is_connected_with_names():
    state = tr(full_cache())
    assert state.link.state == LinkState.CONNECTED
    assert "500 Hz" in state.link.detail
    assert (state.mode, state.body_control, state.actions) == ("WALKING", "HUMANLIKE_GAIT", ["HAND_SHAKE"])
    assert state.fall_state == "IS_READY"
    assert state.motors.max_temp_c == 45 and state.odometry.theta == 0.5


def test_only_low_state_is_degraded():
    c = TopicCache()
    put(c, T.low_state, conv.low_state_to_dict(low_state()))
    assert tr(c).link.state == LinkState.DEGRADED


def test_degraded_detail_names_the_live_topic():
    c = full_cache()
    c._entries[T.low_state] = c._entries[T.low_state].__class__(
        raw=c._entries[T.low_state].raw, received_mono=time.monotonic() - 5, received_wall_ms=1, count=1, rate_hz=None
    )
    state = tr(c)
    assert state.link.state == LinkState.DEGRADED
    assert state.link.detail.startswith("Receiving /robot_states")
    assert "no fresh /low_state" in state.link.detail
    low = next(t for t in state.topics if t.key == "low_state")
    assert low.rate_hz is None  # stale topic shows no rate


def test_stale_robot_data_is_disconnected():
    state = tr(full_cache(age_s=5.0))
    assert state.link.state == LinkState.DISCONNECTED
    assert "stopped" in state.link.detail


def test_fall_down_is_event_topic_never_stale():
    state = tr(full_cache(age_s=30.0))
    fall = next(t for t in state.topics if t.key == "fall_down")
    assert fall.freshness.stale is False and fall.freshness.age_ms >= 30_000


def test_unknown_enum_codes_are_reported_not_guessed():
    assert tr(full_cache(mode=9)).mode == "UNKNOWN(9)"


def test_malformed_topic_reports_error():
    c = full_cache()
    c._entries[T.odometer] = CachedMessage(raw="{bad", received_mono=time.monotonic(), received_wall_ms=1, count=1, rate_hz=None)
    odo = next(t for t in tr(c).topics if t.key == "odometer")
    assert odo.error and "invalid JSON" in odo.error


def test_feed_error_and_mock_pass_through():
    err = Link(state=LinkState.ERROR, detail="booster_interface not available")
    assert tr(full_cache(), link=err).link.state == LinkState.ERROR
    mock = Link(state=LinkState.MOCK, detail="sim")
    assert tr(full_cache(), link=mock, source=DataSource.MOCK).link.state == LinkState.MOCK


# -- derived health / alerts -----------------------------------------------


@pytest.fixture
def bridge_teleop():
    from app.robots.booster_t2.translator import translate_bridge_status, translate_teleop_status

    now = time.monotonic()
    return translate_bridge_status(None, 2000, now), translate_teleop_status(None, 1000, now)


def test_fallen_robot_raises_error(bridge_teleop):
    bridge, teleop = bridge_teleop
    robot = tr(full_cache(fall=2))
    ros = Link(state=LinkState.CONNECTED, detail="")
    alerts = derive_alerts(DataSource.ROS, ros, bridge, teleop, robot)
    assert any(a.severity == Severity.ERROR and "HAS_FALLEN" in a.message for a in alerts)
    health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}
    assert health["robot"].state == SubsystemState.ERROR


def test_connected_robot_health(bridge_teleop):
    bridge, teleop = bridge_teleop
    robot = tr(full_cache())
    ros = Link(state=LinkState.CONNECTED, detail="")
    health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}
    assert health["robot"].state == SubsystemState.OK
    assert health["network"].state == SubsystemState.OK
    assert health["sensors"].state == SubsystemState.OK
    assert "3 joints" in health["sensors"].detail


def test_disconnected_robot_health_and_alert(bridge_teleop):
    bridge, teleop = bridge_teleop
    robot = tr(TopicCache())
    ros = Link(state=LinkState.CONNECTED, detail="")
    health = {h.key: h for h in derive_health(DataSource.ROS, ros, robot.link, bridge, teleop, robot)}
    assert health["robot"].state == SubsystemState.OFFLINE
    assert health["network"].state == SubsystemState.OFFLINE
    alerts = derive_alerts(DataSource.ROS, ros, bridge, teleop, robot)
    assert any(a.subsystem == "robot" and a.severity == Severity.WARN for a in alerts)


# -- API -------------------------------------------------------------------


def test_api_ros_mode_with_robot_data(ros_client, ros_feed):
    for topic, data in (
        (T.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}),
        (T.robot_states, {"current_mode": 1, "current_body_control": 2, "current_actions": []}),
        (T.odometer, {"x": 0.0, "y": 0.0, "theta": 0.0}),
        (T.fall_down, {"fall_down_state": 0, "is_recovery_available": False}),
    ):
        ros_feed.cache.put(topic, json.dumps(data))
    snap = ros_client.get("/api/status").json()
    assert snap["connections"]["ros_robot"]["state"] == "CONNECTED"
    assert snap["robot"]["sdk"] == "OK"
    assert snap["robot"]["robot_mode"] == "PREPARE"
    assert snap["robot_state"]["motors"]["count"] == 3
    assert snap["robot_state"]["imu"]["yaw"] is None


def test_api_mock_robot_state_is_mock(mock_client):
    snap = mock_client.get("/api/status").json()
    assert snap["robot_state"]["link"]["state"] == "MOCK"
    assert snap["robot_state"]["mode"] == "PREPARE"
    assert snap["robot_state"]["motors"]["count"] == 29
    joints = snap["robot_state"]["joints"]
    assert len(joints) == 29 and joints[0]["name"] == "head_yaw" and joints[28]["name"] == "crank_down_right"
    assert snap["robot_state"]["joint_layout"].startswith("T2")
    assert snap["robot_state"]["odometry"] == {"x": 0.0, "y": 0.0, "theta": 0.0}
