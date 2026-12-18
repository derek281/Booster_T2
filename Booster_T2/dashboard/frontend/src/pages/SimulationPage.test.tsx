import { renderToString } from "react-dom/server";
import { describe, expect, it } from "vitest";
import { SimulationPage } from "./SimulationPage";

describe("Simulation layout", () => {
  it("shows head depth, head RGB, Gazebo and robot controls in that order", () => {
    const html = renderToString(<SimulationPage />);
    const panels = ["Head depth camera", "Head RGB camera", "Gazebo", "Robot controls"];
    const positions = panels.map((name) => html.indexOf(`>${name}</h2>`));
    expect(positions.every((position) => position >= 0)).toBe(true);
    expect(positions).toEqual([...positions].sort((a, b) => a - b));
    expect(html).toContain("Give me the task");
    expect(html).toContain("Automation");
    expect(html).not.toMatch(/>RViz<\/h2>/);
  });
});
