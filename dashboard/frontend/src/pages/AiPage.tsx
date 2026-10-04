import { useState } from "react";
import {
  AiAvailabilityPanel,
  AiContextPanel,
  AiIssuesPanel,
  ConversationPanel,
  PlanPanel,
  TaskHistoryPanel,
  TaskInputPanel,
  TaskStatusPanel,
} from "@/components/ai/AiPanels";
import { EmptyState } from "@/components/EmptyState";
import { PageHeader } from "@/components/PageHeader";
import { useRobotAi, type RobotAiView } from "@/hooks/useRobotAi";
import { useRobotStore } from "@/stores/robotStore";
import type { AiContext, Task } from "@/types/aiTasks";

/** One robot's AI view; remounted per robot so no selection, result or error carries over. */
function RobotAi({ context, ai }: { context: AiContext; ai: RobotAiView }) {
  const [selected, setSelected] = useState<string | null>(null);
  const [local, setLocal] = useState<Task | null>(null);
  const [error, setError] = useState<string | null>(null);
  const tasks = ai.tasks.snapshot;
  const listed = tasks?.tasks ?? [];
  const id = selected ?? local?.task_id ?? listed[0]?.task_id ?? null;
  // The polled list is newer than a command's reply unless the reply is newer.
  const fromList = listed.find((t) => t.task_id === id) ?? null;
  const fromReply = local && local.task_id === id && local.robot_id === context.robot_id ? local : null;
  const task = fromList && fromReply ? (fromReply.updated_at > fromList.updated_at ? fromReply : fromList) : (fromList ?? fromReply);
  const onTask = (t: Task | null, e: string | null) => {
    if (t) {
      setLocal(t);
      setSelected(t.task_id);
    }
    setError(e);
  };
  return (
    <div className="aipage__grid">
      <AiContextPanel context={context} />
      <AiAvailabilityPanel tasks={tasks} conversation={ai.conversation} />
      <TaskInputPanel context={context} onTask={onTask} />
      <PlanPanel task={task} />
      <TaskStatusPanel task={task} onTask={onTask} error={error} />
      <AiIssuesPanel context={context} task={task} />
      <TaskHistoryPanel tasks={tasks} selected={id} onSelect={setSelected} />
      <ConversationPanel conversation={ai.conversation} />
    </div>
  );
}

/**
 * AI task orchestration for the active robot (Stage 28). The planner reads the
 * robot's common state and proposes plans of approved high-level actions; every
 * command step runs through that robot's own guarded paths. The AI layer has no
 * robot authority: it cannot enable physical execution or run protected actions.
 */
export function AiPage() {
  const robot = useRobotStore((s) => s.active);
  const ai = useRobotAi();
  const context = ai.context.snapshot;
  return (
    <div className="page aipage">
      <PageHeader title="AI" subtitle={`Task planning over the common state of ${robot?.name ?? "the active robot"}: proposals, validation and software-only runs`} />
      {ai.context.frozen && (
        <div className="sensors__paused" role="status">
          {ai.context.frozen}
        </div>
      )}
      {!context ? (
        <EmptyState title={robot ? `No AI context for ${robot.name}` : "No active robot"} description={ai.context.missing ?? "Reading AI context…"} />
      ) : (
        <RobotAi key={context.robot_id} context={context} ai={ai} />
      )}
    </div>
  );
}
