# Shared dashboard — Stage 05.01: robot-scoped data audit

| | |
|---|---|
| Purpose | Inventory every robot-specific data path before Stage 05 changes behaviour |
| Audited tree | `feature/shared-dashboard` at `747a98d` (Stage 04) |
| Production changes | none (this document only) |
| Outcome | implemented in Stage 05.02–05.08: see [stage05_robot_scoped_data_identity.md](stage05_robot_scoped_data_identity.md) |
| Baseline | backend pytest **102 passed** · frontend vitest **113 passed (21 files)** · `npm run typecheck` clean · `npm run build` OK |

Terms used below:

* **source robot** = the robot whose data a payload contains (who produced it);
* **active robot** = `registry.active()`, the robot the user selected (Stage 04).

They are different things. A payload's `robot_id` must always be the source robot.

## 1. Key findings

1. **One feed, one robot.** All live robot data comes from a single `TelemetryFeed`, chosen at
   startup (`services/container.py`): either `RosManager` (ROS 2) or `MockFeed`. Both are Booster
   T2 feeds. Nothing in `services/`, `api/` or `websocket/` reads `registry.active()`. The active
   robot therefore changes **nothing** about what data is served.
2. **No payload carries `robot_id`.** That includes `DashboardSnapshot` (`/api/status` and every
   WebSocket `snapshot`). Robot identity reaches the browser only as the display string
   `/api/config` → `identity.robot_model = "Booster T2"`, which is hard-coded in `api/config.py`
   (gap G22).
3. **`/api/telemetry` does not exist.** Live telemetry is `GET /api/status` and the
   `/ws/telemetry` `snapshot` message. There are **no separate sensors, safety, perception,
   navigation or manipulation endpoints**. Those pages derive everything from the snapshot, or
   show static or placeholder content.
4. **Commands are not robot-targeted.** The teleop POSTs and the motion request POST carry no
   robot id. They go to the Booster feed whatever robot is active. Today that is harmless because
   only Booster is selectable. Once a second robot becomes selectable, a `cmd-vel` sent "for"
   that robot would still reach Booster's ROS teleop topics. This must be closed before any
   non-Booster robot is selectable (§7, step 05.05).
5. **A mismatch cannot happen yet.** The registry accepts only Booster. Stage 05 makes the
   contract safe *before* Stage 09 makes R1 selectable.
6. **Caches hold data across a robot switch.** On both sides, some state accumulates over time
   (history, trail, motion log, subtitles, held sensor values). After a switch it would show the
   previous robot's data unless it is tagged or reset (§5).

## 2. Endpoint and data-source inventory

`RS` = robot-specific. "Producer today" is always the Booster T2 feed (mock or ROS) unless noted.

