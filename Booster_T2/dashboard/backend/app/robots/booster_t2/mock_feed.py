"""Mock telemetry feed for development without ROS 2 or the robot.

The feed produces the *same raw JSON* the Section 34 bridge and Section 35
teleop node publish, and writes it into a TopicCache, so the real translation
code path is exercised. Every snapshot built from it carries
``source = MOCK`` and the UI shows a MOCK badge; nothing here can move a
robot because nothing here is connected to one.

``MockTeleopCore`` mirrors the decision rules of
ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp so the UI sees
realistic state transitions. It is a simulation, not a controller.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import math
import time
from typing import Any, Optional

from app.config.settings import Settings
from app.models.status import DataSource, Link, LinkState
from app.robots.booster_t2.ros.topic_cache import TopicCache
from app.robots.booster_t2.subtitle_log import ROBOT_USER_ID, SubtitleLog
from app.robots.booster_t2.adapter import BOOSTER_T2_ID

MOCK_BACKEND_NAME = "MOCK-dashboard-feed"
MOCK_JOINTS = 29  # T2 layout in the SDK (kJointCnt7DofArm)
TICK_S = 0.1
BRIDGE_PERIOD_S = 0.5
DEMO_CYCLE_S = 40.0
# After a manual API request, the demo script yields for this long.
MANUAL_HOLD_S = 5.0
# Scripted AI subtitles (mock only, marked as such in the text).
MOCK_CHAT_PERIOD_S = 30.0
MOCK_CHAT = (
    ("mock-user", "Hello Booster, what can you do? (mock subtitle)"),
    (ROBOT_USER_ID, "Hello! This is a simulated reply from the mock feed. (mock subtitle)"),
)


class MockTeleopCore:
    def __init__(self, settings: Settings) -> None:
        self._limits = settings.limits
        self._watchdog_s = max(1, settings.teleop_watchdog_ms) / 1000.0
        self.deadman = False
        self.execute_requested = False
        self._last_command: Optional[float] = None
        self.accepted_count = 0
        self.decision = self._stop("NO_COMMAND", watchdog_ok=False)

    def _stop(self, reason: str, watchdog_ok: bool) -> dict[str, Any]:
        return {
            "valid": False,
            "deadman": self.deadman,
            "execute_requested": self.execute_requested,
            "watchdog_ok": watchdog_ok,
            "limits_ok": True,
            "finite": True,
            "stop_required": True,
            "dry_run_only": True,
            "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0},
            "reason": reason,
        }

    def set_deadman(self, held: bool) -> None:
        self.deadman = held
        if not held:
            self.decision = self._stop("DEADMAN_RELEASED", watchdog_ok=True)

    def set_execute_requested(self, requested: bool) -> None:
        self.execute_requested = requested
        self.decision["execute_requested"] = requested

    def accept(self, vx: float, vy: float, vyaw: float) -> None:
        self._last_command = time.monotonic()
        finite = all(math.isfinite(v) for v in (vx, vy, vyaw))
        base = {
            "deadman": self.deadman,
            "execute_requested": self.execute_requested,
            "watchdog_ok": True,
            "dry_run_only": True,
            "finite": finite,
        }
        if not finite:
            self.decision = {
                **base,
                "valid": False,
                "limits_ok": False,
                "stop_required": True,
                "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0},
                "reason": "NON_FINITE_COMMAND",
            }
            return
        limits_ok = (
            abs(vx) <= self._limits.vx_max
            and abs(vy) <= self._limits.vy_max
            and abs(vyaw) <= self._limits.vyaw_max
        )
        if not limits_ok:
            self.decision = {
                **base,
                "valid": False,
                "limits_ok": False,
                "stop_required": True,
                "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0},
                "reason": "COMPONENT_LIMIT_REJECTED",
            }
            return
        if not self.deadman:
            self.decision = self._stop("DEADMAN_NOT_HELD", watchdog_ok=True)
            return
        self.accepted_count += 1
        self.decision = {
            **base,
            "valid": True,
            "limits_ok": True,
            "stop_required": False,
            "command": {"vx": vx, "vy": vy, "vyaw": vyaw},
            "reason": (
                "VALID_EXECUTION_REQUEST_DRY_RUN"
                if self.execute_requested
                else "VALID_DRY_RUN"
            ),
        }

    def evaluate_watchdog(self) -> None:
        if self._last_command is None:
            self.decision = self._stop("NO_COMMAND", watchdog_ok=False)
            return
        if time.monotonic() - self._last_command > self._watchdog_s:
            self.decision = self._stop("WATCHDOG_TIMEOUT", watchdog_ok=False)
            return
        self.decision["watchdog_ok"] = True


class MockFeed:
    source = DataSource.MOCK
    # Simulates the Booster T2 bridge: the data is Booster-shaped.
    robot_id = BOOSTER_T2_ID

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self.cache = TopicCache()
        self.subtitles = SubtitleLog()
        self._chat_round = 0
        self._last_chat: Optional[float] = None
        self.core = MockTeleopCore(settings)
        self._task: Optional[asyncio.Task[None]] = None
        self._started = time.monotonic()
        self._last_bridge = 0.0
        self._last_manual: Optional[float] = None
        self._demo_phase: Optional[str] = None
        self._teleop_dropout = False
        self._last_fall_publish = 0.0
        self._joint_temps = [38.0 + (i % 7) for i in range(MOCK_JOINTS)]

    # -- lifecycle ---------------------------------------------------------

    async def start(self) -> None:
        self._started = time.monotonic()
        self._publish_bridge()
        self._publish_teleop()
        self._publish_robot(time.monotonic())
        self._task = asyncio.create_task(self._run(), name="mock-feed")

    async def stop(self) -> None:
        if self._task is not None:
            self._task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._task

    async def _run(self) -> None:
        while True:
            self.tick()
            await asyncio.sleep(TICK_S)

    def tick(self) -> None:
        now = time.monotonic()
        if self._settings.mock_scenario == "demo" and not self._manual_active(now):
            self._drive_demo((now - self._started) % DEMO_CYCLE_S)
        else:
            self._teleop_dropout = False
        self.core.evaluate_watchdog()
        if not self._teleop_dropout:
            self._publish_teleop()
        if now - self._last_bridge >= BRIDGE_PERIOD_S:
            self._last_bridge = now
            self._publish_bridge()
        self._publish_robot(now)
        self._publish_chat(now)

    # -- links -------------------------------------------------------------

    def backend_ros_link(self) -> Link:
        return Link(state=LinkState.MOCK, detail="Mock feed, ROS 2 not used")

    def ros_robot_link(self) -> Link:
        return Link(state=LinkState.MOCK, detail="No robot, simulated status only")

    # -- operator requests (same surface as RosManager) ---------------------

    def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -> None:
        self._mark_manual()
        self.core.accept(vx, vy, vyaw)
        self._publish_teleop()

    def publish_deadman(self, held: bool) -> None:
        self._mark_manual()
        self.core.set_deadman(held)
        self._publish_teleop()

    def publish_execute_request(self, requested: bool) -> None:
        self._mark_manual()
        self.core.set_execute_requested(requested)
        self._publish_teleop()

    # -- internals ---------------------------------------------------------

    def _mark_manual(self) -> None:
        self._last_manual = time.monotonic()
        self._teleop_dropout = False

    def _manual_active(self, now: float) -> bool:
        return self._last_manual is not None and now - self._last_manual < MANUAL_HOLD_S

    def _publish_bridge(self) -> None:
        topics = self._settings.topics
        status = {
            "initialized": True,
            "execution_enabled": False,
            "application_state": "ACTIVE",
            "backend_name": MOCK_BACKEND_NAME,
            "operation_count": self.core.accepted_count,
        }
        # Mirrors the Section 34 bridge authority (read-only state only).
        capabilities = {
            "read_only_state": True,
            "posture": False,
            "locomotion": False,
            "builtin_action": False,
            "head": False,
            "gripper": False,
            "dexterous_hand": False,
        }
        self.cache.put(topics.bridge_status, json.dumps(status))
        self.cache.put(topics.bridge_capabilities, json.dumps(capabilities))

    def _publish_robot(self, now: float) -> None:
        """Simulated robot topics in the same dict shape as robot_msg_convert.

        A standing robot in PREPARE mode. Odometry stays at zero because
        execution is dry-run: the simulated robot never moves.
        """
        t = now - self._started
        topics = self._settings.robot_topics
        for i, temp in enumerate(self._joint_temps):
            drift = 0.02 * math.sin(t / 7.0 + i)
            self._joint_temps[i] = min(48.0, max(34.0, temp + drift))
        temps = [int(round(v)) for v in self._joint_temps]
        hottest = max(range(len(temps)), key=temps.__getitem__)
        low_state = {
            "imu": {
                "rpy": [0.004 * math.sin(t * 1.3), 0.006 * math.sin(t * 0.9), 0.0],
                "gyro": [0.002 * math.sin(t * 2.1), 0.0015 * math.cos(t * 1.7), 0.0],
                "acc": [0.02 * math.sin(t), 0.01 * math.cos(t), 9.81],
            },
            "motors": {
                "count": MOCK_JOINTS,
                "max_temp_c": max(temps),
                "mean_temp_c": round(sum(temps) / len(temps), 1),
                "hottest_index": hottest,
                "lost_total": 0,
            },
            "joints": [
                {
                    "q": round(0.05 * math.sin(t / 3.0 + i), 4),
                    "dq": round(0.02 * math.cos(t / 3.0 + i), 4),
                    "tau": round(0.4 * math.sin(t / 5.0 + 2 * i), 4),
                    "temp": temps[i],
                    "lost": 0,
                }
                for i in range(MOCK_JOINTS)
            ],
            "rx_rate_hz": 1 / TICK_S,
        }
        robot_states = {"current_mode": 1, "current_body_control": 2, "current_actions": [], "rx_rate_hz": 1 / TICK_S}
        odometer = {"x": 0.0, "y": 0.0, "theta": 0.0, "rx_rate_hz": 1 / TICK_S}
        self.cache.put(topics.low_state, json.dumps(low_state))
        self.cache.put(topics.robot_states, json.dumps(robot_states))
        self.cache.put(topics.odometer, json.dumps(odometer))
        if now - self._last_fall_publish >= 1.0:
            self._last_fall_publish = now
            self.cache.put(
                topics.fall_down,
                json.dumps({"fall_down_state": 0, "is_recovery_available": False, "rx_rate_hz": 1.0}),
            )
            # Simulated battery (labelled MOCK like every mock value): drains 1 % per 5 minutes from 86 %.
            percent = max(5.0, 86.0 - t / 300.0)
            self.cache.put(
                topics.battery,
                json.dumps({"percent": round(percent, 1), "voltage": round(42.0 + 8.4 * percent / 100.0, 2),
                            "current": round(-6.0 - 0.4 * math.sin(t / 9.0), 2), "temperature": 31.0, "charging": False,
                            "rx_rate_hz": 1.0}),
            )

    def _publish_chat(self, now: float) -> None:
        """A short scripted exchange every MOCK_CHAT_PERIOD_S (demo scenario only)."""
        if self._settings.mock_scenario != "demo":
            return
        if self._last_chat is not None and now - self._last_chat < MOCK_CHAT_PERIOD_S:
            return
        self._last_chat = now
        self._chat_round += 1
        for i, (user, text) in enumerate(MOCK_CHAT):
            self.subtitles.add(
                {"text": text, "user_id": user, "language": "en", "round_id": self._chat_round, "seq": i, "definite": True}
            )

    def _publish_teleop(self) -> None:
        self.cache.put(self._settings.topics.teleop_status, json.dumps(self.core.decision))

    def _enter(self, phase: str) -> bool:
        """Returns True on the first tick of a new demo phase."""
        if self._demo_phase == phase:
            return False
        self._demo_phase = phase
        return True

    def _drive_demo(self, t: float) -> None:
        """Scripted fake operator cycling through every teleop state.

        0-3 s   idle               -> NO_COMMAND
        3-15 s  deadman + commands -> VALID_DRY_RUN (one limit rejection)
        15-18 s commands stop      -> WATCHDOG_TIMEOUT
        18-22 s deadman released   -> DEADMAN_NOT_HELD
        22-30 s execute requested  -> VALID_EXECUTION_REQUEST_DRY_RUN
        30-34 s status dropout     -> STALE in the UI
        34-40 s idle
        """
        defaults = self._settings.teleop_defaults
        self._teleop_dropout = False
        if t < 3.0:
            if self._enter("idle"):
                self.core = MockTeleopCore(self._settings)
        elif t < 15.0:
            if self._enter("drive"):
                self.core.set_deadman(True)
            if 14.0 <= t < 14.3:
                self.core.accept(1.60, 0.0, 0.0)  # deliberately out of limits
            else:
                self._send_wave(t, defaults)
        elif t < 18.0:
            self._enter("watchdog")
        elif t < 22.0:
            if self._enter("deadman_released"):
                self.core.set_deadman(False)
            self._send_wave(t, defaults)
        elif t < 30.0:
            if self._enter("execute_requested"):
                self.core.set_deadman(True)
                self.core.set_execute_requested(True)
            self._send_wave(t, defaults)
        elif t < 34.0:
            if self._enter("dropout"):
                self.core.set_execute_requested(False)
            self._teleop_dropout = True
        else:
            if self._enter("idle_tail"):
                self.core.set_deadman(False)

    def _send_wave(self, t: float, defaults: Any) -> None:
        self.core.accept(
            round(defaults.vx * math.sin(2 * math.pi * t / 6.0), 4),
            round(defaults.vy * math.sin(2 * math.pi * t / 9.0), 4),
            round(defaults.vyaw * math.cos(2 * math.pi * t / 7.0), 4),
        )
