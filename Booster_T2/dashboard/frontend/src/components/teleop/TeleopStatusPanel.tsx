import { BoolIndicator } from "@/components/BoolIndicator";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";
import { formatAge, formatTimestamp } from "@/utils/format";
import { teleopTone } from "@/utils/status";

/** The robot's teleop path decision (authoritative), from its telemetry (Booster: the ROS teleop core). */
export function TeleopStatusPanel({
  snap,
  view,
  lastSentAt,
}: {
  snap: DashboardSnapshot;
  view: LiveView;
  lastSentAt: number | null;
}) {
  const t = snap.teleop;
  const age = view.ageOf(t.freshness);
  const stale = age.stale;
  const state = stale && t.freshness.received ? "STALE" : t.state;
  const sent = lastSentAt === null ? null : new Date(lastSentAt);
  return (
    <Panel
      title="Teleop Path Status"
      icon="teleop_path"
      frozen={view.frozen}
      meta={<StatusBadge state={state} tone={teleopTone(state)} variant="solid" size="sm" title={t.reason ? `Reason: ${t.reason}` : undefined} />}
      className="tstat ta-status"
    >
      <BoolIndicator label="Command Valid" value={t.valid} trueText="Yes" falseText="No" falseTone="warn" stale={stale} />
      <BoolIndicator label="Deadman" value={t.deadman} trueText="ON (Z key)" falseText="OFF (Z key)" stale={stale} />
      <BoolIndicator label="Execute Requested" value={t.execute_requested} trueText="ON (X key)" falseText="OFF (X key)" trueTone="active" stale={stale} />
      <BoolIndicator label="Watchdog" value={t.watchdog_ok} trueText="OK" falseText="TIMEOUT" falseTone="warn" stale={stale} />
      <BoolIndicator label="Stop Required" value={t.stop_required} trueText="Yes" falseText="No" trueTone="warn" stale={stale} />
      <BoolIndicator
        label="Dry Run Only"
        value={t.dry_run_only}
        trueText="Yes"
        falseText="No (PHYSICAL)"
        hint="Yes: physical execution is disabled; the teleop path validates only"
        trueTone="dryrun"
        falseTone="error"
        stale={stale}
      />
      <p className="tstat__foot mono">
        <span>{sent ? `Last sent ${formatTimestamp(lastSentAt)}` : "Nothing sent yet"}</span>
        <span className={stale ? "tstat__stale" : "tstat__fresh"} title="Age of the teleop status message">
          {age.received ? `${stale ? "Stale" : "Fresh"} (${formatAge(age.ageMs)})` : "No status"}
        </span>
        {t.reason && <span className="tstat__reason" title="Reason">{t.reason}</span>}
      </p>
    </Panel>
  );
}
