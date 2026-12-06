import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useRobotStore } from "@/stores/robotStore";
import { useSafetyStore } from "@/stores/safetyStore";
import boosterMock from "@/test/fixtures/safety_booster_mock.json";
import boosterOffline from "@/test/fixtures/safety_booster_offline.json";
import unitreeNoRuntime from "@/test/fixtures/safety_unitree_no_runtime.json";
import unitreeUnarmed from "@/test/fixtures/safety_unitree_unarmed.json";
import registered from "@/test/fixtures/robots.json";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import type { SafetySnapshot } from "@/types/safety";
import { SafetyPage } from "./SafetyPage";

const ROBOTS = registered as RobotDescriptor[];
const robot = (id: RobotId) => ({ ...ROBOTS.find((r) => r.id === id)!, integration_state: "available" as const, selectable: true });
const clone = (s: unknown) => structuredClone(s) as SafetySnapshot;

function load(snapshot: SafetySnapshot | null, active: RobotId = snapshot?.robot_id ?? "booster_t2") {
  useRobotStore.setState({ robots: ROBOTS.map((r) => robot(r.id)), active: robot(active), status: "ready", pending: null, selectError: null });
  useSafetyStore.setState({ snapshot, receivedAt: snapshot ? performance.now() : null, error: null });
  return renderToString(
    <MemoryRouter>
      <SafetyPage />
    </MemoryRouter>,
  );
}

/** The table row of one fact. */
const row = (html: string, key: string) => {
  const at = html.indexOf(`data-fact="${key}"`);
  expect(at, key).toBeGreaterThan(-1);
  return html.slice(at, html.indexOf("</tr>", at));
};

const ALL = [boosterMock, boosterOffline, unitreeNoRuntime, unitreeUnarmed];

describe("SafetyPage (Stage 24)", () => {
  beforeEach(() => useSafetyStore.setState({ snapshot: null, receivedAt: null, error: null }));

  it("renders the sections in the policy-first order", () => {
    const html = load(clone(boosterMock));
    const titles = ["Policy &amp; Status Summary", "Command Permission", "Connection &amp; Runtime", "Physical Execution", "Hardware Acceptance",
      "Robot-Specific Prerequisites", "Robot-Reported State", "Active Warnings &amp; Faults", "Hazardous Actions"];
    let last = -1;
    for (const t of titles) {
      const at = html.indexOf(`>${t}</h2>`);
      expect(at, t).toBeGreaterThan(last);
      last = at;
    }
    expect(html).toContain("OBSERVATION ONLY");
    expect(html).toContain("It is not a safety system");
  });

  it("has no control at all: nothing enables physical execution, acceptance, arming or a bypass", () => {
    for (const fixture of ALL) {
      const html = load(clone(fixture));
      expect(html).not.toMatch(/<button|<input|<select|<textarea|role="switch"|role="checkbox"/);
    }
  });

  it("never claims safe and never shows unknown in a healthy colour", () => {
    for (const fixture of ALL) {
      const html = load(clone(fixture));
      expect(html).not.toMatch(/\bsafe\b|SAFE\b|All clear|Ready to/i);
      const unknown = [...html.matchAll(/data-status="UNKNOWN">([\s\S]*?)<\/tr>/g)];
      for (const [, cells] of unknown) {
        expect(cells).toContain(">Unknown<");
        expect(cells).not.toMatch(/tone-ok|tone-info/);
        expect(cells).toContain("Not reported");
      }
    }
  });

  it("STOP is the teleop STOP, never relabelled as an emergency stop", () => {
    for (const fixture of ALL) {
      const html = load(clone(fixture));
      expect(html).not.toMatch(/e-?stop/i);
      expect(html).toContain("Teleop STOP");
      expect(html).toContain("not an emergency stop");
    }
  });

  it("Booster: policy and reported facts side by side, mock facts marked simulated", () => {
    const html = load(clone(boosterMock));
    expect(row(html, "physical_execution")).toContain(">Denied<");
    expect(row(html, "physical_execution")).toContain("Dashboard policy");
    expect(row(html, "hardware_acceptance")).toContain("NOT_ACCEPTED");
    expect(row(html, "hardware_acceptance")).toContain(">Not met<");
    expect(row(html, "fall_state")).toContain("Robot-reported");
    expect(row(html, "fall_state")).toContain("(simulated)");
    expect(row(html, "port_physical_gate")).toContain(">Not met<");
  });

  it("Booster offline: movement denied, the link a warning, STOP still allowed (Stage 21)", () => {
    const html = load(clone(boosterOffline));
    expect(row(html, "command_movement")).toMatch(/Denied[\s\S]*robot_offline/);
    expect(row(html, "command_stop")).toContain(">Allowed<");
    expect(row(html, "connection")).toMatch(/Warning[\s\S]*OFFLINE/);
    expect(row(html, "fall_state")).toContain(">Unknown<");
  });

  it("Unitree without a runtime: initialized / armed unknown, never met", () => {
    const html = load(clone(unitreeNoRuntime), "unitree_r1");
    for (const key of ["initialized", "armed", "robot_safety_state"]) {
      expect(row(html, key)).toContain(">Unknown<");
      expect(row(html, key)).not.toContain(">Met<");
    }
    expect(row(html, "commands_enabled")).toMatch(/Not met[\s\S]*Dashboard policy/);
    expect(row(html, "link_connected")).toContain(">Unknown<"); // not evaluated after the runtime refusal
  });

  it("Unitree initialized but unarmed is not shown ready", () => {
    const html = load(clone(unitreeUnarmed), "unitree_r1");
    expect(row(html, "initialized")).toContain(">Met<");
    expect(row(html, "armed")).toContain(">Not met<");
    expect(row(html, "robot_prerequisites_met")).toContain(">Not met<");
    expect(row(html, "physical_execution")).toContain(">Denied<");
  });

  it("hazardous actions stay visibly protected", () => {
    const booster = load(clone(boosterMock));
    const unitree = load(clone(unitreeNoRuntime), "unitree_r1");
    for (const [html, ids] of [[booster, ["mode_damping", "lie_down"]], [unitree, ["zero_torque", "damp", "stand_to_lie"]]] as const) {
      for (const id of ids) {
        const r = html.slice(html.indexOf(`data-action="${id}"`), html.indexOf("</tr>", html.indexOf(`data-action="${id}"`)));
        expect(r, id).toContain("PROTECTED · DRY RUN ONLY");
        expect(r, id).toMatch(/>dry_run</);
      }
    }
  });

  it("a status of another robot is never shown for the active robot", () => {
    const html = load(clone(boosterMock), "unitree_r1");
    expect(html).toContain("No safety status for Unitree R1");
    expect(html).toContain("Data belongs to Booster T2");
    expect(html).not.toContain("fall_state");
  });
});
