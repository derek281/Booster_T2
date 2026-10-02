import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { describe, expect, it } from "vitest";
import { PerceptionPage } from "./PerceptionPage";

/** Visible text only (no tags, attributes or React text markers). */
const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ");

const render = () =>
  renderToString(
    <MemoryRouter>
      <PerceptionPage />
    </MemoryRouter>,
  );

describe("PerceptionPage", () => {
  it("renders every section of the mockup", () => {
    const html = render();
    for (const title of ["Head Stereo Camera - Merged AI Stream", "Head Stereo Camera Status", "Perception Pipeline Status",
      "YOLO Detection", "Face Recognition", "Pose Estimation", "Waist Depth Camera - Obstacle Detection",
      "Waist Depth Camera Status", "Obstacle Detection", "Detected Obstacles", "Display Options", "Merged View (All)",
      "Depth View", "Point Cloud", "Safety Zones"]) {
      expect(html).toContain(title);
    }
    expect(html).not.toContain("failed to render");
  });

  it("states that nothing is integrated and shows no detections", () => {
    const html = render();
    expect(html).toContain("Nothing on this page is simulated");
    expect(html).toContain("supports K1 and T1 only, not T2");
    expect(html).not.toContain(">LIVE<");
    expect(html).not.toContain("RUNNING");
    // No detection labels, confidences or distances from the mockup.
    for (const fake of ["John", "Alice", "person", "0.9", "1280", "30 FPS", "0.7 m"]) {
      expect(text(html)).not.toContain(fake);
    }
    expect(html).toContain("NO SIGNAL");
  });

  it("lists the enabled overlays as waiting for data", () => {
    expect(text(render())).toContain("Overlays waiting for data: Detections, Face Names, Pose Skeletons");
  });
});
