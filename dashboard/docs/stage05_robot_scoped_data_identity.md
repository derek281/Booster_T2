Written for: reviewer; this document is the handoff for whoever builds Stage 06.

# Shared dashboard — Stage 05: robot-scoped page data and telemetry identity

## 1. Result: PASS

| Substage | Result |
|---|---|
| 05.01 Robot-scoped telemetry contract audit ([audit](stage05_01_robot_scoped_data_audit.md)) | PASS |
| 05.02 Snapshot + WebSocket robot identity | PASS |
| 05.03 Robot-specific REST payload identity | PASS |
| 05.04 Frontend identity + cache isolation | PASS |
| 05.05 Command target isolation guard | PASS |
| 05.06 Robot-specific page integration | PASS |
| 05.07 Multi-robot isolation / regression tests | PASS |
| 05.08 Final qualification and handoff | PASS |
| **Stage 05** | **PASS** |

Not committed: waiting for reviewer approval.

## 2. Goal

Every robot-specific payload says which robot **produced** it. The frontend never renders one
robot's data as another's. No command for one robot can reach another.

```
payload.robot_id   = robot that produced the data   (data identity)
active_robot_id    = robot the user selected         (selection identity)
```

These are different. The backend never copies the second into the first.

## 3. Baseline (Stage 05.01, at `747a98d`)

backend pytest **102 passed** · frontend vitest **113 passed (21 files)** · typecheck clean · build OK.

## 4. Architecture before Stage 05

* One Booster feed (`RosManager` or `MockFeed`). No payload carried `robot_id`. Robot identity
  reached the browser only as the hard-coded `/api/config` string "Booster T2".
* Teleop and motion POSTs went to the Booster feed whatever robot was active (G23).
* Frontend caches (history, trail, held sensor values, motion and AI hook state) kept their data
  across a robot switch (G24).
* The Stage 04 banner compared display names using `/api/config` (G22).

## 5. Final robot identity architecture

```
TelemetryFeed.robot_id ("booster_t2", declared by RosManager / MockFeed)
   │  source_robot_id(): validates it, raises RobotIdentityError if missing or unknown
   ├─ StatusService.robot_id ─▶ DashboardSnapshot.robot_id ─▶ GET /api/status, WS snapshot
   │                         ─▶ WS hello.robot_id, /api/teleop/status, /api/capabilities[],
   │                            /api/ai/state, /api/config.feed_robot_id
   ├─ TeleopService.robot_id ─▶ CommandResult.robot_id (command target of the teleop path)
   └─ MotionService.robot_id = CATALOG_ROBOT_ID (checked == feed robot at startup)
                              ─▶ MotionCatalogResponse.robot_id, MotionRequestRecord.robot_id

registry.active() ── used ONLY by command_guard.ensure_command_target() (409 on mismatch)

Browser: useRobotStore.active.id ─┐
         payload.robot_id ────────┴─▶ validateRobotIdentity() → MATCH | MISMATCH |
                                      MISSING_IDENTITY | NO_ACTIVE_ROBOT → render only on MATCH
```

New backend modules:
* `app/robots/identity.py`: `KNOWN_ROBOT_IDS`, `source_robot_id()`, `RobotIdentityError`.
* `app/services/command_guard.py`: `ensure_command_target()`, `CommandTargetMismatch`,
  `MISMATCH_CODE`.

New frontend modules:
* `utils/robotIdentity.ts`: `validateRobotIdentity`, `scopedToActiveRobot`, `robotNameLookup`.
* `hooks/useRobotIdentity.ts`: `useActiveRobotId`, `useRobotIdentity`, `useRobotConfig`.

## 6. Live snapshot

`DashboardSnapshot.robot_id: RobotId` is required, with no default. `StatusService` takes it from
the feed when it is constructed, so a feed without identity fails at startup. `SCHEMA_VERSION`
went from 1 to 2. The change is additive: all other fields and values are unchanged (test
`test_snapshot_change_is_additive`).

## 7. WebSocket

`hello.data` is now `{schema_version: 2, source, robot_id}`. Every `snapshot` message is a
`DashboardSnapshot` and so carries `robot_id`. `logs` messages stay global. The frontend's
existing schema check flags an older backend.

## 8. REST identity

