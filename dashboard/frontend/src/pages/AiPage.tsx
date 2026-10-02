import {
  AiChips,
  AiSettingsPanel,
  AiStatusPanel,
  ConversationPanel,
  MemoryPanel,
  MultimodalPanel,
  NO_LLM,
  TaskPlanningPanel,
  VoicePanel,
} from "@/components/ai/AiPanels";
import { useAiState } from "@/hooks/useAiState";

/**
 * Voice, vision, language and task planning. The only live AI data is the
 * robot's own AI chat, read from its subtitle topic; no dashboard LLM, VLM
 * or planner exists yet, and the AI service cannot be controlled from here.
 */
export function AiPage() {
  const ai = useAiState();
  return (
    <div className="page aipage">
      <header className="aipage__header">
        <div className="aipage__title">
          <h1 className="page-header__title">AI</h1>
          <p className="page-header__subtitle">Multimodal AI: voice, vision, language and task planning for Booster T2</p>
        </div>
        <div className="aipage__tools">
          <span className="sensors__tool-label">AI Mode</span>
          <div className="segs" role="group" aria-label="AI mode">
            <button type="button" className="seg" disabled title={NO_LLM}>
              Local LLM
            </button>
            <button type="button" className="seg" disabled title={`${NO_LLM}; the dashboard is local-only`}>
              Cloud LLM
            </button>
          </div>
          <span className="sensors__tool-label">AI Model</span>
          <span className="mfield__box mfield__box--select aipage__model" title={NO_LLM}>
            Not configured <span aria-hidden>▾</span>
          </span>
          <AiChips ai={ai} />
        </div>
      </header>

      <div className="aipage__grid">
        <MultimodalPanel />
        <VoicePanel ai={ai} />
        <ConversationPanel ai={ai} />
        <TaskPlanningPanel />
        <MemoryPanel ai={ai} />
        <div className="aipage__stack ai-side">
          <AiStatusPanel ai={ai} />
          <AiSettingsPanel />
        </div>
      </div>
    </div>
  );
}
