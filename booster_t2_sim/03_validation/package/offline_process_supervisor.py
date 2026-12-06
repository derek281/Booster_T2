import os
import sys
import time
import signal
import subprocess

from pathlib import Path
from datetime import datetime


ROOT = Path(__file__).resolve().parents[2]

REPORT_DIR = (
    ROOT / "03_validation" / "package" / "reports"
)

TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")

LAUNCH_LOG = (
    REPORT_DIR / f"offline_launch_{TIMESTAMP}.log"
)


def group_exists(pgid):

    try:
        os.killpg(pgid, 0)
        return True

    except ProcessLookupError:
        return False


def wait_for_group(process, timeout):

    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:

        process.poll()

        if not group_exists(process.pid):
            return True

        time.sleep(0.2)

    process.poll()

    return not group_exists(process.pid)


def send_signal(process, sig):

    try:

        os.killpg(process.pid, sig)

        print(
            f"Sent {sig.name} to process group "
            f"{process.pid}",
            flush=True,
        )

    except ProcessLookupError:

        print("Process group already terminated")


def shutdown(process):

    print("\n===== PRODUCTION SHUTDOWN =====")

    start = time.monotonic()

    escalated = False

    if group_exists(process.pid):

        send_signal(process, signal.SIGINT)

        if not wait_for_group(process, 20.0):

            escalated = True

            print("[WARN] SIGINT timeout")

            send_signal(process, signal.SIGTERM)

            if not wait_for_group(process, 5.0):

                print("[WARN] SIGTERM timeout")

                send_signal(process, signal.SIGKILL)

                wait_for_group(process, 5.0)

    process.poll()

    terminated = not group_exists(process.pid)

    elapsed = time.monotonic() - start

    print("\n===== SHUTDOWN SUMMARY =====")

    print(f"Shutdown duration: {elapsed:.3f}s")

    print("Launch exit code:", process.returncode)

    print("Process group terminated:", terminated)

    print("Signal escalation required:", escalated)

    success = (
        terminated
        and not escalated
        and process.returncode == 0
    )

    if success:
        print("[PASS] Graceful production shutdown")
    else:
        print("[FAIL] Graceful production shutdown")

    return success



def wait_for_startup(process, timeout=120.0):

    start = time.monotonic()
    deadline = start + timeout
    next_report = start

    print("\n===== PRODUCTION STARTUP READINESS =====")

    while time.monotonic() < deadline:

        if process.poll() is not None:

            raise RuntimeError(
                f"Production launch exited: "
                f"{process.returncode}"
            )

        content = LAUNCH_LOG.read_text(
            encoding="utf-8",
            errors="replace",
        )

        if "OCR initialization failed" in content:

            raise RuntimeError(
                "OCR initialization failed"
            )

        if "process has died" in content:

            raise RuntimeError(
                "Production child process failed"
            )

        if "OCR engine ready" in content:

            elapsed = time.monotonic() - start

            print(
                f"[PASS] OCR engine ready "
                f"after {elapsed:.2f}s",
                flush=True,
            )

            return

        now = time.monotonic()

        if now >= next_report:

            print(
                f"Startup elapsed: {now-start:.1f}s "
                f"/ {timeout:.0f}s",
                flush=True,
            )

            next_report = now + 5.0

        time.sleep(0.5)

    raise TimeoutError(
        "Production startup readiness timeout"
    )


def run_verification(process, filename, timeout):

    if process.poll() is not None:

        raise RuntimeError(
            "Production launch is not running"
        )

    script = (
        ROOT
        / "03_validation"
        / "package"
        / filename
    )

    if not script.is_file():

        raise FileNotFoundError(script)

    print(
        f"\n===== EXECUTE {filename} =====",
        flush=True,
    )

    start = time.monotonic()

    result = subprocess.run(
        [
            sys.executable,
            "-u",
            str(script),
        ],
        cwd=ROOT,
        timeout=timeout,
        check=False,
    )

    elapsed = time.monotonic() - start

    print(
        f"Verification duration: {elapsed:.3f}s"
    )

    print(
        f"Verification exit code: {result.returncode}"
    )

    if result.returncode == 0:

        print(f"[PASS] {filename}")

        return True

    print(f"[FAIL] {filename}")

    return False


def main():

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    runtime_ok = False
    json_ok = False
    annotation_ok = False
    shutdown_ok = False

    process = None

    print("===== START PRODUCTION SYSTEM =====")

    print("Production log:", LAUNCH_LOG)

    with LAUNCH_LOG.open(
        "w",
        encoding="utf-8",
    ) as log:

        try:

            process = subprocess.Popen(
                [
                    "ros2",
                    "launch",
                    "booster_t2_perception",
                    "ocr_perception.launch.py",
                ],
                cwd=ROOT,
                stdout=log,
                stderr=subprocess.STDOUT,
                start_new_session=True,
            )

            print("Launch PID:", process.pid)

            wait_for_startup(
                process,
                timeout=120.0,
            )

            runtime_ok = run_verification(
                process,
                "verify_runtime.py",
                timeout=90,
            )

            json_ok = run_verification(
                process,
                "verify_json.py",
                timeout=75,
            )

            annotation_ok = run_verification(
                process,
                "verify_annotation.py",
                timeout=105,
            )

        except subprocess.TimeoutExpired as error:

            print(
                f"[FAIL] Verification timeout: "
                f"{error.cmd}"
            )

        except KeyboardInterrupt:

            print("[WARN] Verification interrupted")

        except Exception as error:

            print(f"[FAIL] {error}")

        finally:

            if process is not None:

                shutdown_ok = shutdown(process)

    print("\n===== FINAL PRODUCTION LOG =====")

    lines = LAUNCH_LOG.read_text(
        encoding="utf-8",
        errors="replace",
    ).splitlines()

    for line in lines[-60:]:

        print(line)

    # Reject reported child-process failures.
    child_failure = any(
        "process has died" in line
        for line in lines
    )

    print("\n===== FINAL VERIFICATION SUMMARY =====")

    print("Runtime verification:", runtime_ok)

    print("JSON verification:", json_ok)

    print("Annotation verification:", annotation_ok)

    print("Graceful shutdown:", shutdown_ok)

    print("Reported child process failure:", child_failure)

    print("Production log:", LAUNCH_LOG)

    success = (
        runtime_ok
        and json_ok
        and annotation_ok
        and shutdown_ok
        and not child_failure
    )

    if success:

        print("[PASS] OFFLINE PRODUCTION VERIFICATION")

        return 0

    print("[FAIL] OFFLINE PRODUCTION VERIFICATION")

    return 1


if __name__ == "__main__":

    sys.exit(main())
