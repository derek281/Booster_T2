"""The perception functions the worker runs, one class each.

Only the functions switched on are loaded: a model is created when its
function is enabled and dropped when it is disabled (Engine.configure).

    detections  YOLO object detection (ultralytics, yolov8n.pt)         colour frame
    faces       YuNet face detection + SFace recognition (OpenCV DNN)   colour frame
                names come from the known-people database (face_db); unknown faces are saved as "Person N"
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

# Cosine similarity (SFace) at or above which a face is a known person. OpenCV suggests 0.363,
# but different people scored 0.39-0.48 on the robot's camera images (2026-10-07), so a wrong
# merge was common; a stricter threshold may split one person in two, which the Face
# Recognition tab can merge. The backend may send its own (``face_match``).
FACE_MATCH = 0.55
FACE_SCORE = 0.7
MAX_THUMBS = 8
# Saving faces: only clear faces (detection score, size in pixels) are saved.
ENROLL_SCORE = 0.85
ENROLL_MIN_PX = 60
# A known person gets another sample only for a confident but not identical match
# (AUGMENT_MIN <= similarity < AUGMENT_MAX), at most every AUGMENT_EVERY_S: a doubtful
# match must never become a sample (it would make the person match everyone).
AUGMENT_MIN = 0.65
AUGMENT_MAX = 0.9
AUGMENT_EVERY_S = 20.0
MAX_SAMPLES = 8
SEEN_EVERY_S = 2.0
# The database is checked for renames / merges / deletes this often.
GALLERY_CHECK_S = 0.5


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


class Enroller:
    """Unknown faces become a new person only after they were seen clearly HITS times
    within WINDOW_S (one blurry frame never creates a person)."""

    def __init__(self, hits: int = 3, window_s: float = 4.0, same: float = FACE_MATCH, keep: int = 3) -> None:
        self.hits, self.window_s, self.same, self.keep = hits, window_s, same, keep
        self.candidates: list[dict[str, Any]] = []

    def observe(self, emb: np.ndarray, thumb: Optional[bytes], now: float) -> Optional[list[tuple[np.ndarray, Optional[bytes]]]]:
        """``emb`` is L2-normalized. Returns the samples of a new person when one is confirmed."""
        self.candidates = [c for c in self.candidates if now - c["last"] <= self.window_s]
        best, score = None, -1.0
        for c in self.candidates:
            s = float(np.dot(c["mean"], emb))
            if s > score:
                best, score = c, s
        if best is None or score < self.same:
            best = {"samples": [], "mean": emb, "last": now}
            self.candidates.append(best)
        best["samples"].append((emb, thumb))
        best["last"] = now
        mean = np.mean([e for e, _ in best["samples"]], axis=0)
        best["mean"] = mean / (np.linalg.norm(mean) or 1.0)
        if len(best["samples"]) >= self.hits:
            self.candidates.remove(best)
            return best["samples"][-self.keep:]
        return None


class Faces:
    """Face detection (YuNet) + recognition (SFace) against the known-people database.

    While auto-save is on, a clearly seen unknown face becomes "Person N" (``FaceDb``),
    and a known person's samples grow (up to MAX_SAMPLES) on confident, not identical
    matches, so recognition improves while it runs. Photos in the faces folder
    (``<faces_dir>/<Name>/*.jpg``) are imported once as samples of that name.
    """

    def __init__(self, dirs: list[str], faces_dir: str, db_path: str, match: float = FACE_MATCH) -> None:
        from perception_worker.face_db import FaceDb

        det_name, rec_name = MODEL_FILES["faces"]
        self.path = find_model(det_name, dirs)
        self.detector = cv2.FaceDetectorYN.create(str(self.path), "", (320, 320), FACE_SCORE, 0.3, 5000)
        self.recognizer = cv2.FaceRecognizerSF.create(str(find_model(rec_name, dirs)), "")
        expression_name = "facial_expression_recognition_mobilefacenet_2022july.onnx"
        self.expression = None
        try:
            self.expression = cv2.dnn.readNetFromONNX(str(find_model(expression_name, dirs)))
        except (FileNotFoundError, cv2.error):
            pass
        self.db = FaceDb(db_path)
        self.match = match
        self.enroller = Enroller(same=match)
        self.version = -1
        self.checked = 0.0
        self.auto_save = True
        self.ids = np.zeros(0, np.int64)
        self.names: dict[int, str] = {}
        self.counts: dict[int, int] = {}
        self.matrix = np.zeros((0, 128), np.float32)
        self.last_seen: dict[int, float] = {}
        self.last_added: dict[int, float] = {}
        self._import_folder(Path(faces_dir).expanduser())
        self._reload(force=True)

    # -- gallery --

    def _detect(self, bgr: np.ndarray) -> np.ndarray:
        h, w = bgr.shape[:2]
        self.detector.setInputSize((w, h))
        _, faces = self.detector.detect(bgr)
        return faces if faces is not None else np.zeros((0, 15), np.float32)

    def _embed(self, bgr: np.ndarray, face: np.ndarray) -> tuple[np.ndarray, Optional[bytes], np.ndarray]:
        aligned = self.recognizer.alignCrop(bgr, face)
        emb = self.recognizer.feature(aligned).reshape(-1).astype(np.float32)
        emb /= np.linalg.norm(emb) or 1.0
        ok, buf = cv2.imencode(".jpg", aligned, [cv2.IMWRITE_JPEG_QUALITY, 85])
        return emb, (buf.tobytes() if ok else None), aligned

    def _expression(self, aligned: np.ndarray) -> Optional[dict[str, Any]]:
        if self.expression is None:
            return None
        blob = cv2.dnn.blobFromImage(
            aligned, 1.0 / 127.5, (112, 112), (127.5, 127.5, 127.5), swapRB=True,
        )
        try:
            self.expression.setInput(blob, "data")
            logits = np.asarray(self.expression.forward("label"), dtype=np.float64).reshape(-1)
        except cv2.error:
            return None
        labels = ("angry", "disgust", "fearful", "happy", "neutral", "sad", "surprised")
        if logits.size != len(labels) or not np.isfinite(logits).all():
            return None
        weights = np.exp(logits - logits.max())
        probabilities = weights / weights.sum()
        return {
            "label": labels[int(probabilities.argmax())],
            "score": round(float(50 + 50 * (probabilities[3] - probabilities[5])), 1),
        }

    def _reload(self, force: bool = False) -> None:
        now = time.monotonic()
        if not force and now - self.checked < GALLERY_CHECK_S:
            return
        self.checked = now
        version = self.db.version()
        if version == self.version and not force:
            return
        rows = self.db.gallery()
        self.version = version
        self.auto_save = self.db.auto_save()
        self.ids = np.array([pid for pid, _, _ in rows], np.int64)
        self.names = {pid: name for pid, name, _ in rows}
        self.counts = {}
        for pid, _, _ in rows:
            self.counts[pid] = self.counts.get(pid, 0) + 1
        vecs = [np.frombuffer(emb, np.float32) for _, _, emb in rows]
        self.matrix = np.stack(vecs) if vecs else np.zeros((0, 128), np.float32)

    def _import_folder(self, folder: Path) -> None:
        """<folder>/<Name>/*.jpg|png (or <folder>/<Name>.jpg): the largest face of each new photo."""
        if not folder.is_dir():
            return
        images: list[tuple[str, Path]] = []
        for entry in sorted(folder.iterdir()):
            if entry.is_dir():
                images += [(entry.name, p) for p in sorted(entry.iterdir()) if p.suffix.lower() in (".jpg", ".jpeg", ".png")]
            elif entry.suffix.lower() in (".jpg", ".jpeg", ".png"):
                images.append((entry.stem, entry))
        for name, path in images:
            key = f"{path.relative_to(folder)}:{path.stat().st_mtime_ns}"
            if self.db.imported(key):
                continue
            img = cv2.imread(str(path))
            faces = self._detect(img) if img is not None else []
            if len(faces):
                emb, thumb, _ = self._embed(img, max(faces, key=lambda f: f[2] * f[3]))
                self.db.add_sample(self.db.person_named(name.replace("_", " ")), emb.tobytes(), thumb, source="photo")
            self.db.mark_imported(key)

    @property
    def people(self) -> int:
        return self.db.count()

    # -- one frame --

    def run(self, bgr: np.ndarray) -> list[dict[str, Any]]:
        self._reload()
        now, wall = time.monotonic(), time.time()
        out = []
        changed = False
        for f in self._detect(bgr):
            x, y, fw, fh = (float(v) for v in f[:4])
            score = float(f[14])
            emb, thumb, aligned = self._embed(bgr, f)
            clear = score >= ENROLL_SCORE and min(fw, fh) >= ENROLL_MIN_PX
            person, similarity, new = None, None, False
            if len(self.matrix):
                sims = self.matrix @ emb
                i = int(np.argmax(sims))
                similarity = round(float(sims[i]), 3)
                if sims[i] >= self.match:
                    person = int(self.ids[i])
            if person is not None:
                if now - self.last_seen.get(person, 0.0) >= SEEN_EVERY_S:
                    self.last_seen[person] = now
                    self.db.seen(person, wall)
                if (self.auto_save and clear and similarity is not None and AUGMENT_MIN <= similarity < AUGMENT_MAX
                        and self.counts.get(person, 0) < MAX_SAMPLES and now - self.last_added.get(person, 0.0) >= AUGMENT_EVERY_S):
                    self.last_added[person] = now
                    self.db.add_sample(person, emb.tobytes(), thumb)
                    changed = True
            elif self.auto_save and clear:
                confirmed = self.enroller.observe(emb, thumb, now)
                if confirmed:
                    person, name = self.db.add_auto_person([(e.tobytes(), t) for e, t in confirmed])
                    self.names[person] = name
                    self.last_seen[person] = self.last_added[person] = now
                    new = changed = True
            out.append({
                "name": self.names.get(person) if person is not None else None,
                "person_id": person,
                "new": new,
                "similarity": similarity,
                "expression": self._expression(aligned),
                "confidence": round(score, 3),
                "box": box(x, y, x + fw, y + fh),
                "thumbnail": "data:image/jpeg;base64," + base64.b64encode(thumb).decode() if thumb and len(out) < MAX_THUMBS else None,
            })
        if changed:
            self._reload(force=True)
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
        self.face_video = None
        self.face_video_path = None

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
                    self.loaded[key] = Faces(dirs, str(header.get("faces_dir", "")), str(header["faces_db"]),
                                            float(header.get("face_match") or FACE_MATCH))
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
        face_frame = bgr
        video_path = header.get("face_video")
        if video_path != self.face_video_path:
            if self.face_video is not None:
                self.face_video.release()
            self.face_video = cv2.VideoCapture(video_path) if video_path else None
            self.face_video_path = video_path
        if video_path:
            ok, face_frame = self.face_video.read()
            if not ok:
                self.face_video.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ok, face_frame = self.face_video.read()
            if not ok:
                out["errors"]["faces"] = "Demo video unavailable"
                face_frame = None
            else:
                out["face_video_size"] = [face_frame.shape[1], face_frame.shape[0]]
        for key, fn in self.loaded.items():
            frame = depth if key == "obstacles" else face_frame if key == "faces" else (None if video_path else bgr)
            if frame is None:
                continue
            t = time.perf_counter()
            try:
                out[key] = fn.run(frame)
            except Exception as exc:
                out["errors"][key] = f"{type(exc).__name__}: {exc}"
            out["timings_ms"][key] = round((time.perf_counter() - t) * 1000, 1)
        t = time.perf_counter()
        playback = face_frame if video_path else bgr
        if playback is not None:
            out["color_blob"] = len(out_blobs)
            out_blobs.append(jpeg(playback))
        if depth is not None:
            out["depth_blob"] = len(out_blobs)
            out_blobs.append(jpeg(colorize_depth(depth, self.zones)))
        out["timings_ms"]["encode"] = round((time.perf_counter() - t) * 1000, 1)
        return out, out_blobs
