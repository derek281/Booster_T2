import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useAudioStore } from "@/stores/audioStore";
import { useRobotStore } from "@/stores/robotStore";
import { useSensorStore } from "@/stores/sensorStore";
import boosterMock from "@/test/fixtures/sensors_booster_mock.json";
import boosterNoData from "@/test/fixtures/sensors_booster_ros_no_data.json";
import unitreeLive from "@/test/fixtures/sensors_unitree_live.json";
import unitreeUnavailable from "@/test/fixtures/sensors_unitree_unavailable.json";
import registered from "@/test/fixtures/robots.json";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import type { AudioStatus } from "@/types/audio";
import type { JointReading, SensorSnapshot } from "@/types/sensors";
import { SensorsPage } from "./SensorsPage";

const ROBOTS = registered as RobotDescriptor[];
const robot = (id: RobotId) => ({ ...ROBOTS.find((r) => r.id === id)!, integration_state: "available" as const, selectable: true });

const clone = (s: unknown) => structuredClone(s) as SensorSnapshot;

function load(snapshot: SensorSnapshot | null, active: RobotId = snapshot?.robot_id ?? "booster_t2", ageMs = 0) {
  useRobotStore.setState({ robots: ROBOTS.map((r) => robot(r.id)), active: robot(active), status: "ready", pending: null, selectError: null });
  useSensorStore.setState({ snapshot, receivedAt: snapshot ? performance.now() - ageMs : null, error: null });
  return renderToString(
    <MemoryRouter>
      <SensorsPage />
    </MemoryRouter>,
  );
}

const section = (html: string, label: string) => {
  const start = html.indexOf(`aria-label="${label}"`);
  expect(start, label).toBeGreaterThan(-1);
  const next = html.indexOf('<section class="panel', start + 1);
  return html.slice(start, next === -1 ? undefined : next);
};

function withJoints(count: number, layout: string | null): SensorSnapshot {
  const snap = clone(boosterMock);
  const joints: JointReading[] = Array.from({ length: count }, (_, i) => ({
    name: layout ? (i === 0 ? "head_yaw" : `j${i}`) : `joint ${i}`,
    index: i,
    group: layout ? (i < 2 ? "Head" : "Body") : null,
    reported: true,
    position: -0.0001,
    velocity: i === 1 ? null : 0.5,
    effort: i === 1 ? null : 1.25,
    temperature_c: 40 + i,
    extensions: {},
  }));
  snap.joints.values = { ...snap.joints.values!, joints, layout, expected_count: layout ? count : null };
  snap.temperatures.values = {
    readings: joints.map((j) => ({ name: j.name, celsius: j.temperature_c!, kind: "motor", group: j.group })),
    max_c: 40 + count - 1,
    mean_c: 41,
    hottest: joints[count - 1]!.name,
  };
  return snap;
}

