import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import { EMPTY } from "@/utils/format";

const CAMERAS = ["Head Stereo", "Waist Stereo"];

/** Camera inventory. No stream is integrated yet, so every camera is N/A. */
export function CamerasPanel() {
  return (
    <Panel
      title="Cameras (All)"
      className="sa-cams"
      meta={<StatusDot state={null} tone="neutral" label="N/A" title="No camera stream is integrated yet" strong />}
    >
      <div className="table-wrap">
        <table className="data-table data-table--dense sensors__table">
          <thead>
            <tr>
              <th>Name</th>
              <th>Status</th>
              <th>FPS</th>
              <th>Resolution</th>
              <th>Last Update</th>
            </tr>
          </thead>
          <tbody>
            {CAMERAS.map((c) => (
              <tr key={c}>
                <td>{c}</td>
                <td>
                  <StatusDot state={null} tone="neutral" label="N/A" title="Camera stream not integrated yet" />
                </td>
                <td className="mono">{EMPTY}</td>
                <td className="mono">{EMPTY}</td>
                <td className="mono">{EMPTY}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="sensors__note muted">Camera streams are planned with the Perception module.</p>
    </Panel>
  );
}
