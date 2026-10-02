import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardConfig } from "@/types/api";
import { applyTheme, loadTheme } from "@/utils/theme";
import { SettingsPage } from "./SettingsPage";

const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");

const CONFIG: DashboardConfig = {
  version: "0.1.0",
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
  limits: { vx_max: 1.5, vy_max: 0.5, vyaw_max: 1.0 },
  teleop_defaults: { vx: 0.08, vy: 0.06, vyaw: 0.15 },
  teleop_watchdog_ms: 500,
  deadman_lease_ms: 1000,
  stale_thresholds_ms: { robot_state: 1000, robot_states: 3000 },
  log_buffer_size: 2000,
  robot_topics: { low_state: "/low_state", robot_states: "/robot_states", odometer: "/odometer_state", fall_down: "/fall_down", ai_subtitle: "/ai_subtitle" },
  robot_summary_hz: 10,
  network: { host: "127.0.0.1", port: 8000, local_only: true, rmw_implementation: "rmw_cyclonedds_cpp" },
  execution: { physical_execution_enabled: false, motion_execution_path: false, detail: "dry-run only" },
};

const render = () =>
  renderToString(
    <MemoryRouter>
      <SettingsPage />
    </MemoryRouter>,
  );

describe("SettingsPage", () => {
  beforeEach(() => useTelemetryStore.setState({ config: CONFIG, configError: null }));

  it("renders all eight cards and the profile buttons", () => {
    const html = render();
    for (const title of ["Robot Configuration", "Camera Settings", "Perception Settings", "Navigation Settings", "Manipulation Settings",
      "AI Settings", "System Settings", "Network &amp; Device", "Load Profile", "Save Profile", "Import", "Export", "Restore Defaults"]) {
      expect(html).toContain(title);
    }
    expect(html).not.toContain("failed to render");
  });

  it("shows the real configuration from /api/config", () => {
    const t = text(render());
    for (const value of ["Booster T2 (T2 · 31 DoF)", "Dry Run", "1.50 m/s", "0.50 m/s", "1.00 rad/s", "500 ms", "1000 ms",
      "127.0.0.1", "8000", "rmw_cyclonedds_cpp", "This computer only", "/ai_subtitle", "2000 entries", "5 Hz"]) {
      expect(t).toContain(value);
    }
    expect(t).toMatch(/ROS 2 Domain ID 20/);
  });

  it("nothing but the UI theme is editable; profiles and imports are disabled", () => {
    const html = render();
    expect(html.match(/<select/g)).toHaveLength(1);
    expect(html).toContain('aria-label="UI theme"');
    expect(html).not.toMatch(/<input(?![^>]*disabled)[^>]*>/); // every input is disabled
    for (const label of ["Load Profile", "Save Profile"]) expect(html).toMatch(new RegExp(`<button[^>]*disabled[^>]*>${label}`));
  });

  it("theme is applied to <html> and remembered", () => {
    const store = new Map<string, string>();
    vi.stubGlobal("document", { documentElement: { dataset: {} as Record<string, string> } });
    vi.stubGlobal("localStorage", { getItem: (k: string) => store.get(k) ?? null, setItem: (k: string, v: string) => void store.set(k, v) });
    expect(loadTheme()).toBe("dark");
    applyTheme("light");
    expect(document.documentElement.dataset.theme).toBe("light");
    expect(loadTheme()).toBe("light");
    applyTheme("dark");
    expect(loadTheme()).toBe("dark");
    vi.unstubAllGlobals();
  });
});
