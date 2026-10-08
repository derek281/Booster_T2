import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "@/services/apiClient";
import { useMappingStore } from "@/stores/mappingStore";
import type { MappingMode, MappingState, MappingStatus } from "@/types/mapping";
import type { RobotId } from "@/types/robots";
import { useActiveRobotId } from "./useRobotIdentity";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** While RTAB-Map runs the pose and trajectory change every read; otherwise only files and inputs do. */
export const MAPPING_RUNNING_POLL_MS = 500;
export const MAPPING_IDLE_POLL_MS = 2000;
const RUNNING: ReadonlySet<MappingState> = new Set(["STARTING", "MAPPING", "STOPPING"]);

export type MappingAction = "start" | "stop" | "save" | "delete";

export interface RobotMappingView extends ScopedSnapshotView<MappingStatus> {
  /** The action in flight (one at a time), null otherwise. */
  pending: MappingAction | null;
  /** Why the last action failed, null otherwise. */
  actionError: string | null;
  start: (mode: MappingMode, map?: string) => void;
  stop: () => void;
  save: (name: string) => void;
  remove: (name: string) => void;
}

const readStatus = (robotId: RobotId) => api.mapping(robotId).status();

/**
 * The active robot's mapping status with the shared robot-scoped read rules;
 * every action names the robot explicitly, and a reply for a robot that is no
 * longer active is dropped.
 */
export function useRobotMapping(): RobotMappingView {
  // The read rate follows the (identity-gated) status: fast only while RTAB-Map runs.
  const [running, setRunning] = useState(false);
  const view = useRobotScopedSnapshot(useMappingStore, readStatus, {
    intervalMs: running ? MAPPING_RUNNING_POLL_MS : MAPPING_IDLE_POLL_MS,
    noUpdateMs: running ? 3000 : 6000,
    what: "Mapping status",
  });
  const isRunning = view.snapshot !== null && RUNNING.has(view.snapshot.state);
  useEffect(() => setRunning(isRunning), [isRunning]);
  const activeId = useActiveRobotId();
  const current = useRef(activeId);
  current.current = activeId;
  const [pending, setPending] = useState<MappingAction | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  useEffect(() => {
    setPending(null);
    setActionError(null);
  }, [activeId]);

  const run = useCallback((action: MappingAction, send: (robotId: RobotId) => Promise<MappingStatus>) => {
    const id = current.current;
    if (!id) return;
    setPending(action);
    setActionError(null);
    send(id)
      .then((status) => {
        if (current.current === id && status.robot_id === id) useMappingStore.getState().setSnapshot(status, performance.now());
      })
      .catch((err: unknown) => {
        if (current.current === id) setActionError(err instanceof Error ? err.message : String(err));
      })
      .finally(() => {
        if (current.current === id) setPending(null);
      });
  }, []);

  const start = useCallback((mode: MappingMode, map?: string) => run("start", (id) => api.mapping(id).start(mode, map)), [run]);
  const stop = useCallback(() => run("stop", (id) => api.mapping(id).stop()), [run]);
  const save = useCallback((name: string) => run("save", (id) => api.mapping(id).save(name)), [run]);
  const remove = useCallback((name: string) => run("delete", (id) => api.mapping(id).remove(name)), [run]);

  return { ...view, pending, actionError, start, stop, save, remove };
}
