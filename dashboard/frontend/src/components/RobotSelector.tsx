import { StatusBadge } from "@/components/StatusBadge";
import { robotHealth, useHealthStore } from "@/stores/healthStore";
import { integrationLabel, selectionBlockReason, useRobotStore } from "@/stores/robotStore";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import { titleLabel } from "@/utils/status";

import "@/styles/robot-selector.css";

const SCOPE_NOTE =
  "Changes the active robot only. Pages are not robot-aware yet: their data and commands still come from the current backend feed.";

/**
 * Active-robot selector, mounted in the top-bar robot area (Stage 04).
 * Reads and changes the shared robot store; it holds no robot state itself.
 * Stage 11: each selectable robot's option also names its status from the
 * shared health store (no polling of its own). Blocked robots keep their
 * integration label and stay disabled.
 */
export function RobotSelector() {
  const robots = useRobotStore((s) => s.robots);
  const active = useRobotStore((s) => s.active);
  const status = useRobotStore((s) => s.status);
  const error = useRobotStore((s) => s.error);
  const pending = useRobotStore((s) => s.pending);
  const selectError = useRobotStore((s) => s.selectError);
  const load = useRobotStore((s) => s.load);
  const select = useRobotStore((s) => s.select);
  const health = useHealthStore((s) => s.health);

  if (status === "error" || (status === "ready" && !active)) {
    return (
      <div className="robot-selector robot-selector--error" title={error ?? undefined}>
        <span className="robot-selector__label">Active robot</span>
        <span className="robot-selector__problem" role="alert">
          {error ?? "Active robot unknown"}
        </span>
        <button type="button" className="btn btn--sm robot-selector__retry" onClick={() => void load()}>
          Retry
        </button>
      </div>
    );
  }

  if (!active) {
    return (
      <div className="robot-selector" aria-busy="true">
        <span className="robot-selector__label">Active robot</span>
        <span className="robot-selector__loading">Loading robots…</span>
      </div>
    );
  }

  const blocked = robots.map(selectionBlockReason).filter((r): r is string => r !== null);
  const optionLabel = (robot: RobotDescriptor) => {
    if (!robot.selectable) return `${robot.name} (${integrationLabel(robot.integration_state)})`;
    const status = robotHealth(health, robot.id)?.status;
    return status ? `${robot.name} · ${titleLabel(status)}` : robot.name;
  };
  const optionTitle = (robot: RobotDescriptor) => {
    const blockedBy = selectionBlockReason(robot);
    if (blockedBy) return blockedBy;
    const entry = robotHealth(health, robot.id);
    return entry ? `${entry.name}: ${titleLabel(entry.status)}. ${entry.detail}` : undefined;
  };
  const pendingCount = robots.filter((r) => r.integration_state === "integration_pending").length;

  return (
    <div className="robot-selector" aria-busy={pending !== null}>
      <label className="robot-selector__label" htmlFor="active-robot-select">
        Active robot
      </label>
      <div className="robot-selector__row">
        <select
          id="active-robot-select"
          className="select select--sm robot-selector__select"
          value={active.id}
          disabled={pending !== null}
          title={[SCOPE_NOTE, ...blocked].join("\n")}
          onChange={(event) => void select(event.target.value as RobotId)}
        >
          {robots.map((robot) => (
            <option key={robot.id} value={robot.id} disabled={!robot.selectable} title={optionTitle(robot)}>
              {optionLabel(robot)}
            </option>
          ))}
        </select>
        {pendingCount > 0 && (
          <StatusBadge
            state="INTEGRATION_PENDING"
            size="sm"
            label={`${pendingCount} PENDING`}
            title={blocked.join("\n")}
          />
        )}
      </div>
      {selectError ? (
        <span className="robot-selector__error" role="alert" title={selectError}>
          {selectError}
        </span>
      ) : (
        <span className="robot-selector__meta">
          {pending ? "Switching…" : `${active.manufacturer} · ${active.model}`}
        </span>
      )}
    </div>
  );
}
