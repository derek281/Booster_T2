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
 * The active robot's own motion catalog: its categories as tabs, each tab one
 * flat grid of its actions (the catalog's groups are not sub-sections here).
 * Nothing is added or assumed: categories, actions and availability are what
 * the robot's catalog reports. A search only narrows the view.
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
  const selected = catalog.categories.find((c) => c.key === tab)?.key ?? catalog.categories[0]?.key;
  const inScope = catalog.actions.filter((a) => (searching ? matches(a, q) : a.category === selected));
  const visible = inScope.filter((a) => !onlyAvailable || a.availability !== "UNAVAILABLE");
  const hidden = inScope.length - visible.length;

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
            <Icon name={CATEGORY_ICON[c.key] ?? "motions"} size={17} />
            <span className="mtabs__label">{c.label}</span>
            <span className="mtabs__count">{c.available}</span>
          </button>
        ))}
      </nav>
      {searching && (
        <p className="catalog__search" role="status">
          {`${visible.length} action(s) match “${query.trim()}” across all categories`}
        </p>
      )}
      {/* One flat grid per tab: the catalog's groups are not shown as sub-sections. */}
      <div className="catalog" role="tabpanel">
        {visible.length === 0 ? (
          <EmptyState
            title={searching ? "No actions match the search" : "No available actions in this category"}
            description={hidden ? `${hidden} unavailable action(s) hidden: turn off "Show Only Available" to see them.` : undefined}
          />
        ) : (
          visible.map((a) => (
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
          ))
        )}
      </div>
      {hidden > 0 && visible.length > 0 && (
        <p className="catalog__hidden muted">{hidden} action(s) not available on this robot are hidden.</p>
      )}
    </section>
  );
}
