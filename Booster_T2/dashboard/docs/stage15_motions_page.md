# Shared dashboard — Stage 15: Motions page and robot-scoped motion routes

| | |
|---|---|
| Built on | Stage 14 (`7309088`, on `b55ef52`), [stage06](stage06_common_backend_api.md), [stage07](stage07_robot_adapter_framework.md), [stage10](stage10_runtime_connection_manager.md), [stage11](stage11_global_health_status.md), [stage13](stage13_teleop_page.md), [stage14](stage14_teleop_backend_bridge.md) |
| Scope | the Motions page UI; motion reads and dry-run requests on the robot-scoped routes; legacy aliases delegating |
| Out of scope | any motion execution, new motions, Unitree motion path (G2 / G17 / G37), WebSocket redesign (40), responsive cleanup (44), G44 |
| Behaviour changes | none for motion semantics; the frontend names its robot in every motion read and request |

Code: backend `app/api/motions.py` (aliases delegate), `app/api/robot_scoped.py` (docstring);
frontend `pages/MotionsPage.tsx`, `components/motions/` (`ActionCard`, `MotionCatalogPanel`,
`ExecutionControlPanel`, `ActionLogPanel`, `RobotModelPanel`), new
`components/AvailabilitySummary.tsx` (shared with Teleop), new `utils/capabilityAvailability.ts`
(Stage 13 mapping, now shared), `utils/teleopAvailability.ts` (wrapper), `services/apiClient.ts`
(`api.motions(robotId)`), new `services/robotMotions.ts`, `hooks/useMotions.ts`,
`utils/robotMedia.ts` (`robotModelViews`), `utils/motionPoses.ts`, `styles/motions.css`,
`styles/components.css` (`.tavail` moved from `teleop.css`).
Tests: `backend/tests/test_motions_bridge.py`; frontend `pages/MotionsPage.test.tsx`,
`services/motionsRouting.test.ts`, `architecture.test.ts`.

## 1. Stage goal

A robot-neutral Motions page and gap G45 closed: every motion read and dry-run request names its
robot (`/api/robots/{robot_id}/motions/...`). No motion capability is added and nothing executes.

## 2. Previous Motions architecture (at `7309088`)

```
MotionsPage / ManipulationPage
  └─ useMotions ─ api.motions.{catalog,log,request}()                     (no robot id)
       └─ GET /api/motions/catalog · GET /api/motions/log · POST /api/motions/{id}/request   app/api/motions.py
            └─ services.robots.motions(services.feed_robot_id)            RobotScope (Booster)
                 ├─ RobotRegistry.adapter(id) / adapter.availability("motions")   404 / 501 / 409 / 503
                 └─ adapter.paths.motions → Booster MotionService
                      catalog():  motion_catalog.py (real SDK 1.7.3 calls, T2 support classes)
                      request():  ensure_command_target → 409 mismatch / 503 Stage 10 block
                                  unknown id 404 NOT_FOUND · mode execute 409 COMMAND_DISABLED
                                  dry-run checks against the live snapshot; record kept (200)
                      log():      newest first
```

Nothing is ever sent to the robot: there is no action execution path (`execution_path: false`).
The page was Booster-specific: subtitle "Booster T2 official SDK", info card "Using Booster T2
built-in controllers", hard-coded T2 model renders, default tab `posture`, "on T2" texts, an
"Execute" button that only dry-ran, disabled reasons only in tooltips, no Stage 10/11
availability. With Unitree active it fetched the Booster catalog through the legacy alias and hid
it by identity (Stage 05). Unitree: `motions` is `integration_pending`; the adapter refuses with 409
before any path or runtime; the dashboard has no R1 motion path (G2, G17, G37).

## 3. Legacy route audit

