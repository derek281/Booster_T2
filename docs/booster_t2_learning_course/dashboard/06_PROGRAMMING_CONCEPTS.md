# Dashboard · Programming Concepts

Identify what happens immediately, what depends on an event, and what initializes once.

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

A declaration establishes names or state. A callback/worker gets data later. Find its caller and every output branch before changing it.

[Course index](../00_START_HERE.md)
