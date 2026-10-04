# Shared dashboard — Stage 30: Logs page and robot-neutral log / audit model

| | |
|---|---|
| Built on | Stage 29 (`df8f327`) |
| Scope | structured log entries with explicit robot ownership, categories and correlation; audit of every forwarded command; server-side redaction; bounded, stable queries; read-only Unitree native audit; Logs page |
| Result | **PASS** (software) |

## 1. Old model (audit)

`LogService`: in-memory ring buffer (2000), `LogEntry{seq, timestamp, severity, subsystem, message}`,
`GET /api/logs` (limit ≤ 2000, min severity, subsystem, after_seq, search), WebSocket `logs`
envelope, Overview "Recent Logs". No robot, category, correlation, redaction. Writers: startup,
backend `logging` warnings, telemetry state transitions, runtime transitions / refusals / selection,
Booster teleop (refusals, execute request, STOP, lease), Booster and Unitree motion lifecycles.
Gaps found: forwarded **cmd_vel and deadman were not logged** (Stage 01: every forwarded command is
logged); navigation and AI task activity were not logged; robot ownership only in message text.

## 2. New model (`LogEntry`, backward compatible)

Original fields unchanged, plus optional: `robot_id` (None = global), `category`, `code`,
`request_id`, `task_id`, `session_id`, `execution_mode`, `source` (default `dashboard`;
`unitree_r1_audit` for the native audit), `details` (object, ≤ 4 KiB, else `{truncated, size}`).
`LogService.add(severity, subsystem, message, **fields)`: old calls still work.
Levels are the existing DEBUG / INFO / WARN / ERROR / CRITICAL (WARN = warning); sources' own
severities are kept: a state transition is INFO or WARN, never ERROR because a link went offline.

## 3. Ownership

Every robot-specific writer passes `robot_id` explicitly from the object that owns the action:
teleop / motion paths (`self.robot_id`), telemetry transitions (`snapshot.robot_id`), runtime
transitions (the robot whose runtime changed), navigation / manipulation (the resolved robot),
AI tasks (the task's robot), replay import (the session's recording robot). Never the active
selection (AST guard; frontend guard). Global entries stay global: backend start, backend warnings,
the operator's active-robot selection. This closes the "logs without `robot_id`" part of G27–G33.

## 4. Categories

backend, runtime, connection, health, teleop, motion, manipulation, sensor, safety, perception,
navigation, ai, replay, configuration, audit. Optional; legacy entries may have none.

## 5. Correlation

Copied, never invented: motion / manipulation `request_id` (client's or backend-generated);
AI `task_id` on task entries and `{task_id}-s{n}` request ids on the step's motion / manipulation /
navigation entries (task_run lists the dispatched request ids); replay `session_id` on import.
One request can be followed request → validation → result (`motion_validated`, `motion_accepted`,
`motion_completed` …), but this is one process's log, not distributed tracing.

## 6. Command logging (Stage 01: every forwarded command is logged)

| Command | Entry |
|---|---|
| teleop cmd_vel, deadman, execute request, STOP | `command_forwarded` (teleop) with robot and request id; identical consecutive keep-alives are counted into the next entry (`previous_repeats`), not dropped; refusals `command_refused` / `command_rejected`; lease expiry |
| motion request (Booster, Unitree) | lifecycle entries `motion_<state>` with request id, mode, action, backend, physical flag; refusals `command_refused` / `physical_refused` |
| manipulation request | `command_forwarded` / `command_refused` (manipulation) plus the motion path's lifecycle entries |
| navigation goal / cancel | `command_forwarded` / `command_refused` (navigation) |
| AI task | `task_proposed`, `task_run` (dispatched request ids), `task_cancelled` (ai) |

Nothing is executed twice: entries are written after the existing dispatch.

## 7. Unitree native audit

The R1 project's `R1CommandAudit` writes `<workspace>/logs/command_sessions/r1_command_session_*.jsonl`.
`UnitreeR1Adapter.native_audit()` reads those files (newest first, ≤ 20 files, 16 MiB each, ≤ 500
records), maps each line to a common entry (`source = unitree_r1_audit`, category audit, session id
from the file name, severity from the record's own outcome) and redacts it; files are never written,
moved or copied, no runtime or DDS is touched (tested with a factory that fails if called and an
unchanged file hash / mtime). `GET /api/robots/{robot_id}/audit` (limit ≤ 500); Booster has no native
audit outside the dashboard log. Today no R1 audit file exists.

## 8. Storage and retention

Unchanged: in memory, 2000 entries (`DASHBOARD_LOG_BUFFER`), oldest dropped first, **lost on restart**.
The page says so. No persistence is implied.

## 9. Redaction (server-side, at write time)

`app/services/redaction.py`: dict keys matching password / passwd / passphrase / token / api_key /
secret / authorization / private_key / credential(s) / session_key / access_key / cookie → `[REDACTED]`
(recursive, lists included, depth ≤ 8); in text, values after such names (`password=…`,
`"secret": "…"`, `db_passwd: '…'`, `client_secret=…`), bearer / basic credentials and PEM private-key
blocks. Backend `logging` records reach the log as their message only: no traceback.

## 10. API

`GET /api/logs` keeps every old parameter and adds `robot_id` (an id, or `global`; unknown → 404),
`category`, `code`, `request_id`, `task_id`, `session_id`, `before_seq`. Bounded (limit 1..2000, also
clamped in the service), identifiers pattern-checked. Ordering: **`seq` ascending**; when more match
than `limit`, the newest `limit` are returned; `after_seq` / `before_seq` page forward / backward;
equal timestamps never reorder (seq is unique).

## 11. Frontend

Logs page: PageHeader → filters (robot: all / each robot / global; level; category; subsystem;
search; request / task / session id; pause; clear) → severity summary → table (newest first; robot
column shows the entry's own robot or "global") → entry details (all fields, details as text,
correlation ids as links that filter) → robot native audit (read-only). Messages and details are
text (React-escaped); no markup (architecture guard: no `dangerouslySetInnerHTML`).

## 12. Tests

Backend `tests/test_logs.py` (36): compatibility, ordering / paging, bounds, ownership (Booster,
Unitree, global, selection), every command family, correlation (request / task / session),
offline-not-error, redaction (nested, bearer, PEM, quoted), no traceback, script text, details
bound, native audit (normalization, severity, read-only, no runtime), explicit-ownership AST guard.
Updated: Stage 05 global-payload test (entries now name their robot). Frontend: Logs page (7),
queries (4), architecture (2).

## 13. Break checks (restored after each; all caught)

Password visible; nested secret key visible; bearer token visible; teleop entry without robot;
Unitree event assigned to Booster; unbounded query; wrong task correlation; message rendered as HTML;
offline transition forced to ERROR; forwarded command not logged; robot filter leaking another
robot's entries; Unitree audit read building the runtime.

## 14. Stage 31 entry criteria

Logs committed and green; configuration changes can be audited (`category = configuration`) with
redaction of sensitive values.
