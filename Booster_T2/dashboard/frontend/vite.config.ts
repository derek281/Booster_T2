/// <reference types="vitest/config" />
import { fileURLToPath, URL } from "node:url";
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Vite is the build tool: `npm run build` produces frontend/dist, which the
// backend serves at http://127.0.0.1:8000. The dev server below is optional
// (hot reload while editing UI code) and, like the backend, is bound to this
// computer only. It proxies /api and /ws to the local backend.
const backend = "http://127.0.0.1:8000";
const host = "127.0.0.1";

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: { "@": fileURLToPath(new URL("./src", import.meta.url)) },
  },
  server: {
    host,
    port: 5173,
    strictPort: true,
    proxy: {
      "/api": { target: backend },
      "/ws": { target: backend.replace(/^http/, "ws"), ws: true },
    },
  },
  preview: { host, port: 4173 },
  test: {
    environment: "node",
    include: ["src/**/*.test.{ts,tsx}"],
    setupFiles: ["src/test/setup.ts"],
  },
});
