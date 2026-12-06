# Shared dashboard — Stage 13: Teleop page (UI)

| | |
|---|---|
| Built on | Stage 12 (`601223a`, merged in `655a9ac`), [stage10](stage10_runtime_connection_manager.md), [stage11](stage11_global_health_status.md), [stage12](stage12_overview_page.md) |
| Scope | the Teleop page UI: availability, execution mode, control pad and legend, deadman, current command, limits, camera slots, issues |
| Out of scope | backend command integration and robot-scoped teleop routes (Stage 14), command protection (43), streaming (40), cameras (Perception) |
| Backend changes | none; command endpoints, transport and semantics unchanged |

Code: `pages/TeleopPage.tsx`; `components/teleop/` (new: `TeleopAvailability`,
`DeadmanIndicator`, `CurrentCommandCard`; changed: `KeyboardControlsPanel`, `HelpPanel`,
`LimitsPanel`, `CameraPanel`, `KeyboardActiveCard`, `TeleopStatusPanel`; removed: `CommandPanel`);
`utils/teleopAvailability.ts`; `utils/keyboardTeleop.ts` (legend data, `effectsToSend`,
`commandBlock`); `hooks/useKeyboardTeleop.ts` (UI gating); `utils/robotMedia.ts` (camera slots);
`styles/teleop.css`.
Tests: `pages/TeleopPage.test.tsx`, `utils/teleopAvailability.test.ts`,
`utils/keyboardTeleop.test.ts`, `pages/robotIsolation.test.tsx`.

## 1. Audit (at `655a9ac`)

