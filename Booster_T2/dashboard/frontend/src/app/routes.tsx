/**
 * Page registry: the single place to add a dashboard module.
 *
 * A new module (e.g. RealSense, person following) adds one entry here with its
 * page component; the top-bar tabs and router pick it up automatically. Pages with
 * `planned` but no `component` render a consistent placeholder.
 */
import type { ComponentType } from "react";
import type { IconName } from "@/components/Icon";
import { AiPage } from "@/pages/AiPage";
import { FacesPage } from "@/pages/FacesPage";
import { ManipulationPage } from "@/pages/ManipulationPage";
import { MotionsPage } from "@/pages/MotionsPage";
import { NavigationPage } from "@/pages/NavigationPage";
import { PerceptionPage } from "@/pages/PerceptionPage";
import { SafetyPage } from "@/pages/SafetyPage";
import { SensorsPage } from "@/pages/SensorsPage";
import { LogsPage } from "@/pages/LogsPage";
import { ReplayPage } from "@/pages/ReplayPage";
import { SettingsPage } from "@/pages/SettingsPage";
import { SimulationPage } from "@/pages/SimulationPage";
import { TeleopPage } from "@/pages/TeleopPage";

export interface PageDefinition {
  path: string;
  label: string;
  /** Longer name for the top-bar tab and title; defaults to `label`. */
  title?: string;
  icon: IconName;
  description: string;
  component?: ComponentType;
  /** Planned capabilities listed on the placeholder page. */
  planned?: string[];
}

export const PAGES: PageDefinition[] = [
  {
    path: "/teleop",
    label: "Teleop",
    title: "Teleoperation",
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
    description: "Command permission, physical execution policy, acceptance and reported safety state (observation only)",
    component: SafetyPage,
  },
  {
    path: "/perception",
    label: "Perception",
    icon: "perception",
    description: "Object detection, face names, pose skeletons and obstacles on the robot's cameras; only the checked functions run",
    component: PerceptionPage,
  },
  {
    path: "/faces",
    label: "Faces",
    icon: "face",
    description: "Known people of face recognition: unknown faces saved as Person N, renamed, merged or deleted here",
    component: FacesPage,
  },
  {
    path: "/navigation",
    label: "Navigation",
    icon: "navigation",
    description: "RTAB-Map mapping with the head depth camera and IMU: start, stop, save and continue maps",
    component: NavigationPage,
  },
  {
    path: "/simulation",
    label: "Simulation",
    icon: "camera",
    description: "Live Gazebo and RViz views of the Booster T2 corridor",
    component: SimulationPage,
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
    description: "Recorded sessions played back on screen (Section 30/31 recordings and dashboard sessions)",
    component: ReplayPage,
  },
  {
    path: "/logs",
    label: "Logs",
    icon: "logs",
    description: "Dashboard events, commands and audit of every robot (structured, redacted, bounded)",
    component: LogsPage,
  },
  {
    path: "/settings",
    label: "Settings",
    icon: "settings",
    description: "Effective configuration (read-only) and UI theme",
    component: SettingsPage,
  },
];

/** Where the root path and unknown paths land: the first registered page. */
export const HOME_PATH = PAGES[0]!.path;

/** Product name shown in the browser tab (index.html uses the same). */
export const APP_TITLE = "Humanoid Robot Control Center";

/** The registered page for a route path, or undefined (unknown paths redirect). */
export function pageForPath(pathname: string): PageDefinition | undefined {
  const path = pathname.replace(/\/+$/, "") || "/";
  return PAGES.find((page) => page.path === path);
}

/** The name shown in the top-bar tab and title. */
export function pageTitle(page: PageDefinition): string {
  return page.title ?? page.label;
}

/** Browser tab title for a route: "Teleop · Humanoid Robot Control Center". */
export function documentTitle(pathname: string): string {
  const page = pageForPath(pathname);
  return page ? `${page.label} · ${APP_TITLE}` : APP_TITLE;
}
