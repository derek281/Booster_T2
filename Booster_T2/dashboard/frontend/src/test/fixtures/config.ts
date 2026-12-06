/** A complete /api/config body for page tests (Booster feed). */
import type { DashboardConfig } from "@/types/api";

export const CONFIG: DashboardConfig = {
  version: "0.1.0",
  feed_robot_id: "booster_t2",
  identity: { robot_model: "Booster T2", robot_variant: "T2 · 31 DoF", sdk: "Booster Robotics", ros_distro: "ROS 2 Humble", workstation: "ws" },
  mode: "ROS",
  mock_scenario: null,
  telemetry_hz: 5,
  ros_domain_id: 20,
  ros_namespace: "",
  topics: {
    bridge_status: "/b/s",
    bridge_capabilities: "/b/c",
    teleop_status: "/t/s",
    teleop_cmd_vel: "/t/c",
    teleop_deadman: "/t/d",
    teleop_execute_enable: "/t/e",
  },
  limits: { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 },
  teleop_defaults: { vx: 0.80, vy: 0.30, vyaw: 0.50 },
  teleop_watchdog_ms: 500,
  deadman_lease_ms: 1000,
  stale_thresholds_ms: { robot_state: 1000, robot_states: 3000 },
  log_buffer_size: 2000,
  robot_topics: { low_state: "/low_state", robot_states: "/robot_states", odometer: "/odometer_state", fall_down: "/fall_down", ai_subtitle: "/ai_subtitle" },
  robot_summary_hz: 10,
  network: { host: "127.0.0.1", port: 8000, local_only: true, rmw_implementation: "rmw_cyclonedds_cpp" },
  execution: { physical_execution_enabled: false, motion_execution_path: false, detail: "dry-run only" },
};
