import { EmptyState } from "@/components/EmptyState";
import { Icon, type IconName } from "@/components/Icon";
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
  /** Search text: when set, matching actions of every category are shown. */
  query?: string;
}

/** Tab glyph per well-known category key; any other category gets the generic one. */
const CATEGORY_ICON: Record<string, IconName> = {
  posture: "posture",
  builtin: "builtin_action",
  head: "head",
  arms: "arms",
  gripper: "gripper",
  dexterous_hand: "dexterous_hand",
  trajectory: "pipeline",
};

const matches = (a: MotionAction, q: string) =>
  [a.label, a.description, a.group, a.id].some((text) => text?.toLowerCase().includes(q));

/**
 * The active robot's own motion catalog: its categories as tabs, each group
 * a box sized by its card count. Nothing is added or assumed: categories,
 * actions and availability are what the robot's catalog reports. A search
 * only narrows the view.
 */
export function MotionCatalogPanel({ motions, tab, onTab, onlyAvailable, commandBlock = null, query = "" }: MotionCatalogPanelProps) {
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

  const q = query.trim().toLowerCase();
  const searching = q.length > 0;
  const categoryLabel = new Map(catalog.categories.map((c) => [c.key, c.label]));
  const selected = catalog.categories.find((c) => c.key === tab)?.key ?? catalog.categories[0]?.key;
  const inScope = catalog.actions.filter((a) => (searching ? matches(a, q) : a.category === selected));
  const visible = inScope.filter((a) => !onlyAvailable || a.availability !== "UNAVAILABLE");
  const hidden = inScope.length - visible.length;
  const groups = visible.reduce<Map<string, MotionAction[]>>((acc, a) => {
    const key = searching ? `${categoryLabel.get(a.category) ?? a.category} · ${a.group}` : a.group;
    acc.set(key, [...(acc.get(key) ?? []), a]);
    return acc;
  }, new Map());

  return (
    <section className={`panel ma-catalog ${searching ? "ma-catalog--search" : ""}`} aria-label="Motion catalog">
      <nav className="mtabs" role="tablist" aria-label="Motion categories">
        {catalog.categories.map((c) => (
          <button
            key={c.key}
            type="button"
            role="tab"
            aria-selected={!searching && selected === c.key}
            className={`mtabs__tab ${!searching && selected === c.key ? "mtabs__tab--on" : ""}`}
            onClick={() => onTab(c.key)}
            title={`${c.available} of ${c.total} available on this robot`}
          >
            <Icon name={CATEGORY_ICON[c.key] ?? "motions"} size={16} />
            <span className="mtabs__label">{c.label}</span>
          </button>
        ))}
      </nav>
      {searching && (
        <p className="catalog__search" role="status">
          {`${visible.length} action(s) match “${query.trim()}” across all categories`}
        </p>
      )}
      <div className="catalog">
        {visible.length === 0 ? (
          <EmptyState
            title={searching ? "No actions match the search" : "No available actions in this category"}
            description={hidden ? `${hidden} unavailable action(s) hidden: turn off "Show Only Available" to see them.` : undefined}
          />
        ) : (
          [...groups.entries()].map(([group, actions]) => (
            <section
              key={group}
              className="mgroup"
              style={{ flexGrow: actions.length, flexBasis: `${actions.length * 150}px` }}
              aria-label={group}
            >
              <header className="mgroup__head">
                <span className="mgroup__icon" aria-hidden>
                  <Icon name={CATEGORY_ICON[actions[0]!.category] ?? "motions"} size={18} />
                </span>
                <div>
                  <h3 className="mgroup__title">{group}</h3>
                  <p className="mgroup__sub">
                    {`${actions.length} action${actions.length === 1 ? "" : "s"} · ${actions.filter((a) => a.availability === "DRY_RUN").length} available in ${categoryLabel.get(actions[0]!.category) ?? actions[0]!.category}`}
                  </p>
                </div>
              </header>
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
