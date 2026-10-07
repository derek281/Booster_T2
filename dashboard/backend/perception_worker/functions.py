"""The perception functions the worker runs, one class each.

Only the functions switched on are loaded: a model is created when its
function is enabled and dropped when it is disabled (Engine.configure).

    detections  YOLO object detection (ultralytics, yolov8n.pt)         colour frame
    faces       YuNet face detection + SFace recognition (OpenCV DNN)   colour frame
                names come from a gallery folder: <faces_dir>/<Name>/*.jpg
    poses       YOLO pose estimation (yolov8n-pose.pt) + IoU track ids  colour frame
    obstacles   obstacles from the depth image (no model)               depth frame

Coordinates are pixels of the frame as received; the JPEG sent back may be
smaller (MAX_JPEG_WIDTH) but keeps the aspect ratio.
"""

from __future__ import annotations

import base64
import gc
import time
from pathlib import Path
from typing import Any, Optional

import cv2
import numpy as np

FUNCTIONS = ("detections", "faces", "poses", "obstacles")
MODEL_FILES = {
    "detections": ("yolov8n.pt",),
    "faces": ("face_detection_yunet_2023mar.onnx", "face_recognition_sface_2021dec.onnx"),
    "poses": ("yolov8n-pose.pt",),
    "obstacles": (),
}
# Frames sent back are at most this wide (boxes stay in frame pixels).
MAX_JPEG_WIDTH = 1280
JPEG_QUALITY = 80

# Obstacle zones (metres) and depth range drawn / analysed; the backend sends its own (``zones``).
ZONES = {"warning_m": 1.0, "caution_m": 2.0, "min_m": 0.2, "max_m": 5.0}
# Pixels nearer than this can form an obstacle.
OBSTACLE_RANGE_M = 3.0
# A depth step larger than this between neighbouring (downscaled) pixels separates two surfaces.
DEPTH_EDGE_M = 0.12
# Analysis width of the depth image (downscaled by striding).
DEPTH_WORK_WIDTH = 160

# OpenCV's recommended SFace cosine threshold for "same person".
FACE_MATCH = 0.363
FACE_SCORE = 0.7
THUMB_PX = 64
MAX_THUMBS = 8


def find_model(name: str, dirs: list[str]) -> Path:
    for d in dirs:
        p = Path(d).expanduser() / name
        if p.is_file():
            return p
    raise FileNotFoundError(f"{name} not found in {', '.join(dirs) or 'no model folder'}")


# ---- frames ----------------------------------------------------------------------------------

_RAW = {
    "rgb8": (np.uint8, 3), "bgr8": (np.uint8, 3), "rgba8": (np.uint8, 4), "bgra8": (np.uint8, 4),
    "mono8": (np.uint8, 1), "8uc1": (np.uint8, 1), "16uc1": (np.uint16, 1), "mono16": (np.uint16, 1),
    "32fc1": (np.float32, 1),
}


def decode(meta: dict[str, Any], data: bytes) -> np.ndarray:
    """The frame's pixels: compressed (JPEG / PNG) or raw sensor_msgs/Image bytes."""
    if meta.get("media") == "COMPRESSED":
        img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_UNCHANGED)
        if img is None:
            raise ValueError("compressed frame could not be decoded")
        return img
    enc = str(meta.get("encoding", "")).lower()
    if enc not in _RAW:
        raise ValueError(f"unsupported encoding {enc}")
    dtype, ch = _RAW[enc]
    w, h, step = int(meta["width"]), int(meta["height"]), int(meta["step"])
    item = np.dtype(dtype).itemsize
    rows = np.frombuffer(data, np.uint8, count=h * step).reshape(h, step)[:, : w * ch * item]
    dt = np.dtype(dtype).newbyteorder(">" if meta.get("big_endian") else "<")
    arr = np.ascontiguousarray(rows).view(dt).reshape((h, w, ch) if ch > 1 else (h, w))
    return arr.astype(dtype, copy=False)


def to_bgr(img: np.ndarray, meta: dict[str, Any]) -> np.ndarray:
    enc = str(meta.get("encoding", "")).lower()
    if img.ndim == 2:
        if img.dtype != np.uint8:
            img = cv2.convertScaleAbs(img, alpha=255.0 / max(1.0, float(img.max())))
        return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    if meta.get("media") == "COMPRESSED":
        return img[:, :, :3] if img.shape[2] == 4 else img
    if enc == "rgb8":
        return cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    if enc == "rgba8":
        return cv2.cvtColor(img, cv2.COLOR_RGBA2BGR)
    if enc == "bgra8":
        return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
    return img


def to_metres(img: np.ndarray) -> np.ndarray:
    """Depth in metres: 16-bit images are millimetres, float images metres; 0 / NaN = no depth."""
    if img.ndim == 3:
        img = img[:, :, 0]
    if img.dtype == np.uint16:
        return img.astype(np.float32) / 1000.0
    d = img.astype(np.float32)
    d[~np.isfinite(d)] = 0.0
    return d


