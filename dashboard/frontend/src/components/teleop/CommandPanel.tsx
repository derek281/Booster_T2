import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import type { TeleopStatus } from "@/types/api";

function CommandAxis({
  label,
  value,
  unit,
  limit,
  color,
}: {
  label: string;
  value: number;
  unit: string;
  limit: number;
  color: string;
}) {
  const ratio = Math.max(-1, Math.min(1, value / limit));
  return (
    <div className="cmd-axis" style={{ ["--metric-color" as string]: color }}>
      <div className="cmd-axis__value">
        <span className="cmd-axis__label">{label}</span>
        <span className="cmd-axis__number mono">
          {value.toFixed(2)} <small>{unit}</small>
        </span>
      </div>
      <div className="cmd-axis__scale" aria-hidden>
        <div className="metric__track">
          {Array.from({ length: 11 }, (_, i) => (
            <span key={i} className={`metric__tick ${i === 5 ? "metric__tick--zero" : ""}`} style={{ left: `${i * 10}%` }} />
          ))}
          <span className="metric__marker" style={{ left: `${50 + ratio * 50}%` }} />
        </div>
        <div className="cmd-axis__ends mono">
          <span>-{limit.toFixed(2)}</span>
          <span>0</span>
          <span>{limit.toFixed(2)}</span>
        </div>
      </div>
      <div className="cmd-axis__limit">
        Limit<span className="mono">±{limit.toFixed(2)}</span>
      </div>
    </div>
  );
}

/** The velocity the keyboard is requesting right now (before the core decides). */
export function CommandPanel({ teleop, status }: { teleop: KeyboardTeleop; status: TeleopStatus | null }) {
  const { command, limits, state, presets, blockReason } = teleop;
  const preset = presets.find((p) => p.id === state.preset);
  const valid = status?.valid;
  return (
    <Panel
      title="Current Command (Software)"
      meta={
        valid === null || valid === undefined ? (
          <StatusDot state="UNAVAILABLE" />
        ) : (
          <StatusDot state={null} tone={valid ? "ok" : "warn"} label={valid ? "Valid" : "Not accepted"} strong title={status?.reason ?? undefined} />
        )
      }
      className="cmd ta-cmd"
    >
      <CommandAxis label="Linear X (vx)" value={command.command.vx} unit="m/s" limit={limits.vx_max} color="var(--series-vx)" />
      <CommandAxis label="Linear Y (vy)" value={command.command.vy} unit="m/s" limit={limits.vy_max} color="var(--series-vy)" />
      <CommandAxis label="Yaw (vyaw)" value={command.command.vyaw} unit="rad/s" limit={limits.vyaw_max} color="var(--series-vyaw)" />
      <p className="cmd__foot">
        <span>
          Preset <strong>{preset?.label}</strong>
          {command.factor !== 1 && <> · ×{command.factor}</>}
          {command.clamped && <span className="cmd__clamped"> · clamped to limit</span>}
        </span>
        <span className={blockReason ? "cmd__blocked" : "muted"}>{blockReason ?? "Requested by keyboard; the teleop core decides"}</span>
      </p>
    </Panel>
  );
}
