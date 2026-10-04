# Shared dashboard — Stage 29: Replay page and recorded-session playback

| | |
|---|---|
| Built on | Stage 28 (`c31524a`), test-stability fix `178bac2` |
| Scope | Booster replay contract audit, robot-neutral session / frame model, approved replay roots, bounded reads, seek, data-only import, Replay page with a deterministic timeline |
| Result | **PASS** (software). Replay is observational: no command path, isolated from live state, `source = REPLAY` everywhere |

## 1. Booster replay contract (audit; C++ not changed or used)

| Item | Found (Section 30 / 31) |
|---|---|
| Writer | `TelemetryLogger` appends to `logs/telemetry/telemetry.jsonl` (rotation beside it) |
| Line format | one JSON object per line: `{"timestamp_ns", "sequence", "source", "payload": {...}}` |
| Session metadata | none in the file: `ReplayArtifact.session_id` / `robot_id` are optional and not in the JSONL |
| Timestamps | unsigned nanoseconds; the loader requires the key; the validator rejects 0 |
| Ordering | `ReplayValidator`: timestamps non-decreasing (equal allowed), sequence strictly increasing |
| Source | non-empty string; `ReplayChannelFromSource` maps 16 known sources (`imu`, `odometry`, `low_level_state`, `remote_controller`, `posture_state`, `arm_state`, `head_state`, `battery_state`, `system_health`, `mode_status`, `keyboard_teleop`, `gamepad_teleop`, `locomotion_supervisor`, `action_validation`, `action_sequence`, `trained_trajectory`); others → `GENERIC` |
| Payload | must be a JSON object (`{...}`), kept as text by the C++ loader |
| Errors | any missing key / bad line → whole file rejected; empty file → "empty replay" |
| Engine | `ReplayEngine`: IDLE / RUNNING / FINISHED, frame steps |
| Data on disk | `logs/telemetry/` and `docs/section31/` are empty: no recorded sessions |

## 2. Common session model (`app/models/replay.py`)

`ReplaySessionInfo{session_id, robot_id (the recording robot; None only for a file whose header
names no registered robot), robot_display_name, robot_model, schema_version, source_type
(booster_section30 | dashboard), source = REPLAY, file_name (never a path), status (valid | invalid |
empty | unsupported_schema), started_at_ns, ended_at_ns, duration_ns, frame_count,
available_streams[{name, kind, frames}], created_at, notes, issues[{severity, code, message, line}]}`.
Validators: a readable session has an owner; only a valid session has frames.

## 3. Common frame model

`ReplayFrame{sequence, timestamp_ns, offset_ns, robot_id, stream, kind (telemetry | command_event |
log | unknown), payload (JSON object, data only), source = REPLAY}`. `offset_ns` (from the session
start) is what the browser uses: absolute nanoseconds exceed exact JavaScript numbers.

## 4. Sources and discovery roots

Explicit roots only, non-recursive, regular files only (symlinks skipped), at most 200 files per
root, 64 MiB per file, 1 MiB per line, 200 000 frames per session:

| Root | Declared by | Format |
|---|---|---|
| `<booster_t2 workspace>/logs/telemetry/*.jsonl` | `BoosterT2Adapter.replay_sources()` | Section 30 JSONL, owner booster_t2, id `booster_t2-<file stem>` |
| `<DASHBOARD_DATA_DIR>/replay/*.replay.jsonl` (default `~/.local/share/robot_dashboard`) | settings (`data_dir`) | dashboard format: `replay_session` header (schema 1, session_id, robot_id, notes) + frames `{sequence, timestamp_ns, stream, payload}` |
| Unitree | none (`replay_sources()` default `[]`) | no Unitree recordings exist; none faked |

Missing / empty roots give an empty list (issues `root_missing`). Validation follows the C++
validator: malformed line, timestamp regression, duplicate or decreasing sequence → the session is
**invalid** (no frames served, nothing reordered); sequence gaps and unknown streams are warnings;
a newer schema is `unsupported_schema` (its header is not trusted); an empty file is `empty`. JSON is
strict (no NaN / Infinity); integers must be integers (no bool / float / string).

