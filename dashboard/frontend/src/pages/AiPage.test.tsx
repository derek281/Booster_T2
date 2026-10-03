import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { describe, expect, it } from "vitest";
import { AiStatusPanel, ConversationPanel, subtitleHealth, VoicePanel } from "@/components/ai/AiPanels";
import type { AiView } from "@/hooks/useAiState";
import type { AiState, SubtitleEntry } from "@/types/ai";
import { AiPage } from "./AiPage";

const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
const NOW = 1_800_000_000_000;

const entry = (seq: number, text: string, fromRobot: boolean, agoS: number, definite = true): SubtitleEntry => ({
  seq,
  text,
  from_robot: fromRobot,
  language: "en",
  round_id: 1,
  definite,
  first_wall_ms: NOW - agoS * 1000,
  last_wall_ms: NOW - agoS * 1000,
});

function view(entries: SubtitleEntry[]): AiView {
  const state: AiState = {
    robot_id: "booster_t2",
    source: "ROS",
    subtitle_topic: "/ai_subtitle",
    messages: entries.length,
    last_message_age_s: entries.length ? 1 : null,
    entries,
    control_available: false,
    control_detail: "no interface",
  };
  return { state, error: null, fetchedAt: NOW };
}

describe("AiPage", () => {
  it("renders every section of the mockup", () => {
    const html = renderToString(
      <MemoryRouter>
        <AiPage />
      </MemoryRouter>,
    );
    for (const title of ["Multimodal Perception (Head Camera)", "Voice Interaction", "Conversation History", "Task Planning",
      "Knowledge &amp; Memory", "AI System Status", "Settings", "Local LLM", "Cloud LLM", "LLM", "VLM", "ASR", "TTS"]) {
      expect(html).toContain(title);
    }
    expect(html).not.toContain("failed to render");
  });

  it("shows the latest recognized speech and robot reply from the subtitles", () => {
    const ai = view([entry(1, "pick up the red box", false, 5), entry(2, "I will pick it up.", true, 3)]);
    const t = text(renderToString(<VoicePanel ai={ai} />));
    expect(t).toContain("“pick up the red box”");
    expect(t).toContain("“I will pick it up.”");
    expect(t).toContain("Robot AI chat active");
    // Starting / stopping the AI service and TTS are not available.
    expect(renderToString(<VoicePanel ai={ai} />)).toMatch(/<button[^>]*disabled[^>]*>.*Stop Listening/);
  });

  it("lists the conversation newest first and marks unfinished text", () => {
    const ai = view([entry(1, "hello", false, 20), entry(2, "hi there", true, 18, false)]);
    const t = text(renderToString(<ConversationPanel ai={ai} />));
    expect(t.indexOf("hi there")).toBeLessThan(t.indexOf("hello"));
    expect(t).toContain("“hi there” …");
  });

  it("derives ASR / TTS state from subtitle age; LLM and vision stay N/A", () => {
    expect(subtitleHealth(view([]), false).label).toBe("No data");
    expect(subtitleHealth(view([entry(1, "x", false, 5)]), false).label).toBe("Live");
    expect(subtitleHealth(view([entry(1, "x", false, 120)]), false).label).toBe("Idle");
    expect(subtitleHealth(view([entry(1, "x", false, 5)]), true).label).toBe("No data");
    const t = text(renderToString(<AiStatusPanel ai={view([entry(1, "x", false, 5)])} />));
    expect(t).toMatch(/LLM \(dashboard\) N\/A/);
    expect(t).toMatch(/ASR \(robot microphone\) Live/);
  });
});