| Endpoint | Identity | Scope |
|---|---|---|
| `GET /api/status` | `robot_id` | robot |
| `GET /api/teleop/status` | `robot_id` (`TeleopStatusResponse`; the snapshot's nested block is unchanged) | robot |
| `GET /api/capabilities` | `robot_id` per item (`RobotCapabilityStatus`) | robot |
| `POST /api/teleop/*` | `CommandResult.robot_id` = command target | robot command |
| `GET /api/motions/catalog` | `robot_id` (catalog owner) | robot |
| `POST /api/motions/{id}/request`, `GET /api/motions/log` | `robot_id` per record | robot command / records |
| `GET /api/ai/state` | `robot_id` | robot |
| `GET /api/config` | `feed_robot_id` (§9) | mixed |
| `GET /api/health`, `GET /api/logs`, `/api/robots*` | none | global |

## 9. `/api/config` decision

**Option C:** keep the global fields and add explicit identity only for the robot-specific part.
`DashboardConfig.feed_robot_id` names the robot of the configured feed. The model docstring
lists the fields it scopes: `identity`, `topics`, `robot_topics`, `limits`, `teleop_defaults`,
`teleop_watchdog_ms`, `deadman_lease_ms`, `stale_thresholds_ms`, `robot_summary_hz`,
`execution`. There is deliberately **no** whole-object `robot_id`. That would claim the global
settings belong to Booster.

On the frontend, `useRobotConfig()` returns the config only when `feed_robot_id` is the active
robot. Global readers (Sidebar version and mode, Settings System and Network cards, config
export) use the raw config. Splitting the payload per robot is Stage 39 (G25).

## 10. Frontend identity validation

* One rule: `validateRobotIdentity(activeRobotId, payloadRobotId)`. It never rewrites a payload,
  never changes the active robot, and rejects a missing identity.
* `useLiveView()` is the hub for snapshot-driven UI. It returns `snapshot` only on MATCH.
  Otherwise it returns `snapshot: null`, `frozen` = the identity reason, and `identity`.
* The REST hooks `useMotions` and `useAiState` gate with the same helpers. Settings' "test link"
  checks the `/api/status` identity.
* Shell banner: compares `snapshot.robot_id` with the active robot. On MISMATCH: "Active robot is
  X, but the backend telemetry comes from Y. Its data is hidden and its commands are refused."
  On MISSING_IDENTITY: "Backend telemetry has no robot identity." There is **no `/api/config`
  fallback** (G22 closed).

## 11. Cache isolation

| Cache | Handling |
|---|---|
| `telemetryStore.history`, `odomTrail` | only snapshots matching the active robot append; reset by a `useRobotStore` subscription when the active id changes |
| `telemetryStore.snapshot` | kept raw (never relabelled), gated on read by `useLiveView` |
| `useSensorView` held values | tagged with the robot active when paused; dropped when it changes |
| `useMotions` catalog / log / last result | cleared and refetched on active change; rendered only on MATCH (log filtered per record) |
| `useAiState` | cleared and refetched on active change; rendered only on MATCH |
| backend motion log, AI subtitles | each record / state carries its source `robot_id`; the frontend filters. They are not deleted, because they truthfully belong to Booster |

Switch outcomes:
* **Successful switch** (the active id changes): the previous robot's data is invalidated.
* **Failed switch:** `active` is unchanged, so nothing resets (test `robotScopedCache.test.ts`).
* **Re-selecting the same robot:** not a switch.

## 12. Page integration

| Page | Data | Isolation |
|---|---|---|
| Overview, Teleop, Sensors, Navigation, Manipulation, Motions (robot state), top bar | snapshot | `useLiveView` gate |
| Overview identity card, Teleop limits/defaults | config | `useRobotConfig` |
| Motions, Manipulation (catalog, dry runs) | REST | `useMotions` gate |
| AI | REST | `useAiState` gate |
| Settings | config + one `/api/status` | robot cards via `useRobotConfig`, link test via `validateRobotIdentity`, global cards raw |
| Perception, Safety, Replay | placeholders / static | nothing robot-scoped to gate |
| Logs (Overview recent logs) | global | unchanged |

No component checks `activeRobot.id === "booster_t2"`. Booster-specific page content (G14) is
unchanged; it is now only shown with Booster data.

## 13. Command-target guard (G23)

* `ensure_command_target(registry, command_robot_id, command)` runs **in the backend services,
  first, before any side effect**. It covers `TeleopService.cmd_vel / deadman /
  execute_request / stop` and `MotionService.request` (dry-run and execute).
* On mismatch:
  * **Response:** HTTP 409 with
    `detail = {code: "ROBOT_COMMAND_TARGET_MISMATCH", message, active_robot_id, command_robot_id}`.
    The frontend's `apiClient` shows `message`.
  * **Side effects:** nothing is published; no motion is validated or recorded; the active robot
    is unchanged. A WARN log entry is the only effect.
* Not guarded on purpose: the backend deadman-lease release, a safety release that only ever sets
  deadman=false.
* The frontend also blocks keyboard teleop on an identity mismatch. The backend guard is the
  authority.
* Test mechanism: `conftest.FixedActiveRegistry` makes Unitree R1 "active" for the services only.
  The real registry still returns 409 for `POST /api/robots/active/unitree_r1`.

## 14. Booster T2 behaviour

Unchanged while Booster is active. All values, existing fields, teleop forwarding, dry runs,
limits and STOP behave as before. The only change is the additive identity fields
(`test_booster_teleop_unchanged_when_booster_is_active`, `…motion_dry_run_unchanged…`, and all
pre-existing page tests).

## 15. Unitree R1 behaviour

Still `integration_pending` and not selectable (Stage 04 rule untouched). No data path and no
command path. G1 is still open (Stage 09).

## 16. Runtime isolation

Listing, selection, identity reads and rejected commands never load `unitree_r1.robot`,
`unitree_sdk2py` or any `booster_robotics_sdk*` module. The R1 adapter's runtime stays unloaded,
with command execution disabled. Tests: `test_robot_selection`, `test_robot_identity`,
`test_command_target_guard`.

## 17. Command ownership isolation

Selection is still metadata. It does not start a runtime, grant command authority or retarget
commands. The command path's robot is fixed by its owner (the feed / catalog), and the guard only
*refuses*.

## 18. Tests added

Backend:

| File | Tests | What it covers |
|---|---|---|
| `tests/test_robot_identity.py` | 14 | snapshot / WS / REST identity, additive schema, serialization, no relabel under mismatch, missing/unknown identity fails, global payloads unlabelled, config scope, no SDK import |
| `tests/test_command_target_guard.py` | 12 | Booster flow unchanged; 4 teleop commands + motion (dry-run and execute) → 409 with zero publish/record; logged; real registry untouched; service-level guard; lease release not blocked; no runtime/SDK |
| `tests/test_identity_contract.py` | 4 | OpenAPI route inventory; every non-global route requires `robot_id` (config: `feed_robot_id`); every robot POST is guarded (a new POST fails until classified); AST: no `robot_id` from `.active` |
| `tests/conftest.py` | — | `FakeRosFeed.robot_id`, `FixedActiveRegistry`, `mismatch_feed` / `mismatch_client` fixtures |

Frontend:

| File | Tests | What it covers |
|---|---|---|
| `utils/robotIdentity.test.ts` | 6 | 4 states, never rewrites, `scopedToActiveRobot` |
| `stores/robotScopedCache.test.ts` | 4 | history only for active robot; successful switch resets; failed switch keeps; same-robot select is no switch |
| `pages/robotIsolation.test.tsx` | 16 | Overview / Sensors / Navigation show Booster data only on MATCH; hidden on mismatch, missing identity, no active robot; Teleop refusal reason; identity card; Settings robot vs global |
| `architecture.test.ts` | 8 | no SDK/ROS imports; one active-robot store; fetch only in apiClient, WebSocket only in telemetrySocket; no reload; localStorage only theme/sidebar; no `robot_id` from active; raw snapshot / config only via gates; REST robot data fetchers use the identity helpers |
| `layouts/Shell.test.tsx` | +2, 1 rewritten | banner from `snapshot.robot_id`; no config fallback; missing identity banner |
| `test/setup.ts`, `test/fixtures/config.ts` | — | default registry state (Booster active, as after startup); shared full config fixture; fixtures gained `robot_id` |

## 19. Test results

| Command | Result |
|---|---|
| backend `pytest` (full) | **132 passed** (102 + 30) |
| backend identity / guard / selection / architecture subset | 41 passed |
| frontend `vitest run` | **149 passed, 25 files** (113 + 36) |
| `npm run typecheck` | clean |
| `npm run build` | success |

## 20. Files created

* `backend/app/robots/identity.py`
* `backend/app/services/command_guard.py`
* `backend/tests/test_robot_identity.py`
* `backend/tests/test_command_target_guard.py`
* `backend/tests/test_identity_contract.py`
* `frontend/src/utils/robotIdentity.ts`
* `frontend/src/utils/robotIdentity.test.ts`
* `frontend/src/hooks/useRobotIdentity.ts`
* `frontend/src/stores/robotScopedCache.test.ts`
* `frontend/src/pages/robotIsolation.test.tsx`
* `frontend/src/architecture.test.ts`
* `frontend/src/test/fixtures/config.ts`
* `docs/stage05_01_robot_scoped_data_audit.md`
* `docs/stage05_robot_scoped_data_identity.md`

## 21. Files modified

* **Backend app:**
  * `api/{ai,config,motions,status,teleop}.py`
  * `catalog/motion_catalog.py`
  * `main.py`
  * `models/{ai,api,motions,status}.py`
  * `robots/booster_t2.py`
  * `ros/ros_manager.py`
  * `services/{container,feed,mock_feed,motion_service,status_service,teleop_service}.py`
  * `websocket/telemetry.py`
* **Backend tests:** `tests/conftest.py`.
* **Frontend source:**
  * `components/overview/RobotIdentityPanel.tsx`
  * `components/settings/SettingsPanels.tsx`
  * `hooks/{useAiState,useKeyboardTeleop,useLiveView,useMotions,useSensorView}.ts`
  * `layouts/DashboardLayout.tsx`
  * `pages/{SettingsPage,TeleopPage}.tsx`
  * `services/apiClient.ts`
  * `stores/telemetryStore.ts`
  * `types/{ai,api,motions}.ts`
* **Frontend tests:**
  * `layouts/Shell.test.tsx`
  * `pages/{AiPage,SettingsPage}.test.tsx`
  * `test/setup.ts`
  * fixtures `snapshot_{mock,ros_no_data,ros_robot}.json`, `motion_catalog.json`, `motion_record_damping.json`
* **Docs:**
  * `README.md` (test counts)
  * `docs/stage01_dashboard_architecture.md` (gap table)
  * `docs/stage04_multi_robot_selector.md` (§9 note)
  * `docs/stage05_01_robot_scoped_data_audit.md` (outcome link)

No files deleted. `~/robot_project/unitree_r1` untouched.

## 22. Gap status

| Id | Status |
|---|---|
| G6 | **FIXED** for identity: every robot-specific payload carries its source `robot_id`. The snapshot's Booster/ROS shape stays for Stage 06 |
| G22 | **FIXED**: banner uses `snapshot.robot_id`; no config fallback |
| G23 | **FIXED**: backend guard, 409, zero side effects, contract test for future POSTs |
| G24 | **FIXED** for every identified cache (§11) |
| G25 | **REDUCED**: robot scope labelled by `feed_robot_id`; per-robot split is Stage 39 |
| G26 | **FIXED**: fixtures carry `robot_id` |
| G21 | **OPEN** (active robot in backend memory; no cross-tab push) |
| G14 | **OPEN** (Booster-specific page content; now only shown with Booster data) |
| G1 | **OPEN** (Stage 09: R1 runtime constructor / `network_interface` / DDS) |
| G3, G4, G5 | **OPEN** (registry outside `Services` for selection; Booster services not behind `BoosterT2Adapter`; thin `RobotAdapter`): Stage 07/08. Stage 05 passes the registry into `Services` for the guard only |

## 23. Stage 06 readiness: READY

What Stage 06 (common backend API model) can rely on:
* `robot_id` on every robot-specific payload. Producers declare identity; `source_robot_id()`
  validates it.
* The route contract test fails on any new route without a scope decision.

What Stage 06 should do:
* Design the robot-neutral snapshot (Stage 01 §8) around the existing required `robot_id`, with
  Booster fields moving under `extensions.booster_t2`.
* Keep `source_robot_id()` as the only way a payload gets its identity. Add new robot-specific
  routes to `test_identity_contract.py`.
* Every new command POST must call `ensure_command_target` (the contract test enforces it).

Notes:
* **Switching away during Booster teleop.** If a second robot becomes selectable while Booster
  teleop is active, the frontend sends STOP after the switch, and the backend refuses it (409).
  Booster's deadman is then released by the backend lease within 1 s, and the teleop core
  watchdog also stops motion. Stage 10/43 should define "release the old robot's command session
  before switching".
* **Top bar during a mismatch.** It shows UNKNOWN for robot pills; the banner explains why.

## 24. `git status --short`

```
 M dashboard/README.md
 M dashboard/backend/app/api/ai.py
 M dashboard/backend/app/api/config.py
 M dashboard/backend/app/api/motions.py
 M dashboard/backend/app/api/status.py
 M dashboard/backend/app/api/teleop.py
 M dashboard/backend/app/catalog/motion_catalog.py
 M dashboard/backend/app/main.py
 M dashboard/backend/app/models/ai.py
 M dashboard/backend/app/models/api.py
 M dashboard/backend/app/models/motions.py
 M dashboard/backend/app/models/status.py
 M dashboard/backend/app/robots/booster_t2.py
 M dashboard/backend/app/ros/ros_manager.py
 M dashboard/backend/app/services/container.py
 M dashboard/backend/app/services/feed.py
 M dashboard/backend/app/services/mock_feed.py
 M dashboard/backend/app/services/motion_service.py
 M dashboard/backend/app/services/status_service.py
 M dashboard/backend/app/services/teleop_service.py
 M dashboard/backend/app/websocket/telemetry.py
 M dashboard/backend/tests/conftest.py
 M dashboard/docs/stage01_dashboard_architecture.md
 M dashboard/docs/stage04_multi_robot_selector.md
 M dashboard/frontend/src/components/overview/RobotIdentityPanel.tsx
 M dashboard/frontend/src/components/settings/SettingsPanels.tsx
 M dashboard/frontend/src/hooks/useAiState.ts
 M dashboard/frontend/src/hooks/useKeyboardTeleop.ts
 M dashboard/frontend/src/hooks/useLiveView.ts
 M dashboard/frontend/src/hooks/useMotions.ts
 M dashboard/frontend/src/hooks/useSensorView.ts
 M dashboard/frontend/src/layouts/DashboardLayout.tsx
 M dashboard/frontend/src/layouts/Shell.test.tsx
 M dashboard/frontend/src/pages/AiPage.test.tsx
 M dashboard/frontend/src/pages/SettingsPage.test.tsx
 M dashboard/frontend/src/pages/SettingsPage.tsx
 M dashboard/frontend/src/pages/TeleopPage.tsx
 M dashboard/frontend/src/services/apiClient.ts
 M dashboard/frontend/src/stores/telemetryStore.ts
 M dashboard/frontend/src/test/fixtures/motion_catalog.json
 M dashboard/frontend/src/test/fixtures/motion_record_damping.json
 M dashboard/frontend/src/test/fixtures/snapshot_mock.json
 M dashboard/frontend/src/test/fixtures/snapshot_ros_no_data.json
 M dashboard/frontend/src/test/fixtures/snapshot_ros_robot.json
 M dashboard/frontend/src/test/setup.ts
 M dashboard/frontend/src/types/ai.ts
 M dashboard/frontend/src/types/api.ts
 M dashboard/frontend/src/types/motions.ts
?? dashboard/backend/app/robots/identity.py
?? dashboard/backend/app/services/command_guard.py
?? dashboard/backend/tests/test_command_target_guard.py
?? dashboard/backend/tests/test_identity_contract.py
?? dashboard/backend/tests/test_robot_identity.py
?? "dashboard/docs/Intelligent robot-strategy.pdf"
?? "dashboard/docs/Strategy Intelligent Robot Education and Development.doc"
?? dashboard/docs/stage05_01_robot_scoped_data_audit.md
?? dashboard/docs/stage05_robot_scoped_data_identity.md
?? dashboard/frontend/src/architecture.test.ts
?? dashboard/frontend/src/hooks/useRobotIdentity.ts
?? dashboard/frontend/src/pages/robotIsolation.test.tsx
?? dashboard/frontend/src/stores/robotScopedCache.test.ts
?? dashboard/frontend/src/test/fixtures/config.ts
?? dashboard/frontend/src/utils/robotIdentity.test.ts
?? dashboard/frontend/src/utils/robotIdentity.ts
```

The two strategy documents (`Intelligent robot-strategy.pdf`,
`Strategy Intelligent Robot Education and Development.doc`) are not Stage 05 work. They were
added outside this stage and should not go into the Stage 05 commit unless intended.

## 25. `git diff --stat` (tracked files)

```
48 files changed, 409 insertions(+), 111 deletions(-)
```

Counts tracked files only; the 14 new Stage 05 files are listed in §20.
