# Shared dashboard — Stage 06: common backend API model

| | |
|---|---|
| Built on | Stages 01–05 ([architecture](stage01_dashboard_architecture.md), [selector](stage04_multi_robot_selector.md), [robot-scoped data identity](stage05_robot_scoped_data_identity.md)) |
| Baseline | `3a09810` (Stage 05 `ad03236` + strategy documents): backend 132 passed, frontend 149 passed (25 files) |
| Scope | API structure, common error and command models, robot lookup, capability checks, robot-scoped routes, conventions |
| Out of scope | adapter redesign (07), Booster/Unitree integration (08/09), connection and health (10/11), pages, WebSocket redesign (40), physical execution |

Code: `app/models/common.py`, `app/models/robot_api.py`, `app/services/errors.py`,
`app/services/robot_scope.py`, `app/robots/capabilities.py`, `app/api/errors.py`,
`app/api/robot_scoped.py`. Tests: `tests/test_common_api.py`.

## 1. API design goals

1. **Every robot-scoped response names its robot.** A required `robot_id`, taken from the producer
   (Stage 05 rule), never from the active selection.
2. **The robot can be named in the request.** Data and commands have explicit forms
   `/api/robots/{robot_id}/...`, so the backend does not depend only on the mutable active
   robot.
3. **One way to resolve a robot.** `robot_id → RobotAdapter → capability → backend path` lives
   in one class (`RobotScope`). No route checks robot ids itself.
4. **One error shape.** Every failure is `{"detail": ApiErrorBody}` with a stable `code`.
5. **No second command path.** Canonical and legacy routes call the same services. Nothing is
   retargeted, and there is no fallback to another robot.
6. **Compatible.** Existing routes, payload fields and Booster behaviour stay. Changes are
   additive, except the error body (§7, §13).

## 2. Existing API inventory (audit at `3a09810`)

### 2.1 Routes

| Method, path | Request | Response | Scope | Errors before Stage 06 |
|---|---|---|---|---|
| GET `/api/health` | – | `HealthResponse` | global | – |
| GET `/api/status` | – | `DashboardSnapshot` | robot (feed) | – |
| GET `/api/capabilities` | – | `list[RobotCapabilityStatus]` | robot (feed) | – |
| GET `/api/config` | – | `DashboardConfig` | mixed (`feed_robot_id`) | – |
| GET `/api/logs` | query | `list[LogEntry]` | global | 422 list |
| GET `/api/ai/state` | `limit` | `AiState` | robot (feed) | 422 list |
| GET `/api/teleop/status` | – | `TeleopStatusResponse` | robot (feed) | – |
| POST `/api/teleop/{deadman, execute-request, cmd-vel, stop}` | `DeadmanRequest`, `ExecuteRequest`, `CmdVelRequest`, none | `CommandResult` | robot command | 422 string (limit) or list (validation), 503 string, 409 object (Stage 05 mismatch) |
| GET `/api/motions/catalog` | – | `MotionCatalogResponse` | robot (catalog) | – |
| POST `/api/motions/{action_id}/request` | `MotionRequestBody?` | `MotionRequestRecord` | robot command | 404 string, 409 string (execute), 409 object (mismatch) |
| GET `/api/motions/log` | `limit` | `list[MotionRequestRecord]` | robot records | 422 list |
| GET `/api/robots` | – | `list[RobotDescriptor]` | registry | – |
| GET `/api/robots/active` | – | `ActiveRobotResponse` | registry | – |
| POST `/api/robots/active/{robot_id}` | – | `ActiveRobotResponse` | registry | 404 string, 409 string |
| WS `/ws/telemetry` | – | `hello` / `snapshot` / `logs` | robot (feed) + global logs | close 1008 (local-only) |

17 REST operations, 1 WebSocket.

### 2.2 Findings

