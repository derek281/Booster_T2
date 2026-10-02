/**
 * Page registry: the single place to add a dashboard module.
 *
 * A new module (e.g. RealSense, person following) adds one entry here with its
 * page component; the sidebar and router pick it up automatically. Pages with
 * `planned` but no `component` render a consistent placeholder.
 */
import type { ComponentType } from "react";
import type { IconName } from "@/components/Icon";
import { OverviewPage } from "@/pages/OverviewPage";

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
    description: "Supervised velocity teleoperation through the ROS 2 teleop core",
    planned: [
      "Directional pad: forward, backward, left, right, rotate, stop",
      "vx / vy / vyaw controls with displayed limits",
      "Deadman and execution-request controls",
      "Large STOP button (high-level stop request only)",
      "Watchdog, last command and dry-run indicators",
    ],
  },
  {
    path: "/motions",
    label: "Motions",
    icon: "motions",
    description: "Posture, built-in actions and trajectory lifecycle",
    planned: [
      "Posture actions",
      "Built-in gestures",
      "Head, arm, gripper and dexterous hand actions",
      "Custom trained trajectory lifecycle",
      "Driven by the backend action catalog once it is exposed over ROS 2",
    ],
  },
  {
    path: "/sensors",
    label: "Sensors",
    icon: "sensors",
    description: "IMU, odometry, battery, joints, cameras and more",
    planned: ["IMU", "Odometry", "Battery", "Joint state", "Temperature", "Cameras", "LiDAR", "Microphone"],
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
    description: "Camera streams and perception outputs",
    planned: ["Camera streams", "Object / person detection", "Segmentation", "Tracking", "AprilTags", "Depth and point clouds"],
  },
  {
    path: "/navigation",
    label: "Navigation",
    icon: "navigation",
    description: "Map, localization and goals",
    planned: ["Map", "Robot pose", "Goal selection", "Route", "Navigation and localization state", "Obstacles"],
  },
  {
    path: "/manipulation",
    label: "Manipulation",
    icon: "manipulation",
    description: "Arm, end effector and task status (no joint-level control)",
    planned: ["Arm state", "End effector state", "Gripper", "Dexterous hand", "Task, target pose and progress"],
  },
  {
    path: "/ai",
    label: "AI",
    icon: "ai",
    description: "Voice, language models, planning and agents",
    planned: ["Voice / ASR / TTS", "VLM and LLM", "Task planner", "Memory / context", "Autonomous behavior and agent status"],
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
    description: "Dashboard, ROS, network and teleop display settings",
    planned: [
      "Backend / WebSocket URL and theme",
      "ROS domain ID and namespace",
      "Robot interface and backend host",
      "Teleop defaults and watchdog display",
      "Settings never bypass safety or execution gates",
    ],
  },
];
