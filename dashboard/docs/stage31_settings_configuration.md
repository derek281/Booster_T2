# Shared dashboard — Stage 31: Settings page and robot-neutral configuration model

| | |
|---|---|
| Built on | Stage 30 (`cf35f86`) |
| Scope | configuration field inventory, domains, a common field descriptor, robot-owned fields declared by adapters, protected runtime facts, validated changes with revisions, schema-driven Settings page |
| Result | **PASS** (software). G25 **reduced** (the common model no longer assumes Booster; the legacy `/api/config` alias stays mixed for compatibility) |

## 1. Old `/api/config` (audit)

Read-only, built from `Settings` (environment `DASHBOARD_*` only) plus the attached robot's
adapter: version, `feed_robot_id`, identity (`robot_model`, hard-coded `"T2 · 31 DoF"`, sdk, ROS
distro, workstation), mode / mock scenario, telemetry Hz, ROS domain / namespace, the six Booster
bridge topics, five Booster robot topics, Booster limits, teleop defaults, watchdog, deadman lease,
stale thresholds, log buffer, robot summary rate, network (host, port, local only, RMW), execution
facts. Mixed global and Booster scope (G25). Frontend: Settings cards (mostly disabled
placeholders: camera, perception, navigation, manipulation, AI, profiles), theme, a client-side
export of the raw config; Teleop uses the gated legacy config (limits, step defaults); Sidebar
uses version / mode. Unitree settings (`DASHBOARD_UNITREE_R1_INTERFACE`,
`DASHBOARD_UNITREE_R1_INITIALIZE_DDS`, `UNITREE_R1_ROOT`) were not shown at all.

## 2. Field inventory and domains

| Domain | Declared by | Fields (editable in **bold**) |
|---|---|---|
| dashboard | common (`app/config/schema.py`) | version, host (loopback by design), port (start script), **mock_mode**, **mock_scenario**, **telemetry_hz (live)**, **log_buffer_size**, data_dir (environment) |
| common | common | local_only, log_query_limit, replay_import_limit, ai_planner (mock), command_target (explicit robot) |
| booster_t2 | `BoosterT2Adapter.config_fields()` | identity.variant, workspace, replay_root, **ros_domain_id**, **ros_namespace**, **robot_topics.* (5)**, bridge topics (6, contract), **stale.* (5)**, limits.* (3, safety: code review only), **teleop_defaults.* (3, live, ≤ limit)**, deadman_lease_ms, teleop_watchdog_ms, robot_summary_hz |
| unitree_r1 | `UnitreeR1Adapter.config_fields()` | network_interface, initialize_dds, workspace, audit_enabled (all environment-owned / read-only) |
| protected | config service, from runtime manager, health and the Stage 22 policy | active robot, physical execution policy, per robot: runtime owner, runtime state, connection, physical execution allowed, hardware acceptance, every physical prerequisite (Unitree: commands enabled, runtime loaded, initialized, armed, DDS owned) |

UI preferences (theme, sidebar) stay browser-local (`localStorage`), listed as such.

## 3. Field schema (`ConfigField`)

key, domain, robot_id, label, description, type (int / float / bool / str / enum / path),
effective_value, configured_value (shown when it differs: pending restart or environment
override), default_value, source (default / environment / persisted / runtime / code), units,
editable, restart_required, pending_restart, persistable, sensitive, env, enum_values,
minimum / maximum, pattern, read_only_reason. `GET /api/config/schema` → `ConfigView{schema_version,
revision, sections[{domain, robot_id, label, fields}], issues, persistence, browser_local}`.

## 4. Mutability, validation, apply semantics

`PATCH /api/config/values {expected_revision, values}` (extra fields forbidden):

* stale revision → 409 `REVISION_CONFLICT` (new error code);
* every key checked first: unknown → `unknown`; `protected.*` → `protected`; not editable →
  `read_only` (with the reason); invalid → `invalid` (strict types: no strings for numbers, no bools
  for ints, finite numbers only, ranges, enums, patterns for topic / namespace names, text ≤ 256,
  cross-field: teleop step ≤ the axis limit); any refusal → 422 with the list, **nothing applied**;
* live fields (telemetry rate → the hub's period; teleop step defaults → the legacy config the
  Teleop page reads) apply at once; restart-required values are configured and shown **pending**
  (the effective value is the running one); an environment variable keeps the effective value
  (`environment_overridden`); the revision increments; one `configuration` log entry (sensitive
  values redacted).

Protected facts are never accepted, and no field can enable physical execution, accept hardware,
arm or initialize a robot, or bypass safety (tested on the whole editable set).

## 5. Sensitive fields

`sensitive` fields return `[REDACTED]` for effective / configured / default values and are logged
redacted. No production field is sensitive today (no secret is configured through the dashboard);
the mechanism is tested with a test-only field.

## 6. Booster / Unitree

Booster's topics, limits, teleop defaults, thresholds and identity are only in the `booster_t2`
section (robot_id booster_t2). Unitree's interface, DDS request and root are read from the R1
runtime factory's configuration (environment only): reading Settings never builds `R1Robot`
(tested with a factory that fails if called); whether DDS is actually owned and the session
state are protected facts.

## 7. Restart semantics

A restart-required change is configured, not active: `effective_value` stays the running value,
`configured_value` and `pending_restart` say what happens at the next start. In Stage 31 the
configured values live in memory (lost on restart); Stage 32 persists them.

## 8. Frontend

Settings: PageHeader (reload) → Changes (revision, apply / discard, applied / after restart /
kept by environment, refusals per field) and This Browser (theme) → Dashboard → Common policy →
Booster T2 → Unitree R1 → Protected runtime status (no inputs). Inputs exist only for editable
fields. Removed: the placeholder cards, the client-side raw export (Stage 32 adds a validated
export), the hard-coded identity text (architecture guard).

## 9. G25

Closed for the common configuration model and the Settings page (Booster scope is a robot
section). The legacy `GET /api/config` (Sidebar, Teleop) still mixes global and Booster feed
fields, labelled by `feed_robot_id` → **reduced**.

## 10. Tests

Backend `tests/test_config.py` (39); route classification and adapter contract updated.
Frontend: Settings page (7), architecture (3), isolation (Settings labels by robot). Updated:
Stage 05 guard (Settings no longer reads the legacy config).

## 11. Break checks (restored after each; all caught)

Physical-execution toggle as a setting; "Enable physical" control on the page; hardware acceptance
editable; protected keys not refused; Unitree "armed" editable; Booster topic moved to common;
Unitree Settings read building the runtime; range check skipped; sensitive value shown; Booster
fields shown in the Unitree section.

## 12. Stage 32 entry criteria

A store interface (`ConfigStore`: revision, values, save with expected revision, info) that a
versioned file store can replace; `settings_path` on restart-required fields for startup
application; protected facts outside the store.
