import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { usePerceptionStore } from "@/stores/perceptionStore";
import { useRobotStore } from "@/stores/robotStore";
import boosterNone from "@/test/fixtures/perception_booster_none.json";
import malformed from "@/test/fixtures/perception_malformed_frame.json";
import many from "@/test/fixtures/perception_many_detections.json";
import missingDepth from "@/test/fixtures/perception_missing_depth.json";
import noDetections from "@/test/fixtures/perception_no_detections.json";
import oneDetection from "@/test/fixtures/perception_one_detection.json";
import staleFrame from "@/test/fixtures/perception_stale_frame.json";
import unitreeUnsupported from "@/test/fixtures/perception_unitree_unsupported.json";
import registered from "@/test/fixtures/robots.json";
import type { PerceptionSnapshot } from "@/types/perception";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import { PerceptionPage } from "./PerceptionPage";

const ROBOTS = registered as RobotDescriptor[];
const robot = (id: RobotId) => ({ ...ROBOTS.find((r) => r.id === id)!, integration_state: "available" as const, selectable: true });
const clone = (s: unknown) => structuredClone(s) as PerceptionSnapshot;

function load(snapshot: PerceptionSnapshot | null, active: RobotId = snapshot?.robot_id ?? "booster_t2", ageMs = 0) {
  useRobotStore.setState({ robots: ROBOTS.map((r) => robot(r.id)), active: robot(active), status: "ready", pending: null, selectError: null });
  usePerceptionStore.setState({ snapshot, receivedAt: snapshot ? performance.now() - ageMs : null, error: null });
  return renderToString(
    <MemoryRouter>
      <PerceptionPage />
    </MemoryRouter>,
  );
}

const panel = (html: string, title: string) => {
  const start = html.indexOf(`aria-label="${title}"`);
  expect(start, title).toBeGreaterThan(-1);
  const next = html.indexOf('<section class="panel', start + 1);
  return html.slice(start, next === -1 ? undefined : next);
};
const rows = (html: string) => (panel(html, "Objects").match(/<tbody>[\s\S]*?<\/tbody>/)?.[0].match(/<tr/g) ?? []).length;

describe("PerceptionPage (Stage 25)", () => {
  beforeEach(() => usePerceptionStore.setState({ snapshot: null, receivedAt: null, error: null }));

  it("renders availability, camera, summary, objects, depth and issues in order", () => {
    const html = load(clone(oneDetection));
    let last = -1;
    for (const t of ["Perception Availability", "Primary Camera", "Detections &amp; Segmentation", "Objects", "Depth &amp; Point Cloud", "Issues"]) {
      const at = html.indexOf(`>${t}</h2>`);
      expect(at, t).toBeGreaterThan(last);
      last = at;
    }
    expect(html).not.toMatch(/<input|<select|role="switch"/); // no fake actionable controls
  });

  it("Booster without a perception source: not reported with the reasons, no frame, no objects", () => {
    const html = load(clone(boosterNone));
    expect(html).toContain("NO PERCEPTION SOURCE");
    expect(panel(html, "Primary Camera")).toContain("Not reported");
    expect(panel(html, "Primary Camera")).toContain("Head stereo camera");
    expect(panel(html, "Detections &amp; Segmentation")).toContain("supports K1 and T1 only, not T2");
    expect(html).not.toContain("pe-frame__boxes");
    expect(html).not.toContain("MOCK DATA");
  });

  it("Unitree claims no perception: not supported, no camera", () => {
    const html = load(clone(unitreeUnsupported), "unitree_r1");
    expect(panel(html, "Primary Camera")).toContain("Not supported");
    expect(html).not.toMatch(/Head stereo|pe-frame__boxes|MOCK DATA|>Live</);
  });

  it("no detections is a live, empty answer, labelled mock", () => {
    const html = load(clone(noDetections));
    expect(html).toContain("MOCK DATA");
    expect(panel(html, "Objects")).toContain("No objects detected in this frame");
    expect(panel(html, "Detections &amp; Segmentation")).toMatch(/Detections<\/dt><dd class="mono">0</);
  });

  it("one detection: row, box and label; detector-specific fields not shown or required", () => {
    const html = load(clone(oneDetection));
    expect(rows(html)).toBe(1);
    const objects = panel(html, "Objects");
    expect(objects).toContain(">person<");
    expect(objects).toContain("10, 20, 32, 64");
    expect(objects).toMatch(/Tracked: (<!-- -->)?person #1/);
    expect(panel(html, "Primary Camera")).toMatch(/<rect x="10" y="20" width="32" height="64"/);
    expect(html).not.toContain("class_id");
    expect(html).toContain("No image transport (Stage 40)");
  });

  it("many detections", () => {
    const html = load(clone(many));
    expect(rows(html)).toBe(24);
    expect(panel(html, "Detections &amp; Segmentation")).toMatch(/person 8 · chair 8 · bottle 8/);
  });

  it("a stale frame is never shown as fresh", () => {
    const html = load(clone(staleFrame));
    const camera = panel(html, "Primary Camera");
    expect(camera).toContain(">Stale<");
    expect(camera).toContain("Stale:");
    expect(camera).toContain("pe-box--stale");
    expect(camera).not.toContain(">Live<");
    // A fresh frame that ages past its threshold on screen turns stale too.
    const aged = panel(load(clone(oneDetection), "booster_t2", 1500), "Primary Camera");
    expect(aged).toContain(">Stale<");
    expect(aged).not.toContain(">Mock<");
  });

  it("malformed frame metadata: error with the reason, nothing from the frame", () => {
    const html = load(clone(malformed));
    expect(panel(html, "Primary Camera")).toContain("Malformed frame metadata");
    expect(panel(html, "Issues")).toContain(">Error<");
    expect(html).not.toContain("pe-frame__boxes");
    expect(rows(html)).toBe(0);
  });

  it("missing depth: no data, detections still live", () => {
    const html = load(clone(missingDepth));
    expect(panel(html, "Depth &amp; Point Cloud")).toContain("No data");
    expect(panel(html, "Depth &amp; Point Cloud")).toContain("no depth");
    expect(rows(html)).toBe(1);
  });

  it("needs no detector-specific field: a detection with a label only renders", () => {
    const snap = clone(oneDetection);
    const d = snap.detections.values!.detections[0]!;
    snap.detections.values!.detections = [{ label: d.label, confidence: null, bbox: null, track_id: null, timestamp: null, source_camera: null, extensions: {} }];
    snap.extensions = {};
    const html = load(snap);
    expect(rows(html)).toBe(1);
    expect(html).not.toContain("failed to render");
  });

  it("another robot's frame is never shown for the active robot", () => {
    const html = load(clone(oneDetection), "unitree_r1");
    expect(html).toContain("No perception data for Unitree R1");
    expect(html).toContain("Data belongs to Booster T2");
    expect(html).not.toContain("pe-frame__boxes");
  });
});
