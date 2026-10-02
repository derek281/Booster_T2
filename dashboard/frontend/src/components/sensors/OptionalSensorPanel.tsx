import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";

interface OptionalSensorPanelProps {
  title: string;
  icon: IconName;
  sensor: string;
  className?: string;
}

/** Optional sensor that is not configured. Configuration is not implemented yet. */
export function OptionalSensorPanel({ title, icon, sensor, className = "" }: OptionalSensorPanelProps) {
  return (
    <Panel
      title={title}
      className={className}
      bodyClassName="optsensor"
      meta={<StatusDot state={null} tone="neutral" label="N/A" title={`${sensor} not configured`} strong />}
    >
      <Icon name={icon} size={30} strokeWidth={1.5} />
      <span>{sensor} not configured</span>
      <button type="button" className="btn" disabled title="Sensor configuration is not implemented yet">
        Configure
      </button>
    </Panel>
  );
}
