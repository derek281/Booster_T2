"""Perception worker process: ``python -m perception_worker``.

Reads messages on stdin and answers on stdout (``protocol``):

    configure {functions, model_dirs, faces_dir, confidence, image_size}  -> configured
    process   {seq, color, depth} + frame blobs                          -> result + JPEG blobs
    quit

stdout is the message channel only: file descriptor 1 is pointed at stderr
before anything is imported, so library prints cannot corrupt it.
"""

from __future__ import annotations

import os
import sys


def main() -> int:
    channel = os.fdopen(os.dup(1), "wb")
    os.dup2(2, 1)
    sys.stdout = sys.stderr
    try:
        os.nice(int(os.environ.get("DASHBOARD_PERCEPTION_NICE", "10")))
    except OSError:
        pass

    from perception_worker.protocol import ProtocolError, read_message, stream_reader, write_message

    threads = int(os.environ.get("DASHBOARD_PERCEPTION_THREADS", "4"))
    import cv2

    cv2.setNumThreads(threads)
    try:
        import torch

        torch.set_num_threads(threads)
    except ImportError:
        pass
    from perception_worker.functions import Engine

    engine = Engine()
    read = stream_reader(sys.stdin.buffer)
    write_message(channel, {"op": "ready", "pid": os.getpid(), "threads": threads})
    while True:
        try:
            header, blobs = read_message(read)
        except ProtocolError:
            return 0
        op = header.get("op")
        if op == "configure":
            write_message(channel, engine.configure(header))
        elif op == "process":
            reply, out = engine.process(header, blobs)
            write_message(channel, reply, out)
        elif op == "quit":
            return 0
        else:
            write_message(channel, {"op": "error", "error": f"unknown op {op!r}"})


if __name__ == "__main__":
    # os._exit: library threads (torch, OpenMP) can keep a normal interpreter exit waiting.
    code = main()
    sys.stderr.flush()
    os._exit(code)
