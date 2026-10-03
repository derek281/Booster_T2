import { describe, expect, it } from "vitest";
import { APP_TITLE, documentTitle, pageForPath, PAGES } from "./routes";

describe("page registry", () => {
  it("lists exactly the twelve locked pages, in order (Stage 01 section 10)", () => {
    expect(PAGES.map((p) => p.label)).toEqual([
      "Overview", "Teleop", "Motions", "Sensors", "Safety", "Perception",
      "Navigation", "Manipulation", "AI", "Replay", "Logs", "Settings",
    ]);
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
