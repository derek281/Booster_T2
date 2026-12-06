/**
 * WebSocket client for /ws/telemetry with backoff reconnect and liveness.
 *
 * The server pushes a snapshot at the telemetry rate, which doubles as a
 * heartbeat: if nothing arrives for LIVENESS_TIMEOUT_MS the socket is treated
 * as dead and reconnected, so a silently broken link is never shown as live.
 */
import { SCHEMA_VERSION, type TelemetryMessage } from "@/types/api";
import { backoffDelay } from "@/utils/backoff";

export const LIVENESS_TIMEOUT_MS = 4000;

export interface TelemetrySocketHandlers {
  onMessage: (msg: TelemetryMessage) => void;
  onOpen: () => void;
  onClose: (reason: string, attempt: number, retryInMs: number) => void;
  onProtocolError: (message: string) => void;
}

function isTelemetryMessage(value: unknown): value is TelemetryMessage {
  if (!value || typeof value !== "object") return false;
  const v = value as { type?: unknown; data?: unknown };
  return (v.type === "hello" || v.type === "snapshot" || v.type === "logs") && v.data !== undefined;
}

export class TelemetrySocket {
  private ws: WebSocket | null = null;
  private attempt = 0;
  private retryTimer: ReturnType<typeof setTimeout> | null = null;
  private livenessTimer: ReturnType<typeof setInterval> | null = null;
  private lastMessageAt = 0;
  private stopped = true;

  constructor(
    private readonly url: string,
    private readonly handlers: TelemetrySocketHandlers,
  ) {}

  start(): void {
    if (!this.stopped) return;
    this.stopped = false;
    this.connect();
  }

  stop(): void {
    this.stopped = true;
    this.clearTimers();
    this.ws?.close(1000, "client stop");
    this.ws = null;
  }

  private clearTimers(): void {
    if (this.retryTimer) clearTimeout(this.retryTimer);
    if (this.livenessTimer) clearInterval(this.livenessTimer);
    this.retryTimer = null;
    this.livenessTimer = null;
  }

  private connect(): void {
    if (this.stopped) return;
    let ws: WebSocket;
    try {
      ws = new WebSocket(this.url);
    } catch (err) {
      this.scheduleReconnect(err instanceof Error ? err.message : "WebSocket construction failed");
      return;
    }
    this.ws = ws;

    ws.onopen = () => {
      this.attempt = 0;
      this.lastMessageAt = performance.now();
      this.livenessTimer = setInterval(() => {
        if (performance.now() - this.lastMessageAt > LIVENESS_TIMEOUT_MS) {
          ws.close(4000, "liveness timeout");
        }
      }, 1000);
      this.handlers.onOpen();
    };

    ws.onmessage = (event: MessageEvent<string>) => {
      this.lastMessageAt = performance.now();
      let parsed: unknown;
      try {
        parsed = JSON.parse(event.data);
      } catch {
        this.handlers.onProtocolError("Received non-JSON telemetry frame");
        return;
      }
      if (!isTelemetryMessage(parsed)) {
        this.handlers.onProtocolError("Received unknown telemetry message");
        return;
      }
      if (parsed.type === "hello" && parsed.data.schema_version !== SCHEMA_VERSION) {
        this.handlers.onProtocolError(
          `Schema mismatch: backend v${parsed.data.schema_version}, frontend v${SCHEMA_VERSION}`,
        );
      }
      this.handlers.onMessage(parsed);
    };

    ws.onclose = (event) => {
      if (this.ws !== ws) return;
      this.ws = null;
      const reason =
        event.code === 4000 ? "No telemetry received (liveness timeout)" : `Connection closed (${event.code})`;
      this.scheduleReconnect(reason);
    };

    // onerror is always followed by onclose; reconnect is handled there.
    ws.onerror = () => undefined;
  }

  private scheduleReconnect(reason: string): void {
    this.clearTimers();
    if (this.stopped) return;
    this.attempt += 1;
    const delay = backoffDelay(this.attempt);
    this.handlers.onClose(reason, this.attempt, delay);
    this.retryTimer = setTimeout(() => this.connect(), delay);
  }
}