| # | Endpoint / source | Backend implementation | Frontend consumer | RS? | Has `robot_id`? | Producer today | Booster-specific source? | Active robot affects it? | Mismatch possible now? | Stage 05 change |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `GET /api/status` → `DashboardSnapshot` | `api/status.py` → `StatusService.snapshot()` (`services/status_service.py`) from `feed.cache` via `translator.py`, `robot_translator.py` | `SettingsPanels` (`api.status()`, one call) | yes | no | Booster T2 | yes: Section 34/35 bridge topics, `booster_interface` topics | no | no (only Booster selectable) | add top-level `robot_id` (source) (05.02) |
| 2 | WS `/ws/telemetry` `snapshot` | `websocket/telemetry.py` ← `TelemetryHub` (`services/telemetry_hub.py`, keeps `latest`) | `telemetrySocket.ts` → `telemetryStore.setSnapshot` → `useLiveView`, `useSensorView`, history, odometry trail, almost every panel | yes | no | Booster T2 | yes | no | no | same model as #1, so it gets `robot_id` with #1 (05.02) |
| 3 | WS `hello` `{schema_version, source}` | `websocket/telemetry.py` | `telemetrySocket.ts` (schema check) | describes the feed | no | Booster feed | — | no | no | add the feed's `robot_id` (05.02); bump `SCHEMA_VERSION` when the frontend starts requiring it (05.04) |
| 4 | WS `logs` / `GET /api/logs` → `LogEntry[]` | `LogService` (`services/log_service.py`), `api/logs.py` | `telemetryStore.logs`, `RecentLogsPanel` (Overview) | **global** (dashboard event log) | no | dashboard (some entries are about Booster teleop/motions) | no | no | n/a | none now. Optional per-entry `robot_id` in Stage 36 (Logs) |
| 5 | `GET /api/capabilities` → `CapabilityStatus[]` | `api/status.py` (= `snapshot().capabilities`) | none (frontend uses the snapshot copy) | yes | no | Booster T2 (bridge capabilities topic) | yes | no | no | add `robot_id` per item, additive for a list (05.03) |
| 6 | `GET /api/config` → `DashboardConfig` | `api/config.py` | `useTelemetryConnection` → `telemetryStore.config`; Sidebar (version/mode), `SettingsPanels`, `useKeyboardTeleop` (limits), `DashboardLayout` mismatch banner (G22) | **mixed**: dashboard settings (global) + Booster feed config (identity, topics, limits, teleop defaults, stale thresholds) | no | static + Booster | yes (identity hard-coded "Booster T2") | no | no | add `robot_id` = the robot the configured feed serves (05.03). The banner switches to snapshot `robot_id` (05.04) |
| 7 | `GET /api/health` → `HealthResponse` | `api/health.py` | not used by the UI (scripts / manual) | **global** (backend liveness); `mode` and `ros_link` describe the feed | no | backend | partly (`ros_link`) | no | n/a | none. Keep global |
| 8 | `GET /api/teleop/status` → `TeleopStatus` | `api/teleop.py` (= `snapshot().teleop`) | none in UI (snapshot copy used) | yes | no | Booster T2 (Section 35 teleop core) | yes | no | no | add `robot_id` (05.03) |
| 9 | `POST /api/teleop/{deadman, execute-request, cmd-vel, stop}` → `CommandResult` | `api/teleop.py` → `TeleopService` → `feed.publish_*` → `TeleopBridge` (ROS) | `useKeyboardTeleop`, `NavPanels` (STOP) | yes (command) | no (neither request nor response) | goes to Booster | yes | **no** (never checks the active robot) | not yet; becomes a hazard once a 2nd robot is selectable | response: add `robot_id` of the target (05.03). Request validation against the active robot: 05.05 (§7) |
| 10 | `GET /api/motions/catalog` → `MotionCatalogResponse` | `api/motions.py` → `MotionService.catalog()` ← `catalog/motion_catalog.py` (T2 SDK catalog) + live state | `useMotions` → Motions page, Manipulation end-effector panel | yes | no | Booster T2 (static T2 catalog + snapshot state) | yes | no | no | add `robot_id` (05.03) |
| 11 | `POST /api/motions/{id}/request` → `MotionRequestRecord` | `MotionService.request()` (dry-run only) | `useMotions.dryRun` | yes (dry-run command) | no | Booster T2 | yes | no | not yet | add `robot_id` to the record (05.03); validate the request against the active robot in 05.05 |
| 12 | `GET /api/motions/log` → `MotionRequestRecord[]` | `MotionService.log()` (in-memory deque) | `useMotions` (polls 5 s) → ActionLogPanel, Manipulation history | yes | no | Booster T2 records | yes | no | after a switch, old Booster records would show under the new robot | `robot_id` per record (05.03); frontend filters by the active robot (05.04) |
| 13 | `GET /api/ai/state` → `AiState` | `api/ai.py` ← `feed.subtitles` (`SubtitleLog`, `/ai_subtitle`) | `useAiState` (polls 1 s) → AI page | yes | no | Booster T2 (robot AI service) | yes | no | after a switch, Booster conversation would show | add `robot_id` (05.03) |
| 14 | `GET /api/robots`, `GET /api/robots/active`, `POST /api/robots/active/{id}` | `api/robots.py`, `robots/registry.py` | `robotStore` (Stage 04) | **global** (registry); identity is the payload itself | n/a (each descriptor has `id`) | registry | no | — | — | none |
| 15 | Frontend static assets: T2 renders (`assets/booster_t2*.png`, `t2_arm_*.png`, `poses/`), `utils/motionPoses.ts` | build-time (`scripts/render_t2_*.py`) | Overview identity, Motions model, Manipulation | yes (T2 images) | n/a | Booster T2 | yes | no | — | none in Stage 05; per-robot assets in page stages (G14) |
| 16 | Test fixtures `frontend/src/test/fixtures/snapshot_*.json`, `motion_catalog.json`, `motion_record_damping.json` | captured from a Booster backend | page tests | yes | no | Booster T2 | yes | — | — | regenerate or extend with `robot_id` when the models change (05.02–05.04) |

Not present (asked for, verified absent): a `/api/telemetry` endpoint; sensor, safety,
perception, navigation, manipulation and replay endpoints; snapshot files written or read by the
backend. The backend persists nothing; snapshots are rebuilt every tick from `TopicCache`.