| Where | Kind | Stage 15 |
|---|---|---|
| `frontend/src/services/apiClient.ts` (`api.motions.*`; used by `useMotions` → Motions and Manipulation pages) | frontend use | migrated |
| `backend/app/api/motions.py` (3 routes, `deprecated=True`) | legacy compatibility route | kept, delegating (§13) |
| `test_motions.py`, `test_robot_identity.py`, `test_command_target_guard.py`, `test_identity_contract.py`, `test_adapter_framework.py`, `test_booster_integration.py`, `test_common_api.py` | tests (alias behaviour) | kept |
| backend internal | none | — |

## 4. Canonical robot-scoped routes

Existing Stage 06 routes; nothing new.

| Route | Notes |
|---|---|
| `GET /api/robots/{robot_id}/motions/catalog` | read; `active` allowed by the backend |
| `GET /api/robots/{robot_id}/motions/log?limit=` | read; `active` allowed by the backend |
| `POST /api/robots/{robot_id}/motions/{action_id}/request` | `{mode, closure?, request_id?}`; explicit robot only |

## 5. Explicit robot identity

* Backend (unchanged): a motion request to `active` is 400 `EXPLICIT_ROBOT_REQUIRED`.
* Frontend: `api.motions(robotId)` binds the robot when created, like `api.teleop(robotId)`
  (Stage 14). It refuses `active` for requests *and* reads (no request is sent), so a response is
  always about the robot asked. `useMotions` takes the robot from the one robot store
  (`useActiveRobotId`) and, through `motionsRobot(activeId, enabled)`, requests nothing when the
  robot has no motions path.

## 6. Final page layout

1. Header: "Motions"; subtitle names the active robot; badges MOCK / DRY RUN, TEST LATER,
   PHYSICAL DISABLED (`executionBadges(health, "motions")`); tools only when a motions path
   exists: built-in-controllers note, "Show Only Available" switch, "Refresh Catalog".
2. Availability summary (`AvailabilitySummary`, shared with Teleop): headline state and reason;
   Connection, Runtime, Telemetry, Requests (Accepted / Not accepted + backend reason), Execution
   (catalog: "Dry run only" + `execution_path_detail`).
3. Then one of: loading robots / registry error; loading status / status error; "Motions are not
   available for <robot>" panel; or the grid: robot model (only for a robot with model renders),
   catalog, execution control, action log.

States shown: available, commands disabled, runtime unavailable, offline, connecting,
reconnecting, degraded, stale (shown as unknown, nothing sent), error, unsupported, integration
pending, test later; catalog loading, catalog error (backend message), empty catalog, empty
category, no request yet, empty log, refused request.

## 7. Motion catalog model

Shown exactly as the robot's catalog reports it: `robot_id`, `categories` (key, label, total,
available), `actions` (id, label, category, group, description, availability +
`availability_detail`, requirement, hazard, param; Booster also `support`, `sdk_call`, `section`),
`execution_path`, `execution_path_detail`. Tabs are the catalog's categories (default: its first);
groups are the actions' groups. No common motion list, no invented categories; a catalog with
other categories renders those (test). Booster pose thumbnails are used only for the Booster
catalog (`poseFor(action, robotId)`; it also no longer crashes on an unknown category). The
filter only changes the view, never what can be requested.

## 8. Booster behaviour

Unchanged: same `MotionService`, catalog, checks, dry-run records, log, errors and Stage 10
guard. UI wording only: the card button says "Dry run" (was "Execute"; it always only dry-ran),
availability "Not supported" (was "Not on T2"). Grasp actions with a closure are still requested
from the Manipulation page, which uses the same migrated hook.

## 9. Unitree behaviour

`motions` is `integration_pending`: the page shows "Motions are not available for Unitree R1"
with the reason, no catalog, no actions, no buttons, and makes no motion request. The backend
answers catalog, log and request with 409 `ROBOT_INTEGRATION_PENDING`
(`details: {capability: "motions", integration_state}`) from the descriptor; `R1Robot` is not
loaded or built and no SDK module is imported (tested with a loader that fails on any load).

