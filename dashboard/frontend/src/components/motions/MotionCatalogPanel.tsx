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

/** Tabs per category; cards grouped by the catalog's group. */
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
      <nav className="tabs" role="tablist" aria-label="Motion categories">
        {catalog.categories.map((c) => (
          <button
            key={c.key}
            type="button"
            role="tab"
            aria-selected={tab === c.key}
            className={`tabs__tab ${tab === c.key ? "tabs__tab--on" : ""}`}
            onClick={() => onTab(c.key)}
            title={`${c.available} of ${c.total} can be dry-run`}
          >
            {c.label}
            <span className="tabs__count mono">
              {c.available}/{c.total}
            </span>
          </button>
        ))}
      </nav>
      <div className="panel__body catalog">
        {visible.length === 0 ? (
          <EmptyState
            title="No available actions in this category on T2"
            description={hidden ? `${hidden} unsupported action(s) hidden: turn off "Show Only Available" to see them.` : undefined}
          />
        ) : (
          [...groups.entries()].map(([group, actions]) => (
            <section key={group} className="catalog__group">
              <h3 className="catalog__title">{group}</h3>
              <div className="catalog__cards">
                {actions.map((a) => (
                  <ActionCard
                    key={a.id}
                    action={a}
                    selected={last?.action_id === a.id}
                    pending={pending === a.id}
                    onDryRun={() => void dryRun(a.id)}
                  />
                ))}
              </div>
            </section>
          ))
        )}
        {hidden > 0 && visible.length > 0 && (
          <p className="catalog__hidden muted">{hidden} action(s) not supported on T2 are hidden.</p>
        )}
      </div>
    </section>
  );
}
