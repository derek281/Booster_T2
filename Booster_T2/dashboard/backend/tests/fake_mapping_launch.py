"""Stands in for ``ros2 launch mapping/t2_rtabmap.launch.py`` in tests: no ROS.

Appends its launch arguments (and ROS_DOMAIN_ID) to $FAKE_MAPPING_ARGS as one
JSON line, creates the database like RTAB-Map (a new map replaces it), prints
launch-like lines and, on SIGINT, RTAB-Map's save message before exiting 0.
$FAKE_MAPPING_CRASH=1: exits with code 1 by itself; $FAKE_MAPPING_IGNORE_INT=1:
ignores SIGINT (a stop that hangs).
"""

from __future__ import annotations

import json
import os
import signal
import sys
import time
from pathlib import Path


def main() -> int:
    args = dict(a.split(":=", 1) for a in sys.argv[1:] if ":=" in a)

    def saved(*_: object) -> None:
        print("[rtabmap-4] rtabmap: Saving database/long-term memory...done!", flush=True)
        print("[INFO] [rtabmap-4]: process has finished cleanly [pid 4]", flush=True)
        sys.exit(0)

    signal.signal(signal.SIGINT, signal.SIG_IGN if os.environ.get("FAKE_MAPPING_IGNORE_INT") else saved)
    db = Path(args["database_path"])
    if args.get("new_map") == "true" or not db.exists():
        db.write_bytes(b"fake rtabmap database\n")
    else:
        with open(db, "ab") as f:
            f.write(b"another session\n")
    # Recorded last: once the arguments are there, the database exists and SIGINT is handled.
    record = os.environ.get("FAKE_MAPPING_ARGS")
    if record:
        with open(record, "a", encoding="utf-8") as f:
            f.write(json.dumps({**args, "ROS_DOMAIN_ID": os.environ.get("ROS_DOMAIN_ID")}) + "\n")
    print("[INFO] [launch]: Default logging verbosity is set to INFO", flush=True)
    print("[t2_mapping-1] [INFO] [1.0] [booster_t2.mapping.t2_mapping]: TF plan: Published: head joints from /low_state", flush=True)
    if os.environ.get("FAKE_MAPPING_CRASH"):
        time.sleep(0.2)
        print("[ERROR] [rtabmap-4]: process has died [pid 4, exit code -11]", flush=True)
        return 1
    while True:
        time.sleep(0.05)


if __name__ == "__main__":
    sys.exit(main())
