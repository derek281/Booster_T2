/**
 * Page registry: the single place to add a dashboard module.
 *
 * A new module (e.g. RealSense, person following) adds one entry here with its
 * page component; the sidebar and router pick it up automatically. Pages with
 * `planned` but no `component` render a consistent placeholder.
 */
import type { ComponentType } from "react";
import type { IconName } from "@/components/Icon";
import { AiPage } from "@/pages/AiPage";
import { ManipulationPage } from "@/pages/ManipulationPage";
import { MotionsPage } from "@/pages/MotionsPage";
import { NavigationPage } from "@/pages/NavigationPage";
import { OverviewPage } from "@/pages/OverviewPage";
import { PerceptionPage } from "@/pages/PerceptionPage";
import { SensorsPage } from "@/pages/SensorsPage";
import { SettingsPage } from "@/pages/SettingsPage";
import { TeleopPage } from "@/pages/TeleopPage";

export interface PageDefinition {
  path: string;
  label: string;
  icon: IconName;
  description: string;
  component?: ComponentType;
  /** Planned capabilities listed on the placeholder page. */
  planned?: string[];
}

export const PAGES: PageDefinition[] = [
  {
    path: "/overview",
    label: "Overview",
    icon: "overview",
    description: "Robot status, system health and live telemetry",
    component: OverviewPage,
  },
  {
    path: "/teleop",
    label: "Teleop",
    icon: "teleop",
    description: "Keyboard teleoperation through the ROS 2 teleop core (dry-run)",
    component: TeleopPage,
  },
  {
    path: "/motions",
    label: "Motions",
    icon: "motions",
    description: "Booster T2 built-in actions and postures (dry-run validation)",
    component: MotionsPage,
  },
  {
    path: "/sensors",
    label: "Sensors",
    icon: "sensors",
    description: "IMU, joints, temperatures, odometry and sensor availability (read-only)",
    component: SensorsPage,
  },
  {
    path: "/safety",
    label: "Safety",
    icon: "safety",
    description: "Observation of command authorization, watchdog and limits (not a safety system)",
    planned: [
      "Application state and command authorization",
      "Deadman, watchdog and command freshness",
      "Locomotion limits",
      "Stale topics, warnings and errors",
    ],
  },
  {
    path: "/perception",
    label: "Perception",
    icon: "perception",
    description: "Camera streams and perception outputs (not integrated yet)",
    component: PerceptionPage,
  },
  {
    path: "/navigation",
    label: "Navigation",
    icon: "navigation",
    description: "Odometry pose and trail; navigation stack not integrated yet",
    component: NavigationPage,
  },
  {
    path: "/manipulation",
    label: "Manipulation",
    icon: "manipulation",
    description: "Arm joint state and end-effector dry-run requests; grasping not integrated yet",
    component: ManipulationPage,
  },
  {
    path: "/ai",
    label: "AI",
    icon: "ai",
    description: "Robot AI conversation (read-only); LLM, vision and planning not integrated yet",
    component: AiPage,
  },
  {
    path: "/replay",
    label: "Replay",
    icon: "replay",
    description: "Integration with the project replay framework (Section 31)",
    planned: ["Replay file selection", "Source, sequence, timestamp and frame", "Play / pause / step / speed", "Progress and replay state"],
  },
  {
    path: "/logs",
    label: "Logs",
    icon: "logs",
    description: "Live dashboard event log",
    planned: ["Severity and subsystem filters", "Search", "Auto-scroll and pause", "Clear view (does not delete backend logs)"],
  },
  {
    path: "/settings",
    label: "Settings",
    icon: "settings",
    description: "Effective configuration (read-only) and UI theme",
    component: SettingsPage,
  },
];

/** Product name shown in the browser tab (index.html uses the same). */
export const APP_TITLE = "Humanoid Robot Control Center";

/** The registered page for a route path, or undefined (unknown paths redirect). */
export function pageForPath(pathname: string): PageDefinition | undefined {
  const path = pathname.replace(/\/+$/, "") || "/";
  return PAGES.find((page) => page.path === path);
}

/** Browser tab title for a route: "Teleop · Humanoid Robot Control Center". */
export function documentTitle(pathname: string): string {
  const page = pageForPath(pathname);
  return page ? `${page.label} · ${APP_TITLE}` : APP_TITLE;
}
