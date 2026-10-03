import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import { CAPABILITY_UI_STATES, type CapabilityUiState } from "@/types/uiStates";
import { CapabilityStateBadge } from "./CapabilityStateBadge";

describe("CapabilityStateBadge", () => {
  it("renders every locked capability state with its label and description", () => {
    for (const state of Object.keys(CAPABILITY_UI_STATES) as CapabilityUiState[]) {
      const html = renderToStaticMarkup(<CapabilityStateBadge state={state} />);
      expect(html).toContain(CAPABILITY_UI_STATES[state].label.toUpperCase());
      expect(html).toContain(`title="${CAPABILITY_UI_STATES[state].description}"`);
    }
  });

  it("keeps unsupported, integration pending and dry run visually distinct", () => {
    const tone = (state: CapabilityUiState) =>
      /tone-(\w+)/.exec(renderToStaticMarkup(<CapabilityStateBadge state={state} />))?.[1];
    expect(tone("UNSUPPORTED")).toBe("neutral");
    expect(tone("INTEGRATION_PENDING")).toBe("pending");
    expect(tone("DRY_RUN")).toBe("dryrun");
    expect(tone("AVAILABLE")).toBe("ok");
  });

  it("appends extra detail to the tooltip", () => {
    const html = renderToStaticMarkup(<CapabilityStateBadge state="UNSUPPORTED" detail="No LiDAR on this robot" />);
    expect(html).toContain("No LiDAR on this robot");
  });
});
