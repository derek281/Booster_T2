import { useState } from "react";
import {
  ArmMotionPanel,
  ArmStatePanel,
  DetectionsPanel,
  EndEffectorPanel,
  ManipExecutionPanel,
  RecentActionsPanel,
  RobotViewPanel,
  SelectedTargetPanel,
  SequencePanel,
  TargetGraspPanel,
  type EndEffector,
} from "@/components/manipulation/ManipPanels";
import { NavCameraPanel } from "@/components/navigation/NavPanels";
import { PageHeader } from "@/components/PageHeader";
import { useMotions } from "@/hooks/useMotions";
import { useSensorView } from "@/hooks/useSensorView";

/**
 * Arm and hand state plus end-effector requests. Open / Close dry-run the
 * real SDK catalog actions; detection, grasp planning and arm motion do not
 * exist for T2 yet, so those controls are disabled with the reason.
 */
export function ManipulationPage() {
  const sensors = useSensorView(true);
  const motions = useMotions();
  const [effector, setEffector] = useState<EndEffector>("dexterous_hand");
  const low = sensors.topic("low_state");

  return (
    <div className="page manipulation">
      <PageHeader
        title="Manipulation"
        subtitle="Object detection, grasping and arm / hand control"
        className="manipulation__header"
        actionsClassName="manipulation__tools"
        actions={
          <>
            <span className="sensors__tool-label">Control Source</span>
            <div className="segs" role="group" aria-label="Control source">
              <button type="button" className="seg seg--on" aria-pressed="true" title="Booster SDK built-in end-effector actions (dry-run)">
                SDK (Built-in)
              </button>
              <button type="button" className="seg" aria-pressed="false" disabled title="Keyboard teleop drives locomotion only">
                Teleop (Keyboard)
              </button>
            </div>
            <label className="manipulation__select">
              <span className="sensors__tool-label">End Effector</span>
              <select value={effector} onChange={(e) => setEffector(e.target.value as EndEffector)} title="Which end-effector actions Open / Close request">
                <option value="dexterous_hand">Dexterous Hand</option>
                <option value="gripper">Gripper</option>
              </select>
            </label>
          </>
        }
      />

      <div className="manipulation__grid">
        <NavCameraPanel title="Head Camera (Manipulation View)" className="mp-cam" />
        <div className="manipulation__stack mp-detcol">
          <DetectionsPanel />
          <SelectedTargetPanel />
        </div>
        <RobotViewPanel />
        <ArmStatePanel snap={sensors.snap} health={low} />
        <EndEffectorPanel motions={motions} effector={effector} />
        <ArmMotionPanel motions={motions} />
        <TargetGraspPanel />
        <SequencePanel />
        <ManipExecutionPanel motions={motions} />
        <RecentActionsPanel motions={motions} />
      </div>
    </div>
  );
}
