"""Booster T2 configuration fields (Stage 31): declared by the Booster adapter, never common.

The Booster feed's ROS 2 topics, stale thresholds, teleop defaults and
limits, and the T2 identity. Editable: topic names, ROS domain / namespace and
stale thresholds (next start), teleop step defaults (live, never above the
limits). Read-only: the bridge topic contract, locomotion limits, deadman
lease and watchdog (safety-relevant: changed in code review only).
"""

from __future__ import annotations

from app.config.schema import FieldSpec
from app.config.settings import Settings

BOOSTER_T2_ID = "booster_t2"
TOPIC = r"/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}"
NAMESPACE = r"(/[A-Za-z0-9_]+)*"
SAFETY = "Safety-relevant: changed only in code review, never from the browser"
CONTRACT = "Fixed by the booster_t2_ros_bridge topic contract"


def _spec(key: str, label: str, type_: str, read, default, **kw) -> FieldSpec:  # type: ignore[no-untyped-def]
    return FieldSpec(f"{BOOSTER_T2_ID}.{key}", BOOSTER_T2_ID, label, type_, read, default, robot_id=BOOSTER_T2_ID, **kw)


def _below_limit(axis: str):  # type: ignore[no-untyped-def]
    def check(value, effective):  # type: ignore[no-untyped-def]
        limit = effective(f"{BOOSTER_T2_ID}.limits.{axis}_max")
        return None if value <= limit else f"must not exceed the {axis} limit {limit}"
    return check


def booster_config_fields(workspace: str, replay_root: str) -> list[FieldSpec]:
    robot_topics = ("low_state", "robot_states", "odometer", "fall_down", "ai_subtitle")
    env_topic = {"low_state": "LOW_STATE", "robot_states": "STATES", "odometer": "ODOMETER", "fall_down": "FALL_DOWN", "ai_subtitle": "AI_SUBTITLE"}
    defaults = Settings()
    specs = [
        _spec("identity.variant", "Variant", "str", lambda s: "T2 · 31 DoF", "T2 · 31 DoF", read_only_reason="The T2 hardware variant"),
        _spec("workspace", "Workspace", "path", lambda s: workspace, workspace, read_only_reason="The Booster project location"),
        _spec("replay_root", "Recordings", "path", lambda s: replay_root, replay_root, read_only_reason="Section 30 telemetry directory"),
        _spec("ros_domain_id", "ROS domain id", "int", lambda s: s.ros_domain_id, 0, env="ROS_DOMAIN_ID", settings_path="ros_domain_id",
              editable=True, minimum=0, maximum=232),
        _spec("ros_namespace", "ROS namespace", "str", lambda s: s.ros_namespace, "", env="DASHBOARD_ROS_NAMESPACE",
              settings_path="ros_namespace", editable=True, pattern=NAMESPACE),
    ]
    for name in robot_topics:
        specs.append(_spec(f"robot_topics.{name}", f"Topic {name}", "str", lambda s, n=name: getattr(s.robot_topics, n),
                           getattr(defaults.robot_topics, name), env=f"DASHBOARD_ROBOT_{env_topic[name]}_TOPIC",
                           settings_path=f"robot_topics.{name}", editable=True, pattern=TOPIC))
    specs.append(_spec("camera_topics", "Camera topics", "str",
                       lambda s: ", ".join(s.camera_topics) or "auto (every image topic on the ROS 2 graph)",
                       "auto (every image topic on the ROS 2 graph)", env="DASHBOARD_CAMERA_TOPICS",
                       read_only_reason="Discovered on the ROS 2 graph; restrict with DASHBOARD_CAMERA_TOPICS (comma separated)"))
    for name in ("bridge_status", "bridge_capabilities", "teleop_status", "teleop_cmd_vel", "teleop_deadman", "teleop_execute_enable"):
        specs.append(_spec(f"topics.{name}", f"Bridge topic {name}", "str", lambda s, n=name: getattr(s.topics, n),
                           getattr(defaults.topics, name), read_only_reason=CONTRACT))
    for key, attr, env, label in (("robot_state_ms", "robot_stale_ms", "DASHBOARD_ROBOT_STALE_MS", "/low_state stale after"),
                                  ("robot_states_ms", "robot_states_stale_ms", "DASHBOARD_ROBOT_STATES_STALE_MS", "/robot_states stale after"),
                                  ("bridge_status_ms", "bridge_stale_ms", None, "Bridge status stale after"),
                                  ("capabilities_ms", "capabilities_stale_ms", None, "Capabilities stale after"),
                                  ("teleop_status_ms", "teleop_stale_ms", None, "Teleop status stale after")):
        specs.append(_spec(f"stale.{key}", label, "int", lambda s, a=attr: getattr(s, a), getattr(defaults, attr), env=env,
                           settings_path=attr, units="ms", editable=True, minimum=100, maximum=60_000))
    for axis, unit in (("vx", "m/s"), ("vy", "m/s"), ("vyaw", "rad/s")):
        specs.append(_spec(f"limits.{axis}_max", f"{axis} limit", "float", lambda s, a=axis: getattr(s.limits, f"{a}_max"),
                           getattr(defaults.limits, f"{axis}_max"), units=unit, read_only_reason=SAFETY))
        specs.append(_spec(f"teleop_defaults.{axis}", f"{axis} step default", "float", lambda s, a=axis: getattr(s.teleop_defaults, a),
                           getattr(defaults.teleop_defaults, axis), units=unit, editable=True, restart_required=False, minimum=0.01,
                           maximum=10.0, check=_below_limit(axis), description="Keyboard teleop step (applied live)"))
    specs += [
        _spec("deadman_lease_ms", "Deadman lease", "int", lambda s: s.deadman_lease_ms, defaults.deadman_lease_ms, units="ms",
              read_only_reason=SAFETY),
        _spec("teleop_watchdog_ms", "Teleop watchdog", "int", lambda s: s.teleop_watchdog_ms, defaults.teleop_watchdog_ms, units="ms",
              read_only_reason="Owned by the teleop node (display only)"),
        _spec("robot_summary_hz", "Robot summary rate", "float", lambda s: s.robot_summary_hz, defaults.robot_summary_hz, units="Hz",
              read_only_reason="Fixed in code"),
    ]
    return specs
