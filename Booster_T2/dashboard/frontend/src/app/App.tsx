import { useEffect } from "react";
import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { useTelemetryConnection } from "@/hooks/useTelemetryConnection";
import { DashboardLayout } from "@/layouts/DashboardLayout";
import { PlaceholderPage } from "@/pages/PlaceholderPage";
import { startHealthPolling } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import { HOME_PATH, PAGES } from "./routes";

export function App() {
  useTelemetryConnection();
  // Robot registry: loaded once for the whole app (StrictMode runs effects twice).
  useEffect(() => {
    const { status, load } = useRobotStore.getState();
    if (status === "idle") void load();
  }, []);
  // Global health/status (Stage 11): one poller for the whole app.
  useEffect(() => startHealthPolling(), []);
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<DashboardLayout />}>
          {PAGES.map((page) => {
            const Page = page.component;
            return (
              <Route
                key={page.path}
                path={page.path}
                element={Page ? <Page /> : <PlaceholderPage page={page} />}
              />
            );
          })}
          <Route path="*" element={<Navigate to={HOME_PATH} replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
