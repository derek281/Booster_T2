"""AI subtitle log and /api/ai/state."""

from types import SimpleNamespace as NS

from app.robots.booster_t2.ros import robot_msg_convert as conv
from app.robots.booster_t2.subtitle_log import ROBOT_USER_ID, SubtitleLog


def sub(text, user="u1", round_id=1, definite=True):
    return {"text": text, "user_id": user, "round_id": round_id, "definite": definite, "language": "en"}


def test_partial_chunks_refine_one_entry():
    log = SubtitleLog()
    log.add(sub("pick", definite=False))
    log.add(sub("pick up the", definite=False))
    log.add(sub("pick up the box", definite=True))
    log.add(sub("Sure.", user=ROBOT_USER_ID))
    entries = log.entries()
    assert [e.text for e in entries] == ["pick up the box", "Sure."]
    assert entries[0].definite and not entries[0].from_robot and entries[1].from_robot
    assert log.stats()[0] == 4


def test_new_round_or_definite_starts_new_entry_and_blank_is_ignored():
    log = SubtitleLog(capacity=3)
    log.add(sub("one"))
    log.add(sub("two"))
    log.add(sub("   "))
    log.add(sub("three", round_id=2))
    log.add(sub("four", round_id=3))
    assert [e.text for e in log.entries()] == ["two", "three", "four"]


def test_subtitle_conversion():
    msg = NS(text="hi", language="en", user_id=ROBOT_USER_ID, seq=3, definite=True, paragraph=False, round_id=7, magic_number="x")
    assert conv.subtitle_to_dict(msg) == {
        "text": "hi", "language": "en", "user_id": ROBOT_USER_ID, "seq": 3, "definite": True, "paragraph": False, "round_id": 7,
    }


def test_ai_state_mock_is_read_only(mock_client):
    state = mock_client.get("/api/ai/state").json()
    assert state["source"] == "MOCK" and state["subtitle_topic"] == "/ai_subtitle"
    assert state["control_available"] is False and "no interface" in state["control_detail"]
    assert all("user_id" not in e for e in state["entries"])


def test_ai_state_ros_without_robot_is_empty(ros_client):
    state = ros_client.get("/api/ai/state").json()
    assert state["messages"] == 0 and state["entries"] == [] and state["last_message_age_s"] is None
