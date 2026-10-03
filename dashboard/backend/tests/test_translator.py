import json

from app.models.status import ApplicationState, CapabilityState, TeleopState
from app.robots.booster_t2.ros.topic_cache import CachedMessage
from app.robots.booster_t2.translator import (
    translate_bridge_status,
    translate_capabilities,
    translate_teleop_status,
)

NOW = 1000.0

# Exact output of test_ros_teleop_core (Section 35).
REAL_TELEOP = (
    '{"valid":false,"deadman":true,"execute_requested":true,"watchdog_ok":false,'
    '"limits_ok":true,"finite":true,"stop_required":true,"dry_run_only":true,'
    '"command":{"vx":0,"vy":0,"vyaw":0},"reason":"WATCHDOG_TIMEOUT"}'
)
REAL_BRIDGE = (
    '{"initialized":true,"execution_enabled":false,"application_state":"ACTIVE",'
    '"backend_name":"ros2-bridge","operation_count":3}'
)
REAL_CAPS = (
    '{"read_only_state":true,"posture":false,"locomotion":false,"builtin_action":false,'
    '"head":false,"gripper":false,"dexterous_hand":false}'
)


def msg(raw: str, age_s: float = 0.0) -> CachedMessage:
    return CachedMessage(raw=raw, received_mono=NOW - age_s, received_wall_ms=1.0, count=1, rate_hz=None)


def teleop(**overrides) -> CachedMessage:
    data = json.loads(REAL_TELEOP)
    data.update(overrides)
    return msg(json.dumps(data))


def test_real_bridge_status_translates():
    status = translate_bridge_status(msg(REAL_BRIDGE), 2000, NOW)
    assert status.application_state == ApplicationState.ACTIVE
    assert status.execution_enabled is False
    assert status.operation_count == 3
    assert status.error is None
    assert status.freshness.stale is False


def test_never_received_is_stale_and_empty():
    status = translate_bridge_status(None, 2000, NOW)
    assert status.freshness.received is False
    assert status.freshness.stale is True
    assert status.execution_enabled is None
    assert translate_teleop_status(None, 1000, NOW).state == TeleopState.UNAVAILABLE


def test_stale_detection_uses_threshold():
    assert translate_bridge_status(msg(REAL_BRIDGE, 1.9), 2000, NOW).freshness.stale is False
    status = translate_bridge_status(msg(REAL_BRIDGE, 2.1), 2000, NOW)
    assert status.freshness.stale is True
    assert status.freshness.age_ms == 2100


def test_malformed_json_is_error_not_exception():
    status = translate_bridge_status(msg("{not json"), 2000, NOW)
    assert status.error and "invalid JSON" in status.error
    assert translate_teleop_status(msg("[1,2]"), 1000, NOW).state == TeleopState.ERROR


def test_unknown_application_state_maps_to_unknown():
    raw = REAL_BRIDGE.replace("ACTIVE", "WEIRD")
    assert translate_bridge_status(msg(raw), 2000, NOW).application_state == ApplicationState.UNKNOWN


def test_wrong_types_are_not_coerced():
    raw = '{"initialized":"yes","execution_enabled":1,"application_state":"IDLE"}'
    status = translate_bridge_status(msg(raw), 2000, NOW)
    assert status.initialized is None
    assert status.execution_enabled is None


def test_teleop_states():
    assert translate_teleop_status(teleop(), 1000, NOW).state == TeleopState.STOP_REQUIRED
    assert translate_teleop_status(teleop(reason="NO_COMMAND"), 1000, NOW).state == TeleopState.IDLE
    valid = teleop(valid=True, stop_required=False, reason="VALID_DRY_RUN",
                   command={"vx": 0.08, "vy": 0.0, "vyaw": 0.1})
    status = translate_teleop_status(valid, 1000, NOW)
    assert status.state == TeleopState.DRY_RUN
    assert status.command is not None and status.command.vx == 0.08
    stale = CachedMessage(raw=valid.raw, received_mono=NOW - 5, received_wall_ms=1, count=1, rate_hz=None)
    assert translate_teleop_status(stale, 1000, NOW).state == TeleopState.STALE


def test_teleop_missing_required_fields_is_error():
    status = translate_teleop_status(msg('{"valid":true}'), 1000, NOW)
    assert status.state == TeleopState.ERROR


def test_capabilities_mapping():
    tele = translate_teleop_status(None, 1000, NOW)
    caps = {c.key: c for c in translate_capabilities(msg(REAL_CAPS), tele, 2000, NOW)}
    assert caps["locomotion"].state == CapabilityState.UNAVAILABLE
    assert caps["head"].state == CapabilityState.UNAVAILABLE
    assert caps["arms"].state == CapabilityState.NOT_CONFIGURED
    assert caps["ai"].state == CapabilityState.NOT_CONFIGURED
    assert len(caps) == 11


def test_locomotion_is_dry_run_when_teleop_node_live():
    tele = translate_teleop_status(teleop(), 1000, NOW)
    caps = {c.key: c for c in translate_capabilities(msg(REAL_CAPS), tele, 2000, NOW)}
    assert caps["locomotion"].state == CapabilityState.DRY_RUN


def test_capabilities_stale_and_missing():
    tele = translate_teleop_status(None, 1000, NOW)
    stale = {c.key: c for c in translate_capabilities(msg(REAL_CAPS, 10), tele, 2000, NOW)}
    assert stale["head"].state == CapabilityState.STALE
    none = {c.key: c for c in translate_capabilities(None, tele, 2000, NOW)}
    assert none["head"].state == CapabilityState.UNAVAILABLE
