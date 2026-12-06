import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useCameraStore } from "@/stores/cameraStore";
import { usePerceptionRuntimeStore } from "@/stores/perceptionRuntimeStore";
import { useRobotStore } from "@/stores/robotStore";
import registered from "@/test/fixtures/robots.json";
import type { CameraList, CameraStream } from "@/types/cameras";
import type {
  FunctionState,
  PerceptionFunctionKey,
  PerceptionFunctionStatus,
  PerceptionResults,
  PerceptionRuntimeStatus,
} from "@/types/perceptionRuntime";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import { PerceptionPage } from "./PerceptionPage";

const ROBOTS = registered as RobotDescriptor[];
const robot = (id: RobotId) => ({ ...ROBOTS.find((r) => r.id === id)!, integration_state: "available" as const, selectable: true });
const LABELS: Record<PerceptionFunctionKey, string> = {
  detections: "YOLO Detection",
  faces: "Face Recognition",
  poses: "Pose Estimation",
  obstacles: "Obstacle Detection",
};
const box = { x: 10, y: 20, width: 30, height: 40 };

function fn(key: PerceptionFunctionKey, state: FunctionState = "OFF", detail = ""): PerceptionFunctionStatus {
  const on = state !== "OFF";
  return { key, label: LABELS[key], enabled: on, state, detail: detail || (on ? "Running on /camera/head/color" : "Off: not loaded and not run"),
    model: on ? `${key}.pt` : null, last_ms: on ? 20 : null, avg_ms: on ? 21 : null };
}

function status(on: Partial<Record<PerceptionFunctionKey, FunctionState>> = {}, results: Partial<PerceptionResults> | null = null,
  extra: Partial<PerceptionRuntimeStatus> = {}): PerceptionRuntimeStatus {
  const keys: PerceptionFunctionKey[] = ["detections", "faces", "poses", "obstacles"];
  const running = Object.keys(on).length > 0;
  return {
    robot_id: "booster_t2", server_time: 0, active: true, detail: "",
    functions: keys.map((k) => fn(k, on[k] ?? "OFF")),
    worker: { running, pid: running ? 42 : null, cpu_percent: running ? 87 : null, rss_mb: running ? 612 : null, threads: 4, detail: "" },
    color_source: { key: "head_color", label: "Head camera (color)", topic: "/camera/head/color/image_raw", kind: "color" },
    depth_source: { key: "waist_depth", label: "Waist camera (depth)", topic: "/camera/waist/depth/image_raw", kind: "depth" },
    results: results && {
      seq: 7, processed_at: 0, color: null, depth: null, detections: null, faces: null, poses: null, obstacles: null,
      timings_ms: {}, total_ms: 88, ...results,
    },
    fps: running ? 9.5 : null, faces_dir: "/data/perception/faces", gallery_people: null,
    zones: { warning_m: 1, caution_m: 2, min_m: 0.2, max_m: 5 },
    ...extra,
  };
}

const COLOR = { stream: "head_color", width: 1280, height: 720, url: "/api/robots/booster_t2/perception/runtime/frames/color?seq=7" };
const DEPTH = { stream: "waist_depth", width: 640, height: 480, url: "/api/robots/booster_t2/perception/runtime/frames/depth?seq=7" };

const cam = (key: string, kind: string, label: string, position: string): CameraStream => ({
  key, label: `${label} (${kind})`, kind, topic: `/camera/${position}/${kind}/image_raw`, camera: position, camera_label: label,
  position, state: "LIVE", detail: "", fps: 30, age_ms: 33, width: kind === "color" ? 1280 : 640, height: kind === "color" ? 720 : 480,
  encoding: kind === "color" ? "rgb8" : "16uc1", media: "RAW", frame_url: `/f/${key}`, stream_url: null,
});
const CAMERAS: CameraList = {
  robot_id: "booster_t2", available: true, detail: "",
  cameras: [cam("head_color", "color", "Head camera", "head"), cam("waist_depth", "depth", "Waist camera", "waist")],
};

function load(s: PerceptionRuntimeStatus | null, active: RobotId = "booster_t2") {
  useRobotStore.setState({ robots: ROBOTS.map((r) => robot(r.id)), active: robot(active), status: "ready", pending: null, selectError: null });
  usePerceptionRuntimeStore.setState({ snapshot: s, receivedAt: s ? performance.now() : null, error: null });
  useCameraStore.setState({ snapshot: CAMERAS, receivedAt: performance.now(), error: null });
  return renderToString(
    <MemoryRouter>
      <PerceptionPage />
    </MemoryRouter>,
  );
}

const section = (html: string, label: string) => {
  const start = html.indexOf(`aria-label="${label}"`);
  expect(start, label).toBeGreaterThan(-1);
  const next = html.indexOf("<section", start + 1);
  return html.slice(start, next === -1 ? undefined : next);
};
const checkbox = (html: string, label: string) => {
  const at = html.indexOf(`</span>${label}</label>`);
  expect(at, label).toBeGreaterThan(-1);
  return html.slice(html.lastIndexOf("<input", at), at);
};

