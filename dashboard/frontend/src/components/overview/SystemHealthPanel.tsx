import { Panel } from "@/components/Panel";
import { SubsystemCard } from "@/components/SubsystemCard";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";

export function SystemHealthPanel({ snap, view }: { snap: DashboardSnapshot; view: LiveView }) {
  return (
    <Panel title="System Health" frozen={view.frozen} link={{ to: "/safety", label: "View Details" }} className="ov-health">
      <div className="tile-grid tile-grid--health">
        {snap.health.map((h) => (
          <SubsystemCard key={h.key} health={h} frozen={view.frozen !== null} />
        ))}
      </div>
    </Panel>
  );
}
