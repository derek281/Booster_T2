import { BoolIndicator } from "@/components/BoolIndicator";
import { MetricCard } from "@/components/MetricCard";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";
import { formatAge } from "@/utils/format";
import { teleopTone } from "@/utils/status";

/**
 * Motion status as decided by the ROS teleop core. Velocities are the core's
 * *accepted* command (zeroed whenever a stop is required), not the operator's
 * raw request and not measured robot velocity.
 */
export function MotionStatusPanel({ snap, view }: { snap: DashboardSnapshot; view: LiveView }) {
  const { teleop, limits } = snap;
  const age = view.ageOf(teleop.freshness);
  const stale = age.stale;
  const cmd = teleop.command;
  const state = stale && teleop.freshness.received ? "STALE" : teleop.state;

  return (
    <Panel
      title="Motion Status"
      frozen={view.frozen}
      meta={<StatusBadge state={state} tone={teleopTone(state)} variant="solid" size="sm" title={teleop.reason ?? undefined} />}
      className="ov-motion"
      bodyClassName="motion"
    >
      <div className="motion__axes">
        <MetricCard label="vx" unit="m/s" value={stale ? null : cmd?.vx} limit={limits.vx_max} color="var(--series-vx)" stale={stale} />
        <MetricCard label="vy" unit="m/s" value={stale ? null : cmd?.vy} limit={limits.vy_max} color="var(--series-vy)" stale={stale} />
        <MetricCard label="vyaw" unit="rad/s" value={stale ? null : cmd?.vyaw} limit={limits.vyaw_max} color="var(--series-vyaw)" stale={stale} />
      </div>

      <div className="motion__flags">
        <BoolIndicator label="Deadman" value={teleop.deadman} trueText="ON" falseText="OFF" stale={stale} />
        <BoolIndicator label="Execute Request" value={teleop.execute_requested} trueText="ON" falseText="OFF" trueTone="active" stale={stale} hint="Operator intent only; the core remains dry-run" />
        <BoolIndicator label="Watchdog" value={teleop.watchdog_ok} trueText="OK" falseText="TIMEOUT" falseTone="warn" stale={stale} />
        <BoolIndicator
          label="Command Freshness"
          value={teleop.freshness.received ? !stale : null}
          trueText="FRESH"
          falseText="STALE"
          falseTone="stale"
          sub={age.ageMs !== null ? `(${formatAge(age.ageMs)})` : undefined}
          hint="Teleop status age vs its stale threshold"
        />
        <BoolIndicator label="Stop Required" value={teleop.stop_required} trueText="Yes" falseText="No" trueTone="warn" stale={stale} />
        <BoolIndicator label="Dry-run Only" value={teleop.dry_run_only} trueText="DRY RUN" falseText="LIVE" trueTone="dryrun" falseTone="error" stale={stale} />
      </div>

      <div className="motion__footer">
        <span className="muted">Core decision</span>
        <span className="mono">{teleop.reason ?? "—"}</span>
        <span className="motion__note">Accepted command, not measured velocity</span>
      </div>
      {teleop.error && (
        <p className="inline-error tone-error" role="alert">
          Teleop status: {teleop.error}
        </p>
      )}
    </Panel>
  );
}
