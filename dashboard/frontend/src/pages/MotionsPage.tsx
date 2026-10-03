import { useState } from "react";
import { Icon } from "@/components/Icon";
import { ActionLogPanel } from "@/components/motions/ActionLogPanel";
import { ExecutionControlPanel } from "@/components/motions/ExecutionControlPanel";
import { MotionCatalogPanel } from "@/components/motions/MotionCatalogPanel";
import { RobotModelPanel } from "@/components/motions/RobotModelPanel";
import { PageHeader } from "@/components/PageHeader";
import { useLiveView } from "@/hooks/useLiveView";
import { useMotions } from "@/hooks/useMotions";
import type { MotionCategoryKey } from "@/types/motions";

/**
 * Built-in actions and postures from the Booster T2 SDK, as classified by the
 * project's action catalog. Requests are dry-run validations only.
 */
export function MotionsPage() {
  const view = useLiveView();
  const motions = useMotions();
  const [tab, setTab] = useState<MotionCategoryKey>("posture");
  const [onlyAvailable, setOnlyAvailable] = useState(true);

  return (
    <div className="page motions">
      <PageHeader
        title="Motions"
        subtitle="Built-in actions and postures (Booster T2 official SDK) · dry-run only"
        className="motions__header"
        actionsClassName="motions__tools"
        actions={
          <>
            <div className="info-card">
              <Icon name="info" size={22} />
              <div>
                <strong>Using Booster T2 built-in controllers</strong>
                <span>No custom motion controller</span>
              </div>
            </div>
            <button
              type="button"
              role="switch"
              aria-checked={onlyAvailable}
              className={`switch ${onlyAvailable ? "switch--on" : ""}`}
              onClick={() => setOnlyAvailable((v) => !v)}
              title="Hide actions that are not supported on T2 or excluded by policy"
            >
              <span className="switch__track" aria-hidden>
                <span className="switch__thumb" />
              </span>
              Show Only Available
            </button>
            <button type="button" className="btn btn--accent" onClick={() => void motions.refreshCatalog()} disabled={motions.loading}>
              <Icon name="refresh" size={16} /> {motions.loading ? "Refreshing…" : "Refresh Capabilities"}
            </button>
          </>
        }
      />

      <div className="motions__grid">
        <RobotModelPanel snap={view.snapshot} view={view} />
        <MotionCatalogPanel motions={motions} tab={tab} onTab={setTab} onlyAvailable={onlyAvailable} />
        <ExecutionControlPanel motions={motions} />
        <ActionLogPanel motions={motions} />
      </div>
    </div>
  );
}
