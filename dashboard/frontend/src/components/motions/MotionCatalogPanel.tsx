import { EmptyState } from "@/components/EmptyState";
import type { Motions } from "@/hooks/useMotions";
import type { MotionAction, MotionCategoryKey } from "@/types/motions";
import { ActionCard } from "./ActionCard";

interface MotionCatalogPanelProps {
  motions: Motions;
  /** Selected category; null or a key the catalog lacks = the catalog's first category. */
  tab: MotionCategoryKey | null;
  onTab: (tab: MotionCategoryKey) => void;
  onlyAvailable: boolean;
  /** Why the backend does not accept motion requests now, or null. */
  commandBlock?: string | null;
}

/**
 * The active robot's own motion catalog: its categories as tabs, each group
 * a box sized by its card count. Nothing is added or assumed: categories,
 * actions and availability are what the robot's catalog reports.
 */
export function MotionCatalogPanel({ motions, tab, onTab, onlyAvailable, commandBlock = null }: MotionCatalogPanelProps) {
  const { catalog, catalogError, last, pending, dryRun, simulate, status } = motions;
  const busyWith = status?.active ? status.active.label : null;
  if (!catalog) {
    return (
      <section className="panel ma-catalog">
        <div className="panel__body">
          <EmptyState
            tone={catalogError ? "error" : "neutral"}
            title={catalogError ? "Motion catalog unavailable" : "Loading motion catalog…"}
            description={catalogError ?? undefined}
          />
        </div>
      </section>
    );
  }
  if (catalog.actions.length === 0) {
    return (
      <section className="panel ma-catalog">
        <div className="panel__body">
          <EmptyState title="No motions in the catalog" description="The robot's motion catalog lists no actions." />
        </div>
      </section>
    );
  }

  const selected = catalog.categories.find((c) => c.key === tab)?.key ?? catalog.categories[0]?.key;
  const visible = catalog.actions.filter(
    (a) => a.category === selected && (!onlyAvailable || a.availability !== "UNAVAILABLE"),
  );
  const hidden = catalog.actions.filter((a) => a.category === selected).length - visible.length;
  const groups = visible.reduce<Map<string, MotionAction[]>>((acc, a) => {
    acc.set(a.group, [...(acc.get(a.group) ?? []), a]);
    return acc;
  }, new Map());

  return (
    <section className="panel ma-catalog" aria-label="Motion catalog">
      <nav className="mtabs" role="tablist" aria-label="Motion categories">
        {catalog.categories.map((c) => (
          <button
            key={c.key}
            type="button"
            role="tab"
            aria-selected={selected === c.key}
            className={`mtabs__tab ${selected === c.key ? "mtabs__tab--on" : ""}`}
            onClick={() => onTab(c.key)}
            title={`${c.available} of ${c.total} available on this robot`}
          >
            {c.label}
          </button>
        ))}
      </nav>
      <div className="catalog">
        {visible.length === 0 ? (
          <EmptyState
            title="No available actions in this category"
            description={hidden ? `${hidden} unavailable action(s) hidden: turn off "Show Only Available" to see them.` : undefined}
          />
        ) : (
          [...groups.entries()].map(([group, actions]) => (
            <section
              key={group}
              className="mgroup"
              style={{ flexGrow: actions.length, flexBasis: `${actions.length * 150}px`, maxWidth: `${actions.length * 260}px` }}
              aria-label={group}
            >
              <h3 className="mgroup__title">{group}</h3>
              <div className="mgroup__cards" style={{ gridTemplateColumns: `repeat(${actions.length}, minmax(0, 1fr))` }}>
                {actions.map((a) => (
                  <ActionCard
                    key={a.id}
                    action={a}
                    robotId={catalog.robot_id}
                    selected={last?.action_id === a.id}
                    pending={pending === a.id}
                    commandBlock={commandBlock}
                    busyWith={busyWith}
                    onDryRun={() => void dryRun(a.id)}
                    onSimulate={() => void simulate(a.id)}
                  />
                ))}
              </div>
            </section>
          ))
        )}
      </div>
      {hidden > 0 && visible.length > 0 && (
        <p className="catalog__hidden muted">{hidden} action(s) not available on this robot are hidden.</p>
      )}
    </section>
  );
}