| Finding | Detail |
|---|---|
| Four error shapes | `detail` as a string (most `HTTPException`s), a list (422 handler), an object (Stage 05 mismatch), and the local-only middleware's own string body. No stable code except the mismatch |
| Per-route error mapping | `api/teleop.py` and `api/motions.py` each mapped service exceptions to HTTP with `try/except` |
| Registry bypassed `Services` | `api/robots.py` imported the module-level `registry`. Only the Stage 05 guard used `services.registry` |
| No robot-scoped routes | Every data and command route served "the" feed robot implicitly; there was no way to name the robot |
| Booster-specific routes | `/api/teleop/*` (Booster ROS teleop topics), `/api/motions/*` (T2 catalog), `/api/ai/state` (Booster `/ai_subtitle`), `/api/config` (Booster topics), `/api/status` (Booster/ROS-shaped snapshot) |
| Unitree-specific routes | none (only the registry entry) |
| Duplicate shapes | `TeleopStatusResponse` = `snapshot.teleop` + `robot_id`; `/api/capabilities` = `snapshot.capabilities` + `robot_id`; `HealthResponse.mode` = `config.mode` = `snapshot.backend.mode` |
| Implicit robot assumptions | API title "Booster T2 Dashboard API"; `/api/config` hard-codes "Booster T2" identity; command results had no command name or mode |
| Capability model | descriptor capabilities are bools (G7); no capability check anywhere in the request path |
| HTTP status usage | 404 unknown robot/motion; 409 non-selectable robot, motion execute, target mismatch; 422 validation and limits; 503 ROS publish failure. No 200-for-failure, except the motion dry run whose verdict is the data (§10) |

## 3. Canonical robot id rules

* Ids: `booster_t2`, `unitree_r1` (`RobotId`, `KNOWN_ROBOT_IDS`). ASIMOV is excluded.
* In a **response**, `robot_id` is the robot the data or command path belongs to:
  * the producer's declared id (`source_robot_id()`, Stage 05); or
  * the resolved robot of the request path, for metadata about that robot.
  It is never copied from `registry.active()` (AST test `test_source_identity_is_never_taken_from_the_active_robot`).
* In a **request**, the robot is a path segment. Bodies do not carry `robot_id`, so a request
  cannot name two robots.
* Unknown ids are `404 ROBOT_NOT_FOUND`, with the requested id in `details.robot_id` and
  `robot_id: null` (never guessed). The path parameter is a plain string, validated by
  `RobotScope`, so an unknown id gets 404 rather than a 422 schema error.
* Route modules contain no robot id literals and import nothing from `app.robots`
  (test `test_route_modules_do_not_import_adapters_or_hard_code_robot_ids`).

## 4. Robot-scoped route strategy

Canonical routes (new, `app/api/robot_scoped.py`):

| Method, path | Response | Needs capability | `active` alias |
|---|---|---|---|
| GET `/api/robots/{robot_id}` | `RobotDescriptor` | – | yes |
| GET `/api/robots/{robot_id}/status` | `RobotStatusResponse` | – (metadata) | yes |
| GET `/api/robots/{robot_id}/capabilities` | `RobotCapabilitiesResponse` | – (metadata) | yes |
| GET `/api/robots/{robot_id}/telemetry` | `DashboardSnapshot` | `telemetry` | yes |
| GET `/api/robots/{robot_id}/teleop/status` | `TeleopStatusResponse` | `teleop` + `telemetry` | yes |
| GET `/api/robots/{robot_id}/motions/catalog` | `MotionCatalogResponse` | `motions` | yes |
| GET `/api/robots/{robot_id}/motions/log` | `list[MotionRequestRecord]` | `motions` | yes |
| POST `/api/robots/{robot_id}/teleop/{cmd-vel, deadman, execute-request, stop}` | `CommandResult` | `teleop` | **no** |
| POST `/api/robots/{robot_id}/motions/{action_id}/request` | `MotionRequestRecord` | `motions` | **no** |

Resolution order for every robot-scoped route (`RobotScope`):

```
robot_id ─▶ RobotRegistry.adapter()          404 ROBOT_NOT_FOUND
         ─▶ capability_support(descriptor)   501 CAPABILITY_UNSUPPORTED
         ─▶ integration_state                409 ROBOT_INTEGRATION_PENDING / 503 ROBOT_UNAVAILABLE
         ─▶ path.robot_id == robot_id        503 CAPABILITY_UNAVAILABLE
         ─▶ service (commands: Stage 05 guard first, then the existing checks)
```

