# Dashboard · Callback Execution Flow

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

[SimulationNavigation.tsx](../../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) · lines 36–45 in the inspected worktree.

```tsx
export function SimulationNavigationPanel({ snapshot }: { snapshot: SimulationNavigation }) {
  const [grid, setGrid] = useState<OccupancyGrid | null>(null);
  const [selecting, setSelecting] = useState(true);
  const [fields, setFields] = useState({ x: "", y: "", yaw: "0" });
  const [draft, setDraft] = useState<TargetPose | null>(null);
  const [message, setMessage] = useState("");
  const [pending, setPending] = useState<string | null>(null);
  const [dirty, setDirty] = useState(false);

  const acknowledged = pending !== null && snapshot.request_id === pending;
```

```mermaid
flowchart LR
  N0["Message or event arrives"]
  N1["Executor, server or main loop dispatch"]
  N2["SimulationNavigation"]
  N3["Validate and transform"]
  N4["Publish, persist or return"]
  N0 --> N1 --> N2 --> N3 --> N4
```

On shutdown, trace what owns the worker, socket, node or child process. A service responds when its handler returns; action lifecycle applies only where an action interface exists.

[Course index](../00_START_HERE.md)
