import { useEffect, useRef } from "react";
import { Outlet, useLocation } from "react-router-dom";
import { documentTitle } from "@/app/routes";
import { ErrorBoundary } from "@/components/ErrorBoundary";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { Sidebar } from "./Sidebar";
import { TopStatusBar } from "./TopStatusBar";
import { useSidebarCollapsed } from "./useSidebarCollapsed";

/**
 * Application shell (Stage 03): top bar across the full width, sidebar on the
 * left, and one scrolling content viewport. Pages render inside <main>.
 */
export function DashboardLayout() {
  const [collapsed, toggleSidebar] = useSidebarCollapsed();
  const { pathname } = useLocation();
  const contentRef = useRef<HTMLElement>(null);
  const protocolError = useTelemetryStore((s) => s.protocolError);
  const connection = useTelemetryStore((s) => s.connection);

  // Each page starts at the top and names itself in the browser tab.
  useEffect(() => {
    document.title = documentTitle(pathname);
    contentRef.current?.scrollTo?.({ top: 0 });
  }, [pathname]);

  return (
    <div className={`shell ${collapsed ? "shell--collapsed" : ""}`}>
      <a className="skip-link" href="#main-content">
        Skip to content
      </a>
      <TopStatusBar collapsed={collapsed} />
      <Sidebar collapsed={collapsed} onToggle={toggleSidebar} />
      <div className="shell__main">
        {connection.socket !== "CONNECTED" && connection.socket !== "CONNECTING" && (
          <div className="link-banner tone-error" role="alert">
            Backend telemetry link {connection.socket.toLowerCase()}: {connection.lastError ?? "unknown error"}.
            {" "}Retrying with backoff (attempt {connection.attempt}). Values on screen are not live.
          </div>
        )}
        {protocolError && (
          <div className="link-banner tone-warn" role="alert">
            {protocolError}
          </div>
        )}
        <main className="content" id="main-content" ref={contentRef} tabIndex={-1}>
          <ErrorBoundary scope="Page">
            <Outlet />
          </ErrorBoundary>
        </main>
      </div>
    </div>
  );
}
