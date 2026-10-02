/**
 * Global live-telemetry state (Zustand).
 *
 * One store holds the latest snapshot plus the browser<->backend link state.
 * Components select narrow slices so unrelated panels do not re-render.
 */
import { create } from "zustand";
import type {
  ConnectionStatus,
  DashboardConfig,
  DashboardSnapshot,
  LogEntry,
} from "@/types/api";
import { appendOdom, emptyTrail, odomPointFromSnapshot, type OdometryTrail } from "./odometryTrail";
import { appendSample, sampleFromSnapshot, type TelemetrySample } from "./telemetryHistory";

export const MAX_LOG_ENTRIES = 1000;

interface TelemetryState {
  snapshot: DashboardSnapshot | null;
  /** performance.now() when the latest snapshot arrived. */
  snapshotReceivedAt: number | null;
  connection: ConnectionStatus;
  protocolError: string | null;
  logs: LogEntry[];
  /** Last ~12 s of accepted teleop command, for the Live Telemetry charts. */
  history: TelemetrySample[];
  /** Fresh odometry since page load, for the Navigation map. */
  odomTrail: OdometryTrail;
  config: DashboardConfig | null;
  configError: string | null;

  setSnapshot: (snapshot: DashboardSnapshot) => void;
  setConnection: (patch: Partial<ConnectionStatus>) => void;
  setProtocolError: (message: string | null) => void;
  appendLogs: (entries: LogEntry[]) => void;
  setConfig: (config: DashboardConfig | null, error: string | null) => void;
  clearOdomTrail: () => void;
}

export const useTelemetryStore = create<TelemetryState>()((set) => ({
  snapshot: null,
  snapshotReceivedAt: null,
  connection: { socket: "CONNECTING", attempt: 0, nextRetryAt: null, lastError: null },
  protocolError: null,
  logs: [],
  history: [],
  odomTrail: emptyTrail,
  config: null,
  configError: null,

  setSnapshot: (snapshot) =>
    set((s) => {
      const now = performance.now();
      return {
        snapshot,
        snapshotReceivedAt: now,
        history: appendSample(s.history, sampleFromSnapshot(snapshot, now)),
        odomTrail: appendOdom(s.odomTrail, odomPointFromSnapshot(snapshot, now)),
      };
    }),
  setConnection: (patch) => set((s) => ({ connection: { ...s.connection, ...patch } })),
  setProtocolError: (protocolError) => set({ protocolError }),
  appendLogs: (entries) =>
    set((s) => {
      const lastSeq = s.logs.length ? s.logs[s.logs.length - 1]!.seq : 0;
      const fresh = entries.filter((e) => e.seq > lastSeq);
      if (!fresh.length) return s;
      return { logs: [...s.logs, ...fresh].slice(-MAX_LOG_ENTRIES) };
    }),
  setConfig: (config, configError) => set({ config, configError }),
  clearOdomTrail: () => set({ odomTrail: emptyTrail }),
}));
