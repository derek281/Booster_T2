# Shared dashboard — Stage 12: Overview page

| | |
|---|---|
| Built on | Stages 10–11 (`0aed36c`), [stage10](stage10_runtime_connection_manager.md), [stage11](stage11_global_health_status.md) |
| Scope | the Overview page only: a robot-neutral operational summary of the active robot |
| Out of scope | Teleop (13–14), commands, new robot functions, WebSocket redesign (40), full responsive cleanup (44) |
| Backend changes | none (Stage 10/11 APIs already expose what the page needs) |

Code: `pages/OverviewPage.tsx`; `components/overview/` (`ActiveRobotPanel`, `StatusCards`,
`OverviewStatusCard`, `AttentionPanel`, `CapabilitySummary`, `RobotDataPanel`, `SubsystemsPanel`,
kept: `LiveTelemetryPanel`, `RecentLogsPanel`); `hooks/useActiveRobotHealth.ts`;
`utils/overview.ts` (display mappings), `utils/robotMedia.ts` (optional pictures);
`styles/overview.css`. Tests: `pages/OverviewPage.test.tsx`, `pages/robotIsolation.test.tsx`,
`test/healthFixtures.ts`.

## 1. Stage 12 goal

At a glance, for the active robot:
* which robot it is;
* whether the backend and the robot are connected;
* whether the runtime runs and telemetry is fresh;
* whether commands are accepted, and that physical execution is off;
* which capabilities exist;
* what needs attention;
* the key live values.

The page must work for Booster T2 and Unitree R1 without pretending.

## 2. Previous Overview state (audit at `0aed36c`)

| Panel | Source | Problem |
|---|---|---|
| Robot Status | `snapshot.connections`, `robot.sdk`, application state, robot mode, fall state, execution | Booster/ROS labels ("ROS 2 Status", "SDK Status"); duplicated the Stage 11 connection logic |
| Robot (identity) | `/api/config` identity + topic freshness by `RobotTopicKey` (`low_state`, `robot_states`, `odometer`) | hard-coded `booster_t2.png` and a "Booster T2" fallback; Booster topic keys in the page |
| Motion Status | `snapshot.teleop` | Booster teleop-core detail, already on the Teleop page |
| System Health | `snapshot.health` (`derive_health`) | Booster-only, duplicated Stage 11 health |
| Capabilities | `snapshot.capabilities` (bridge runtime list) | not the common nine-area model |
| Recent Logs | log stream | fine (global) |
| Live Telemetry | teleop accepted-command history | Booster teleop; the only chart of it in the UI |
| whole page | gated on a snapshot | with Unitree active: a red "No telemetry from backend", which is wrong (it is integration pending, not an error) |

Responsive: breakpoints at 1600/1250/1000/720 px. No direct `fetch`: data came from the stores.

## 3. Final layout

```
PageHeader  Overview · "Operational summary of the active robot, <name>" · [MOCK DATA · NOT A REAL ROBOT]
Active robot     picture (optional) · name · maker · model · id · [status] [health] [integration] [data source] · detail
Status cards     Connection | Runtime | Telemetry | Commands | Health | Physical execution
Attention (issues)                    | Capabilities (nine areas + runtime-reported list)
Live robot data                       | Subsystems (only when the adapter provides them)
Live Telemetry chart (teleop only)    | Recent logs
```

Six cards in a row ≥ 1500 px, three below, two below 900 px. The two-column rows stack below
1250 px (mid, data) and 1500 px (bottom). A row whose second panel is absent lets the
remaining panel span (`:only-child`).

## 4. Data sources

| Data | Source | Poller |
|---|---|---|
| active robot identity | `useRobotStore` (registry, Stage 04) | none (loaded once, reconciled by health) |
| status, runtime, connection, telemetry freshness, commands, issues, capabilities, subsystems | `useHealthStore` → `/api/health` (Stage 11) via `useActiveRobotHealth` | the one App-level poller (1 s) |
| live values, runtime-reported capabilities, command chart | `useLiveView` (identity-gated WebSocket snapshot, Stage 05) | existing WebSocket |
| logs | `useTelemetryStore.logs` | existing WebSocket |

No new endpoint, store or polling loop. The page imports no API client.

## 5. Active-robot identity

