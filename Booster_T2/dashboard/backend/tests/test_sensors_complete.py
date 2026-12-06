"""Sensors tab completion (2026-10-07): battery bridged from the SDK, cameras / depth / microphone from the
streams the dashboard relays, and the dashboard computer's own load as Compute."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from app.models.audio import AudioStatus, AudioStreamState
from app.models.cameras import CameraList, CameraStream, CameraStreamState
from app.models.sensors import SensorOrigin, SensorState
from app.robots.booster_t2.ros import robot_msg_convert as conv
from app.robots.sensors import audio_group, camera_groups
from app.services.host_stats import HostStats
from app.services.sensor_service import SensorService
from tests.test_robot_state import T, full_cache, put, tr
from tests.test_sensors import booster_snapshot

# ---- battery -----------------------------------------------------------------------------------


def battery_msg(percentage=0.82, voltage=48.6, current=-5.5, temperature=float("nan"), status=2):
    return SimpleNamespace(percentage=percentage, voltage=voltage, current=current, temperature=temperature, power_supply_status=status)


def test_battery_message_conversion_keeps_unknowns_unknown():
    assert conv.battery_to_dict(battery_msg()) == {"percent": 82.0, "voltage": 48.6, "current": -5.5, "temperature": None, "charging": False}
    unknown = conv.battery_to_dict(battery_msg(percentage=float("nan"), status=0))
    assert unknown["percent"] is None and unknown["charging"] is None  # never inferred from the current
    assert conv.battery_to_dict(battery_msg(status=1))["charging"] is True


def test_battery_reaches_the_sensors_with_its_own_freshness():
    cache = full_cache()
    put(cache, T.battery, conv.battery_to_dict(battery_msg()))
    battery = booster_snapshot(cache).battery
    assert battery.state == SensorState.LIVE and battery.origin == SensorOrigin.ROBOT and battery.source == "/booster_t2/battery_state"
    v = battery.values
    assert (v.percent, v.voltage_v, v.current_a, v.temperature_c, v.charging) == (82.0, 48.6, -5.5, None, False)
    assert battery.freshness.stale_after_ms == 5000


def test_a_slow_battery_turns_stale_not_zero():
    cache = full_cache()
    put(cache, T.battery, conv.battery_to_dict(battery_msg()), age_s=6.0)
    battery = booster_snapshot(cache).battery
    assert battery.state == SensorState.STALE and battery.values.percent == 82.0 and "stale after 5000 ms" in battery.reason


def test_no_battery_message_says_which_node_brings_it():
    battery = booster_snapshot(full_cache()).battery
    assert battery.state == SensorState.NO_DATA and battery.values is None and battery.supported
    assert "booster_t2_actions_node" in battery.reason


def test_battery_topic_is_listed_with_the_other_robot_topics():
    state = tr(full_cache())
    assert [t.key for t in state.topics] == ["low_state", "robot_states", "odometer", "fall_down", "battery"]
    assert state.battery is None


# ---- cameras / depth / microphone ------------------------------------------------------------


def stream(key, kind, state=CameraStreamState.LIVE, age=40):
    return CameraStream(key=key, label=f"{key} label", kind=kind, topic=f"/camera/{key}", position="head", state=state, detail=f"{key} detail",
                        fps=15.0 if state == CameraStreamState.LIVE else 0.0, age_ms=age, width=640, height=480, encoding="rgb8",
                        frame_url=f"/f/{key}")


def cams(*streams, available=True, detail="2 of 2 camera streams live"):
    return CameraList(robot_id="booster_t2", available=available, detail=detail, cameras=list(streams))


def test_camera_and_depth_groups_come_from_the_relayed_streams():
    g = camera_groups(cams(stream("head_color", "color"), stream("waist_depth", "depth", age=120)), SensorOrigin.ROBOT, hardware=["Head cam"])
    cameras, depth = g["cameras"], g["depth"]
    assert cameras.state == SensorState.LIVE and cameras.source == "/camera/head_color" and cameras.devices == ["head_color label"]
    device = cameras.values.devices[0]
    assert (device["width"], device["height"], device["fps"], device["state"]) == (640, 480, 15.0, "LIVE")
    assert depth.state == SensorState.LIVE and depth.freshness.age_ms == 120


def test_cameras_partly_live_say_so_and_waiting_streams_are_no_data():
    g = camera_groups(cams(stream("a", "color"), stream("b", "color", CameraStreamState.STALE, 5000)), SensorOrigin.ROBOT)
    assert g["cameras"].state == SensorState.LIVE and g["cameras"].reason == "1 of 2 colour streams live"
    assert g["depth"].state == SensorState.NO_DATA and "No depth camera stream" in g["depth"].reason
    waiting = camera_groups(cams(stream("a", "color", CameraStreamState.WAITING, None)), SensorOrigin.ROBOT)["cameras"]
    assert waiting.state == SensorState.NO_DATA and waiting.values is None and waiting.reason == "a detail" and waiting.devices == ["a label"]


def test_cameras_unavailable_carry_the_reason_and_known_hardware():
    g = camera_groups(cams(available=False, detail="Mock mode: no camera images"), SensorOrigin.MOCK, hardware=["Head cam"])
    assert g["cameras"].state == SensorState.UNAVAILABLE and g["cameras"].devices == ["Head cam"] and "Mock mode" in g["cameras"].reason


@pytest.mark.parametrize("state,expected", [
    (AudioStreamState.LIVE, SensorState.LIVE),
    (AudioStreamState.STALE, SensorState.STALE),
    (AudioStreamState.IDLE, SensorState.NO_DATA),
    (AudioStreamState.CONNECTING, SensorState.NO_DATA),
    (AudioStreamState.ERROR, SensorState.ERROR),
    (AudioStreamState.UNAVAILABLE, SensorState.UNAVAILABLE),
])
def test_microphone_group_follows_the_audio_stream(state, expected):
    audio = AudioStatus(robot_id="booster_t2", available=state != AudioStreamState.UNAVAILABLE, state=state, detail="detail", service="audio svc",
                        sample_rate=16000, channels=1, age_ms=30, level_dbfs=-42.0)
    g = audio_group(audio, SensorOrigin.ROBOT)
    assert g.state == expected and g.devices == ["Microphone"]
    if expected in (SensorState.LIVE, SensorState.STALE):
        assert g.values.devices[0]["sample_rate"] == 16000 and g.values.devices[0]["level_dbfs"] == -42.0
    if state == AudioStreamState.IDLE:
        assert "On demand" in g.reason


# ---- compute: the dashboard computer --------------------------------------------------------


def fake_proc(tmp_path, busy, total):
    (tmp_path / "proc").mkdir(exist_ok=True)
    idle = total - busy
    (tmp_path / "proc" / "stat").write_text(f"cpu  {busy} 0 0 {idle} 0 0 0 0 0 0\n")
    (tmp_path / "proc" / "meminfo").write_text("MemTotal:       16000000 kB\nMemAvailable:    4000000 kB\n")
    return str(tmp_path / "proc")


def test_host_load_from_proc(tmp_path, monkeypatch):
    proc = fake_proc(tmp_path, 100, 1000)
    host = HostStats(perception_cpu=lambda: 87.5, proc=proc, sys_root=str(tmp_path), nvidia_smi=None)
    fake_proc(tmp_path, 400, 2000)  # +300 busy of +1000
    r = host.reading()
    assert r.cpu_percent == 30.0 and r.memory_percent == 75.0 and r.memory_total_gb == pytest.approx(15.3, abs=0.1)
    assert r.perception_cpu_percent == 87.5 and r.gpu_name is None and r.cpu_temperature_c is None and r.error is None
    assert host.reading() is r  # sampled at most every SAMPLE_S


def test_compute_is_the_dashboard_computer_only_when_the_robot_reports_none(tmp_path, mock_client):
    service = SensorService(mock_client.app.state.services.robots, HostStats(proc=fake_proc(tmp_path, 1, 10), sys_root=str(tmp_path),
                                                                           nvidia_smi=None))
    compute = service.snapshot("booster_t2").compute
    assert compute.state == SensorState.LIVE and compute.origin == SensorOrigin.DASHBOARD
    assert compute.source.startswith("Dashboard computer (") and compute.values.memory_percent == 75.0
    assert "does not report its own load" in compute.reason
    plain = SensorService(mock_client.app.state.services.robots).snapshot("booster_t2").compute
    assert plain.state == SensorState.NOT_REPORTED  # no host sampling: the robot's own (absent) report stays


def test_unreadable_proc_is_an_error_not_zero(tmp_path, mock_client):
    service = SensorService(mock_client.app.state.services.robots, HostStats(proc=str(tmp_path / "none"), sys_root=str(tmp_path), nvidia_smi=None))
    compute = service.snapshot("booster_t2").compute
    assert compute.state == SensorState.ERROR and compute.values is None and "does not expose" in compute.reason
