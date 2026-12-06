import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { App } from "@/app/App";
import { applyTheme, loadTheme } from "@/utils/theme";
// Self-hosted variable fonts (bundled into dist; no network at runtime).
import "@fontsource-variable/inter";
import "@fontsource-variable/jetbrains-mono";
import "@/styles/tokens.css";
import "@/styles/global.css";
import "@/styles/layout.css";
import "@/styles/components.css";
import "@/styles/overview.css";
import "@/styles/teleop.css";
import "@/styles/motions.css";
import "@/styles/sensors.css";
import "@/styles/safety.css";
import "@/styles/perception.css";
import "@/styles/faces.css";
import "@/styles/navigation.css";
import "@/styles/manipulation.css";
import "@/styles/ai.css";
import "@/styles/replay.css";
import "@/styles/logs.css";
import "@/styles/settings.css";

applyTheme(loadTheme());

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
