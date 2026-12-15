import { useEffect, useState } from "react";
import { Panel } from "@/components/Panel";
import { api, type OcrSnapshot } from "@/services/apiClient";
import type { RobotId } from "@/types/robots";

export function OcrResults({ robotId }: { robotId: RobotId }) {
  const [status, setStatus] = useState<OcrSnapshot | null>(null);
  const [failure, setFailure] = useState(false);

  useEffect(() => {
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    async function refresh() {
      try {
        const next = await api.ocr(robotId);
        if (active && next.robot_id === robotId) {
          setStatus(next);
          setFailure(false);
        }
      } catch {
        if (active) {
          setStatus(null);
          setFailure(true);
        }
      } finally {
        if (active) timer = setTimeout(refresh, 1500);
      }
    }
    void refresh();
    return () => {
      active = false;
      clearTimeout(timer);
    };
  }, [robotId]);

  return (
    <Panel title="OCR results">
      {status?.detections && status.detections.length > 0 ? (
        <ul>{status.detections.map(({ text, confidence }, i) => <li key={i}>{text} · {(confidence * 100).toFixed(0)}%</li>)}</ul>
      ) : <p role="status">{failure ? "Could not read OCR results. Retrying…"
        : !status ? "Checking for OCR results…"
        : !status.available ? "OCR monitoring requires a ROS dashboard profile."
        : !status.connected ? "Waiting for the OCR node to publish."
        : status.detections ? "No text detected in the latest result." : "No recent OCR result."}</p>}
    </Panel>
  );
}
