# SimulationNavigation.tsx

A browser selects a map-frame target and shows controller feedback. The robot-specific mapping view uses a separate runtime.

[Open the original source](../../../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Browser draft → HTTP → Unix datagram → simulated planner. WebSocket telemetry is a separate inbound data path.

This file is the first implementation step to read. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["main"]
  N1["SimulationNavigation"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 9–13

```tsx
export function useSimulationNavigation(enabled: boolean) {
  const [snapshot, setSnapshot] = useState<SimulationNavigation | null>(null);
  useEffect(() => {
    if (!enabled) return;
    let alive = true;
```

### Lines 36–40

```tsx
export function SimulationNavigationPanel({ snapshot }: { snapshot: SimulationNavigation }) {
  const [grid, setGrid] = useState<OccupancyGrid | null>(null);
  const [selecting, setSelecting] = useState(true);
  const [fields, setFields] = useState({ x: "", y: "", yaw: "0" });
  const [draft, setDraft] = useState<TargetPose | null>(null);
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 9 | `export function useSimulationNavigation(enabled: boolean) {` |
| 25 | `void poll();` |
| 36 | `export function SimulationNavigationPanel({ snapshot }: { snapshot: SimulationNavigation }) {` |

## Data, math and interpretation

A click is transformed with the inverse SVG screen matrix. The displayed vertical axis reverses map Y. The backend serializes goal fields, and controller status acknowledges a request ID.

A 3–4 m offset gives a straight-line distance of 5 m. The route can be longer because the planner avoids walls.

The software goal controls shown here target the simulated walker. Physical mapping and camera panels depend on the actual selected robot and backend mode.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).

## Draft, transmission and acknowledgement

The target editor keeps draft coordinates separate from the goal reported by the controller. A map click goes through OccupancyMap's inverse SVG transform, then the free-cell check. Starting a goal creates a request UUID. The API accepts a simulated session identifier and sends a Unix datagram. The status component waits for the controller to echo the request UUID, so the HTTP acceptance and controller acknowledgement are separate events.

Read the pause and cancel cases in dashboard_simulation_tasks.py to see how requested goals and routes are retained or cleared. The map overlay receives a route independently of distance-to-goal, which is a straight-line number derived from the latest pose. A stalled route can have nonzero direct distance with no useful movement.