A *path* is a backend service that serves one robot: `StatusService` (telemetry), `TeleopService`
and `MotionService`, each with its own `robot_id`. A robot without a path of its own is refused.
It is never served by another robot's path.

No `/v2` and no new namespace: the canonical routes sit under the existing `/api/robots` registry
prefix. Route precedence: `/api/robots/active` and `POST /api/robots/active/{robot_id}` are
registered before `/api/robots/{robot_id}`. Requests are matched on method and path, so
`GET /api/robots/active/status` reaches the robot-scoped status route with the alias.

## 5. Active robot vs explicit robot

| Form | Use | Rule |
|---|---|---|
| `/api/robots/{robot_id}/...` | reads and commands | preferred; the robot is explicit |
| `/api/robots/active/...` | reads only (convenience) | resolves the selected robot first, then behaves exactly like the explicit form. The response's `robot_id` names the resolved robot, so a client can check it |
| `/api/robots/active/...` for a command | refused | `400 EXPLICIT_ROBOT_REQUIRED`, no side effect |
| legacy `/api/teleop/*`, `/api/motions/*`, `/api/status` | existing frontend | serve the backend feed's robot (Booster T2), as before |

Why commands may not use the alias: the active robot can change in another tab between a page
load and a command (G21). A command sent "to the active robot" could then reach a different robot
than the operator saw. Naming the robot makes that impossible.

Explicit commands **also** pass the Stage 05 target guard: the named robot must be the active
robot, otherwise `409 ROBOT_COMMAND_TARGET_MISMATCH`. Selection is an operator interlock, not
command ownership. It never retargets anything and never starts a runtime.

## 6. Common success model

* HTTP 2xx with the resource model itself. There is **no** `{ok, data}` wrapper. The HTTP status is
  the success signal, and errors have a different body (§7).
* Why not wrap:
  * the canonical routes return the same types as the legacy routes and the WebSocket
    (`/api/robots/booster_t2/telemetry` = `GET /api/status` = WS `snapshot.data`), so a page can
    migrate by changing only the URL;
  * a wrapper would break every existing consumer for no added information.
* Robot-scoped models carry a required `robot_id` (enforced for every route by
  `tests/test_identity_contract.py`).
* Live and metadata models built per request carry `server_time` (§12).
* Commands return a `CommandOutcome` (§10), which plays the role of `ok` for commands.

## 7. Common error model

```json
{"detail": {"code": "ROBOT_INTEGRATION_PENDING",
            "message": "Unitree R1 is integration_pending: registered, but the dashboard cannot use this robot yet",
            "robot_id": "unitree_r1",
            "retryable": false,
            "details": {"capability": "telemetry", "integration_state": "integration_pending"}}}
```

`ApiErrorBody` (`app/models/common.py`), with the frontend mirror in `types/common.ts`. `detail` is kept as the key
because FastAPI and the frontend `apiClient` already use it.

| Code | HTTP | Retryable | When |
|---|---|---|---|
| `INVALID_REQUEST` | 422 | no | schema validation (incl. NaN/inf, bad `request_id`); `details.errors` = `[{loc, msg, type}]`, never the raw input |
| `EXPLICIT_ROBOT_REQUIRED` | 400 | no | a command addressed to `active` |
| `NOT_FOUND` | 404 | no | unknown path; unknown motion action (`details.action_id`, `robot_id` = catalog robot) |
| `METHOD_NOT_ALLOWED` | 405 | no | wrong method (the `Allow` header is kept) |
| `LOCAL_ONLY` | 403 | no | non-loopback peer or foreign `Host` (middleware) |
| `ROBOT_NOT_FOUND` | 404 | no | unknown robot id |
| `ROBOT_INTEGRATION_PENDING` | 409 | no | robot registered but not integrated (data, command or selection) |
| `ROBOT_UNAVAILABLE` | 503 | yes | robot `integration_state: unavailable` |
| `CAPABILITY_UNSUPPORTED` | 501 | no | the robot does not have the capability (descriptor) |
| `CAPABILITY_UNAVAILABLE` | 503 | no | supported and integrated, but this backend has no path for that robot |
| `COMMAND_DISABLED` | 409 | no | execution requested where only dry-run exists (motion `mode: execute`) |
| `COMMAND_REJECTED` | 422 | no | backend limit check (e.g. `vx` over limit) |
| `ROBOT_COMMAND_TARGET_MISMATCH` | 409 | no | named robot ≠ active robot. `robot_id` = command robot; `details` = `{active_robot_id, command_robot_id, command}` |
| `RUNTIME_UNAVAILABLE` | 503 | yes | the robot path could not publish (e.g. ROS 2 down) |
| `HTTP_ERROR` | other | no | fallback for any other status; `details.status` |

