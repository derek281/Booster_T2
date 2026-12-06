import { useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import { useRobotAudio } from "@/hooks/useRobotAudio";
import type { AudioStreamState } from "@/types/audio";
import { EMPTY, fixed } from "@/utils/format";
import type { Tone } from "@/utils/status";

const STATE: Record<AudioStreamState, { label: string; tone: Tone }> = {
  LIVE: { label: "Live", tone: "ok" },
  STALE: { label: "Stale", tone: "stale" },
  CONNECTING: { label: "Connecting", tone: "info" },
  IDLE: { label: "Idle", tone: "neutral" },
  UNAVAILABLE: { label: "Unavailable", tone: "neutral" },
  ERROR: { label: "Error", tone: "error" },
};
/** The meter spans this range of dBFS (quieter reads as empty). */
const FLOOR_DB = -60;

const meter = (db: number | null) => (db === null ? 0 : Math.round(100 * Math.min(1, Math.max(0, (db - FLOOR_DB) / -FLOOR_DB))));

/**
 * The robot's microphone. It streams only while someone listens: "Listen"
 * opens the live audio (and holds the robot's capture session), "Stop"
 * closes it. The level meter is the robot's own sound, never simulated.
 */
export function MicrophonePanel() {
  const [listening, setListening] = useState(false);
  const audio = useRobotAudio(listening);
  const s = audio.snapshot;
  const state = s ? STATE[s.state] : { label: "Loading", tone: "neutral" as Tone };
  const canListen = s !== null && s.available && s.state !== "UNAVAILABLE";

  return (
    <Panel
      title="Microphone"
      icon="voice"
      className="sa-mic"
      bodyClassName="mic"
      meta={<StatusDot state={null} tone={state.tone} label={state.label} title={s?.detail} strong />}
      frozen={audio.frozen}
    >
      {!s ? (
        <p className="muted">{audio.missing ?? "Reading the microphone status…"}</p>
      ) : (
        <>
          <div className="mic__meter" aria-label="Sound level" title={s.level_dbfs === null ? "No sound frames" : `${fixed(s.level_dbfs, 0)} dBFS`}>
            <span className="mic__level" style={{ ["--level" as string]: `${meter(s.level_dbfs)}%` }} />
            {s.peak_dbfs !== null && <span className="mic__peak" style={{ ["--peak" as string]: `${meter(s.peak_dbfs)}%` }} />}
          </div>
          <dl className="mic__kv">
            <div>
              <dt>Level</dt>
              <dd className="mono">{s.level_dbfs === null ? EMPTY : `${fixed(s.level_dbfs, 0)} dBFS`}</dd>
            </div>
            <div>
              <dt>Format</dt>
              <dd className="mono">{s.sample_rate ? `${s.sample_rate / 1000} kHz · ${s.channels ?? "?"} ch` : EMPTY}</dd>
            </div>
            <div>
              <dt>Frames</dt>
              <dd className="mono">{s.fps === null ? EMPTY : `${fixed(s.fps, 0)} /s`}</dd>
            </div>
          </dl>
          <div className="mic__actions">
            <button
              type="button"
              className={`btn ${listening ? "btn--danger" : "btn--primary"}`}
              disabled={!canListen && !listening}
              onClick={() => setListening((on) => !on)}
              title={canListen ? "Play the robot's microphone here (it streams only while you listen)" : s.detail}
            >
              <Icon name="voice" size={15} /> {listening ? "Stop listening" : "Listen"}
            </button>
            {listening && s.stream_url && <audio className="mic__player" src={s.stream_url} autoPlay controls aria-label="Robot microphone" />}
          </div>
          <p className="mic__detail muted">{s.detail}</p>
        </>
      )}
    </Panel>
  );
}
