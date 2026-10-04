/**
 * The active robot's AI context, tasks and conversation (Stage 28). Robot-scoped:
 * a robot switch drops them, so one robot's tasks or context are never shown for
 * another (the tasks stay with their robot on the backend).
 */
import type { AiState } from "@/types/ai";
import type { AiContext, TaskList } from "@/types/aiTasks";
import { createRobotScopedStore } from "./robotScopedStore";

export const useAiContextStore = createRobotScopedStore<AiContext>();
export const useAiTasksStore = createRobotScopedStore<TaskList>();
export const useAiConversationStore = createRobotScopedStore<AiState>();
