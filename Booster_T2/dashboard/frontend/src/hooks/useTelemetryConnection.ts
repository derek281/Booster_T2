import { useEffect } from "react";
import { api, ApiError, telemetrySocketUrl } from "@/services/apiClient";
import { TelemetrySocket } from "@/services/telemetrySocket";
import { useTelemetryStore } from "@/stores/telemetryStore";

/** Owns the single telemetry WebSocket and loads backend config. Mount once. */
export function useTelemetryConnection(): void {
  useEffect(() => {
    const store = useTelemetryStore.getState();
    const socket = new TelemetrySocket(telemetrySocketUrl(), {
      onOpen: () => {
        store.setConnection({ socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null });
        store.setProtocolError(null);
        void loadConfig();
      },
      onClose: (reason, attempt, retryInMs) => {
        store.setConnection({
          // Treat the first few retries as a transient reconnect; after that
          // the backend is considered down until it comes back.
          socket: attempt <= 3 ? "RECONNECTING" : "DISCONNECTED",
          attempt,
          nextRetryAt: performance.now() + retryInMs,
          lastError: reason,
        });
      },
      onProtocolError: (message) => store.setProtocolError(message),
      onMessage: (msg) => {
        if (msg.type === "snapshot") store.setSnapshot(msg.data);
        else if (msg.type === "logs") store.appendLogs(msg.data);
      },
    });

    async function loadConfig() {
      try {
        store.setConfig(await api.config(), null);
      } catch (err) {
        store.setConfig(null, err instanceof ApiError ? err.message : "Failed to load config");
      }
    }

    socket.start();
    return () => socket.stop();
  }, []);
}