## 5. API (bounded)

| Route | |
|---|---|
| `GET /api/replay/sessions` | metadata of every discovered session + roots + root issues |
| `GET /api/replay/sessions/{id}` | one session |
| `GET /api/replay/sessions/{id}/frames?after_sequence&limit&stream` | page of ≤ 1000 frames (default 200), cursor `next_after_sequence` |
| `GET /api/replay/sessions/{id}/state?offset_ns` (or `at_ns`) | seek: latest frame of each telemetry stream at or before the instant, plus the last ≤ 50 command / log events |
| `POST /api/replay/import` | data-only import (§9) |

Invalid / empty sessions: frames and state → 422. Parsed sessions are cached (4).

## 6. Timeline (`utils/replayTimeline.ts`)

Pure state machine on an injected clock: STOPPED, PLAYING, PAUSED, SEEKING, ENDED, ERROR; position,
duration, rate (0.25×, 0.5×, 1×, 2×, 4×: on-screen speed only), anchor while playing. Seek → SEEKING
→ the state at the position is read → settle (resume playing, pause, or ENDED). Ticks every 100 ms
while playing. Replies for an older request are dropped, so a seek never shows another position's
state. Seek reconstructs from frames at or before the instant; nothing is interpolated.

## 7. Live / replay isolation

Backend: `ReplayService` holds the registry (for roots and names) and files; no robot path, command
service, telemetry hub or runtime. Frontend: `replayStore` is its own store, not reset by robot
selection (sessions belong to their recording robot) and never written into the telemetry, health,
sensor or other robot-scoped stores; replay files read no active robot. Tested by comparing live
telemetry / health before and after replay reads, with every command entry point replaced by a
function that fails the test.

## 8. Command-event policy

Recorded teleop, motion, manipulation, navigation and AI task frames are `command_event`s: shown in
"Recorded Events" labelled RECORDED COMMAND, "never sent to a robot". No replay module imports a
command service, teleop client, guard or vendor SDK; no `eval` / `exec` / `compile` / `import_module`
/ subprocess (AST guards). A payload carrying code text stays text (tested: nothing executed).

## 9. File / import validation

`ReplayImportRequest{file_name (plain name, pattern, ≤ 80), content, robot_id?}` (extra fields
forbidden): ≤ 8 MiB; the whole file is validated as in §4 and must be `valid`; a header-less file
needs the `robot_id` of a robot that declares that format (Booster Section 30) and is stored
converted with a header; the session id must be new; the target is `<data_dir>/replay/<name>.replay.jsonl`
(resolved inside it; written to a temp file, fsynced, hard-linked: never overwrites). No data
directory → 503. Nothing is written into a robot project.

## 10. Empty state

The real repository has no recordings: the page shows **No recorded sessions** and the roots it
reads. No demo sessions in production; tests write fixtures into temporary directories.

## 11. Tests

Backend `tests/test_replay.py` (51) with `tests/replay_fixtures.py` (Booster Section 30, generic
Unitree, empty, partial streams, command events, stale sensor, malformed, out-of-order, duplicate
sequence, unknown stream, future schema). Frontend: timeline (6), playback (4), page (5),
architecture (3). Adapter contract and route inventory updated.

| Level | |
|---|---|
| A | models, parser, validation, timeline, page, architecture |
| B | Booster adapter roots with fixtures, Unitree adapter without runtime (spy factory) |
| C | a real T2 Section 30 recording read end to end `[IMPLEMENTED — TEST LATER]` (no recording exists) |

## 12. Break checks (restored after each; all caught)

Command service imported by replay (backend); teleop STOP sent on a recorded event (frontend); live
store overwritten; REPLAY labelled LIVE; owner taken from the active robot; float timestamps
accepted; timestamp regression accepted; content evaluated as code; seek keeping future frames
(backend); a late reply from another position shown (frontend); unbounded frame endpoint; import
path traversal. (One check first passed for the wrong reason, the malformed-line test was isolated,
then it caught it.)

## 13. Stage 30 entry criteria

Replay committed and green; replay activity can be logged with a `session_id` correlation in the
structured log model.
