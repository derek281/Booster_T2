"""Run and clean up camera validation processes."""

import os
import signal
import subprocess
import sys
import time

from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

OUTPUT = ROOT / "03_validation/yolo/camera_results"

CAMERA_LOG = OUTPUT / "camera.log"


def group_exists(process):

    process.poll()

    try:
        os.killpg(process.pid, 0)
        return True
    except ProcessLookupError:
        return False


def stop_process(process):

    for sig, timeout in (
        (signal.SIGINT, 10.0),
        (signal.SIGTERM, 5.0),
        (signal.SIGKILL, 5.0),
    ):

        if not group_exists(process):
            break

        print(
            f"Stopping group {process.pid}: "
            f"{sig.name}",
            flush=True,
        )

        try:
            os.killpg(process.pid, sig)
        except ProcessLookupError:
            break

        deadline = time.monotonic() + timeout

        while time.monotonic() < deadline:

            if not group_exists(process):
                break

            time.sleep(0.2)

    process.wait(timeout=5)

    clean = not group_exists(process)

    print(
        "[PASS] Process group removed"
        if clean
        else "[FAIL] Process group remains",
        flush=True,
    )

    return clean


def main():

    camera = None
    validator = None

    validation_ok = False
    cleanup_ok = True

    camera_command = [
        "ros2",
        "run",
        "booster_t2_perception",
        "extended_camera_node",
        "--ros-args",
        "-p", "mode:=sequence",
        "-p", (
            "source:="
            + str(
                ROOT
                / "perception_ws/fixtures/images/yolo"
            )
        ),
        "-p", "sequence_interval:=3.0",
        "-p", "fps:=10.0",
        "-p", "width:=640",
        "-p", "height:=480",
    ]

    with CAMERA_LOG.open("w") as log:

        try:

            print("===== START CAMERA NODE =====")

            camera = subprocess.Popen(
                camera_command,
                cwd=ROOT,
                stdout=log,
                stderr=subprocess.STDOUT,
                start_new_session=True,
            )

            print("Camera PID:", camera.pid)

            print("===== START YOLO VALIDATOR =====")

            validator = subprocess.Popen(
                [
                    sys.executable,
                    "-u",
                    str(
                        ROOT
                        / "03_validation/yolo/test_camera_yolo.py"
                    ),
                ],
                cwd=ROOT,
                start_new_session=True,
            )

            deadline = time.monotonic() + 120.0

            while validator.poll() is None:

                if camera.poll() is not None:

                    raise RuntimeError(
                        "Camera exited unexpectedly"
                    )

                if time.monotonic() >= deadline:

                    raise TimeoutError(
                        "Validation exceeded 120 seconds"
                    )

                time.sleep(0.2)

            validation_ok = (
                validator.returncode == 0
                and camera.poll() is None
            )

            print(
                "Validator exit code:",
                validator.returncode,
            )

        except KeyboardInterrupt:

            print("[FAIL] Validation interrupted")

        except Exception as error:

            print(f"[FAIL] {error!r}")

        finally:

            print("===== CLEAN UP PROCESSES =====")

            for process in (validator, camera):

                if process is not None:

                    try:

                        stopped = stop_process(process)

                        cleanup_ok = (
                            stopped and cleanup_ok
                        )

                    except Exception as error:

                        cleanup_ok = False

                        print(
                            f"[FAIL] Cleanup: {error!r}"
                        )

    print("Camera log:", CAMERA_LOG)

    if validation_ok and cleanup_ok:

        print("[PASS] CAMERA VALIDATION SUPERVISOR")

        return 0

    print("[FAIL] CAMERA VALIDATION SUPERVISOR")

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
