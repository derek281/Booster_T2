"""Dashboard backend settings.

All settings come from environment variables (prefix ``DASHBOARD_``) so the
same code runs on a laptop in mock mode and on the robot workstation against
ROS 2 without edits.

Settings are display/plumbing configuration only. Nothing here can enable
physical execution: execution authority lives in the C++ core / ROS 2 layer.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from functools import lru_cache
from typing import Optional


def _env_bool(name: str, default: bool) -> bool:
    raw = os.environ.get(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: int, minimum: int, maximum: int) -> int:
    raw = os.environ.get(name)
    if raw is None:
        return default
    try:
        value = int(raw)
    except ValueError:
        return default
    return max(minimum, min(maximum, value))


def _env_float(name: str, default: float, minimum: float, maximum: float) -> float:
    raw = os.environ.get(name)
    if raw is None:
        return default
    try:
        value = float(raw)
    except ValueError:
        return default
    return max(minimum, min(maximum, value))


@dataclass(frozen=True)
class TopicNames:
    """ROS 2 topic names published/consumed by booster_t2_ros_bridge."""

    bridge_status: str = "/booster_t2/bridge/status"
    bridge_capabilities: str = "/booster_t2/bridge/capabilities"
    teleop_status: str = "/booster_t2/teleop/status"
    teleop_cmd_vel: str = "/booster_t2/teleop/cmd_vel"
    teleop_deadman: str = "/booster_t2/teleop/deadman"
    teleop_execute_enable: str = "/booster_t2/teleop/execute_enable"


@dataclass(frozen=True)
class RobotTopicNames:
    """Topics published by the robot itself (Booster SDK DDS, rt/<name>).

    Types come from booster_interface (ros2_ws/src/booster_ros2_interface).
    Read-only: the dashboard never subscribes to or publishes LowCmd.
    """

    low_state: str = "/low_state"
    robot_states: str = "/robot_states"
    odometer: str = "/odometer_state"
    fall_down: str = "/fall_down"
    # AI service subtitles (ASR + robot replies); published only while it runs.
    ai_subtitle: str = "/ai_subtitle"
    # Battery (sensor_msgs/BatteryState): the SDK's rt/battery_state, republished by
    # booster_t2_actions_node (booster_t2_ros_bridge); booster_interface has no battery type.
    battery: str = "/booster_t2/battery_state"


@dataclass(frozen=True)
class LocomotionLimits:
    """Mirror of the ROS teleop core limits (docs/section35/SECTION35.md).

    Used for input validation and display. The ROS teleop core remains the
    authority; these values never widen what the core accepts.
    """

    # Raised 2026-10-02 from 0.25 / 0.25 / 0.50 (kept in sync with
    # RosTeleopCore::kMaxV* and the C++ core validators).
    vx_max: float = 2.0
    vy_max: float = 0.50
    vyaw_max: float = 1.00


@dataclass(frozen=True)
class TeleopDefaults:
    vx: float = 0.80
    vy: float = 0.30
    vyaw: float = 0.50


@dataclass(frozen=True)
class Settings:
    mock_mode: bool = True
    profile: str = "legacy"
    # "demo" scripts a fake operator so every UI state can be exercised;
    # "idle" publishes mock status with no simulated operator input.
    mock_scenario: str = "demo"
    # The dashboard is local-only: the backend always binds loopback.
    host: str = "127.0.0.1"
    port: int = 8000
    telemetry_hz: float = 5.0
    ros_domain_id: int = 0
    ros_namespace: str = ""
    # Topic stale thresholds. The bridge publishes every 500 ms and the teleop
    # node every 100 ms, so these allow several missed messages.
    bridge_stale_ms: int = 2000
    capabilities_stale_ms: int = 2000
    teleop_stale_ms: int = 1000
    # Teleop core watchdog (display only, the ROS node owns the real value).
    teleop_watchdog_ms: int = 500
    # The backend republishes deadman=false if the UI stops refreshing a held
    # deadman within this lease. This is link hygiene, not a safety system.
    deadman_lease_ms: int = 1000
    log_buffer_size: int = 2000
    topics: TopicNames = field(default_factory=TopicNames)
    robot_topics: RobotTopicNames = field(default_factory=RobotTopicNames)
    # Camera image topics shown on the Teleop page. Empty = discover every sensor_msgs
    # Image / CompressedImage topic on the ROS 2 graph (head, waist, colour, depth);
    # otherwise only these topics (comma separated, DASHBOARD_CAMERA_TOPICS).
    camera_topics: tuple[str, ...] = ()
    # Robot topic thresholds. Publish rates are not documented, so these are
    # configurable; fall_down may be event-driven and is never marked stale.
    robot_stale_ms: int = 1000
    robot_states_stale_ms: int = 3000
    # The SDK's battery publish rate is not documented: allow a slow publisher.
    battery_stale_ms: int = 5000
    # Robot messages are summarised at most this often (low_state can be ~500 Hz).
    robot_summary_hz: float = 10.0
    limits: LocomotionLimits = field(default_factory=LocomotionLimits)
    teleop_defaults: TeleopDefaults = field(default_factory=TeleopDefaults)
    # Dashboard-owned data directory (Stage 29: replay/; outside every robot project). None = none
    # (tests): no dashboard replay root, nothing written.
    data_dir: Optional[str] = None
    # Dual-robot mock mode: host a simulated Unitree R1 next to the Booster mock feed
    # (``DASHBOARD_UNITREE_R1_MOCK``, on by default when started from the environment; mock mode only).
    unitree_r1_mock: bool = False
    # Sensors page Compute: sample the dashboard computer's own CPU / memory / GPU load
    # (``DASHBOARD_HOST_STATS``, on when started from the environment; tests opt in).
    host_stats: bool = False

    @property
    def monitoring_only(self) -> bool:
        return self.profile in {"monitoring", "simulation_ros"}

    @property
    def simulation_enabled(self) -> bool:
        return self.profile in {"simulation", "simulation_ros"} or (self.profile == "legacy" and self.mock_mode)

    @property
    def physical_views_enabled(self) -> bool:
        return not self.mock_mode and self.profile != "simulation_ros"

    @property
    def mode(self) -> str:
        return "MOCK" if self.mock_mode else "ROS"


def load_settings() -> Settings:
    scenario = os.environ.get("DASHBOARD_MOCK_SCENARIO", "demo").strip().lower()
    mock = _env_bool("DASHBOARD_MOCK_MODE", True)
    profile = os.environ.get("DASHBOARD_PROFILE", "").strip().lower()
    mock_profiles = {"demonstration", "simulation"}
    ros_profiles = {"monitoring", "simulation_ros", "guarded_control"}
    if profile not in (mock_profiles if mock else ros_profiles):
        profile = "simulation" if mock else "monitoring"
    return Settings(
        profile=profile,
        mock_mode=mock,
        mock_scenario=scenario if scenario in {"demo", "idle"} else "demo",
        port=_env_int("DASHBOARD_PORT", 8000, 1, 65535),
        telemetry_hz=_env_float("DASHBOARD_TELEMETRY_HZ", 5.0, 0.5, 20.0),
        ros_domain_id=_env_int("ROS_DOMAIN_ID", 0, 0, 232),
        ros_namespace=os.environ.get("DASHBOARD_ROS_NAMESPACE", ""),
        log_buffer_size=_env_int("DASHBOARD_LOG_BUFFER", 2000, 100, 100_000),
        robot_topics=RobotTopicNames(
            low_state=os.environ.get("DASHBOARD_ROBOT_LOW_STATE_TOPIC", "/low_state"),
            robot_states=os.environ.get("DASHBOARD_ROBOT_STATES_TOPIC", "/robot_states"),
            odometer=os.environ.get("DASHBOARD_ROBOT_ODOMETER_TOPIC", "/odometer_state"),
            fall_down=os.environ.get("DASHBOARD_ROBOT_FALL_DOWN_TOPIC", "/fall_down"),
            ai_subtitle=os.environ.get("DASHBOARD_ROBOT_AI_SUBTITLE_TOPIC", "/ai_subtitle"),
            battery=os.environ.get("DASHBOARD_ROBOT_BATTERY_TOPIC", "/booster_t2/battery_state"),
        ),
        camera_topics=tuple(t.strip() for t in os.environ.get("DASHBOARD_CAMERA_TOPICS", "").split(",") if t.strip()),
        robot_stale_ms=_env_int("DASHBOARD_ROBOT_STALE_MS", 1000, 100, 60_000),
        robot_states_stale_ms=_env_int("DASHBOARD_ROBOT_STATES_STALE_MS", 3000, 100, 60_000),
        battery_stale_ms=_env_int("DASHBOARD_ROBOT_BATTERY_STALE_MS", 5000, 100, 600_000),
        unitree_r1_mock=_env_bool("DASHBOARD_UNITREE_R1_MOCK", True),
        host_stats=_env_bool("DASHBOARD_HOST_STATS", True),
        data_dir=os.environ.get("DASHBOARD_DATA_DIR") or os.path.join(os.path.expanduser("~"), ".local", "share", "robot_dashboard"),
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return load_settings()