`ActiveRobotPanel`:
* name, `manufacturer · model · robot_id` from the registry descriptor;
* status (`Connected`, `Integration pending`, …) and health level badges from Stage 11;
* an integration badge when the robot is not active/available;
* the data source;
* the backend's one-line detail.

The picture comes from `utils/robotMedia.ts` by robot id (Booster has one; Unitree has none, so
no picture). Nothing names Booster as a fallback.

## 6. Health / status summary

Six `OverviewStatusCard`s. Each has a solid badge with a text label, one detail line and one meta
line (age or timestamp). All values are the backend's. `utils/overview.ts` only maps them to
Stage 01 UI words, and no Overview-only health is calculated.

| Card | State | Detail / meta |
|---|---|---|
| Connection | `runtime.connection_state` | adapter hops ("ROS 2: Connected · Robot: Offline"); data source |
| Runtime | `runtime.runtime_state` | loaded, transport, ownership; last transition age; "cannot be released in-process" when so |
| Telemetry | `FRESH` / `STALE` / `NO DATA` / `UNAVAILABLE` from `runtime.telemetry` | age and threshold |
| Commands | `MOCK` / `DRY RUN` / `UNAVAILABLE` / `INTEGRATION PENDING` | backend block reason; "Overview is read-only" |
| Health | `level` | error / warning / note counts; top issue |
| Physical execution | `DISABLED` (`EXECUTING`, loud, only if the backend ever reports it) | execution mode; "disabled until Stage 43" |

Top-bar consistency: the top bar keeps the one-word status and hop pills. The Overview gives
the detail behind them (hop details, reasons, ages) and does not repeat the pill row.

## 7. Runtime summary

From the Stage 10 snapshot:
* loaded or not;
* transport initialized, not initialized, or "no transport (simulated)";
* runtime owner or "metadata only in this backend";
* releasable;
* last transition;
* data source and execution mode.

Low-level transport names appear only as the adapter's hop labels.

## 8. Telemetry summary

* Freshness is Stage 11's `runtime.telemetry` (`Freshness`, `_ms` age, threshold). The age is
  extrapolated by the time since the health read, the same idea as `useLiveView.ageOf`.
  It is shown via `formatAge` (ms below 1 s, then 0.1 s). Stale is the `stale` tone, never error.
* Live values (`RobotDataPanel`) come from the identity-gated snapshot only:
  * robot mode, application state, execution state, robot SDK, fall state;
  * joints (count, max temperature, lost), mean joint temperature;
  * IMU roll/pitch/yaw;
  * robot uptime (N/A: not published), battery/power (N/A: not reported);
  * backend uptime.

  Values are marked stale when the snapshot is frozen or the robot's telemetry is stale. The
  page uses no topic keys.

## 9. Capability summary

`CapabilitySummary` lists all nine areas from `health.capabilities` with `CapabilityStateBadge`:

| Condition | UI state |
|---|---|
| support `unsupported` / `integration_pending` / `test_later` | Unsupported / Integration pending / Test later |
| connection `OFFLINE` or `ERROR` | Offline |
| path unavailable, or connection `STALE` | Unavailable |
| teleop / motions with an execution mode | Dry run |
| otherwise | Available |

Capability comes from the adapter, never from page existence. When the active robot's snapshot
is shown, the runtime's own capability list (Booster bridge) follows under "Reported by the robot
runtime" (preserved from the old panel).

## 10. Alerts / issues

`AttentionPanel`: the active robot's Stage 11 issues.
* Errors and warnings come first; INFO issues follow under "Notes" (integration pending,
  interface missing, test later, simulated data).
* Each entry has a severity badge, the message, and `subsystem · code`.
* With nothing to check, it shows "No warnings or errors".

Messages are the backend's operator text. The backend never puts raw exceptions in issues
(Stage 11 test).

## 11. Booster behaviour

* **Mock:** "MOCK DATA · NOT A REAL ROBOT" header badge, "Mock data" badge, Commands `MOCK`,
  Physical execution `DISABLED`, `DATA_SIMULATED` note.
* **ROS:** Commands `DRY RUN`, ROS 2 and Robot hops, live values from the robot topics.
* Existing information is preserved through common data:
  * subsystem tiles (`extensions.subsystems`);
  * the runtime capability list;
  * the accepted-command chart (shown only when the teleop path is available);
  * recent logs;
  * mode, application, execution and fall state in Live robot data.
* Motion Status left the Overview; its detail is on the Teleop page.

## 12. Unitree behaviour

