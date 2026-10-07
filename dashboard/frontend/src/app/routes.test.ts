import { describe, expect, it } from "vitest";
import { APP_TITLE, documentTitle, HOME_PATH, pageForPath, PAGES } from "./routes";

describe("page registry", () => {
  it("lists the pages in order (Stage 01 section 10, Overview removed; Faces added 2026-10-07)", () => {
    expect(PAGES.map((p) => p.label)).toEqual([
      "Teleop", "Motions", "Sensors", "Safety", "Perception", "Faces",
      "Navigation", "Manipulation", "AI", "Replay", "Logs", "Settings",
    ]);
  });

  it("has no Overview tab and lands on the first page instead", () => {
    expect(pageForPath("/overview")).toBeUndefined();
    expect(HOME_PATH).toBe("/teleop");
  });

  it("finds a page by path, ignoring a trailing slash", () => {
    expect(pageForPath("/teleop")?.label).toBe("Teleop");
    expect(pageForPath("/teleop/")?.label).toBe("Teleop");
    expect(pageForPath("/nope")).toBeUndefined();
  });

  it("names the browser tab after the page", () => {
    expect(documentTitle("/sensors")).toBe(`Sensors · ${APP_TITLE}`);
    expect(documentTitle("/unknown")).toBe(APP_TITLE);
  });
});
