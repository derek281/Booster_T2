import { describe, expect, it } from "vitest";
import { appStateTone, frozenReason, SNAPSHOT_STALE_MS, stateLabel, teleopTone, titleLabel, toneFor } from "./status";

describe("toneFor", () => {
  it("keeps dry-run, execution and mock visually distinct", () => {
    const tones = new Set([toneFor("DRY_RUN"), toneFor("EXEC_REQUESTED"), toneFor("EXECUTING"), toneFor("MOCK")]);
    expect(tones.size).toBe(4);
  });
  it("marks stale and disconnected distinctly from ok", () => {
    expect(toneFor("STALE")).toBe("stale");
    expect(toneFor("DISCONNECTED")).toBe("error");
    expect(toneFor("CONNECTED")).toBe("ok");
  });
  it("shows OFFLINE as muted grey, distinct from red ERROR", () => {
    expect(toneFor("OFFLINE")).toBe("neutral");
    expect(toneFor("ERROR")).toBe("error");
  });
  it("falls back to neutral for unknown or missing states", () => {
    expect(toneFor("SOMETHING_NEW")).toBe("neutral");
    expect(toneFor(null)).toBe("neutral");
  });
  it("makes teleop ACTIVE loud, unlike application ACTIVE", () => {
    expect(teleopTone("ACTIVE")).toBe("active");
    expect(toneFor("ACTIVE")).toBe("ok");
  });
});

describe("appStateTone", () => {
  it("shows IDLE as blue and ERROR as red", () => {
    expect(appStateTone("IDLE")).toBe("info");
    expect(appStateTone("ERROR")).toBe("error");
  });
  it("makes real execution the loudest execution state", () => {
    expect(toneFor("EXECUTING")).toBe("error");
  });
});

describe("stateLabel", () => {
  it("humanizes", () => {
    expect(stateLabel("STOP_REQUIRED")).toBe("STOP REQUIRED");
    expect(stateLabel(undefined)).toBe("N/A");
    expect(titleLabel("NOT_CONFIGURED")).toBe("Not configured");
    expect(titleLabel("CONNECTED")).toBe("Connected");
  });
});

describe("frozenReason", () => {
  it("is null only when connected and recent", () => {
    expect(frozenReason("CONNECTED", 100)).toBeNull();
    expect(frozenReason("CONNECTED", SNAPSHOT_STALE_MS + 1)).not.toBeNull();
    expect(frozenReason("RECONNECTING", 100)).not.toBeNull();
    expect(frozenReason("CONNECTED", null)).not.toBeNull();
  });
});
