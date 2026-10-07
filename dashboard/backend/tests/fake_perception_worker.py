"""A perception worker for tests: the real protocol, no image stack.

Every message it receives is appended to $FAKE_WORKER_LOG (one JSON line),
so tests see which functions were configured and run. Functions named in
$FAKE_WORKER_MISSING fail to load, like a missing model file.
"""

from __future__ import annotations

import json
import os
import sys

from perception_worker.protocol import ProtocolError, read_message, stream_reader, write_message

RESULTS = {
    "detections": [{"label": "person", "confidence": 0.9, "box": {"x": 1, "y": 2, "width": 3, "height": 4}}],
    "faces": [{"name": None, "similarity": None, "confidence": 0.8, "box": {"x": 1, "y": 2, "width": 3, "height": 4}}],
    "poses": [{"track_id": 1, "confidence": 0.7, "box": {"x": 1, "y": 2, "width": 3, "height": 4}, "keypoints": []}],
    "obstacles": {"obstacles": [{"id": 1, "type": "obstacle", "distance_m": 0.7, "zone": "warning",
                                 "box": {"x": 1, "y": 2, "width": 3, "height": 4}}], "warning": 1, "caution": 0, "safe": 0,
                  "closest_m": 0.7},
}


def main() -> int:
    log = os.environ.get("FAKE_WORKER_LOG")
    missing = set(filter(None, os.environ.get("FAKE_WORKER_MISSING", "").split(",")))
    out = sys.stdout.buffer
    read = stream_reader(sys.stdin.buffer)
    loaded: list[str] = []
    write_message(out, {"op": "ready", "pid": os.getpid()})
    while True:
        try:
            header, blobs = read_message(read)
        except ProtocolError:
            return 0
        if log:
            with open(log, "a", encoding="utf-8") as f:
                f.write(json.dumps({**header, "loaded": loaded, "blob_sizes": [len(b) for b in blobs]}) + "\n")
        op = header.get("op")
        if op == "configure":
            loaded = [k for k in header["functions"] if k not in missing]
            write_message(out, {"op": "configured", "gallery_people": 0, "functions": {
                k: {"loaded": k in loaded, "error": f"FileNotFoundError: {k} model not found" if k in missing else None,
                    "model": None if k in missing else f"{k}.pt"} for k in header["functions"]}})
        elif op == "process":
            reply = {"op": "result", "seq": header["seq"], "errors": {}, "timings_ms": {k: 5.0 for k in loaded}}
            blobs_out = []
            if header.get("color") is not None:
                reply["color_blob"] = len(blobs_out)
                blobs_out.append(b"\xff\xd8color")
            if header.get("depth") is not None:
                reply["depth_blob"] = len(blobs_out)
                blobs_out.append(b"\xff\xd8depth")
            for k in loaded:
                if header.get("depth" if k == "obstacles" else "color") is not None:
                    reply[k] = RESULTS[k]
            write_message(out, reply, blobs_out)
        elif op == "quit":
            return 0


if __name__ == "__main__":
    sys.exit(main())
