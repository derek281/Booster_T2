import { NavLink } from "react-router-dom";
import { PAGES } from "@/app/routes";
import { Icon } from "@/components/Icon";
import { useTelemetryStore } from "@/stores/telemetryStore";

interface SidebarProps {
  collapsed: boolean;
  onToggle: () => void;
}

export function Sidebar({ collapsed, onToggle }: SidebarProps) {
  const config = useTelemetryStore((s) => s.config);
  return (
    <nav className={`sidebar ${collapsed ? "sidebar--collapsed" : ""}`} aria-label="Primary">
      <ul className="sidebar__nav">
        {PAGES.map((page) => (
          <li key={page.path}>
            <NavLink
              to={page.path}
              className={({ isActive }) => `sidebar__link ${isActive ? "sidebar__link--active" : ""}`}
              title={collapsed ? page.label : page.description}
            >
              <Icon name={page.icon} size={21} />
              <span className="sidebar__label">{page.label}</span>
            </NavLink>
          </li>
        ))}
      </ul>

      <div className="sidebar__footer">
        <span className="sidebar__version mono">
          {config ? `v${config.version} · ${config.mode}` : "backend —"}
        </span>
        <button
          type="button"
          className="sidebar__toggle"
          onClick={onToggle}
          aria-label={collapsed ? "Expand sidebar" : "Collapse sidebar"}
          title={collapsed ? "Expand sidebar" : "Collapse sidebar"}
        >
          <Icon name={collapsed ? "expand" : "collapse"} size={17} />
        </button>
      </div>
    </nav>
  );
}
