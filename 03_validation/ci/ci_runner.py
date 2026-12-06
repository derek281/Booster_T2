"""Unified local CI runner for Booster T2 perception."""

import argparse
import json
import os
import shlex
import signal
import subprocess
import time

from datetime import datetime
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
CI_DIR = ROOT / "03_validation" / "ci"
PACKAGE_DIR = ROOT / "03_validation" / "package"


def timestamp():
    return datetime.now().astimezone().isoformat()


def load_config():
    path = CI_DIR / "ci_config.yaml"

    with path.open(encoding="utf-8") as stream:
        return yaml.safe_load(stream)


class CIRunner:

    def __init__(self, profile):

        self.config = load_config()
        self.profile = profile

        self.settings = self.config["profiles"][profile]
        self.environment = self.config["environment"]
        self.timeouts = self.config["timeouts"]

        self.workspace = (
            ROOT / self.config["project"]["workspace"]
        )

        self.package = self.config["project"]["package"]

        self.python = self.environment[
            "python_executable"
        ]

        self.ros_setup = Path(
            self.environment["ros_setup"]
        )

        self.workspace_setup = (
            self.workspace / "install" / "setup.bash"
        )

        run_id = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        self.report_dir = (
            ROOT
            / self.config["ci"]["report_directory"]
            / f"{profile}_{run_id}"
        )

        self.report_dir.mkdir(
            parents=True,
            exist_ok=False,
        )

        self.results = []
        self.started_at = timestamp()
        self.start_time = time.monotonic()

        self.env = os.environ.copy()

        domain_key = (
            "offline_ros_domain_id"
            if profile == "offline"
            else "ros_domain_id"
        )

        self.env["ROS_DOMAIN_ID"] = str(
            self.environment[domain_key]
        )

        self.env["ROS_LOCALHOST_ONLY"] = (
            "1"
            if self.environment["ros_localhost_only"]
            else "0"
        )

        self.env[
            "PYTEST_DISABLE_PLUGIN_AUTOLOAD"
        ] = "1"

        self.env[
            "PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"
        ] = "True"

        self.env["PYTHONUNBUFFERED"] = "1"

        self.env["YOLO_OFFLINE"] = (
            "true"
            if self.environment["yolo_offline"]
            else "false"
        )


        self.stop_on_failure = self.config[
            "ci"
        ]["stop_on_failure"]

    def validate_environment(self):

        if self.environment["automatic_installation"]:
            raise RuntimeError(
                "Automatic installation is prohibited"
            )

        if not self.ros_setup.is_file():
            raise FileNotFoundError(self.ros_setup)

        if self.profile == "offline":

            if os.environ.get(
                "CI_NETWORK_ISOLATED"
            ) != "1":

                raise RuntimeError(
                    "Offline namespace not initialized"
                )

            import socket

            interfaces = {
                name
                for _, name in socket.if_nameindex()
            }

            if interfaces != {"lo"}:

                raise RuntimeError(
                    f"Unexpected interfaces: {interfaces}"
                )

    def shell_command(
        self,
        command,
        use_workspace=True,
    ):

        parts = [
            "set -e",
            "set -o pipefail",
            f"source {shlex.quote(str(self.ros_setup))}",
        ]

        if use_workspace:

            parts.append(
                "source "
                + shlex.quote(
                    str(self.workspace_setup)
                )
            )

        parts.append(
            "exec " + shlex.join(
                [str(item) for item in command]
            )
        )

        return [
            "bash",
            "-c",
            "\n".join(parts),
        ]

    @staticmethod
    def terminate_process(process):

        # Allow the existing production supervisor
        # to execute its graceful shutdown routine.

        for sig, timeout in (
            (signal.SIGINT, 45),
            (signal.SIGTERM, 5),
            (signal.SIGKILL, 5),
        ):

            try:
                os.killpg(process.pid, sig)

            except ProcessLookupError:
                pass

            try:
                process.wait(timeout=timeout)

            except subprocess.TimeoutExpired:
                continue

            try:
                os.killpg(process.pid, 0)

            except ProcessLookupError:
                return True

        return False

    def run_stage(
        self,
        name,
        command,
        timeout,
        cwd=None,
        use_workspace=True,
    ):

        print(
            f"\n===== CI STAGE: {name} =====",
            flush=True,
        )

        log_path = self.report_dir / f"{name}.log"

        started = time.monotonic()
        returncode = 1
        status = "FAIL"
        error = None
        process = None

        wrapped = self.shell_command(
            command,
            use_workspace=use_workspace,
        )

        with log_path.open(
            "w",
            encoding="utf-8",
        ) as log:

            try:

                process = subprocess.Popen(
                    wrapped,
                    cwd=cwd or ROOT,
                    env=self.env,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    start_new_session=True,
                )

                returncode = process.wait(
                    timeout=timeout
                )

                status = (
                    "PASS"
                    if returncode == 0
                    else "FAIL"
                )

            except subprocess.TimeoutExpired:

                status = "TIMEOUT"
                returncode = 124

                cleaned = self.terminate_process(
                    process
                )

                error = (
                    f"Timeout after {timeout}s; "
                    f"stage group cleaned={cleaned}"
                )

            except KeyboardInterrupt:

                status = "INTERRUPTED"
                returncode = 130

                if process is not None:
                    self.terminate_process(process)

                error = "CI interrupted by user"

            except Exception as exc:

                error = str(exc)

                if process is not None:
                    self.terminate_process(process)

        elapsed = time.monotonic() - started

        result = {
            "stage": name,
            "status": status,
            "returncode": returncode,
            "duration_seconds": round(elapsed, 3),
            "command": [
                str(item) for item in command
            ],
            "log": str(log_path),
            "error": error,
        }

        self.results.append(result)

        print(
            log_path.read_text(
                encoding="utf-8",
                errors="replace",
            )
        )

        print(
            f"[{status}] {name} | "
            f"{elapsed:.2f}s | "
            f"exit={returncode}"
        )

        if error:
            print(error)

        self.write_reports()

        return status == "PASS"

    def create_stages(self):

        stages = []

        if self.settings["fixture_preparation"]:

            stages.append({
                "name": "00_fixture_preparation",
                "command": [
                    self.python,
                    "-u",
                    str(CI_DIR / "prepare_fixtures.py"),
                ],
                "timeout": self.timeouts[
                    "fixture_preparation"
                ],
                "use_workspace": False,
            })

        if self.settings["dependency_verification"]:

            stages.append({
                "name": "01_dependencies",
                "command": [
                    self.python,
                    "-u",
                    str(
                        PACKAGE_DIR
                        / "verify_dependencies.py"
                    ),
                ],
                "timeout": self.timeouts[
                    "dependency_verification"
                ],
                "use_workspace": False,
            })

        if self.settings["package_build"]:

            stages.append({
                "name": "02_package_build",
                "command": [
                    "colcon",
                    "build",
                    "--packages-select",
                    self.package,
                    "--symlink-install",
                ],
                "timeout": self.timeouts[
                    "package_build"
                ],
                "cwd": self.workspace,
                "use_workspace": False,
            })

        if self.settings["static_verification"]:

            stages.append({
                "name": "03_static_verification",
                "command": [
                    "bash",
                    str(
                        PACKAGE_DIR
                        / "verify_package.sh"
                    ),
                ],
                "timeout": self.timeouts[
                    "static_verification"
                ],
            })

        if self.settings["regression_tests"]:

            command = [
                self.python,
                "-m",
                "pytest",
                "-c",
                str(CI_DIR / "pytest.ini"),
                "-q",
                str(CI_DIR / "tests"),
                "--junitxml="
                + str(
                    self.report_dir
                    / "pytest_results.xml"
                ),
            ]

            if self.profile == "quick":

                command.extend(["-m", "unit"])

            stages.append({
                "name": "04_regression_tests",
                "command": command,
                "timeout": self.timeouts[
                    "regression_tests"
                ],
            })

        production_modes = (
            (
                "production_verification",
                "05_ocr_production",
                "ocr",
            ),
            (
                "yolo_production_verification",
                "06_yolo_production",
                "yolo",
            ),
        )

        for key, stage_name, mode in production_modes:

            if not self.settings[key]:

                continue

            if not self.environment["isolate_production"]:

                raise RuntimeError(
                    "Production isolation is mandatory"
                )

            stages.append({
                "name": stage_name,
                "command": [
                    "bash",
                    str(
                        CI_DIR
                        / "run_isolated_production.sh"
                    ),
                    mode,
                    str(
                        self.environment[
                            "production_ros_domain_id"
                        ]
                    ),
                    self.python,
                ],
                "timeout": self.timeouts[key],
            })

        return stages

    def write_reports(self, final_status="RUNNING"):

        elapsed = time.monotonic() - self.start_time

        report = {
            "project": self.config["project"]["name"],
            "profile": self.profile,
            "status": final_status,
            "started_at": self.started_at,
            "updated_at": timestamp(),
            "duration_seconds": round(elapsed, 3),
            "network_isolated": (
                self.profile == "offline"
                and os.environ.get(
                    "CI_NETWORK_ISOLATED"
                ) == "1"
            ),
            "ros_domain_id": self.env["ROS_DOMAIN_ID"],
            "stages": self.results,
        }

        json_path = self.report_dir / "summary.json"

        json_path.write_text(
            json.dumps(
                report,
                indent=2,
                ensure_ascii=False,
            ) + "\n",
            encoding="utf-8",
        )

        lines = [
            "# Booster T2 CI Report",
            "",
            f"- Profile: {self.profile}",
            f"- Status: {final_status}",
            f"- Started: {self.started_at}",
            f"- Duration: {elapsed:.2f}s",
            f"- ROS domain: {self.env['ROS_DOMAIN_ID']}",
            (
                "- Network isolated: "
                + str(report["network_isolated"])
            ),
            "",
            "| Stage | Status | Duration | Exit code |",
            "|---|---|---:|---:|",
        ]

        for item in self.results:

            lines.append(
                f"| {item['stage']} "
                f"| {item['status']} "
                f"| {item['duration_seconds']:.2f}s "
                f"| {item['returncode']} |"
            )

        lines.extend([
            "",
            "## Execution logs",
            "",
        ])

        for item in self.results:

            filename = Path(item["log"]).name

            lines.append(
                f"- [{filename}]({filename})"
            )

        (self.report_dir / "SUMMARY.md").write_text(
            "\n".join(lines) + "\n",
            encoding="utf-8",
        )

    def run(self):

        print("===== BOOSTER T2 LOCAL CI =====")
        print("Profile:", self.profile)
        print("Project:", ROOT)
        print("Report directory:", self.report_dir)
        print("ROS domain:", self.env["ROS_DOMAIN_ID"])

        success = True
        exit_code = 0

        try:

            self.validate_environment()

            stages = self.create_stages()

            if not stages:
                raise RuntimeError(
                    "No CI stages configured"
                )

            for stage in stages:

                passed = self.run_stage(**stage)

                if not passed:

                    success = False
                    exit_code = 1

                    if self.results[-1][
                        "returncode"
                    ] == 130:

                        exit_code = 130
                        break

                    if self.stop_on_failure:
                        break

        except KeyboardInterrupt:

            success = False
            exit_code = 130

        except Exception as exc:

            success = False
            exit_code = 1

            print(f"[FAIL] CI runner: {exc}")

        final_status = "PASS" if success else "FAIL"

        self.write_reports(final_status)

        passed_count = sum(
            item["status"] == "PASS"
            for item in self.results
        )

        print("\n===== CI FINAL SUMMARY =====")
        print("Profile:", self.profile)
        print("Executed stages:", len(self.results))
        print("Passed stages:", passed_count)

        print(
            "Failed stages:",
            len(self.results) - passed_count,
        )

        print(
            "Duration:",
            f"{time.monotonic()-self.start_time:.2f}s",
        )

        print("Reports:", self.report_dir)

        print(
            f"[{final_status}] "
            f"CI PROFILE: {self.profile}"
        )

        return exit_code


def main():

    parser = argparse.ArgumentParser(
        description="Booster T2 local CI runner"
    )

    parser.add_argument(
        "profile",
        choices=["quick", "full", "offline"],
    )

    args = parser.parse_args()

    runner = CIRunner(args.profile)

    return runner.run()


if __name__ == "__main__":
    raise SystemExit(main())