### 2.1 Backend data sources (below the endpoints)

| Source | File | Robot | Feeds |
|---|---|---|---|
| `RosManager` + `StatusBridge` (`/booster_t2/bridge/status`, `/booster_t2/bridge/capabilities`, `/booster_t2/teleop/status`) | `ros/ros_manager.py`, `ros/status_bridge.py` | Booster T2 | #1, #2, #5, #8 |
| `RobotStateBridge` (`/low_state`, `/robot_states`, `/odometer_state`, `/fall_down`; `booster_interface`) | `ros/robot_state_bridge.py`, `ros/robot_msg_convert.py` (`T2_JOINT_NAMES`) | Booster T2 | `snapshot.robot_state` |
| `SubtitleLog` (`/ai_subtitle`) | `services/subtitle_log.py` | Booster T2 | #13 |
| `TeleopBridge` (publishes Twist/Bool) | `ros/teleop_bridge.py` | Booster T2 | #9 (command path) |
| `MockFeed` (simulated bridge JSON, same translator) | `services/mock_feed.py` | simulates Booster T2 | all of the above in mock mode |
| T2 motion catalog | `catalog/motion_catalog.py` | Booster T2 | #10–#12 |
| `UnitreeR1Adapter` | `robots/unitree_r1.py` | Unitree R1 | **nothing**: no data path; runtime never loaded (G1) |
| Other DDS / vendor | — | — | none in the dashboard process |

## 3. Frontend consumer inventory

| Consumer | Reads | Robot assumption |
|---|---|---|
| `services/telemetrySocket.ts` | WS `hello`, `snapshot`, `logs` | accepts any snapshot; checks `schema_version` only |
| `stores/telemetryStore.ts` | `snapshot`, `config`, `logs`, `history`, odometry `trail` | one robot; history and trail accumulate since page load |
| `stores/telemetryHistory.ts`, `stores/odometryTrail.ts` | samples from snapshots | no robot tag; would mix robots after a switch |
| `hooks/useLiveView.ts` | snapshot + freshness → `frozen` reason | treats every snapshot as the robot's |
| `hooks/useSensorView.ts` | `snapshot.robot_state` (+ held values when paused) | held values survive a switch |
| `hooks/useTelemetryConnection.ts` | `api.config()` once | identity from config (Booster) |
| `hooks/useKeyboardTeleop.ts` | `snapshot.teleop`, `snapshot.limits`, `config`; POSTs teleop | commands go to whichever robot the backend feeds |
| `hooks/useMotions.ts` | catalog, log (poll 5 s), dry-run POST | local `useState`; not reset on a switch |
| `hooks/useAiState.ts` | `/api/ai/state` (poll 1 s) | local `useState`; not reset on a switch |
| `stores/robotStore.ts` | registry (Stage 04) | the source of the active robot |
| `layouts/TopStatusBar.tsx` | `snapshot.connections`, `robot`, `teleop`, `robot_state` topics, `alerts`, `source` | Booster/ROS indicators; `robotModeTone` uses Booster `RobotMode` names |
| `layouts/DashboardLayout.tsx` | `robotStore.active` vs `config.identity.robot_model` | G22 banner (string comparison of names) |
| Overview panels | `robot`, `bridge`, `robot_state`, `capabilities`, `health`, `limits`, `source` | `RobotIdentityPanel` / `RobotStatusPanel` say Booster T2, show the T2 image, use `fallTone` (Booster `FallDownState`) |
| Teleop panels | `snapshot.teleop`, `limits` | Section 35 teleop core |
| Motions | catalog, log, `robot_state` | T2 catalog, T2 pose images, "Booster T2 built-in controllers" |
| Sensors | `robot_state` (IMU, joints, motors, topics) | Booster topic names, T2 joint layout, "No battery topic in booster_interface" |
| Perception | static placeholders (`perceptionStatus.ts`) | mentions Booster cameras |
| Navigation | `robot_state.odometry`, `limits`, trail; STOP POST | `/odometer_state` |
| Manipulation | `robot_state.joints` (T2 arm indices), motion dry-runs | `JointIndexWith7DofArm`, T2 images |
| AI | `/api/ai/state` | Booster AI service text |
| Settings | `config`, one `api.status()` | Booster identity, topics, SDK |

