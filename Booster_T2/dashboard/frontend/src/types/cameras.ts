/** A robot's camera streams (Teleop camera panels), from `GET /api/robots/{robot_id}/cameras`. */

export type CameraStreamState = "LIVE" | "STALE" | "WAITING" | "ERROR";

export interface CameraStream {
  key: string;
  label: string;
  kind: "color" | "depth" | string;
  topic: string;
  /** The camera this stream belongs to (from the topic path), e.g. "head". */
  camera: string;
  camera_label: string;
  position: "head" | "waist" | "other" | string;
  state: CameraStreamState;
  detail: string;
  fps: number | null;
  age_ms: number | null;
  width: number | null;
  height: number | null;
  encoding: string | null;
  /** COMPRESSED: JPEG / PNG shown over MJPEG; RAW: pixel bytes drawn on a canvas; null before the first frame. */
  media: "COMPRESSED" | "RAW" | null;
  /** Latest frame as the robot sent it (RAW: layout in the X-Image-* headers). */
  frame_url: string;
  /** MJPEG stream of a COMPRESSED stream; null for RAW. */
  stream_url: string | null;
}

export interface CameraList {
  robot_id: string;
  /** Whether this robot's camera images reach the dashboard at all. */
  available: boolean;
  detail: string;
  cameras: CameraStream[];
}
