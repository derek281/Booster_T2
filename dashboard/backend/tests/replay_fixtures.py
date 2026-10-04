"""Deterministic replay fixtures (Stage 29), written into a temporary root per test.

Booster: a Section 30 JSONL recording (header-less, as the Booster TelemetryLogger writes it).
Dashboard format: a generic Unitree session and every edge case. No fixture is real robot data;
none is shipped in a production directory.
"""

from __future__ import annotations

import json
from pathlib import Path

T0 = 1_790_000_000_000_000_000  # ns
MS = 1_000_000


def _line(obj) -> str:  # type: ignore[no-untyped-def]
    return json.dumps(obj)


def header(session_id: str, robot_id: str = "unitree_r1", version: int = 1, **extra) -> str:  # type: ignore[no-untyped-def]
    return _line({"type": "replay_session", "schema_version": version, "session_id": session_id, "robot_id": robot_id, **extra})


def frame(seq: int, t_ms: int, stream: str, **payload) -> str:  # type: ignore[no-untyped-def]
    return _line({"sequence": seq, "timestamp_ns": T0 + t_ms * MS, "stream": stream, "payload": payload})


def s30(seq: int, t_ms: int, source: str, **payload) -> str:  # type: ignore[no-untyped-def]
    return _line({"timestamp_ns": T0 + t_ms * MS, "sequence": seq, "source": source, "payload": payload})


BOOSTER_SECTION30 = [
    s30(1, 0, "imu", roll=0.01, pitch=0.02, yaw=0.0),
    s30(2, 100, "odometry", x=0.0, y=0.0, theta=0.0),
    s30(3, 200, "mode_status", mode="PREPARE"),
    s30(4, 300, "keyboard_teleop", vx=0.2, vy=0.0, vyaw=0.0, deadman=True),
    s30(5, 400, "odometry", x=0.05, y=0.0, theta=0.0),
    s30(6, 500, "action_validation", action="wave_hand", result="VALIDATED"),
    s30(7, 1000, "odometry", x=0.2, y=0.01, theta=0.02),
]

UNITREE_GENERIC = [
    header("unitree-walk-1", "unitree_r1", notes="generic dashboard-format session"),
    frame(1, 0, "joint_state", count=26),
    frame(2, 50, "imu", roll=0.0, pitch=0.0, yaw=0.1),
    frame(3, 100, "health", status="CONNECTED"),
    frame(4, 200, "motion", action_id="wave_hand_continuous", mode="simulate", request_id="u-1"),
    frame(5, 300, "imu", roll=0.0, pitch=0.01, yaw=0.12),
    frame(6, 400, "log", severity="INFO", message="recorded note"),
    frame(7, 2000, "health", status="STALE"),
]

COMMAND_EVENTS = [
    header("booster-commands", "booster_t2"),
    frame(1, 0, "teleop", vx=0.3, vy=0.0, vyaw=0.0, command="cmd_vel"),
    frame(2, 100, "motion", action_id="mode_damping", mode="physical", request_id="r-1"),
    frame(3, 200, "manipulation", action_id="hand_open_left", mode="dry_run"),
    frame(4, 300, "navigation", goal={"frame": "map", "x": 1.0, "y": 2.0}, mode="simulate"),
    frame(5, 400, "ai_task", task_id="booster_t2-task-9", intent="wave", code="__import__('os').system('touch /tmp/pwned')"),
    frame(6, 500, "odometry", x=1.0, y=2.0, theta=0.0),
]

FIXTURES: dict[str, list[str]] = {
    "unitree_generic.replay.jsonl": UNITREE_GENERIC,
    "empty.replay.jsonl": [header("empty-session", "booster_t2")],
    "partial_streams.replay.jsonl": [header("partial-imu", "booster_t2"), frame(1, 0, "imu", yaw=0.0), frame(2, 10, "imu", yaw=0.1)],
    "command_events.replay.jsonl": COMMAND_EVENTS,
    "stale_sensor.replay.jsonl": [header("stale-sensor", "booster_t2"), frame(1, 0, "sensors", joints="LIVE"), frame(2, 900, "sensors", joints="STALE", age_ms=1500)],
    "malformed.replay.jsonl": [header("malformed", "booster_t2"), frame(1, 0, "imu", yaw=0.0), '{"sequence": 2, "timestamp_ns": NaN, "stream": "imu"', frame(3, 20, "imu")],
    "out_of_order.replay.jsonl": [header("out-of-order", "booster_t2"), frame(1, 100, "imu"), frame(2, 50, "imu")],
    "duplicate_sequence.replay.jsonl": [header("dup-seq", "booster_t2"), frame(1, 0, "imu"), frame(1, 10, "imu")],
    "unknown_stream.replay.jsonl": [header("unknown-stream", "unitree_r1"), frame(1, 0, "imu"), frame(3, 10, "thermal_camera_x", c=40.5)],
    "future_schema.replay.jsonl": [header("future", "booster_t2", version=2), frame(1, 0, "imu")],
}


def write(root: Path, booster_root: Path | None = None) -> None:
    """Dashboard fixtures under ``root/replay``; the Booster recording under ``booster_root``."""
    (root / "replay").mkdir(parents=True, exist_ok=True)
    for name, lines in FIXTURES.items():
        (root / "replay" / name).write_text("\n".join(lines) + "\n")
    if booster_root is not None:
        booster_root.mkdir(parents=True, exist_ok=True)
        (booster_root / "telemetry.jsonl").write_text("\n".join(BOOSTER_SECTION30) + "\n")
