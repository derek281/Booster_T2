import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import type { LiveView } from "@/hooks/useLiveView";
import type { TeleopStatus } from "@/types/api";
import type { ExecutionMode } from "@/types/common";
import { fixed, formatAge, formatTimestamp } from "@/utils/format";
import { MOTION_LABELS, type MotionKey } from "@/utils/keyboardTeleop";

function CommandAxis({ label, value, unit, limit, color }: { label: string; value: number; unit: string; limit: number; color: string }) {
  const supported = limit > 0;
  const ratio = supported ? Math.max(-1, Math.min(1, value / limit)) : 0;
  return (
    <div className="cmd-axis" style={{ ["--metric-color" as string]: color }}>
      <div className="cmd-axis__value">
        <span className="cmd-axis__label">
          {label} ({unit})
        </span>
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
          <span>{supported ? `-${limit.toFixed(2)}` : "n/a"}</span>
          <span>0.00</span>
          <span>{supported ? limit.toFixed(2) : "n/a"}</span>
        </div>
      </div>
    </div>
  );
}

const MODE_TEXT: Record<ExecutionMode, string> = { MOCK: "Mock", DRY_RUN: "Dry run", PHYSICAL: "Physical" };

/** "Forward + Rotate left", "STOP" or "None": what the held keys ask for. */
function commandName(teleop: KeyboardTeleop): string {
  if (teleop.state.stopLatched) return "STOP";
  const held = (Object.keys(MOTION_LABELS) as MotionKey[]).filter((m) => teleop.state.motion[m]);
  return held.length ? held.map((m) => MOTION_LABELS[m].caption).join(" + ") : "None";
}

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
      title="Current Command"
      icon="telemetry"
      className="cmd ta-cmd"
      meta={<StatusBadge state={sending ? "ACTIVE" : blockReason ? "UNAVAILABLE" : "IDLE"} label={sending ? "SENDING" : blockReason ? "NOT SENDING" : "IDLE"} size="sm" />}
    >
      <p className="cmd__name" title="Requested by keyboard">
        Command: <strong>{commandName(teleop)}</strong>
      </p>
      <CommandAxis label="Linear X" value={command.command.vx} unit="m/s" limit={limits.vx_max} color="var(--series-vy)" />
      <CommandAxis label="Linear Y" value={command.command.vy} unit="m/s" limit={limits.vy_max} color="var(--series-vy)" />
      <CommandAxis label="Angular Z" value={command.command.vyaw} unit="rad/s" limit={limits.vyaw_max} color="var(--series-vyaw)" />

      <div className="cmd__reported" title={reported?.reason ? `Decision ${reported.reason}` : undefined}>
        <span className="cmd__subhead">Reported</span>
        {reported?.command ? (
          <span className={`cmd__values mono ${stale ? "cmd__values--stale" : ""}`}>
            {`vx ${fixed(reported.command.vx)} · vy ${fixed(reported.command.vy)} · vyaw ${fixed(reported.command.vyaw)}`}
          </span>
        ) : (
          <span className="cmd__empty muted">{reported ? "No accepted command reported" : "No command data from the robot's teleop path"}</span>
        )}
        <StatusBadge state={verdict} label={verdictText.toUpperCase()} size="sm" title={age?.received ? `status ${formatAge(age.ageMs)} old` : "no status"} />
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
      </p>
    </Panel>
  );
}