With the default configuration:
* Integration pending; Runtime `UNAVAILABLE`; Connection `OFFLINE` (hops R1 runtime / DDS);
  Telemetry `UNAVAILABLE`; Commands `INTEGRATION PENDING`; Health `UNKNOWN`; Physical execution
  `DISABLED`;
* notes: integration pending, "R1 runtime unavailable: no network interface configured …",
  runtime not loaded;
* Live robot data: "telemetry integration is pending" (no values);
* no subsystems, no chart, no runtime capability list.

A Booster snapshot in the store is never shown as Unitree's (test). Nothing constructs `R1Robot`
for display: the page only reads `/api/health`. Unitree is still not selectable. The page logic
renders it in tests and for later use.

## 13. Empty / unavailable states

| Situation | Shown |
|---|---|
| registry loading | "Loading robots…" |
| registry error | "Active robot unknown" + reason (error tone) |
| no health yet | identity panel + "Loading robot status…" |
| health read failed, none yet | identity panel + "Robot status unavailable: <error>. Retrying." |
| health older than 3 s | every card `STALE` with "Status delayed …"; panels frozen |
| robot offline / runtime unloaded | cards say so; capabilities Offline |
| no telemetry | Live robot data empty state with the reason |
| unsupported metric | N/A pill with a hint |

No blank panels, no fake values, and no spinner without an end: every loading state has an
error counterpart.

## 14. Refresh behaviour

Unchanged. The health poller (1 s, no overlap) and the WebSocket (telemetry rate) were already
there. The page re-renders every second for ages (`useNow(1000)`). No new polling, no
high-frequency loop.

## 15. Visual rules

* Stage 02 tokens only (design guard passes); states through `toneFor()`.
* New tones for Stage 10/11 words: `HEALTHY` ok, `UNHEALTHY` error, `RUNNING` ok, `LOADING`,
  `STARTING`, `STOPPING` info, `LOADED`, `UNLOADED`, `DISABLED` neutral, `FAILED` error.
* Every state has a text label; stale cards also get a dashed border.
* Cards are `section`s with `h3` headings (`aria-labelledby`); panels keep their `h2`. Focus
  styles are the global ones.
* No command controls: the only button on the page is the chart's "Table" view toggle (test).

## 16. Remaining gaps

| Id | Gap |
|---|---|
| G41 (new) | Live robot data still reads the Booster-shaped snapshot (robot mode, application state, SDK, fall state); no battery source for either robot (G6, G16; Stage 40) |
| G42 (new) | Visual validation not performed (no browser on this workstation): 1920/1366/1024 px and both themes are unverified on screen; the layout was checked only by review of the grid rules |
| G6, G25, G34 | unchanged |
| G37 | Unitree has no dashboard telemetry path, so its live data stays empty |

## 17. Stage 13 entry criteria

* Green baseline (results below). The Unitree project is unchanged.
* Teleop (Stage 13) builds on:
  * the same shared state: `useActiveRobotHealth` for command availability and the block reason;
  * `runtime.commands_enabled` and `execution_mode`;
  * the Stage 10 refusal reasons (`details.reason`: switching, runtime state, connection).
* The Overview stays informational. Command controls belong to Teleop and Motions.

## Tests and results

`pages/OverviewPage.test.tsx` (13):
* identity from the registry;
* healthy mock Booster cards;
* mock and dry-run commands, physical execution disabled;
* stale telemetry is stale, not error;
* degraded and failed states with issues;
* nine capability areas with common UI states;
* Unitree pending / unavailable / offline;
* no Booster telemetry as Unitree's;
* Booster live values and preserved subsystems;
* no command controls;
* loading states;
* API error states;
* stale health on every card.

`pages/robotIsolation.test.tsx`: the Overview marker is now the joints line; the identity test
checks the registry name and that the Booster feed config never appears for another robot.

Break checks:
* bypassing the identity gate in the live-data panel fails 4 tests;
* dropping the integration-pending command state fails the Unitree test.

| Command | Result |
|---|---|
| backend `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest` (full) | 295 passed (no backend change) |
| `pyflakes app tests` | clean |
| frontend `vitest run` | **174 passed** (27 files) |
| `tsc -b` | clean |
| `npm run build` | success |
| `git -C ~/robot_project/unitree_r1 status --short` | empty (HEAD `c9479a5`) |
| visual validation | **not performed** (no browser available) |
