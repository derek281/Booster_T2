/**
 * Motion reads and dry-run requests for one robot (Stage 15), free of React
 * so the robot-switch rules are testable. `useMotions` supplies the view
 * (its state setters) and the target.
 *
 * A target is a client bound to one robot plus `isCurrent()`: whether that
 * robot is still the one the page shows. A response for a robot that is no
 * longer current is dropped: it never updates the newly selected robot's
 * catalog, log, last result, error or pending state.
 */
import { ApiError, type MotionsClient } from "@/services/apiClient";
import type { MotionCatalog, MotionRequestRecord, MotionStatus } from "@/types/motions";

/**
 * The robot whose motions the page reads and requests: the active robot,
 * only while it has a motions path (`enabled`). Null = no request at all
 * (no active robot, or e.g. Unitree R1 while its motions are integration pending).
 */
export function motionsRobot<Id extends string>(activeId: Id | null, enabled: boolean): Id | null {
  return enabled ? activeId : null;
}

export interface MotionsTarget {
  client: MotionsClient;
  isCurrent: () => boolean;
}

export interface MotionsView {
  catalog: (catalog: MotionCatalog) => void;
  catalogError: (message: string | null) => void;
  loading: (loading: boolean) => void;
  log: (log: MotionRequestRecord[]) => void;
  last: (record: MotionRequestRecord) => void;
  pending: (actionId: string | null) => void;
  requestError: (message: string | null) => void;
  status: (status: MotionStatus) => void;
}

const describe = (err: unknown) => (err instanceof ApiError ? err.message : "Request failed");

export async function loadCatalog({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise<void> {
  view.loading(true);
  try {
    const catalog = await client.catalog();
    if (!isCurrent()) return;
    view.catalog(catalog);
    view.catalogError(null);
  } catch (err) {
    if (isCurrent()) view.catalogError(describe(err));
  } finally {
    if (isCurrent()) view.loading(false);
  }
}

export async function loadLog({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise<void> {
  try {
    const log = await client.log();
    if (isCurrent()) view.log(log);
  } catch {
    /* the log is secondary; catalog and request errors are surfaced */
  }
}

/** The robot's motion lifecycle status (Stage 16); secondary like the log. */
export async function loadStatus({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise<void> {
  try {
    const status = await client.status();
    if (isCurrent()) view.status(status);
  } catch {
    /* shown as unknown; catalog and request errors are surfaced */
  }
}

/** The modes the page requests (Stage 18). "physical" is never sent: physical execution is disabled. */
export type PageMotionMode = "dry_run" | "simulate";

/** A dry run: validate only, nothing dispatched. */
export function requestDryRun(target: MotionsTarget, view: MotionsView, actionId: string, closure?: number): Promise<void> {
  return requestMotion(target, view, actionId, "dry_run", closure);
}

/** A simulation through the robot's action authority: nothing reaches the robot. */
export function requestSimulation(target: MotionsTarget, view: MotionsView, actionId: string): Promise<void> {
  return requestMotion(target, view, actionId, "simulate");
}

async function requestMotion(target: MotionsTarget, view: MotionsView, actionId: string, mode: PageMotionMode, closure?: number): Promise<void> {
  const { client, isCurrent } = target;
  view.pending(actionId);
  view.requestError(null);
  try {
    const record = await client.request(actionId, mode, closure);
    if (!isCurrent()) return;
    view.last(record);
    await Promise.all([loadLog(target, view), loadStatus(target, view)]);
  } catch (err) {
    if (isCurrent()) view.requestError(describe(err));
  } finally {
    if (isCurrent()) view.pending(null);
  }
}
