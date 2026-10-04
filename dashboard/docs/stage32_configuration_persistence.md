# Shared dashboard — Stage 32: configuration persistence, validation and import / export

| | |
|---|---|
| Built on | Stage 31 (`0b3c09a`) |
| Scope | durable configuration for editable fields, startup load with precedence, atomic writes, revisions and conflicts, backup / rollback, previewed import, safe export |
| Result | **PASS** (software) |

## 1. Sources and precedence

| Source | Holds | Precedence |
|---|---|---|
| runtime facts | active robot, runtime / connection state, physical permission, hardware acceptance, Unitree initialized / armed / commands enabled, DDS ownership | authoritative; never configured, persisted, imported or exported |
| environment | `DASHBOARD_*`, `ROS_DOMAIN_ID`, `DASHBOARD_UNITREE_R1_*`, `UNITREE_R1_ROOT` | wins over persisted values (read when the backend starts) |
| persisted file | editable, non-sensitive fields | over code defaults |
| code defaults | `Settings`, adapter field specs | fallback |
| browser-local | theme, sidebar | this browser only |

A field set by the environment shows `source = environment`, its effective (environment) value
and, separately, the configured value that would apply without the variable. The process
environment is never changed.

## 2. Persistable scope

Persisted: editable, non-sensitive fields (dashboard: mock mode, mock scenario, telemetry rate, log
buffer; Booster: ROS domain / namespace, robot topics, stale thresholds, teleop step defaults).
Never persisted: protected runtime facts, read-only fields (limits, deadman lease, Unitree
environment-owned settings, data directory, host / port), sensitive fields (kept for the session
only; none exist in production today), current commands / tasks.

## 3. File, format, schema and revision

`<DASHBOARD_DATA_DIR>/config/dashboard_config.json` (default `~/.local/share/robot_dashboard/config/`,
the dashboard's own directory) and `dashboard_config.prev.json` (backup). Human-readable JSON,
indented, sorted: `{"schema_version": 1, "revision": N, "saved_at": "...", "values": {"<domain>": {"<key>": value}}}`.
Persistence is refused (and nothing written) when the directory is inside a registered robot
project (Booster or Unitree workspace); then changes return 503 and the page says so. Supported:
schema 1, and schema 0 (flat `{"values": {"<domain>.<key>": value}}`, migrated on load); any other
version is refused and the file is **not overwritten** (a newer dashboard wrote it).

## 4. Startup load

Before any service reads the settings: read the file → structural parse (strict JSON, size ≤ 256 KiB,
known top-level fields, storable domains, key syntax) → every value validated against its field
(editable, persistable, type, range, enum, pattern, cross-field) → **all or nothing**: any refusal
applies nothing and reports `persisted_config_invalid` (defaults and environment apply; the file is
kept as it is) → restart-required values applied to `Settings` unless their environment variable is
set → services built (log buffer, telemetry rate, Booster topics and thresholds use them) → live
values (teleop step defaults) resolved from the configured values.

## 5. Atomic write, backup, rollback

serialize → re-parse (what is written must read back) → temp file in the same directory → flush +
fsync → current file copied atomically to the backup → `os.replace` → directory fsync. A failure at
any step (tested: replace and fsync failing) raises 503, leaves the previous file byte-identical,
removes the temp file and applies nothing (in-memory values, hooks and revision unchanged).
`POST /api/config/rollback {expected_revision}` restores the backup's values (validated like an
import; nothing to restore → 404), applies live values again and writes a new revision.

## 6. Revisions and conflicts

Every successful change increments the revision (file and API). `PATCH /api/config/values`,
import apply and rollback name the revision they were made from; a stale one is 409
`REVISION_CONFLICT` and overwrites nothing (tested with four concurrent writers: one succeeds).

## 7. Import

`POST /api/config/import/preview {content}` (≤ 64 KiB, strict JSON, data only): changes (current →
new, restart required, environment keeps its value), unchanged, refused entries with reasons
(protected, unknown: incl. path-like keys and unknown domains, read_only, invalid), `can_apply`.
Nothing is changed by a preview. `POST /api/config/import/apply {content, expected_revision}`:
validated again, **all or nothing** (any refused entry → 422, nothing applied), then persisted like a
change. There is no file name or path in an import: nothing is written where an import says.

## 8. Export

`GET /api/config/export`: the persisted values only, grouped by domain, with schema version,
revision and time. Never secrets, protected facts, hardware acceptance, physical policy,
runtime / session state (tested on the file and the export).

## 9. Restart-required semantics

A restart-required value is persisted at once and shown as configured / pending; the effective
value stays the running one until the next start, where it is applied (`source = persisted`,
not pending). A pending value is never shown as active.

## 10. Frontend

Settings: Changes (revision, apply / discard, results, configuration issues such as an invalid or
refused file) → Saved Configuration (location, Export download, Roll back, Import: file → preview of
changes / refusals → explicit "Apply import" (disabled when anything is refused) / "Discard
import") → This Browser (theme) → configuration sections. The browser's file picker is the only file
access; no path is entered.

## 11. Tests

Backend `tests/test_config_persistence.py` (41): no file, valid file, precedence (persisted over
default, environment over persisted, runtime facts never from the file), invalid files (7 kinds) not
applied, migration, future schema refused and kept, save format / backup / no temp files, write
failures (replace, fsync), stale revision, concurrent writers, pending restart across a restart,
secrets and runtime facts never written, export / import round trip, 14 refused imports, size limit
at the exact boundary, strict documents, import revision, rollback, no writes into the Unitree or
Booster project (and a stand-in workspace), default data directory outside every robot project.
Replay import now refuses a data directory inside a robot project too. Frontend: import / rollback
actions (4), Settings preview (1), architecture (1).

## 12. Break checks (restored after each; all caught)

Invalid persisted file partly applied (persisted physical enable); refused import partly applied
(imported hardware acceptance); secret exported; non-atomic write; stale revision overwriting;
persistence into a robot project (stand-in workspace, so the real Unitree project is never touched);
future schema accepted; import applied during preview (backend); pending restart value shown active;
runtime state persisted; frontend applying an import on preview. Path traversal has no mutation
target here (an import carries no file name or path); path-like keys are refused as unknown keys,
and file-name traversal is covered by the replay import (Stage 29).

## 13. Stage 33 entry criteria

Configuration is durable, versioned and validated; protected facts stay outside it; Stages 29–32
committed and green.
