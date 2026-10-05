import { describe, expect, it } from "vitest";
import type { CameraStream } from "@/types/cameras";
import { cameraGroups } from "./cameraGroups";

const s = (camera: string, position: string, kind: string): CameraStream => ({
  key: `${camera}_${kind}`, label: `${camera} (${kind})`, kind, topic: `/camera/${camera}/${kind}`, camera,
  camera_label: `${camera} camera`, position, state: "LIVE", detail: "", fps: 30, age_ms: 0, width: 640, height: 480,
  encoding: null, media: "COMPRESSED", frame_url: "", stream_url: null,
});

describe("cameraGroups", () => {
  it("puts head before waist before others, colour before depth", () => {
    const groups = cameraGroups([s("front", "other", "color"), s("waist", "waist", "depth"), s("head", "head", "depth"), s("waist", "waist", "color"), s("head", "head", "color")]);
    expect(groups.map((g) => g.map((x) => x.key))).toEqual([
      ["head_color", "head_depth"],
      ["waist_color", "waist_depth"],
      ["front_color"],
    ]);
  });

  it("is empty without streams", () => {
    expect(cameraGroups([])).toEqual([]);
  });
});
