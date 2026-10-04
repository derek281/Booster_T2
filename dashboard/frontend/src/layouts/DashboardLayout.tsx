import { useEffect, useRef } from "react";
import { Outlet, useLocation } from "react-router-dom";
import { documentTitle } from "@/app/routes";
import { ErrorBoundary } from "@/components/ErrorBoundary";
import { useRobotIdentity } from "@/hooks/useRobotIdentity";
import { useRobotStore } from "@/stores/robotStore";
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
  // Robot identity of the live telemetry (Stage 05): the snapshot's own
  // robot_id against the active robot. No /api/config fallback.
  const snapshotRobotId = useTelemetryStore((s) => (s.snapshot ? s.snapshot.robot_id : undefined));
  const hasSnapshot = useTelemetryStore((s) => s.snapshot !== null);
  const activeRobot = useRobotStore((s) => s.active);
  const identity = useRobotIdentity(snapshotRobotId);
  const robots = useRobotStore((s) => s.robots);
  const robotName = (id: string | null) => robots.find((r) => r.id === id)?.name ?? id ?? "another robot";
  const robotBanner = hasSnapshot && activeRobot && identity.state !== "MATCH" ? identity : null;
  // Identity accent of the active robot (styles/tokens.css), by registry position.
  const robotIndex = activeRobot ? robots.findIndex((r) => r.id === activeRobot.id) : -1;
  const robotAccent = robotIndex >= 0 ? String((robotIndex % 3) + 1) : undefined;

  // Each page starts at the top and names itself in the browser tab.
  useEffect(() => {
    document.title = documentTitle(pathname);
    contentRef.current?.scrollTo?.({ top: 0 });
  }, [pathname]);

  return (
    <div className={`shell ${collapsed ? "shell--collapsed" : ""}`} data-robot-accent={robotAccent}>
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
        {robotBanner && (
          <div className="link-banner tone-warn" role="alert" data-identity={robotBanner.state}>
            {robotBanner.state === "MISMATCH"
              ? `Active robot is ${activeRobot?.name}, but the backend telemetry comes from ${robotName(robotBanner.payloadRobotId)}. Its data is hidden and its commands are refused.`
              : "Backend telemetry has no robot identity. Robot data is hidden."}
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