def jpeg(img: np.ndarray) -> bytes:
    h, w = img.shape[:2]
    if w > MAX_JPEG_WIDTH:
        img = cv2.resize(img, (MAX_JPEG_WIDTH, round(h * MAX_JPEG_WIDTH / w)), interpolation=cv2.INTER_AREA)
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, JPEG_QUALITY])
    if not ok:
        raise ValueError("JPEG encoding failed")
    return buf.tobytes()


def colorize_depth(depth: np.ndarray, zones: dict[str, float]) -> np.ndarray:
    """Near = red, far = blue (zones min_m..max_m); no depth = black."""
    valid = depth > 0
    lo, hi = zones["min_m"], zones["max_m"]
    norm = np.clip((depth - lo) / (hi - lo), 0.0, 1.0)
    img = cv2.applyColorMap(((1.0 - norm) * 255).astype(np.uint8), cv2.COLORMAP_JET)
    img[~valid] = 0
    return img


def box(x1: float, y1: float, x2: float, y2: float) -> dict[str, float]:
    return {"x": round(x1, 1), "y": round(y1, 1), "width": round(max(0.0, x2 - x1), 1), "height": round(max(0.0, y2 - y1), 1)}


# ---- functions -------------------------------------------------------------------------------


class Detections:
    def __init__(self, dirs: list[str], conf: float, imgsz: int) -> None:
        from ultralytics import YOLO

        self.path = find_model(MODEL_FILES["detections"][0], dirs)
        self.model = YOLO(str(self.path))
        self.conf, self.imgsz = conf, imgsz

    def run(self, bgr: np.ndarray) -> list[dict[str, Any]]:
        r = self.model.predict(bgr, imgsz=self.imgsz, conf=self.conf, verbose=False)[0]
        names = r.names
        return [
            {"label": str(names[int(k)]), "confidence": round(float(c), 3), "box": box(*xyxy)}
            for xyxy, c, k in zip(r.boxes.xyxy.tolist(), r.boxes.conf.tolist(), r.boxes.cls.tolist())
        ]


def _iou(a: dict[str, float], b: dict[str, float]) -> float:
    ax2, ay2, bx2, by2 = a["x"] + a["width"], a["y"] + a["height"], b["x"] + b["width"], b["y"] + b["height"]
    iw = max(0.0, min(ax2, bx2) - max(a["x"], b["x"]))
    ih = max(0.0, min(ay2, by2) - max(a["y"], b["y"]))
    inter = iw * ih
    union = a["width"] * a["height"] + b["width"] * b["height"] - inter
    return inter / union if union > 0 else 0.0


class IouTracker:
    """Track ids that follow a box from frame to frame (greedy best overlap)."""

    def __init__(self, min_iou: float = 0.3, max_age_s: float = 1.5) -> None:
        self.min_iou, self.max_age_s = min_iou, max_age_s
        self.tracks: dict[int, tuple[dict[str, float], float]] = {}
        self.next_id = 1

    def update(self, boxes: list[dict[str, float]], now: float) -> list[int]:
        self.tracks = {i: t for i, t in self.tracks.items() if now - t[1] <= self.max_age_s}
        pairs = sorted(((_iou(b, t[0]), bi, ti) for bi, b in enumerate(boxes) for ti, t in self.tracks.items()), reverse=True)
        ids: list[Optional[int]] = [None] * len(boxes)
        used: set[int] = set()
        for iou, bi, ti in pairs:
            if iou < self.min_iou:
                break
            if ids[bi] is None and ti not in used:
                ids[bi] = ti
                used.add(ti)
        for bi, b in enumerate(boxes):
            if ids[bi] is None:
                ids[bi] = self.next_id
                self.next_id += 1
            self.tracks[ids[bi]] = (b, now)  # type: ignore[index]
        return [i for i in ids if i is not None]


class Poses:
    def __init__(self, dirs: list[str], conf: float, imgsz: int) -> None:
        from ultralytics import YOLO

        self.path = find_model(MODEL_FILES["poses"][0], dirs)
        self.model = YOLO(str(self.path))
        self.conf, self.imgsz = conf, imgsz
        self.tracker = IouTracker()

    def run(self, bgr: np.ndarray) -> list[dict[str, Any]]:
        r = self.model.predict(bgr, imgsz=self.imgsz, conf=self.conf, verbose=False)[0]
        boxes = [box(*xyxy) for xyxy in r.boxes.xyxy.tolist()]
        confs = r.boxes.conf.tolist()
        kps = r.keypoints.data.tolist() if r.keypoints is not None else [[] for _ in boxes]
        ids = self.tracker.update(boxes, time.monotonic())
        return [
            {"track_id": tid, "confidence": round(float(c), 3), "box": b,
             "keypoints": [{"x": round(p[0], 1), "y": round(p[1], 1), "confidence": round(p[2], 3)} for p in k]}
            for tid, c, b, k in zip(ids, confs, boxes, kps)
        ]