describe("PerceptionPage", () => {
  beforeEach(() => usePerceptionRuntimeStore.setState({ snapshot: null, receivedAt: null, error: null }));

  it("has the Display Options run switches and the view choice", () => {
    const html = load(status());
    expect(html).toContain("Visual perception with object detection, face recognition, pose estimation and obstacle detection");
    for (const label of ["Detections", "Face Names", "Pose Skeletons", "Obstacles"]) {
      expect(checkbox(html, label)).toContain('type="checkbox"');
      expect(checkbox(html, label)).not.toContain("checked");
    }
    expect(html).toMatch(/Merged View \(All\)[\s\S]*Colour Camera[\s\S]*Depth Camera/);
  });

  it("with everything off nothing runs, and every card says how to switch it on", () => {
    const html = load(status());
    expect(html).toContain("No colour function is on");
    expect(html).toContain("Obstacles is off");
    expect(section(html, "YOLO Detection")).toContain("Off: not running. Check “Detections” in Display Options to run it.");
    expect(section(html, "Face Recognition")).toContain("Check “Face Names”");
    expect(section(html, "Pose Estimation")).toContain("Check “Pose Skeletons”");
    expect(section(html, "Detected Obstacles")).toContain("Check “Obstacles”");
    const pipeline = section(html, "Perception Pipeline Status");
    expect(pipeline).toContain(">IDLE<");
    expect(pipeline).toContain("Not running");
    expect(html).not.toContain("<image");
  });

  it("a checked function is checked, runs and shows its results on the frame it ran on", () => {
    const html = load(status({ detections: "RUNNING" }, {
      color: COLOR,
      detections: [
        { label: "person", confidence: 0.9, box },
        { label: "person", confidence: 0.8, box },
        { label: "chair", confidence: 0.7, box },
      ],
    }));
    expect(checkbox(html, "Detections")).toContain("checked");
    expect(checkbox(html, "Face Names")).not.toContain("checked");
    expect(html).toContain(`href="${COLOR.url.replace("&", "&amp;")}"`);
    expect(html).toContain('viewBox="0 0 1280 720"');
    expect(html).toContain(">person 0.90</text>");
    const card = section(html, "YOLO Detection");
    expect(card).toContain("<b>3</b> objects");
    expect(card).toMatch(/person<\/span><span class="plist__value">2</);
    expect(card).toContain(">0.80<"); // average confidence
    expect(section(html, "Face Recognition")).toContain("Off: not running");
    expect(section(html, "Perception Pipeline Status")).toContain("~ 88 ms");
    expect(section(html, "Perception Pipeline Status")).toContain("87 % · 612 MB");
  });

  it("faces: known names, unknown count, and where to name them", () => {
    const html = load(status({ faces: "RUNNING" }, {
      color: COLOR,
      faces: [
        { name: "Alice", similarity: 0.62, confidence: 0.97, box, thumbnail: "data:image/jpeg;base64,AAAA" },
        { name: null, similarity: 0.1, confidence: 0.9, box, thumbnail: null },
      ],
    }, { gallery_people: 0 }));
    const card = section(html, "Face Recognition");
    expect(card).toContain("<b>1</b> recognized");
    expect(card).toContain(">Alice<");
    expect(card).toMatch(/Unknown<\/span><span class="plist__value">1</);
    expect(card).toContain("New faces are saved as Person 1, 2, …");
    expect(card).toMatch(/<a [^>]*href="\/faces"[^>]*>Name them in Face Recognition<\/a>/);
    expect(html).toContain(">Alice</text>");
    expect(html).toContain(">Unknown</text>");
  });

  it("poses: track ids and skeletons", () => {
    const kp = Array.from({ length: 17 }, (_, i) => ({ x: i * 10, y: i * 10, confidence: i === 16 ? 0.1 : 0.9 }));
    const html = load(status({ poses: "RUNNING" }, { color: COLOR, poses: [{ track_id: 3, confidence: 0.91, box, keypoints: kp }] }));
    expect(section(html, "Pose Estimation")).toContain("Track ID 3");
    expect(html).toContain('aria-label="Pose skeletons"');
    expect(html.match(/class="pviz__joint"/g)).toHaveLength(16); // the low-confidence ankle is left out
  });

  it("obstacles: depth frame, zones, closest distance and the table", () => {
    const html = load(status({ obstacles: "RUNNING" }, {
      depth: DEPTH,
      obstacles: {
        obstacles: [
          { id: 1, type: "obstacle", distance_m: 0.7, zone: "warning", box },
          { id: 2, type: "obstacle", distance_m: 2.4, zone: "safe", box },
        ],
        warning: 1, caution: 0, safe: 1, closest_m: 0.7,
      },
    }));
    expect(html).toContain('viewBox="0 0 640 480"');
    expect(html).toContain(">0.7 m</text>");
    expect(html).toContain("CAUTION &lt; 1.0 m");
    const card = section(html, "Obstacle Detection");
    expect(card).toContain("pzone--warning pzone--big");
    expect(card).toContain(">0.7 m<");
    expect(section(html, "Detected Obstacles").match(/<tr /g)).toHaveLength(2);
    expect(html).toContain("No colour function is on");
  });

  it("explains a function that cannot run", () => {
    const s = status({ poses: "RUNNING" });
    s.functions[2] = fn("poses", "ERROR", "FileNotFoundError: yolov8n-pose.pt not found in /models");
    const html = load(s);
    expect(section(html, "Pose Estimation")).toContain("yolov8n-pose.pt not found");
    expect(section(html, "Perception Pipeline Status")).toContain(">ERROR<");
  });

  it("camera status comes from the camera list", () => {
    const card = section(load(status()), "Head camera Status");
    expect(card).toContain("1280 × 720");
    expect(card).toContain("30 FPS");
    expect(card).toContain("33 ms");
    expect(card).toContain("RGB8 (raw)");
  });

  it("another robot than the active one: the switches are disabled with the reason", () => {
    const html = load(status({}, null, { active: false, detail: "UNITREE is not the active robot: perception runs on the active robot's cameras only" }));
    expect(html).toMatch(/<fieldset class="popts" disabled/);
    expect(html).toContain("perception runs on the active robot&#x27;s cameras only");
  });

  it("without a status: says why", () => {
    expect(load(null)).toContain("Reading the perception status");
  });
});
