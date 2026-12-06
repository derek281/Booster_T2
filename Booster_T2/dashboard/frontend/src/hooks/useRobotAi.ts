import { api } from "@/services/apiClient";
import { useAiContextStore, useAiConversationStore, useAiTasksStore } from "@/stores/aiStore";
import type { RobotId } from "@/types/robots";
import { useRobotScopedSnapshot } from "./useRobotScopedSnapshot";

/** Read interval of the AI context and tasks (REST). */
export const AI_POLL_MS = 1000;

/** The active robot's AI context, tasks and conversation (Stage 28), with the shared robot-scoped read rules. */
export function useRobotAi() {
  const context = useRobotScopedSnapshot(useAiContextStore, (id: RobotId) => api.ai(id).context(), { intervalMs: AI_POLL_MS, what: "AI context" });
  const tasks = useRobotScopedSnapshot(useAiTasksStore, (id: RobotId) => api.ai(id).tasks(), { intervalMs: AI_POLL_MS, what: "AI tasks" });
  const conversation = useRobotScopedSnapshot(useAiConversationStore, (id: RobotId) => api.ai(id).conversation(), {
    intervalMs: AI_POLL_MS,
    noUpdateMs: 5000,
    what: "Robot AI conversation",
  });
  return { context, tasks, conversation };
}

export type RobotAiView = ReturnType<typeof useRobotAi>;
