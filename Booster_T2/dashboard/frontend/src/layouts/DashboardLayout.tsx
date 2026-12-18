import { useEffect, useRef, useState } from "react";
import { Outlet, useLocation } from "react-router-dom";
import { documentTitle } from "@/app/routes";
import { ErrorBoundary } from "@/components/ErrorBoundary";
import { useRobotIdentity } from "@/hooks/useRobotIdentity";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { api } from "@/services/apiClient";
import { TopStatusBar } from "./TopStatusBar";

/**
 * Application shell (Stage 03; top-bar tabs replace the sidebar 2026-10-07):
 * top bar across the full width with the page tabs, and one scrolling content
 * viewport below it. Pages render inside <main>.
 */
const profileLabels: Record<string, string> = {
  demonstration: "Demonstration · generated telemetry",
  simulation: "Gazebo simulation · simulator panels use live virtual data; other robot telemetry is mock",
  simulation_ros: "Gazebo simulation · ROS sensor streams and virtual controls",
  monitoring: "ROS monitoring · physical movement controls disabled",
  guarded_control: "ROS guarded controls · robot authorization checked separately",
};

export function DashboardLayout() {
  const { pathname } = useLocation();
  const connection = useTelemetryStore((s) => s.connection);
  const [profile, setProfile] = useState<string>();
  useEffect(() => {
    let current = true;
    api.simulationStatus().then((status) => {
      if (current) setProfile(status.profile);
    }).catch(() => {
      if (current) setProfile(undefined);
    });
    return () => { current = false; };
  }, [connection.socket]);
  const linkLost = connection.socket !== "CONNECTED" && connection.socket !== "CONNECTING";
  const contentRef = useRef<HTMLElement>(null);
  const protocolError = useTelemetryStore((s) => s.protocolError);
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
    <div className="shell" data-robot-accent={robotAccent}>
      <a className="skip-link" href="#main-content">
        Skip to content
      </a>
      <TopStatusBar />
      <div className="shell__main">
        <div className={`link-banner shell__connection ${linkLost ? "tone-error" : ""}`}
          role={linkLost ? "alert" : "status"}>
          {linkLost
            ? `Backend telemetry link ${connection.socket.toLowerCase()}: ${connection.lastError ?? "unknown error"}. Retrying with backoff (attempt ${connection.attempt}). Values on screen are not live.`
            : profileLabels[profile ?? ""] ?? "Booster T2 dashboard"}
        </div>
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