class Faces:
    def __init__(self, dirs: list[str], faces_dir: str) -> None:
        det_name, rec_name = MODEL_FILES["faces"]
        self.path = find_model(det_name, dirs)
        self.detector = cv2.FaceDetectorYN.create(str(self.path), "", (320, 320), FACE_SCORE, 0.3, 5000)
        self.recognizer = cv2.FaceRecognizerSF.create(str(find_model(rec_name, dirs)), "")
        self.gallery: list[tuple[str, np.ndarray]] = []
        self.gallery_dir = Path(faces_dir).expanduser()
        self._load_gallery()

    def _detect(self, bgr: np.ndarray) -> np.ndarray:
        h, w = bgr.shape[:2]
        self.detector.setInputSize((w, h))
        _, faces = self.detector.detect(bgr)
        return faces if faces is not None else np.zeros((0, 15), np.float32)

    def _load_gallery(self) -> None:
        """<faces_dir>/<Name>/*.jpg|png (or <faces_dir>/<Name>.jpg): the largest face of each image."""
        if not self.gallery_dir.is_dir():
            return
        images: list[tuple[str, Path]] = []
        for entry in sorted(self.gallery_dir.iterdir()):
            if entry.is_dir():
                images += [(entry.name, p) for p in sorted(entry.iterdir()) if p.suffix.lower() in (".jpg", ".jpeg", ".png")]
            elif entry.suffix.lower() in (".jpg", ".jpeg", ".png"):
                images.append((entry.stem, entry))
        for name, path in images:
            img = cv2.imread(str(path))
            if img is None:
                continue
            faces = self._detect(img)
            if len(faces):
                face = max(faces, key=lambda f: f[2] * f[3])
                self.gallery.append((name.replace("_", " "), self.recognizer.feature(self.recognizer.alignCrop(img, face))))

    @property
    def people(self) -> int:
        return len({name for name, _ in self.gallery})

    def run(self, bgr: np.ndarray) -> list[dict[str, Any]]:
        out = []
        h, w = bgr.shape[:2]
        for i, f in enumerate(self._detect(bgr)):
            x, y, fw, fh = (float(v) for v in f[:4])
            name, similarity = None, None
            if self.gallery:
                feat = self.recognizer.feature(self.recognizer.alignCrop(bgr, f))
                scored = [(float(self.recognizer.match(feat, g, cv2.FaceRecognizerSF_FR_COSINE)), n) for n, g in self.gallery]
                best, best_name = max(scored)
                similarity = round(best, 3)
                name = best_name if best >= FACE_MATCH else None
            thumb = None
            if i < MAX_THUMBS:
                x1, y1 = max(0, int(x)), max(0, int(y))
                x2, y2 = min(w, int(x + fw)), min(h, int(y + fh))
                if x2 > x1 and y2 > y1:
                    crop = cv2.resize(bgr[y1:y2, x1:x2], (THUMB_PX, THUMB_PX), interpolation=cv2.INTER_AREA)
                    ok, buf = cv2.imencode(".jpg", crop, [cv2.IMWRITE_JPEG_QUALITY, 80])
                    thumb = "data:image/jpeg;base64," + base64.b64encode(buf.tobytes()).decode() if ok else None
            out.append({"name": name, "similarity": similarity, "confidence": round(float(f[14]), 3),
                        "box": box(x, y, x + fw, y + fh), "thumbnail": thumb})
        return out