Rules:

* **Where errors are raised.** Services raise `ApiProblem` (`app/services/errors.py`) or a domain
  subclass: `CommandRejected`, `FeedUnavailable`, `UnknownMotion`, `ExecutionUnavailable`,
  `CommandTargetMismatch`. The subclasses keep their old Python base classes, so existing
  `except` clauses still work.
* **One handler converts them.** `app/api/errors.py` turns them into responses, and also wraps
  validation errors and plain `HTTPException`s. Routes contain no `try/except`.
* **One status per code** (`ERROR_STATUS`). `retryable` is derived from the code (`RETRYABLE_CODES`), never chosen per call.
* **Never 2xx for a refusal.**
* **OpenAPI** documents `ApiErrorResponse` for 400/404/409/422/501/503 on every `/api` route.

Choice notes: 409 = refused because of the current state of the robot or dashboard; 501 = the
robot does not implement the function (permanent, not the client's fault); 503 = cannot be served
now.

## 8. Capability validation

* Vocabulary: the nine keys locked in Stage 01 §9 (`CapabilityKey`, `CAPABILITY_KEYS`). A test
  checks that they equal the `RobotCapabilitySummary` fields.
* Descriptor support (G7, at API level): `capability_support(descriptor, key)` gives
  `supported | unsupported | integration_pending | test_later`.
  * `false` → `unsupported`.
  * `true` on an `integration_pending` robot → `integration_pending`.
  * Otherwise `supported`.
  * `test_later` is in the vocabulary, but no adapter reports hardware-test state yet (Stage 07).
* The descriptor's `capabilities` stay bools (no frontend break). The state per area is served by
  `GET /api/robots/{robot_id}/capabilities` and used by every check.
* One check, two uses:
  * `RobotScope.capability_problem()` / `path_problem()` return the `ApiProblem` a request
    would get;
  * `RobotScope._path()` raises it;
  * `GET .../status` reports it per path (`paths[].error_code`), so the UI can show the reason
    without trying.
* Nothing is faked. Unitree R1 stays `integration_pending` and not selectable. Its capabilities
  read `integration_pending` / `unsupported`, and its data and command routes are 409.

## 9. Read API conventions

* **Metadata reads** (`/api/robots/{id}`, `/status`, `/capabilities`):
  * answer for every registered robot, including integration-pending ones;
  * use descriptors only and never load a runtime.
* **Data reads** (`/telemetry`, `/teleop/status`, `/motions/*`):
  * need the capability and the robot's own path;
  * return the same models as the legacy routes.
* `RobotStatusResponse`:
  * `name`, `integration_state`, `selectable`;
  * `selected`: selection only, not authority;
  * `source`: the robot's data source, or null;
  * `execution_mode` of its command paths, or null;
  * `paths[]` for telemetry / teleop / motions: `available`, `detail`, `error_code`.
  * Connection and health states are not invented here (Stages 10–11).
* Not added: sensors, health, runtime-status and AI read routes. Sensors and health are
  sections of the snapshot today. Runtime status needs the Stage 07 adapter contract. For AI
  see §17.

## 10. Command API conventions

Request:

* Target robot: in the path (canonical).
* Command name: the route (`teleop/cmd-vel`, …, `motions/{action_id}/request`).
* Parameters: the typed body (`CmdVelRequest`, `DeadmanRequest`, `ExecuteRequest`,
  `MotionRequestBody`, optional `StopRequest`). There is no untyped `params` bag.
* Every body inherits `CommandRequestBase.request_id`: optional, 1–64 characters of
  `[A-Za-z0-9._:-]`, echoed back.
* Dry-run choice: `MotionRequestBody.mode` (`dry_run` / `execute`; `execute` →
  `409 COMMAND_DISABLED`).

Result (`CommandOutcome`, base of `CommandResult` and `MotionRequestRecord`):

| Field | Meaning |
|---|---|
| `robot_id` | robot that owns the command path that handled it |
| `command` | `cmd_vel`, `deadman`, `execute_request`, `stop`, `motion_request` |
| `accepted` | teleop: passed the backend checks and was forwarded (the teleop core still decides; see teleop status). Motion: dry run passed (`result == DRY_RUN_OK`) |
| `execution_mode` | `MOCK` (mock feed) or `DRY_RUN` (ROS paths end in the dry-run teleop core / dashboard validator). Derived from the path, never from the request. A physical mode is added with Stage 43 |
| `request_id` | echoed, or null |
| `message` | reason / status text |

Existing fields stay (`forwarded`, `source`; motion `seq`, `result`, `checks`, …).

* A refused command is an error response (§7), never `accepted: false`.
* The one 2xx with `accepted: false` is a motion dry run that fails a check. The evaluation is the
  requested result, and it is recorded.
* There is no generic command dispatcher. Each command route calls the existing service method.
  Future robots add their commands behind their adapter (Stage 07+). The API never names vendor SDK
  methods.

## 11. Telemetry identity

* Unchanged from Stage 05:
  * `DashboardSnapshot.robot_id` is required and comes from the feed;
  * the WS `hello` carries `robot_id`;
  * `SCHEMA_VERSION` stays 2, since Stage 06 does not change the snapshot.
* New: `/api/robots/{id}/telemetry` returns a snapshot only for the robot that owns the feed.
  * Asking for Unitree gives 409 (pending), or 503 `CAPABILITY_UNAVAILABLE` once integrated
    without a feed.
  * Booster data is never returned under another robot's URL.
  * Tests assert that the refusal body does not contain `booster_t2`.
* With the active robot ≠ the feed robot, `/api/robots/active/telemetry` refuses (the active robot
  has no data). `/api/robots/booster_t2/telemetry` still returns Booster data labelled Booster.

## 12. Timestamp and freshness conventions

| Kind | Convention | Examples |
|---|---|---|
| Wall-clock time | **Unix epoch milliseconds** (number) | `server_time`, `Freshness.last_update`, `LogEntry.timestamp`, `MotionRequestRecord.timestamp`, `SubtitleEntry.first_wall_ms` |
| Age / duration | milliseconds, `_ms` suffix | `Freshness.age_ms` (monotonic clock), `stale_after_ms`, `deadman_lease_ms` |
| Staleness | `Freshness.stale` + `stale_after_ms` per live source | every snapshot section |
| ISO-8601 | not used in the API | – |

* `server_time` is when the backend built the response; every new Stage 06 read model has it.
* *Received* time is `Freshness.last_update`; *age* is `Freshness.age_ms`.
* *Source* time (the robot's own clock) is not exposed: the ROS bridge payloads carry no
  translated stamp. Stage 40 decides whether to add `source_time`.
* Stale data is **not** an error. It is returned with `stale: true` and shown as stale (Stage 01
  rule). Only a missing path is an error (`CAPABILITY_UNAVAILABLE`).
* Legacy exceptions, kept for compatibility:
  * `HealthResponse.uptime_s` and `BackendInfo.uptime_s` (seconds);
  * `AiState.last_message_age_s` (seconds);
  * rates in Hz (`telemetry_hz`, `robot_summary_hz`).

## 13. Legacy and compatibility routes

| Legacy route | Canonical replacement | Status |
|---|---|---|
| GET `/api/status` | GET `/api/robots/{id}/telemetry` | alias, OpenAPI `deprecated` |
| GET `/api/capabilities` | GET `/api/robots/{id}/capabilities` (`runtime` = this list without per-item `robot_id`) | alias, deprecated |
| GET `/api/teleop/status` | GET `/api/robots/{id}/teleop/status` | alias, deprecated |
| POST `/api/teleop/{cmd-vel, deadman, execute-request, stop}` | POST `/api/robots/{id}/teleop/...` | alias, deprecated |
| GET `/api/motions/catalog`, `/api/motions/log` | GET `/api/robots/{id}/motions/...` | alias, deprecated |
| POST `/api/motions/{action_id}/request` | POST `/api/robots/{id}/motions/{action_id}/request` | alias, deprecated |
| GET `/api/ai/state` | none yet (§17) | robot-scoped, kept |
| GET `/api/config` | none (mixed; split per robot in Stage 39, G25) | kept |
| GET `/api/health`, `/api/logs`, `/api/robots`, `/api/robots/active`, POST `/api/robots/active/{id}` | – | global, canonical |

* Aliases call the same services with the same checks. Their responses are identical to the
  canonical routes for Booster: test `test_canonical_reads_match_the_legacy_aliases`.
* The frontend keeps using the aliases. Each page moves to the canonical form when its own stage
  makes it robot-aware (12+). New code must use the canonical routes.
* Contract changes visible to existing clients:
  * **Error `detail` is now always an object.** It was sometimes a string or list. The frontend
    `apiClient` already read `detail.message`, and now also exposes `ApiError.code`, `.robotId`
    and `.retryable`.
  * **Stage 05 mismatch body.** `active_robot_id` / `command_robot_id` moved into `details`;
    `robot_id` = command robot.
  * **Additive response fields.** `CommandResult` and `MotionRequestRecord` gained `command`,
    `accepted`, `execution_mode`, `request_id`.
  * **API title.** Now "Robot Dashboard API" (was "Booster T2 Dashboard API", G8).

## 14. WebSocket boundary

* `/ws/telemetry` is unchanged: `hello {schema_version, source, robot_id}`, `snapshot`
  (Booster/ROS-shaped `DashboardSnapshot`), `logs`.
* It streams the backend feed's robot only. There is no per-robot subscription and no
  error message type. A non-local client is closed with 1008.
* Later migration items (Stage 40):
  * per-robot subscription (`robot_id` in the URL or a subscribe message);
  * a robot-neutral snapshot (Stage 01 §8: common sections + `extensions.<robot_id>`);
  * error frames in the common error shape;
  * pushing active-robot changes to other tabs (G21).
* No second streaming path was added.

## 15. Unitree safety boundary

* No route instantiates `R1Robot`, starts DDS, imports `unitree_r1.robot`, `unitree_sdk2py` or
  `booster_robotics_sdk*`, or enables commands.
  * `_no_unitree_runtime()` in `test_common_api.py` runs after the Unitree metadata reads and
    after every refused Unitree data read and command. The Stage 04 selection test covers
    selection.
  * They assert:
    * the R1 adapter's `runtime_loaded` and `command_execution_enabled` are both false;
    * none of these modules is in `sys.modules`.
* Lookups use `RobotRegistry.adapter()` / `.descriptor` only. `UnitreeR1Adapter.descriptor` is
  pure. `get_runtime()` and `execute_command()` are not called by any common code.
* Unitree commands are refused before any service is reached (`ROBOT_INTEGRATION_PENDING`). They
  never reach the Booster feed (`published == []`, motion log unchanged).
* Not modified:
  * `~/robot_project/unitree_r1`, `R1CommandManager` and the Unitree SDK;
  * any `LowCmd` path.
* The architecture guard (`test_architecture_rules.py`) scans the new modules (coverage
  assertion added) and still passes.
* G1 stays open for Stage 09.

## 16. Booster compatibility

* Every legacy route keeps its path, request, success body and status codes. The success bodies
  only gain additive fields.
* All 132 pre-Stage 06 backend tests pass. Changes to them:
  * five tests (`test_api`, `test_motions`, `test_robots`, `test_robot_selection`,
    `test_command_target_guard`) read `detail.message` / `detail.code` instead of a string
    `detail`, and the mismatch fields from `details.*`;
  * the identity contract test now also covers the canonical routes.
* Teleop forwarding, limits, deadman lease, STOP, motion dry runs and the Stage 05 guard are
  unchanged. The services gained only:
  * the `request_id` parameter;
  * the outcome fields;
  * `StatusService.source`.
* Frontend:
  * 149 existing tests pass unchanged; `tsc -b` is clean and the build passes;
  * pages were not touched;
  * the only frontend changes are types and `ApiError` metadata.
* Command authority is unchanged. The canonical routes call the same `TeleopService` /
  `MotionService` instances: one command path per robot, now reachable under two URLs.

## 17. Known gaps

| Id | Gap | Where |
|---|---|---|
| G6 (rest) | Snapshot is still Booster/ROS-shaped; no common sections / `extensions.<robot_id>` | 07/08 (adapters own telemetry), 40 (live telemetry) |
| G7 | Fixed at API level (`capabilities` endpoint). Descriptor field still bool; `test_later` not produced | 07 (adapter reports support per area) |
| G21 | Active robot is backend memory; no push to other tabs. Mitigated: commands cannot use the alias | 10 / 40 |
| G25 | `/api/config` mixed scope | 39 |
| G27 | `/api/ai/state` has no canonical form. Stage 01 §9 defines `ai` as dashboard AI integration and Booster's subtitles as robot data; the capability that gates them (`audio`? a new area?) needs an amendment | AI/audio stage |
| G28 | Path ownership is per service (`StatusService` / `TeleopService` / `MotionService.robot_id`), not per adapter | resolved in Stage 07 ([stage07_robot_adapter_framework.md](stage07_robot_adapter_framework.md)) |
| G29 | Explicit commands still require the robot to be active (Stage 05 interlock). STOP to the previous robot after a switch is refused (lease + teleop watchdog stop it) | 10 / 43 |
| G30 | `request_id` is echoed only: not logged, no idempotency | 43 (command protection) |
| G31 | Unhandled exceptions are Starlette's plain 500, not the common body; WebSocket has no error frames | 40 / 44 |
| G32 | Request-body validation runs before robot lookup, so an unknown robot with an invalid body gets 422, not 404 | accepted (FastAPI order) |
| G33 | Log entries carry `subsystem`, not `robot_id` | Logs page stage (37) |
| G1, G3, G4, G5, G14 | unchanged (G3 reduced: every route now uses `services.registry`) | 07–09, pages |

## 18. Stage 07 entry criteria

Met by this stage:

* backend `pytest` 198 passed; frontend `vitest` 153 passed (26 files); `tsc -b` clean;
  `npm run build` OK.
* Every `/api` route has a declared robot scope (identity contract), and every robot command
  route, legacy or canonical, is guarded (contract test fails for unclassified new POSTs).
* One lookup (`RobotScope`) and one error model (`ApiProblem` → `ApiErrorBody`).

What Stage 07 (adapter framework) should build on:

* Move path ownership from the services to adapters:
  * `RobotScope._path()` keeps its contract (lookup → capability → integration → path);
  * the path becomes `adapter.telemetry()` / `adapter.commands()` instead of
    `StatusService` / `TeleopService` / `MotionService`.
* Let adapters report support per area, including `test_later`, then switch the descriptor field
  to `CapabilitySupport` (frontend type change and `SCHEMA_VERSION` rule).
* New robot routes go under `/api/robots/{robot_id}/...` and use `RobotScope`. Route modules must
  not import `app.robots` (test).
* Services raise `ApiProblem` subclasses. New codes are added to `ErrorCode`, `ERROR_STATUS` and
  `types/common.ts` together.
* Keep the Unitree boundary: descriptors only, until Stage 09 fixes G1.