## 10. Execution mode

Header badges from the backend facts; the Execution item and Execution Control panel say "Dry
Run · validate only · no physical execution" and show "Execute Request — not available: no
execution path" as disabled. "Active Motion: NONE" follows from `execution_path: false` (nothing
can execute); Stop Action stays disabled ("Nothing is executing"). Nothing is called E-STOP.
Hazards are labelled in text ("Hazard: …").

## 11. Command guard behaviour

No new guard. `MotionService.request` runs `ensure_command_target` → `RobotRuntimeManager.command_block`:
409 when the robot is not active, 503 `RUNTIME_UNAVAILABLE` while switching, while the runtime
is not RUNNING (e.g. FAILED) and while CONNECTING / RECONNECTING (motion requests are not
STOP-exempt). Reads are not blocked. The page disables every Dry run button while health says
commands are not accepted, showing the backend's reason; the backend still decides.

## 12. Cross-robot isolation

* A client is bound to its robot; a request built for A always goes to A's route.
* A request for A after B became active is refused (409), never redirected; B's route never uses
  A's path (no Booster catalog or log for Unitree).
* `services/robotMotions` drops any response (catalog, log, record, error, pending) whose robot is
  no longer the one shown; a robot switch also clears the previous robot's data and refetches.
  Data is additionally shown only when its `robot_id` is the active robot (Stage 05).

## 13. Legacy route compatibility

`/api/motions/{catalog,log,{action_id}/request}` stay (deprecated) for external callers; each is
one line naming `services.feed_robot_id` and calling the canonical handler (`robot_scoped.robot_motion_*`).
Tested by patching the canonical handlers and by an AST check that the alias modules (motions and
teleop) contain only delegating returns. The frontend may not use them (architecture guard).

## 14. Errors / status codes

Common Stage 06 body; unchanged codes.

| Situation | Code | HTTP |
|---|---|---|
| `active` as request target | `EXPLICIT_ROBOT_REQUIRED` | 400 |
| unknown robot | `ROBOT_NOT_FOUND` | 404 |
| unknown motion id | `NOT_FOUND` (`details.action_id`) | 404 |
| integration pending (Unitree) | `ROBOT_INTEGRATION_PENDING` | 409 |
| robot not active | `ROBOT_COMMAND_TARGET_MISMATCH` | 409 |
| mode `execute` | `COMMAND_DISABLED` | 409 |
| capability unsupported | `CAPABILITY_UNSUPPORTED` | 501 |
| no motions path in this backend | `CAPABILITY_UNAVAILABLE` | 503 |
| switching / runtime not running / connecting | `RUNTIME_UNAVAILABLE` (retryable) | 503 |
| invalid body (e.g. unknown mode) | `INVALID_REQUEST` | 422 |

A dry run that fails its checks (unsupported action, bad closure) is a 200 record with result
`REJECTED`, as before. The page shows refusals as "Request refused: <backend message>".

## 15. Accessibility

Dry run buttons are named "Dry run <action>"; unavailable ones use `disabled` and show the reason
as visible text under the button; tabs use `role="tab"` / `aria-selected`; the filter is a
`role="switch"` with `aria-checked`; states are text badges, not colour only; hazards have a text
label (`role="img"`, `aria-label`); request errors use `role="alert"`; focus uses the global
`:focus-visible` style.

## 16. Responsive behaviour

Conceptual only (no browser): the existing grid (model 3 / catalog 9, control 7 / log 5) becomes
two columns at ≤1400 px and one at ≤900 px; a robot without model renders gets a
catalog-full-width variant. Availability items: 5 columns, 3 at ≤1500 px, 2 at ≤860 px. New text
wraps (`overflow-wrap: anywhere`, two-line clamp on card reasons). Light / dark: Stage 02 tokens
only (design-token test passes).

## 17. Visual-validation result

