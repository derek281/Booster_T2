import { EmptyState } from "@/components/EmptyState";
import type { Motions } from "@/hooks/useMotions";
import type { MotionAction, MotionCategoryKey } from "@/types/motions";
import { ActionCard } from "./ActionCard";

interface MotionCatalogPanelProps {
  motions: Motions;
  tab: MotionCategoryKey;
  onTab: (tab: MotionCategoryKey) => void;
  onlyAvailable: boolean;
}

/** Category tabs; each catalog group is its own box, sized by its card count. */
export function MotionCatalogPanel({ motions, tab, onTab, onlyAvailable }: MotionCatalogPanelProps) {
  const { catalog, catalogError, last, pending, dryRun } = motions;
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

  const visible = catalog.actions.filter(
    (a) => a.category === tab && (!onlyAvailable || a.availability !== "UNAVAILABLE"),
  );
  const hidden = catalog.actions.filter((a) => a.category === tab).length - visible.length;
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
            aria-selected={tab === c.key}
            className={`mtabs__tab ${tab === c.key ? "mtabs__tab--on" : ""}`}
            onClick={() => onTab(c.key)}
            title={`${c.available} of ${c.total} available on T2`}
          >
            {c.label}
          </button>
        ))}
      </nav>
      <div className="catalog">
        {visible.length === 0 ? (
          <EmptyState
            title="No available actions in this category on T2"
            description={hidden ? `${hidden} unsupported action(s) hidden: turn off "Show Only Available" to see them.` : undefined}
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
                    selected={last?.action_id === a.id}
                    pending={pending === a.id}
                    onExecute={() => void dryRun(a.id)}
                  />
                ))}
              </div>
            </section>
          ))
        )}
      </div>
      {hidden > 0 && visible.length > 0 && (
        <p className="catalog__hidden muted">{hidden} action(s) not supported on T2 are hidden.</p>
      )}
    </section>
  );
}