Files with Booster-specific strings or logic (non-test), by count: `ManipPanels.tsx` 9,
`RobotModelPanel.tsx` 6, `SettingsPanels.tsx` 5, `MotionsPage.tsx` 4, `TemperaturePanel.tsx` 3,
`BatteryPanel.tsx` 3, `RobotIdentityPanel.tsx` 3, `MotionCatalogPanel.tsx` 3, `utils/status.ts` 2
(`robotModeTone`, `fallTone`), `motionPoses.ts` 2, `types/api.ts` 2, `ManipulationPage.tsx` 2,
`JointStatesPanel.tsx` 2, `perceptionStatus.ts` 2, `RobotStatusPanel.tsx` 2, `ActionCard.tsx` 2,
and one each in `odometryTrail.ts`, `SensorsPage.tsx`, `NavigationPage.tsx`, `AiPage.tsx`,
`TopStatusBar.tsx`, `ImuPanel.tsx`, `OdometryMapPanel.tsx`, `NavPanels.tsx`, `AiPanels.tsx`,
`routes.tsx`. These are page-content assumptions (Stage 01 G14). Stage 05 does not rewrite
them. It makes sure they are only rendered when the data really is Booster's.

## 4. Robot identity matrix

| Payload | Classification | Should carry `robot_id`? | Where identity is set |
|---|---|---|---|
| `DashboardSnapshot` (REST + WS) | robot-specific | **yes**, top level | feed (`TelemetryFeed.robot_id`) via `StatusService` |
| WS `hello` | feed descriptor | **yes** (feed robot) | feed |
| `CapabilityStatus[]` (`/api/capabilities`) | robot-specific list | **yes**, per item | snapshot |
| `TeleopStatus` (`/api/teleop/status`) | robot-specific | **yes** | snapshot |
| `CommandResult` (teleop POSTs) | robot-specific command result | **yes** (target robot) | `TeleopService` ← feed |
| `MotionCatalogResponse` | robot-specific | **yes** | `MotionService` ← feed / catalog owner |
| `MotionRequestRecord` (POST + log) | robot-specific | **yes**, per record | `MotionService` ← feed |
| `AiState` | robot-specific | **yes** | feed (`subtitles` belong to the feed robot) |
| `DashboardConfig` | mixed | **yes**, meaning "robot of the configured feed"; the global fields stay as they are | `api/config.py` ← feed |
| `HealthResponse` | global | **no** | — |
| `LogEntry` / WS `logs` | global event log | **no** (optional per-entry tag later) | — |
| `RobotDescriptor`, `ActiveRobotResponse` | registry | no extra field (`id` is the identity) | registry |

## 5. Caches that can go stale after a robot switch

| Cache | Side | Content | Risk after switch | Proposed handling |
|---|---|---|---|---|
| `TelemetryHub.latest` | backend | last snapshot, sent first to new WS clients | none once it carries the source `robot_id` (it stays truthful) | label only |
| `MotionService` request log | backend | Booster dry-run records | shown as the new robot's history | `robot_id` per record; frontend filters |
| `SubtitleLog` | backend | Booster conversation | shown on the new robot's AI page | `AiState.robot_id`; frontend gates |
| `LogService` | backend | global events | none (global) | — |
| `telemetryStore.snapshot` | frontend | last snapshot | rendered as the new robot until the next one arrives | gate on `snapshot.robot_id === active.id` |
| `telemetryStore.history` | frontend | chart samples since load | mixed robots in one chart | reset on active-robot change (or tag samples) |
| `telemetryStore.trail` | frontend | odometry trail | mixed robots on the map | reset on active-robot change |
| `useSensorView` held values | frontend | paused readings | shown after a switch | drop on active-robot change |
| `useMotions` catalog / log | frontend | T2 catalog, Booster log | wrong catalog for the new robot | refetch on change + check `robot_id` |
| `useAiState` | frontend | Booster subtitles | wrong conversation | refetch on change + check `robot_id` |
| `useKeyboardTeleop` limits | frontend | Booster limits from snapshot/config | wrong limits | gate with the snapshot identity |

No `localStorage` holds robot data (only theme and sidebar state).

## 6. Proposed normalized robot-scoped response contract

**Additive field, no envelope.** Every robot-specific payload gets a required top-level field:

```json
{
  "robot_id": "booster_t2",
  "...existing fields unchanged...": "..."
}
```

* For lists of robot-specific items (`/api/capabilities`, `/api/motions/log`), each item gets
  `robot_id`. This avoids changing a list into an envelope, which would break existing consumers.
* No `{robot_id, timestamp, data}` envelope. Every robot-specific payload is already an object
  (or a list of objects) with its own timestamps, so an envelope would only add breakage.

Rules:

