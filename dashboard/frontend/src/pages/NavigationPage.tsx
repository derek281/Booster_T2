import {
  NavCameraPanel,
  NavControlsPanel,
  NavMetricsPanel,
  NavStatusPanel,
  NO_NAV,
  ObstacleSettingsPanel,
  PathPlanningPanel,
  PointCloudPanel,
} from "@/components/navigation/NavPanels";
import { OdometryMapPanel } from "@/components/navigation/OdometryMapPanel";
import { useSensorView } from "@/hooks/useSensorView";

const MODES = ["Manual Goal", "Auto Explore", "Follow Me", "Waypoint"];

/**
 * Localization, mapping and autonomous navigation. No navigation stack is
 * integrated yet: the robot pose and trail come from /odometer_state, the
 * rest shows N/A, and only STOP (the teleop STOP) can be sent.
 */
export function NavigationPage() {
  const sensors = useSensorView(true);
  const odom = sensors.topic("odometer");
  const snap = sensors.snap;

  return (
    <div className="page navigation">
      <header className="navigation__header">
        <div className="navigation__title">
          <h1 className="page-header__title">Navigation</h1>
          <p className="page-header__subtitle">Localization, mapping and autonomous navigation</p>
        </div>
        <div className="navigation__modes" role="group" aria-label="Navigation mode">
          <span className="sensors__tool-label">Navigation Mode</span>
          <div className="segs">
            {MODES.map((m, i) => (
              <button key={m} type="button" className={`seg ${i === 0 ? "seg--on" : ""}`} aria-pressed={i === 0} disabled title={NO_NAV}>
                {m}
              </button>
            ))}
          </div>
        </div>
      </header>

      <div className="navigation__grid">
        <NavCameraPanel title="Head Camera (Navigation View)" className="na-head" />
        <NavCameraPanel title="Waist Camera (Depth + Obstacle Detection)" className="na-waist" />
        <OdometryMapPanel health={odom} />
        <PointCloudPanel />
        <NavStatusPanel snap={snap} odom={odom} />
        <NavControlsPanel />
        <PathPlanningPanel snap={snap} />
        <ObstacleSettingsPanel />
        <NavMetricsPanel odom={odom} />
      </div>
    </div>
  );
}
