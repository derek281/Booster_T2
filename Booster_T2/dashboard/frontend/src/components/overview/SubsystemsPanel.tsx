import { Panel } from "@/components/Panel";
import { SubsystemCard } from "@/components/SubsystemCard";
import type { SystemHealth } from "@/types/api";
import type { RobotHealthSnapshot } from "@/types/health";

function subsystems(health: RobotHealthSnapshot): SystemHealth[] {
  const raw = health.extensions["subsystems"];
  if (!Array.isArray(raw)) return [];
  return raw.filter(
    (s): s is SystemHealth =>
      !!s && typeof s === "object" && typeof (s as SystemHealth).key === "string" && typeof (s as SystemHealth).state === "string",
  );
}

/**
 * Per-subsystem detail an adapter provides with its health
 * (`extensions.subsystems`; Booster: its existing subsystem tiles). Renders
 * nothing for a robot that provides none.
 */
export function SubsystemsPanel({ health, stale }: { health: RobotHealthSnapshot; stale: string | null }) {
  const items = subsystems(health);
  if (items.length === 0) return null;
  return (
    <Panel title="Subsystems" frozen={stale} link={{ to: "/safety", label: "View Details" }} className="ov-subsystems">
      <div className="tile-grid tile-grid--health">
        {items.map((h) => (
          <SubsystemCard key={h.key} health={h} frozen={stale !== null} />
        ))}
      </div>
    </Panel>
  );
}