describe("SensorsPage (Stage 23, common sensor model)", () => {
  beforeEach(() => useSensorStore.setState({ snapshot: null, receivedAt: null, error: null }));

  it("renders the robot-neutral sections in order and labels mock data", () => {
    const html = load(clone(boosterMock));
    const titles = ["Sensor Availability", "Sensor Freshness", "Joint States", "IMU", "Power / Battery", "Temperatures",
      "Network &amp; Compute", "Other Sensors", "Cameras, Depth, LiDAR &amp; Audio"];
    let last = -1;
    for (const title of titles) {
      const at = html.indexOf(`>${title}</h2>`);
      expect(at, title).toBeGreaterThan(last);
      last = at;
    }
    expect(html).toContain("View sensor data and status from Booster T2 (read-only)");
    expect(html).toContain("MOCK DATA");
    expect(html).toContain("(simulated)");
    expect(html).not.toContain("failed to render");
  });

  it("Booster: joint rows, body groups and live values from the common model", () => {
    const html = load(withJoints(29, "T2 (SDK JointIndexWith7DofArm)"));
    expect(html).toContain("head_yaw");
    expect(html).toMatch(/Joints reported<\/dt><dd[^>]*>29</);
    expect(html).not.toContain("-0.00");
    expect(section(html, "Temperatures")).toMatch(/Head<\/span>.*41 °C/);
  });

  it("any joint count, no layout: names from indices and one motor row", () => {
    const html = load(withJoints(31, null));
    expect(html).toContain("joint 30");
    expect(html).toMatch(/Joints reported<\/dt><dd[^>]*>31</);
    expect(section(html, "Temperatures")).toContain("All motors");
  });

  it("missing velocity / effort render as missing, never 0", () => {
    const html = section(load(withJoints(3, "T2 (SDK JointIndexWith7DofArm)")), "Joint States");
    const row = html.slice(html.indexOf(">j1<"), html.indexOf("</tr>", html.indexOf(">j1<")));
    // position reported (0.00), velocity and effort not reported (—), temperature reported
    expect(row).toMatch(/0\.00<\/td><td class="mono">—<\/td><td class="mono">—<\/td><td class="mono">41</);
  });

  it("no battery: Not reported with the reason, no charge level or voltage", () => {
    for (const fixture of [unitreeLive, unitreeUnavailable]) {
      const battery = section(load(clone(fixture)), "Power / Battery");
      expect(battery).toContain("Not reported");
      expect(battery).not.toMatch(/\d+\s*%|\d+(\.\d+)?\s*V\b/);
    }
  });

  it("Unitree: its own joints, IMU stream and hardware-test-later label, nothing from Booster", () => {
    const html = load(clone(unitreeLive), "unitree_r1");
    expect(html).toContain("View sensor data and status from Unitree R1 (read-only)");
    expect(html).toMatch(/Joints reported<\/dt><dd[^>]*>26</);
    expect(html).toContain("LeftHipPitch");
    expect(html).toContain("HARDWARE TEST LATER");
    expect(html).toContain("rt/secondary_imu");
    expect(section(html, "IMU")).toContain("Stale"); // stale IMU next to live joints
    expect(section(html, "Joint States")).toContain("Live");
    for (const booster of ["head_yaw", "/low_state", "T2 (SDK", "Head stereo camera", "Booster"]) expect(html).not.toContain(booster);
  });

  it("Unitree without a runtime: not available with the reason, no values", () => {
    const html = load(clone(unitreeUnavailable), "unitree_r1");
    expect(section(html, "Joint States")).toContain("Not available");
    expect(section(html, "Joint States")).toContain("R1Robot runtime not loaded");
    expect(html).toContain("hardware test later");
    expect(html).toContain("NO SENSOR SOURCE");
    expect(html).toContain("No sensor source in this backend for this robot");
    expect(html).not.toMatch(/°C<\/span>|rad\/s\)<\/th>/);
  });

  it("ROS without robot data shows no values and no Live state", () => {
    const html = load(clone(boosterNoData));
    expect(section(html, "Joint States")).toContain("No data on /low_state");
    expect(html).not.toContain(">Live<");
  });

  it("data older than its stale threshold is shown Stale, never Live", () => {
    const snap = clone(boosterMock);
    snap.origin = "ROBOT";
    for (const g of [snap.joints, snap.imu, snap.temperatures]) g.origin = "ROBOT";
    const fresh = load(snap);
    expect(section(fresh, "Joint States")).toContain(">Live<");
    const stale = load(snap, "booster_t2", 1500); // the response itself is 1.5 s old: past 1000 ms
    expect(section(stale, "Joint States")).toContain(">Stale<");
    expect(section(stale, "Joint States")).not.toContain(">Live<");
    expect(section(stale, "IMU")).toContain("Stale:");
  });

  it("a snapshot of another robot is never shown for the active robot", () => {
    const html = load(clone(boosterMock), "unitree_r1");
    expect(html).toContain("No sensor data for Unitree R1");
    expect(html).toContain("Data belongs to Booster T2");
    expect(html).not.toContain("head_yaw");
  });

  it("needs no Booster-only field: a minimal robot snapshot renders", () => {
    const snap = clone(unitreeUnavailable);
    snap.extensions = {};
    snap.robot_specific = [];
    snap.sources = [];
    for (const key of ["cameras", "depth", "lidar", "audio"] as const) snap[key].devices = [];
    const html = load(snap, "unitree_r1");
    expect(html).not.toContain("failed to render");
    expect(html).toContain("Sensor Availability");
  });

  it("battery: charge gauge and values, labelled mock in mock mode", () => {
    const battery = section(load(clone(boosterMock)), "Power / Battery");
    expect(battery).toContain("Mock");
    expect(battery).toMatch(/battery__gauge--ok[\s\S]*86 %/);
    expect(battery).toMatch(/Voltage<\/dt><dd class="mono">49\.2 V/);
    const low = clone(boosterMock);
    low.battery.values = { ...low.battery.values!, percent: 9 };
    expect(section(load(low), "Power / Battery")).toContain("battery__gauge--low");
  });

  it("compute: the dashboard computer, labelled as such, with CPU, memory, GPU and the perception worker", () => {
    const net = section(load(clone(boosterMock)), "Network &amp; Compute");
    expect(net).toContain("Dashboard computer (workstation): the robot does not report its own load");
    expect(net).toMatch(/CPU<\/span>[\s\S]*42 % · 16 cores · load 3\.2/);
    expect(net).toContain("9.0 / 15.5 GB");
    expect(net).toMatch(/netc__bar--busy[\s\S]*GPU<\/span>[\s\S]*91 % · NVIDIA GeForce RTX 2060/);
    expect(net).toContain("120 % of a core");
    expect(net).toMatch(/CPU temp\.<\/dt><dd class="mono">Not reported/);
  });

  it("cameras and microphone: one line per relayed stream, or why there is none", () => {
    const mock = section(load(clone(boosterMock)), "Cameras, Depth, LiDAR &amp; Audio");
    expect(mock).toContain("Mock mode: no camera images");
    const live = clone(boosterMock);
    live.cameras = {
      ...live.cameras, state: "LIVE", available: true, origin: "ROBOT", reason: "", source: "/camera/head/color/image_raw",
      freshness: { received: true, last_update: Date.now(), age_ms: 40, stale: false, stale_after_ms: 2000 },
      values: { devices: [{ name: "Head camera (color)", width: 1280, height: 720, fps: 15, state: "LIVE" }] },
    };
    expect(section(load(live), "Cameras, Depth, LiDAR &amp; Audio")).toContain('<span class="sinv__device">Head camera (color) · 1280×720 · 15 FPS</span>');
  });

  it("microphone panel: listen only when the robot's audio service is reachable", () => {
    const audio = (over: Partial<AudioStatus>): AudioStatus => ({
      robot_id: "booster_t2", available: true, state: "IDLE", detail: "No capture session", service: "audio", topic: null,
      session_id: null, sample_rate: 16000, channels: 1, frames: 0, fps: null, age_ms: null, level_dbfs: null, peak_dbfs: null,
      stream_url: "/api/robots/booster_t2/audio/stream.wav", ...over,
    });
    useAudioStore.setState({ snapshot: audio({}), receivedAt: performance.now(), error: null });
    let mic = section(load(clone(boosterMock)), "Microphone");
    expect(mic).toMatch(/<button type="button" class="btn btn--primary"[^>]*>.*Listen<\/button>/);
    expect(mic).not.toMatch(/<button[^>]*disabled[^>]*>.*Listen/);
    expect(mic).toContain("16 kHz · 1 ch");
    expect(mic).toContain(">Idle<");
    useAudioStore.setState({ snapshot: audio({ available: false, state: "UNAVAILABLE", detail: "Mock mode: no microphone" }), receivedAt: performance.now(), error: null });
    mic = section(load(clone(boosterMock)), "Microphone");
    expect(mic).toMatch(/<button[^>]*disabled[^>]*>.*Listen/);
    expect(mic).toContain("Mock mode: no microphone");
    expect(mic).not.toContain("<audio");
    useAudioStore.setState({ snapshot: null, receivedAt: null, error: null });
  });

  it("Auto Refresh is a switch with a visible track", () => {
    const html = load(clone(boosterMock));
    expect(html).toMatch(/role="switch" aria-checked="true" class="switch switch--on"[\s\S]*switch__track[\s\S]*switch__thumb/);
  });
});