class Obstacles:
    """Obstacles from a depth image: near surfaces, split at depth steps, floor bands left out.

    A heuristic without camera intrinsics or mounting pose: distances are the depth the
    camera measured (10th percentile of the surface), zones follow ``zones``.
    """

    path = None

    def __init__(self, zones: dict[str, float]) -> None:
        self.zones = zones

    def run(self, depth: np.ndarray) -> dict[str, Any]:
        h, w = depth.shape
        s = max(1, w // DEPTH_WORK_WIDTH)
        d = depth[::s, ::s]
        z = self.zones
        valid = (d > z["min_m"]) & (d < z["max_m"])
        gy, gx = np.gradient(np.where(valid, d, 0.0))
        edges = (np.abs(gx) > DEPTH_EDGE_M) | (np.abs(gy) > DEPTH_EDGE_M)
        mask = (valid & (d < OBSTACLE_RANGE_M) & ~edges).astype(np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        n, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
        mh, mw = mask.shape
        min_area = max(12, int(0.003 * mask.size))
        found = []
        for i in range(1, n):
            x, y, bw, bh, area = (int(v) for v in stats[i])
            if area < min_area:
                continue
            # Floor: a wide, flat band (a wall in front is wide but tall, and stays).
            if bw >= 0.6 * mw and (bh <= 0.2 * mh or y + bh >= mh - 1 and bh <= 0.5 * mh):
                continue
            dist = float(np.percentile(d[labels == i], 10))
            zone = "warning" if dist < z["warning_m"] else "caution" if dist < z["caution_m"] else "safe"
            found.append({"type": "obstacle", "distance_m": round(dist, 2), "zone": zone,
                          "box": box(x * s, y * s, min(w, (x + bw) * s), min(h, (y + bh) * s))})
        found.sort(key=lambda o: o["distance_m"])
        for i, o in enumerate(found, 1):
            o["id"] = i
        return {
            "obstacles": found,
            "warning": sum(o["zone"] == "warning" for o in found),
            "caution": sum(o["zone"] == "caution" for o in found),
            "safe": sum(o["zone"] == "safe" for o in found),
            "closest_m": found[0]["distance_m"] if found else None,
        }


# ---- engine ----------------------------------------------------------------------------------


class Engine:
    """The loaded functions and one frame's processing."""

    def __init__(self) -> None:
        self.loaded: dict[str, Any] = {}
        self.errors: dict[str, str] = {}
        self.zones = dict(ZONES)

    def configure(self, header: dict[str, Any]) -> dict[str, Any]:
        wanted = [f for f in header.get("functions", []) if f in FUNCTIONS]
        dirs = [str(d) for d in header.get("model_dirs", [])]
        conf = float(header.get("confidence", 0.4))
        imgsz = int(header.get("image_size", 640))
        self.zones = {**ZONES, **{k: float(v) for k, v in (header.get("zones") or {}).items() if k in ZONES}}
        if "obstacles" in self.loaded:
            self.loaded["obstacles"].zones = self.zones
        for key in list(self.loaded):
            if key not in wanted:
                del self.loaded[key]
        self.errors = {k: v for k, v in self.errors.items() if k in wanted}
        gc.collect()
        for key in wanted:
            if key in self.loaded:
                continue
            try:
                if key == "detections":
                    self.loaded[key] = Detections(dirs, conf, imgsz)
                elif key == "poses":
                    self.loaded[key] = Poses(dirs, conf, imgsz)
                elif key == "faces":
                    self.loaded[key] = Faces(dirs, str(header.get("faces_dir", "")))
                else:
                    self.loaded[key] = Obstacles(self.zones)
                self.errors.pop(key, None)
            except Exception as exc:  # a missing model or library is reported, the others still run
                self.errors[key] = f"{type(exc).__name__}: {exc}"
        faces = self.loaded.get("faces")
        return {
            "op": "configured",
            "functions": {
                k: {"loaded": k in self.loaded, "error": self.errors.get(k),
                    "model": getattr(self.loaded.get(k), "path", None) and Path(self.loaded[k].path).name}
                for k in wanted
            },
            "gallery_people": faces.people if faces else None,
        }

    def process(self, header: dict[str, Any], blobs: list[bytes]) -> tuple[dict[str, Any], list[bytes]]:
        out: dict[str, Any] = {"op": "result", "seq": header.get("seq"), "timings_ms": {}, "errors": {}}
        out_blobs: list[bytes] = []
        color_meta, depth_meta = header.get("color"), header.get("depth")
        bgr = depth = None
        t0 = time.perf_counter()
        if color_meta is not None:
            try:
                bgr = to_bgr(decode(color_meta, blobs[color_meta["blob"]]), color_meta)
            except Exception as exc:
                out["errors"]["color"] = f"colour frame: {exc}"
        if depth_meta is not None and "obstacles" in self.loaded:
            try:
                depth = to_metres(decode(depth_meta, blobs[depth_meta["blob"]]))
            except Exception as exc:
                out["errors"]["depth"] = f"depth frame: {exc}"
        out["timings_ms"]["decode"] = round((time.perf_counter() - t0) * 1000, 1)
        for key, fn in self.loaded.items():
            frame = depth if key == "obstacles" else bgr
            if frame is None:
                continue
            t = time.perf_counter()
            try:
                out[key] = fn.run(frame)
            except Exception as exc:
                out["errors"][key] = f"{type(exc).__name__}: {exc}"
            out["timings_ms"][key] = round((time.perf_counter() - t) * 1000, 1)
        t = time.perf_counter()
        if bgr is not None:
            out["color_blob"] = len(out_blobs)
            out_blobs.append(jpeg(bgr))
        if depth is not None:
            out["depth_blob"] = len(out_blobs)
            out_blobs.append(jpeg(colorize_depth(depth, self.zones)))
        out["timings_ms"]["encode"] = round((time.perf_counter() - t) * 1000, 1)
        return out, out_blobs
