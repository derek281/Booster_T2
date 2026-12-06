import type { CapabilityStatus } from "@/types/api";
import { stateLabel } from "@/utils/status";
import { Icon, type IconName } from "./Icon";
import { StatusDot } from "./StatusDot";

const ICON: Record<string, IconName> = {
  locomotion: "locomotion",
  posture: "posture",
  builtin_action: "builtin_action",
  head: "head",
  arms: "arms",
  gripper: "gripper",
  dexterous_hand: "dexterous_hand",
  perception: "perception",
  navigation: "map_pin",
  voice: "voice",
  ai: "ai",
};

export function CapabilityCard({ capability, frozen }: { capability: CapabilityStatus; frozen?: boolean }) {
  const state = frozen ? "STALE" : capability.state;
  return (
    <div className="tile tile--compact" title={capability.detail}>
      <span className="tile__icon">
        <Icon name={ICON[capability.key] ?? "telemetry"} size={22} strokeWidth={1.6} />
      </span>
      <span className="tile__body">
        <span className="tile__label">{capability.label}</span>
        <StatusDot state={state} label={stateLabel(state)} />
      </span>
    </div>
  );
}
