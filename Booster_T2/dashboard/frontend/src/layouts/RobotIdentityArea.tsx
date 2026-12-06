import { RobotSelector } from "@/components/RobotSelector";

/**
 * Top-bar location for the active robot, visible on every page (Stage 03).
 * Stage 04: the robot registry selector lives here; it is the only place the
 * active robot is shown or changed (state: stores/robotStore.ts).
 */
export function RobotIdentityArea() {
  return (
    <div className="topbar__robot">
      <RobotSelector />
    </div>
  );
}
