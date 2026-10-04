import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import type { LiveView } from "@/hooks/useLiveView";
import type { TeleopStatus } from "@/types/api";
import type { ExecutionMode } from "@/types/common";
import { fixed, formatAge, formatTimestamp } from "@/utils/format";

function CommandAxis({ label, value, unit, limit, color }: { label: string; value: number; unit: string; limit: number; color: string }) {
  const supported = limit > 0;
  const ratio = supported ? Math.max(-1, Math.min(1, value / limit)) : 0;
  return (
    <div className="cmd-axis" style={{ ["--metric-color" as string]: color }}>
      <div className="cmd-axis__value">
        <span className="cmd-axis__label">{label}</span>
        <span className="cmd-axis__number mono">
          {supported ? value.toFixed(2) : "—"} <small>{unit}</small>
        </span>
      </div>
      <div className="cmd-axis__scale" aria-hidden>
        <div className="metric__track">
          {Array.from({ length: 11 }, (_, i) => (
            <span key={i} className={`metric__tick ${i === 5 ? "metric__tick--zero" : ""}`} style={{ left: `${i * 10}%` }} />
          ))}
          {supported && (
            <span
              className="cmd-axis__fill"
              style={{ left: `${50 + Math.min(ratio, 0) * 50}%`, width: `${Math.abs(ratio) * 50}%` }}
            />
          )}
          {supported && <span className="metric__marker" style={{ left: `${50 + ratio * 50}%` }} />}
        </div>
        <div className="cmd-axis__ends mono">
          <span>-{limit.toFixed(2)}</span>
          <span>0</span>
          <span>{limit.toFixed(2)}</span>
        </div>
      </div>
      <div className="cmd-axis__limit">
        Limit<span className="mono">{supported ? `±${limit.toFixed(2)}` : "n/a"}</span>
      </div>
    </div>
  );
}

const MODE_TEXT: Record<ExecutionMode, string> = { MOCK: "Mock", DRY_RUN: "Dry run" };

/**
 * What the keyboard requests now and what the robot's teleop path last
 * reported (Stage 13). The request is the operator's input (zero while no key
 * is held); the reported command is robot data and shows an explicit empty
 * state when none was received.
 */
export function CurrentCommandCard({
  teleop,
  status,
  view,
  executionMode,
}: {
  teleop: KeyboardTeleop;
  status: TeleopStatus | null;
  view: LiveView;
  executionMode: ExecutionMode | null;
}) {
  const { command, limits, state, presets, blockReason, lastSentAt } = teleop;
  const preset = presets.find((p) => p.id === state.preset);
  const sending = !blockReason && (state.deadman || command.moving);
  const age = status ? view.ageOf(status.freshness) : null;
  const reported = status && age?.received ? status : null;
  const stale = age?.stale ?? true;
  const verdict = !reported ? "UNAVAILABLE" : stale ? "STALE" : reported.valid === true ? "OK" : reported.valid === false ? "WARN" : "UNKNOWN";
  const verdictText = !reported ? "No data" : stale ? "Stale" : reported.valid === true ? "Accepted" : reported.valid === false ? "Not accepted" : "Unknown";

  return (
    <Panel
      title="Current command"
      className="cmd ta-cmd"
      meta={<StatusBadge state={sending ? "ACTIVE" : blockReason ? "UNAVAILABLE" : "IDLE"} label={sending ? "SENDING" : blockReason ? "NOT SENDING" : "IDLE"} size="sm" />}
    >
      <h3 className="cmd__subhead">Requested by keyboard</h3>
      <CommandAxis label="Linear X (vx)" value={command.command.vx} unit="m/s" limit={limits.vx_max} color="var(--series-vx)" />
      <CommandAxis label="Linear Y (vy)" value={command.command.vy} unit="m/s" limit={limits.vy_max} color="var(--series-vy)" />
      <CommandAxis label="Angular Z (vyaw)" value={command.command.vyaw} unit="rad/s" limit={limits.vyaw_max} color="var(--series-vyaw)" />

      <div className="cmd__reported">
        <h3 className="cmd__subhead">
          Reported by the teleop path <StatusBadge state={verdict} label={verdictText.toUpperCase()} size="sm" title={reported?.reason ?? undefined} />
        </h3>
        {reported?.command ? (
          <p className={`cmd__values mono ${stale ? "cmd__values--stale" : ""}`}>
            {`vx ${fixed(reported.command.vx)} · vy ${fixed(reported.command.vy)} · vyaw ${fixed(reported.command.vyaw)}`}
          </p>
        ) : (
          <p className="cmd__empty muted">{reported ? "No accepted command reported" : "No command data from the robot's teleop path"}</p>
        )}
        <p className="cmd__meta">
          {`${reported?.reason ? `Decision ${reported.reason} · ` : ""}${age?.received ? `status ${formatAge(age.ageMs)} old` : "no status"}`}
        </p>
      </div>

      <p className="cmd__foot">
        <span>
          {[
            `Preset ${preset?.label ?? "—"}${command.factor !== 1 ? ` ×${command.factor}` : ""}`,
            executionMode ? MODE_TEXT[executionMode] : "no execution mode",
            `last sent ${lastSentAt === null ? "never" : formatTimestamp(lastSentAt)}`,
          ].join(" · ")}
          {command.clamped && <span className="cmd__clamped"> · clamped to limit</span>}
        </span>
        <span className={blockReason ? "cmd__blocked" : "muted"}>{blockReason ?? "The robot's teleop path decides"}</span>
      </p>
    </Panel>
  );
}
