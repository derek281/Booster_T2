import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "@/services/apiClient";
import { usePerceptionRuntimeStore } from "@/stores/perceptionRuntimeStore";
import type { FaceSource, PerceptionFunctionKey, PerceptionRuntimeStatus } from "@/types/perceptionRuntime";
import type { RobotId } from "@/types/robots";
import { useActiveRobotId } from "./useRobotIdentity";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** Results change with every processed frame; the status is small (JPEGs are fetched by URL). */
export const PERCEPTION_RUNTIME_POLL_MS = 250;

export interface PerceptionRuntimeView extends ScopedSnapshotView<PerceptionRuntimeStatus> {
  /** Functions whose switch request is in flight. */
  pending: ReadonlySet<PerceptionFunctionKey>;
  /** Why the last switch request failed, null otherwise. */
  switchError: string | null;
  /** Switch one function on or off for the active robot (only functions switched on run). */
  setFunction: (key: PerceptionFunctionKey, on: boolean, faceSource?: FaceSource) => void;
}

const readStatus = (robotId: RobotId) => api.perceptionRuntime(robotId).status();

/**
 * The active robot's perception functions and latest results, with the shared
 * robot-scoped read rules; switching names the robot explicitly, and a reply
 * for a robot that is no longer active is dropped.
 */
export function usePerceptionRuntime(): PerceptionRuntimeView {
  const view = useRobotScopedSnapshot(usePerceptionRuntimeStore, readStatus, {
    intervalMs: PERCEPTION_RUNTIME_POLL_MS,
    what: "Perception status",
  });
  const activeId = useActiveRobotId();
  const current = useRef(activeId);
  current.current = activeId;
  const [pending, setPending] = useState<ReadonlySet<PerceptionFunctionKey>>(new Set());
  const [switchError, setSwitchError] = useState<string | null>(null);

  useEffect(() => {
    setPending(new Set());
    setSwitchError(null);
  }, [activeId]);

  const setFunction = useCallback((key: PerceptionFunctionKey, on: boolean, faceSource?: FaceSource) => {
    const id = current.current;
    if (!id) return;
    setPending((p) => new Set(p).add(key));
    setSwitchError(null);
    api
      .perceptionRuntime(id)
      .configure({ [key]: on }, faceSource)
      .then((status) => {
        if (current.current === id && status.robot_id === id) usePerceptionRuntimeStore.getState().setSnapshot(status, performance.now());
      })
      .catch((err: unknown) => {
        if (current.current === id) setSwitchError(err instanceof Error ? err.message : String(err));
      })
      .finally(() =>
        setPending((p) => {
          const next = new Set(p);
          next.delete(key);
          return next;
        }),
      );
  }, []);

  return { ...view, pending, switchError, setFunction };
}
