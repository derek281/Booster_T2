import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { useTelemetryConnection } from "@/hooks/useTelemetryConnection";
import { DashboardLayout } from "@/layouts/DashboardLayout";
import { PlaceholderPage } from "@/pages/PlaceholderPage";
import { PAGES } from "./routes";

export function App() {
  useTelemetryConnection();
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
          <Route path="*" element={<Navigate to="/overview" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
