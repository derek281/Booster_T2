import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import type { MotionCatalog } from "@/types/motions";

/**
 * Execution mode is fixed to Dry Run: there is no action execution path to
 * the robot and physical execution is disabled. Stop Action is disabled
 * because nothing can be executing.
 */
export function ExecutionControlPanel({ catalog }: { catalog: MotionCatalog | null }) {
  const reason = catalog?.execution_path_detail ?? "Execution path unknown";
  return (
    <Panel title="Execution Control" className="ma-control" bodyClassName="exec">
      <span className="exec__label">Execution Mode</span>
      <div className="exec__modes">
        <div className="exec__mode exec__mode--on tone-dryrun" aria-pressed="true" role="button" aria-disabled="true">
          <Icon name="info" size={18} />
          <div>
            <strong>Dry Run</strong>
            <span>Validate only · no physical execution</span>
          </div>
        </div>
        <div className="exec__mode exec__mode--off" aria-disabled="true" role="button" title={reason}>
          <Icon name="execution" size={18} />
          <div>
            <strong>Execute Request</strong>
            <span>Not available: no execution path</span>
          </div>
        </div>
      </div>
      <button type="button" className="btn exec__stop" disabled title="Nothing is executing: actions are dry-run only">
        <Icon name="stop_square" size={18} /> Stop Action
      </button>
    </Panel>
  );
}