| Area | Found | Action |
|---|---|---|
| Header | "Teleoperation (Keyboard Only)", always-green "KEYBOARD MODE", subtitle about the "ROS teleop core" | robot-neutral title, subtitle names the active robot, neutral "KEYBOARD INPUT" badge, execution badges |
| Availability | none from Stage 10/11; a private block reason from the snapshot (`sendBlockReason`) | availability summary from the shared health; the backend's command block feeds `sendBlockReason` |
| Execution mode | MOCK badge only | MOCK / DRY RUN / TEST LATER / PHYSICAL DISABLED from the backend facts |
| Keyboard pad | captions hard-coded per key; the help list duplicated them | rendered from `MOTION_KEYS` / `KEY_LEGEND` (one mapping); axis with zero limit shown "not supported" |
| STOP | Esc labelled "Emergency Stop" (legend and help) | "STOP" everywhere; Esc = "STOP, same as Space" |
| Deadman | key cap only | `DeadmanIndicator`: active / inactive / required / disabled / unavailable + what the robot reports |
| Current command | only the keyboard request (zeros) | keyboard request and the teleop path's reported command separated; explicit "No command data" |
| Limits | "Motion Limits (Development)" | "Speed limits" with sources; display only |
| Cameras | two Booster camera names hard-coded in the page; "NOT CONFIGURED / NO SIGNAL" | camera slots per robot id (`robotCameras`); explicit state set (`NO_SOURCE` today) |
| Status panel | "Teleop Status (From ROS 2)" | "Teleop path status" (same data, from the active robot's snapshot) |
| Keyboard hook | sent deadman=true on a Z press even while blocked (released again next render); active for any robot | disabled without a teleop path; enabling requests not published while blocked |
| Routes | legacy `/api/teleop/*` (feed robot implicit) | unchanged: robot-scoped routes are Stage 14 |
| Unitree | page rendered Booster panels with "No teleop status" | unavailable panel, no drive controls |

Keyboard focus rules (kept): keys are read only while the Teleop page is mounted, never from
`input` / `textarea` / `select` / contenteditable targets. Blur, a hidden tab, and leaving the page
release the deadman (leaving while active sends STOP).

## 2. Layout

```
PageHeader   Teleop · "Keyboard teleoperation of the active robot, <name>…" · [MOCK|DRY RUN] [TEST LATER] [PHYSICAL DISABLED] [KEYBOARD INPUT]  | keyboard card
Availability [state] reason
             Connection · Runtime · Telemetry · Commands (Accepted / STOP only / Not accepted) · Deadman
Attention    (only when there are teleop-relevant issues)
teleop path  cameras | keyboard pad + legend | current command | teleop path status | presets | speed limits | help
no path      "Teleop is not available for <robot>" panel (no drive controls)
```

The grid keeps the Stage 03 areas. The availability items wrap 5 → 3 (≤ 1500 px) → 2 (≤ 860
px); the grid wraps 12 → 2 columns (≤ 1400 px) → 1 (≤ 860 px). One or no named camera spans the
camera row.

## 3. Availability (one state source)

`teleopAvailability(health, stale)` maps the active robot's Stage 11 health. It decides nothing:
whether motion is accepted is the backend's `runtime.commands_enabled`.

| Order | Condition | State |
|---|---|---|
| 1 | no health yet | Unknown (keyboard off) |
| 2 | teleop `unsupported` / `integration_pending` / `test_later` | Unsupported / Integration pending / Test later (no path) |
| 3 | supported, path unavailable | Commands disabled or Runtime unavailable (no path) |
| 4 | health older than 3 s | Unknown: "commands are not sent until the status is current" |
| 5 | runtime not `RUNNING` | Runtime unavailable |
| 6 | connection not `CONNECTED` | Offline / Connecting / Reconnecting / Degraded / Stale / Error |
| 7 | backend refuses commands | Commands disabled (with the backend's reason) |
| 8 | otherwise | Available |

Flags: `hasPath` (keyboard enabled at all), `canDrive` (= `commands_enabled`), `stopAccepted`
(motion accepted, or connecting / reconnecting: the Stage 10 STOP-only rule).

**Stage 10 connecting rule.** While the Booster ROS graph is still being discovered and robot
data is live:
* the page shows **Connecting** and Commands **STOP only**, with the backend's reason ("…only
  STOP is accepted");
* the movement keys are disabled and the motion stream does not send;
* STOP (Space / Esc) still goes out.

Nothing works around the guard.

## 4. Execution mode

Header badges from the backend:
* `MOCK` (mock feed) or `DRY RUN` (validated only);
* `TEST LATER` when teleop is implemented but not hardware-tested;
* `PHYSICAL DISABLED` whenever `physical_commands_enabled` is false, which is always today.

The keyboard card and pad never look "live robot" when commands are blocked.

## 5. Booster

Unchanged concepts and commands:
* W/S forward/backward, A/D lateral, Q/E rotation, Space/Esc STOP, Z deadman (hold), Shift ×2,
  C ×0.5, X execute request (intent only), R reset, F1–F3 presets, H help;
* 10 Hz `cmd_vel` while active, deadman refresh 300 ms, one zero command on release, STOP on
  leaving while active;
* the teleop path status panel (valid, deadman, execute, watchdog, stop required, dry-run only,
  reason).

The same legacy endpoints are called.

## 6. Unitree

Integration pending, with no dashboard command path:
* the availability shows **Integration pending** with the reason;
* a "Teleop is not available for Unitree R1" panel says that no drive controls are shown and
  keyboard input sends nothing;
* the keyboard card shows "Keyboard control unavailable"; Deadman is Unavailable; the header
  shows `PHYSICAL DISABLED`.

There is no pad, no command card, no button and no Unitree action (ZeroTorque, Damp, StandToLie,
arm) anywhere. The keyboard hook is disabled (`enabled: false`): keys are ignored, nothing is sent,
not even STOP (there is no path to stop). A Booster snapshot in the store is never shown for Unitree.

## 7. Control pad and keyboard legend

* The pad is a legend of `<kbd>` key caps, not buttons. There are no new clickable motion controls.
* Keys, captions and axes come from `MOTION_KEYS`, `MOTION_LABELS`, `MOTION_AXIS` and
  `KEY_LEGEND`. A test checks that the legend covers every key the reducer handles. F4 (custom
  preset) is handled but not advertised: it is not configurable.
* An axis whose backend limit is 0 is shown "not supported" and its keys are disabled
  (configuration-driven; Booster supports all three).
* Disabled state: when the keyboard is blocked or unavailable the keys are dimmed. The panel
  badge says Active / Blocked / Unavailable with the reason in its tooltip.

## 8. Keyboard safety (UI gating only)

`useKeyboardTeleop({ enabled, commandBlock })`. Each rule below only removes requests:

* `enabled = availability.hasPath`. When false: no key handling and no sending, STOP included.
* `commandBlock` (the backend's refusal reason while it refuses motion) blocks motion, deadman
  and execute requests through `sendBlockReason`. STOP is still sent.
* `effectsToSend` (pure, tested): while externally blocked, a deadman press and an execute
  toggle are not published; STOP and a deadman release are. The local STOP latch and focus do
  not count as external blocks, so the Z press that clears a latch still publishes immediately.

Backend lease, watchdog, the Stage 05 target guard and the Stage 10 runtime guard are unchanged.

## 9. Deadman

`DeadmanIndicator`, never activated by the page:

| State | When |
|---|---|
| Active | Z held |
| Inactive | Z not held ("Hold Z to enable motion") |
| Required | STOP latched ("press Z again to resume") |
| Disabled | sending blocked (reason) |
| Unavailable | no teleop path |

Each state also says what the robot's teleop path reports (ON / OFF / not reported).

## 10. STOP

"STOP (all motion)" on the Space key cap and in the help. Esc: "STOP, same as Space". It is a
motion stop through the existing `/stop` request (zero velocity, deadman and execute released). It
is not an emergency stop and is not called one (test). G29 stays with Stage 43.

## 11. Current command

`CurrentCommandCard`:
* **Requested by keyboard:** vx, vy, vyaw with bars and limits. This is the operator's input, zero
  while no key is held.
* **Reported by the teleop path:** the command the robot's teleop path last accepted
  (`snapshot.teleop.command`), its verdict (Accepted / Not accepted / Stale / No data), its
  decision reason and the status age. Without data it says "No command data from the robot's
  teleop path". There are no invented zeros.
* **Footer:** preset (×factor), execution mode, last sent time, and the block reason.

There is no request id: the keyboard does not send one.

## 12. Speed and limits

"Speed limits" lists linear X, linear Y and angular Z from the backend configuration (snapshot
limits, then `/api/config`), plus the command watchdog. It is display only. The presets are local
velocity choices; requests are always clamped to the limits in the browser, and the robot's
teleop path re-validates. Nothing can widen a limit.

## 13. Camera

`CameraPanel` with explicit states (`LIVE`, `LOADING`, `STALE`, `OFFLINE`, `UNAVAILABLE`,
`NO_SOURCE`). Only `NO_SOURCE` occurs: "No camera stream in the dashboard yet · Planned with the
Perception module". There is no fake feed and no new video transport. Slot names come from
`robotCameras(robot_id)`: Booster has the head and waist stereo cameras.

## 14. Issues

The "Attention" panel appears only when needed. It shows the active robot's Stage 11 issues: all
warnings and errors, plus notes about commands, the runtime and the dashboard (simulated data,
integration pending, interface missing). It uses the shared `IssueList`. A delayed status freezes
the panel with the reason. No raw exceptions reach issues (Stage 11).

## 15. Loading, error and empty states

| Situation | Shown |
|---|---|
| registry loading / error | "Loading robots…" / "Active robot unknown" |
| no health yet | availability Unknown + "Loading teleop status…" (keyboard off) |
| health read failed | "Teleop status unavailable: <error>. Retrying." |
| no teleop path | the unavailable panel with the reason |
| no teleop status in telemetry | "No teleop path status" with the reason |
| link down | keyboard card "Backend link not live" |

## 16. Visual rules and accessibility

* Stage 02 tokens only (design guard passes); tones via the shared badges. Offline is neutral and
  Error is red (test).
* Every state has text. The availability bar has `aria-label` and a `role="status"` reason. Key
  groups have `aria-label`s. Key caps are `<kbd>`. Disabled keys are dimmed and the panel badge
  says why. The keyboard card is `aria-live="polite"`. Preset buttons keep `aria-pressed` and
  real `disabled`.
* No new focus traps; the global focus ring is unchanged.

## 17. Remaining gaps

| Id | Gap |
|---|---|
| G43 (new) | The keyboard still calls the legacy `/api/teleop/*` routes (feed robot implicit); moving to `/api/robots/{id}/teleop/*` is backend bridging (Stage 14) |
| G44 (new) | No clickable STOP button on Teleop (keyboard Space/Esc only, as before); a pointer STOP is a command-protection decision (Stage 43) |
| G42 | Visual validation still not performed (no browser): 1920/1440/1366/1024 px and both themes unverified on screen |
| G6 / G41 | Teleop path status and reported command still read the Booster-shaped snapshot (`snapshot.teleop`) |
| G37 | Unitree has no dashboard teleop path |

## 18. Stage 14 entry criteria

* Green baseline (below). The Unitree project is unchanged.
* Stage 14 (teleop backend bridge) can:
  * switch the keyboard to the robot-scoped routes;
  * add a Unitree teleop path behind its adapter (high-level only, through `R1CommandManager`);
  * keep the Stage 10 guard.
* The UI already reacts to `commands_enabled`, `command_block_reason`, `execution_mode`, the
  teleop capability support and its availability without change.

## Tests and results

`pages/TeleopPage.test.tsx` (18):
* robot-neutral header naming the active robot;
* Booster available;
* mock and dry-run never live;
* commands disabled with the backend reason and a blocked pad;
* connecting: STOP only, STOP key not disabled;
* stale and offline (offline not error);
* Unitree integration pending;
* Unitree never gets controls;
* pad labels from the mapping;
* an unsupported axis;
* the deadman indicator;
* no E-STOP;
* request versus reported command;
* empty command state;
* speed limits;
* no fake camera;
* loading and error states;
* link-down reason.

`utils/teleopAvailability.test.ts` (10): availability order and flags, the connecting STOP-only
rule, offline versus error, runtime down, Unitree, unsupported and test later, no or old status,
execution badges, the deadman states.

`utils/keyboardTeleop.test.ts` (+5): the legend equals the handled keys, no emergency wording,
a disabled keyboard sends nothing, blocked gating, the backend command block.

`pages/robotIsolation.test.tsx`: Teleop for another robot shows its unavailable state and none of
Booster's data.

Break checks:
* giving the integration-pending robot a teleop path fails 4 tests;
* letting blocked effects through fails the gating test.

| Command | Result |
|---|---|
| backend `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest` | 295 passed (no backend change) |
| `pyflakes app tests` | clean |
| frontend `vitest run` | **203 passed** (28 files) |
| `tsc -b` | clean |
| `npm run build` | success |
| `git -C ~/robot_project/unitree_r1 status --short` | empty (HEAD `c9479a5`) |
| visual validation | **not performed** (no browser available) |
