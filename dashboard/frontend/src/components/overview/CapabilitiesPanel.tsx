import { CapabilityCard } from "@/components/CapabilityCard";
import { Panel } from "@/components/Panel";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";

/** Capabilities reflect ROS bridge authority, not the full SDK feature set. */
export function CapabilitiesPanel({ snap, view }: { snap: DashboardSnapshot; view: LiveView }) {
  return (
    <Panel title="Capabilities" frozen={view.frozen} link={{ to: "/motions", label: "View All" }} className="ov-capabilities">
      <div className="tile-grid tile-grid--caps">
        {snap.capabilities.map((c) => (
          <CapabilityCard key={c.key} capability={c} frozen={view.frozen !== null} />
        ))}
      </div>
    </Panel>
  );
}
