"""Teleop camera streams: the store, the message relay and the robot-scoped routes."""

from __future__ import annotations

import struct
import zlib
from types import SimpleNamespace

import pytest

from app.models.cameras import CameraFrameMedia, CameraList, CameraStreamState
from app.robots.booster_t2.cameras import (
    COMPRESSED_TYPE,
    IMAGE_TYPE,
    MAX_RAW_HZ,
    STALE_MS,
    CameraStore,
    classify_topic,
    compressed_frame,
    discover_cameras,
    raw_frame,
)

PREFIX = "/api/robots/booster_t2/cameras"

# The fake T2's image topics (Fake_booster_t2 config/simulator.yaml), as ROS 2 lists them.
GRAPH = [
    ("/camera/head/color/image_raw/compressed", [COMPRESSED_TYPE]),
    ("/camera/head/aligned_depth_to_color/image_raw", [IMAGE_TYPE]),
    ("/camera/waist/color/image_raw/compressed", [COMPRESSED_TYPE]),
    ("/camera/waist/aligned_depth_to_color/image_raw", [IMAGE_TYPE]),
    ("/low_state", ["booster_interface/msg/LowState"]),
]


def store() -> CameraStore:
    return CameraStore(discover_cameras(GRAPH))


def by_key(snap: CameraList) -> dict:
    return {c.key: c for c in snap.cameras}


def jpeg(width: int, height: int) -> bytes:
    """A minimal JPEG header: SOI, an APP0 segment, then SOF0 with the size (enough for the size parser)."""
    app0 = b"\xff\xe0" + struct.pack(">H", 16) + b"JFIF\x00" + b"\x01\x01\x00\x00\x01\x00\x01\x00\x00"
    sof0 = b"\xff\xc0" + struct.pack(">HBHHB", 11, 8, height, width, 1) + b"\x01\x11\x00"
    return b"\xff\xd8" + app0 + sof0 + b"\xff\xd9"


def png(width: int, height: int) -> bytes:
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + ihdr + struct.pack(">I", zlib.crc32(b"IHDR" + ihdr))


def depth_msg(width: int = 4, height: int = 2, step: int | None = None):  # type: ignore[no-untyped-def]
    step = step if step is not None else width * 2
    return SimpleNamespace(width=width, height=height, encoding="16UC1", is_bigendian=0, step=step, data=bytes(step * height))


# ---- discovery -----------------------------------------------------------------------------------


def test_topics_are_grouped_into_cameras_by_path():
    specs = {s.key: s for s in discover_cameras(GRAPH)}
    assert set(specs) == {"head_color", "head_depth", "waist_color", "waist_depth"}
    assert specs["waist_depth"].topic == "/camera/waist/aligned_depth_to_color/image_raw"
    assert (specs["waist_depth"].kind, specs["waist_depth"].position, specs["waist_depth"].camera_label) == ("depth", "waist", "Waist camera")
    assert specs["head_color"].compressed and not specs["head_depth"].compressed
    assert specs["head_color"].label == "Head camera (color)"


def test_compressed_is_preferred_and_only_restricts():
    graph = [("/camera/head/color/image_raw", [IMAGE_TYPE]), ("/camera/head/color/image_raw/compressed", [COMPRESSED_TYPE])]
    (spec,) = discover_cameras(graph)
    assert spec.topic.endswith("/compressed")
    only = {"/camera/head/color/image_raw"}
    assert [s.topic for s in discover_cameras(graph, only)] == ["/camera/head/color/image_raw"]


def test_other_names_still_classify():
    spec = classify_topic("/front_cam/image_raw", IMAGE_TYPE)
    assert (spec.camera, spec.kind, spec.position, spec.label) == ("front_cam", "color", "other", "Front cam camera (color)")
    assert classify_topic("/camera/waist/depth/image_rect_raw", IMAGE_TYPE).key == "waist_depth"
    assert classify_topic("/low_state", "booster_interface/msg/LowState") is None


def test_streams_are_ordered_head_then_waist_colour_first():
    snap = store().snapshot("booster_t2", PREFIX)
    assert [c.key for c in snap.cameras] == ["head_color", "head_depth", "waist_color", "waist_depth"]


def test_nothing_discovered_yet_is_explained():
    snap = CameraStore().snapshot("booster_t2", PREFIX)
    assert snap.available and snap.cameras == []
    assert "No camera image topic" in snap.detail


def test_a_stream_is_added_once():
    s = CameraStore()
    (spec,) = discover_cameras(GRAPH[:1])
    assert s.add(spec) and not s.add(spec)


# ---- store -------------------------------------------------------------------------------------


def test_streams_wait_until_the_robot_sends_frames():
    s = store()
    s.set_publishers("head_color", 0)
    cams = by_key(s.snapshot("booster_t2", PREFIX, now=10.0))
    assert set(cams) == {"head_color", "head_depth", "waist_color", "waist_depth"}
    assert cams["head_color"].state == CameraStreamState.WAITING
    assert "No publisher on /camera/head/color/image_raw/compressed" in cams["head_color"].detail
    assert cams["head_depth"].state == CameraStreamState.WAITING
    assert cams["head_color"].media is None and cams["head_color"].stream_url is None
    assert s.frame("head_color") is None