1. **`robot_id` is the source robot.** It is set where the data is produced: the feed
   (`TelemetryFeed.robot_id`, `"booster_t2"` for both `RosManager` and `MockFeed`), the catalog
   owner, the service that forwards a command. It is **never** copied from `registry.active()`
   or from the request.
2. **Required, no default.** `robot_id: RobotId` with no default in the Pydantic models. A
   producer that cannot state its identity fails when the model is built (an error), instead of
   serialising a guess.
3. **`source` stays separate.** `source` (`MOCK` / `ROS`, later `REPLAY`) says *how* the data was
   produced; `robot_id` says *which robot*. Mock data simulating a Booster is
   `robot_id: "booster_t2", source: "MOCK"`.
4. **Global payloads stay unlabelled.** That covers health, logs and the registry.
5. **The frontend only renders when identities match.** It renders robot-specific data only when
   `payload.robot_id === useRobotStore.active.id`. Otherwise it shows a mismatch state, never the
   data as if it belonged to the active robot.
6. **Commands state their target.** Command responses carry the target `robot_id`. From 05.05,
   requests are rejected (409) when the active robot is not the robot the command path serves.

## 7. Migration plan (Stage 05.02 onward)

| Step | Scope | Changes | Tests |
|---|---|---|---|
| **05.02** Telemetry snapshots | backend | `TelemetryFeed.robot_id` (protocol + `RosManager` + `MockFeed` + test fakes, all `"booster_t2"`). Required `DashboardSnapshot.robot_id`, set by `StatusService` from the feed. WS `hello` gains `robot_id`. Frontend `types/api.ts` + fixtures gain the field (type only, no behaviour) | snapshot has `booster_t2`; survives JSON round trip; selecting another robot (test registry) does not relabel; a feed without identity fails; Booster values unchanged; no SDK import |
| **05.03** API response identity | backend | `robot_id` on `TeleopStatus`, `CommandResult`, `MotionCatalogResponse`, `MotionRequestRecord`, `AiState`, `CapabilityStatus` items, `DashboardConfig`. Set from the feed or owner, never from the registry | per endpoint: `booster_t2`; global endpoints unchanged; additive-only schema check; no relabel after the active robot changes; unknown identity is explicit |
| **05.04** Frontend validation layer | frontend | one helper/hook (e.g. `useRobotScoped(payload)`) comparing `payload.robot_id` with `active.id`. `useLiveView` treats a mismatch like a frozen view with a "data belongs to X" reason. Reset history, trail and held sensor values on an active-robot change. `useMotions` / `useAiState` refetch and gate. Banner source moves from `config.identity` to snapshot `robot_id` (closes G22). Bump `SCHEMA_VERSION` to 2 once the frontend requires `robot_id` | mismatch is never rendered as active; match renders unchanged; caches reset on switch; banner from snapshot |
| **05.05** Command identity guard (**needs your approval**: touches the command path) | backend | robot-specific POSTs (teleop, motion request) return 409 when `registry.active().id != feed.robot_id`. Optionally the request names its target `robot_id` | Booster flow unchanged; rejected when active ≠ feed robot; no publish happens on rejection |
| Later | — | page content per robot (G14), per-robot assets, robot-aware Settings (Stage 39), log entry tags (Stage 36), replay identity (Stage 37) | — |

Notes for the next steps:

* 05.02 and 05.03 are additive. Booster behaviour and values do not change. The only visible
  difference is the new field.
* After 05.04, a backend without `robot_id` (older build) is treated as unknown identity, so
  nothing robot-specific renders. That is the safe failure. Front and back ship together from
  this repo, so no compatibility shim is needed.
* Until 05.05 (or an equivalent guard), **no stage may make a second robot selectable**, because
  commands would still reach Booster. Stage 09 depends on it.

## 8. Gaps found

| Id | Gap | Resolve in |
|---|---|---|
| G6 | No `robot_id` on telemetry snapshots (confirmed; also on every other robot-specific payload, §4) | 05.02 / 05.03 |
| G22 | Mismatch banner relies on the hard-coded `config.identity.robot_model` | 05.04 |
| G23 | Commands (teleop POSTs, motion request) do not check the active robot; they always reach the Booster feed | 05.05 (before any second robot is selectable) |
| G24 | Frontend caches (history, trail, held sensor values, motions/AI hook state) survive an active-robot change | 05.04 |
| G25 | `/api/config` mixes global dashboard settings with Booster feed configuration in one payload | 05.03 (label), Stage 39 (split per robot) |
| G26 | Test fixtures are Booster-only, captured without `robot_id` | 05.02–05.04 |