**NOT PERFORMED**: no browser on this machine. 1920 / 1366 / 1024 px in light and dark are not
verified on screen.

## 18. Tests

Backend `test_motions_bridge.py` (16): catalog from the adapter's motion path; explicit Booster
request reaches the existing `MotionService` (`request_id` echo, nothing published); `active`
refused for requests, allowed for reads; unknown robot 404; unknown motion / execute / invalid mode
on canonical and legacy routes; Unitree integration pending without a runtime; unsupported 501;
connecting refuses requests, not reads; FAILED and switching refuse; no cross-robot execution;
legacy aliases delegate; alias modules have no logic (motions, teleop); route modules know no
robot implementation (motions, robot_scoped).

Frontend: `MotionsPage.test.tsx` (20; replaces 7): robot-neutral header, available, mock / dry run
/ physical disabled, commands disabled, connecting, Unitree integration pending with no catalog
or buttons, loading and error states, catalog rendering, catalog-derived tabs, filter, named Dry
run buttons, visible disabled reasons, command block, hazard text, empty catalog, catalog error,
execution panel, no request yet, last dry run, refused request. `motionsRouting.test.ts` (10):
robot-scoped URLs, `active` refused, path encoding, `motionsRobot` gate, current result applied,
stale result / catalog / log / error dropped after a switch, future requests follow the
selection, refusal messages and the 404 body. `architecture.test.ts` (+1).

Results: backend 332 passed; focused (motions, adapters, Booster, Unitree, runtime, health,
teleop bridge, architecture) 157 passed; frontend 238 passed (30 files); `tsc -b` clean; build OK;
pyflakes clean.

Break checks (each restored):

| Mutation | Caught by |
|---|---|
| frontend motion URL back to `/api/motions/*` | 3 frontend tests (architecture, routing) |
| backend accepts `active` for a motion request | 2 backend tests |
| frontend client lets `active` through | 2 frontend tests (motions, teleop) |
| motion request bypasses RobotScope (adapter path directly) | 5 backend tests |
| route module imports the Booster `MotionService` | 1 backend test |
| a Unitree motion request builds the runtime | 1 backend test |
| stale robot A result updates robot B's view | 1 frontend test |
| legacy motion alias keeps its own logic | 2 backend tests |
| motions requested for a robot without a motions path | 1 frontend test (after extracting `motionsRobot`; the first version of this check, a change inside the hook, was not caught) |

The hook wiring itself (`useMotions`, effects) is not executed in tests: there is no DOM test
environment; its logic lives in `services/robotMotions.ts`, which is.

## 19. G45 status

**Closed**: no frontend source uses `/api/motions/*` (architecture guard), every motion read and
request names its robot, and the legacy aliases only delegate.

## 20. Remaining gaps

| Id | Gap |
|---|---|
| G46 (new) | The common motion model is Booster-shaped (`T2Support`, `sdk_call`, `section`) and has no active / running motion state |
| G2 / G17 / G37 | No Unitree motion path; `R1CommandManager` commands are not exposed (and need protection first) |
| G13 | No Booster action execution path; physical execution disabled |
| G6 / G41 | Robot model joint summary reads the Booster-shaped snapshot |
| G30 | `request_id` echo only; the frontend sends none |
| G42 | Visual validation not performed |
| G44 | Teleop pointer STOP (not touched) |

Physical execution: Booster motion software path — catalog and dry-run validation implemented,
no execution path; Booster physical motion — disabled. Unitree motion software path —
integration pending; Unitree physical motion — not accepted.

## 21. Stage 16 entry criteria

* Stage 15 committed; backend pytest, frontend vitest, `tsc -b`, build and pyflakes green.
* No frontend source uses `/api/motions/*` or `/api/teleop/*`.
* Motion semantics, guards and dry-run-only behaviour unchanged; physical execution disabled;
  Unitree motions integration pending with no runtime built by a request.
* `~/robot_project/unitree_r1` unchanged.
