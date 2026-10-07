"""The allowlist against the vendored Booster SDK headers and ROS 2 interface (no build, no robot)."""

from __future__ import annotations

import re

from booster_t2_actions.catalog import (
    APPROVED,
    GET_UP_V1,
    HAND_ACTION_OPEN,
    HAND_INDEX_RIGHT,
    LOCO_API_IDS,
    ROBOT_MODE,
    RPC_STATUS,
    WHOLE_BODY_DANCE,
)
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

SDK = REPO / "sdk" / "booster_robotics_sdk" / "include" / "booster" / "robot"
LOCO_API = (SDK / "b1" / "b1_loco_api.hpp").read_text()
LOCO_CLIENT = (SDK / "b1" / "b1_loco_client.hpp").read_text()
API_CONST = (SDK / "b1" / "b1_api_const.hpp").read_text()
SHARED = (SDK / "common" / "robot_shared.hpp").read_text()
ERRORS = (SDK / "rpc" / "error.hpp").read_text()
IFACE = REPO / "ros2_ws" / "src" / "booster_ros2_interface"


def enum_values(text: str, name: str) -> dict[str, int]:
    body = re.search(r"enum (?:class )?" + name + r"\b[^{]*\{(.*?)\};", text, re.S).group(1)
    return {k: int(v) for k, v in re.findall(r"(k\w+)\s*=\s*(-?\d+)", body)}


def to_json_keys(cls: str) -> set[str]:
    block = re.search(r"class " + cls + r"\b.*?nlohmann::json ToJson\(\) const \{(.*?)return json;", LOCO_API, re.S).group(1)
    return set(re.findall(r'json\["(\w+)"\]', block))


PARAMETER = {
    "ChangeMode": "ChangeModeParameter", "GetUp": "GetUpParameter", "GetUpWithMode": "GetUpWithModeParameter",
    "WaveHand": "WaveHandParameter", "Handshake": "HandshakeParameter", "HandOnChestGreeting": "HandOnChestGreetingParameter",
    "WholeBodyDance": "WholeBodyDanceParameter", "RotateHead": "RotateHeadParameter",
    "ControlGripper": "ControlGripperParameter", "ControlDexterousHand": "ControlDexterousHandParameter",
}


def test_api_ids_match_the_sdk():
    sdk_ids = enum_values(LOCO_API, "LocoApiId")
    for api, number in LOCO_API_IDS.items():
        assert sdk_ids[f"k{api}"] == number, api


def test_every_approved_api_is_a_b1_loco_client_method():
    for spec in APPROVED.values():
        assert re.search(r"int32_t\s+" + spec.api + r"\(", LOCO_CLIENT), spec.api


def test_bodies_match_the_sdk_parameter_serialization():
    for spec in APPROVED.values():
        if spec.api in ("LieDown", "GetTrainedTrajStatus"):
            assert dict(spec.body) == {}  # LieDown() takes no parameter
            continue
        assert set(spec.body) == to_json_keys(PARAMETER[spec.api]), spec.action_id


def test_enum_values_match_the_sdk():
    modes = enum_values(SHARED, "RobotMode")
    assert {k: modes[k] for k in ROBOT_MODE} == dict(ROBOT_MODE)
    assert enum_values(API_CONST, "HandIndex")["kRightHand"] == HAND_INDEX_RIGHT
    assert enum_values(API_CONST, "HandAction")["kHandOpen"] == HAND_ACTION_OPEN
    assert enum_values(LOCO_API, "GetUpVersion")["kV1"] == GET_UP_V1
    dances = enum_values(LOCO_API, "WholeBodyDanceId")
    assert {k: dances[k] for k in WHOLE_BODY_DANCE} == dict(WHOLE_BODY_DANCE)


def test_rpc_status_codes_match_the_sdk():
    codes = {int(v) for v in re.findall(r"kRpcStatusCode\w+\s*=\s*(-?\d+);", ERRORS)}
    assert codes == set(RPC_STATUS)


def test_rpc_service_shape_matches_the_transport():
    srv = (IFACE / "srv" / "RpcService.srv").read_text().split("---")
    assert srv[0].split() == ["booster_interface/BoosterApiReqMsg", "msg"]
    assert srv[1].split() == ["booster_interface/BoosterApiRespMsg", "msg"]
    assert (IFACE / "msg" / "BoosterApiReqMsg.msg").read_text().split() == ["int64", "api_id", "string", "body"]
    assert (IFACE / "msg" / "BoosterApiRespMsg.msg").read_text().split() == ["int64", "status", "string", "body"]


def test_ros_bridge_payloads_match_every_approved_action():
    import json
    header = (REPO / "ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp").read_text()
    entries = json.loads(header.split('R"CATALOG(', 1)[1].split(')CATALOG"', 1)[0])
    assert entries == [{"api_id": s.api_id, "body": dict(s.body)} for s in APPROVED.values()]
