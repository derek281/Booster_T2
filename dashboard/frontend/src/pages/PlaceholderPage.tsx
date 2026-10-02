import { EmptyState } from "@/components/EmptyState";
import { PageHeader } from "@/components/PageHeader";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { PageDefinition } from "@/app/routes";

/** Consistent placeholder for modules that are registered but not built yet. */
export function PlaceholderPage({ page }: { page: PageDefinition }) {
  return (
    <div className="page">
      <PageHeader
        title={page.label}
        subtitle={page.description}
        actions={<StatusBadge state="NOT_CONFIGURED" />}
      />
      <Panel title="Module status">
        <EmptyState
          title={`${page.label} is not implemented yet`}
          description="No backend data source is connected for this module. Nothing on this page is simulated."
        />
      </Panel>
      {page.planned && (
        <Panel title="Planned">
          <ul className="planned-list">
            {page.planned.map((item) => (
              <li key={item}>
                <span>{item}</span>
                <StatusBadge state="NOT_CONFIGURED" size="sm" />
              </li>
            ))}
          </ul>
        </Panel>
      )}
    </div>
  );
}
