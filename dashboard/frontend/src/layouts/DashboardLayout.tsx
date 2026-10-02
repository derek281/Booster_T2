import { useEffect, useState } from "react";
import { Outlet } from "react-router-dom";
import { ErrorBoundary } from "@/components/ErrorBoundary";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { Sidebar } from "./Sidebar";
import { TopStatusBar } from "./TopStatusBar";

const COLLAPSE_KEY = "booster.sidebar.collapsed";

function readCollapsed(): boolean {
  try {
    const stored = localStorage.getItem(COLLAPSE_KEY);
    if (stored !== null) return stored === "1";
  } catch {
    /* storage unavailable */
  }
  return window.innerWidth < 1100;
}

export function DashboardLayout() {
  const [collapsed, setCollapsed] = useState(readCollapsed);
  const protocolError = useTelemetryStore((s) => s.protocolError);
  const connection = useTelemetryStore((s) => s.connection);

  useEffect(() => {
    try {
      localStorage.setItem(COLLAPSE_KEY, collapsed ? "1" : "0");
    } catch {
      /* storage unavailable */
    }
  }, [collapsed]);

  return (
    <div className={`shell ${collapsed ? "shell--collapsed" : ""}`}>
      <TopStatusBar collapsed={collapsed} />
      <Sidebar collapsed={collapsed} onToggle={() => setCollapsed((c) => !c)} />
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
        <main className="content">
          <ErrorBoundary scope="Page">
            <Outlet />
          </ErrorBoundary>
        </main>
      </div>
    </div>
  );
}