def test_live_then_stale():
    s = store()
    s.arrival("head_color", now=1.0)
    s.put("head_color", compressed_frame(SimpleNamespace(format="jpeg", data=jpeg(640, 480))), now=1.0)
    cam = by_key(s.snapshot("booster_t2", PREFIX, now=1.1))["head_color"]
    assert cam.state == CameraStreamState.LIVE
    assert (cam.width, cam.height, cam.fps, cam.media) == (640, 480, 1.0, CameraFrameMedia.COMPRESSED)
    assert cam.stream_url == f"{PREFIX}/head_color/stream.mjpg"
    assert s.frame("head_color").seq == 1
    cam = by_key(s.snapshot("booster_t2", PREFIX, now=1.0 + STALE_MS / 1000 + 0.5))["head_color"]
    assert cam.state == CameraStreamState.STALE
    assert cam.fps == 0.0


def test_raw_streams_have_no_mjpeg_url():
    s = store()
    s.put("head_depth", raw_frame(depth_msg()))
    cam = by_key(s.snapshot("booster_t2", PREFIX))["head_depth"]
    assert cam.media == CameraFrameMedia.RAW and cam.stream_url is None
    assert cam.frame_url == f"{PREFIX}/head_depth/frame"


def test_a_broken_stream_reports_why():
    s = store()
    s.fail("head_depth", "Cannot show frames from /x: unsupported image encoding 8UC3")
    cam = by_key(s.snapshot("booster_t2", PREFIX))["head_depth"]
    assert cam.state == CameraStreamState.ERROR
    assert "8UC3" in cam.detail


def test_raw_images_are_rate_limited_but_every_message_counts():
    s = store()
    period = 1.0 / MAX_RAW_HZ
    assert s.arrival("head_depth", now=5.0)
    assert not s.arrival("head_depth", now=5.0 + period / 2)
    assert s.arrival("head_depth", now=5.0 + period * 1.01)


# ---- relay (no image processing) ------------------------------------------------------------------


def test_jpeg_is_relayed_unchanged_with_its_size():
    data = jpeg(1280, 720)
    frame = compressed_frame(SimpleNamespace(format="jpeg", data=data))
    assert frame["data"] == data and frame["content_type"] == "image/jpeg"
    assert (frame["width"], frame["height"]) == (1280, 720)


def test_png_is_relayed_unchanged_with_its_size():
    frame = compressed_frame(SimpleNamespace(format="png", data=png(320, 240)))
    assert frame["content_type"] == "image/png" and (frame["width"], frame["height"]) == (320, 240)


def test_unknown_compressed_format_is_an_error():
    with pytest.raises(ValueError, match="JPEG or PNG"):
        compressed_frame(SimpleNamespace(format="h264", data=b"\x00\x00\x00\x01"))


def test_raw_image_keeps_its_layout():
    frame = raw_frame(depth_msg(width=4, height=2, step=12))  # padded rows
    assert (frame["media"], frame["encoding"], frame["step"], frame["big_endian"]) == (CameraFrameMedia.RAW, "16uc1", 12, False)
    assert len(frame["data"]) == 24


def test_raw_image_errors():
    with pytest.raises(ValueError, match="unsupported image encoding"):
        raw_frame(SimpleNamespace(width=2, height=2, encoding="8UC3", is_bigendian=0, step=6, data=bytes(12)))
    short = depth_msg()
    short.data = bytes(3)
    with pytest.raises(ValueError, match="too short"):
        raw_frame(short)


# ---- routes ------------------------------------------------------------------------------------


def test_mock_mode_shows_no_camera_images(mock_client):
    snap = CameraList.model_validate(mock_client.get(PREFIX).json())
    assert not snap.available and snap.cameras == []
    assert "Mock mode" in snap.detail
    assert mock_client.get(f"{PREFIX}/head_color/frame").status_code == 404


def test_ros_mode_serves_the_latest_frames(ros_client, ros_feed):
    ros_feed.cameras = store()
    data = jpeg(640, 480)
    ros_feed.cameras.put("head_color", compressed_frame(SimpleNamespace(format="jpeg", data=data)))
    ros_feed.cameras.put("head_depth", raw_frame(depth_msg(width=4, height=2)))
    ros_feed.cameras.put("waist_depth", raw_frame(depth_msg(width=4, height=2)))
    snap = CameraList.model_validate(ros_client.get("/api/robots/active/cameras").json())
    assert snap.available and snap.robot_id == "booster_t2"
    assert by_key(snap)["head_color"].state == CameraStreamState.LIVE
    assert by_key(snap)["waist_depth"].state == CameraStreamState.LIVE
    assert by_key(snap)["waist_color"].state == CameraStreamState.WAITING

    resp = ros_client.get(f"{PREFIX}/head_color/frame")
    assert resp.status_code == 200 and resp.headers["content-type"] == "image/jpeg"
    assert resp.content == data
    assert resp.headers["x-robot-id"] == "booster_t2"  # identity of a binary route (test_identity_contract)

    raw = ros_client.get(f"{PREFIX}/head_depth/frame")
    assert raw.headers["content-type"] == "application/octet-stream" and len(raw.content) == 16
    assert (raw.headers["x-image-width"], raw.headers["x-image-height"], raw.headers["x-image-encoding"],
            raw.headers["x-image-step"], raw.headers["x-image-big-endian"]) == ("4", "2", "16uc1", "8", "0")
    assert ros_client.get(f"{PREFIX}/nope/frame").status_code == 404
