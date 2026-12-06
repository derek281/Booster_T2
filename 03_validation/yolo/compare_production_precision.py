"""Compare FP32 and FP16 in the combined perception pipeline."""

import hashlib
import json
import math
import os
import re
import socket
import statistics
import subprocess
import time

from datetime import datetime
from pathlib import Path
from unittest.mock import patch

import yaml
import rclpy

import verify_production_yolo as validator


ROOT = Path(__file__).resolve().parents[2]

CONFIG = (
    ROOT
    / "perception_ws/src/booster_t2_perception"
    / "config/yolo.yaml"
)

OUTPUT = (
    ROOT
    / "03_validation/yolo/production_results"
    / (
        "precision_comparison_"
        + datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )
    )
)

RUN_ORDER = (
    "fp32",
    "fp16",
    "fp16",
    "fp32",
)

DURATION = 30.0

COOLDOWN = 5.0


def sha256(path):

    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()


def write_json(path, data):

    path.write_text(
        json.dumps(
            data,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )


def verify_network():

    interfaces = {
        name
        for _, name in socket.if_nameindex()
    }

    assert interfaces == {"lo"}, interfaces

    routes = subprocess.check_output(
        ["ip", "route", "show"],
        text=True,
    )

    assert not routes.strip()

    ipv6_default = subprocess.check_output(
        ["ip", "-6", "route", "show", "default"],
        text=True,
    )

    assert not ipv6_default.strip()

    print("[PASS] Strict network isolation")


def create_configs():

    paths = {}

    for precision in ("fp32", "fp16"):

        config = yaml.safe_load(
            CONFIG.read_text(
                encoding="utf-8"
            )
        )

        parameters = config[
            "yolo_node"
        ]["ros__parameters"]

        assert parameters["device"] == "cuda:0"

        assert parameters["image_size"] == 640

        assert parameters["max_frame_age_ms"] == 150.0

        assert parameters["max_result_age_ms"] == 200.0

        parameters["half_precision"] = (
            precision == "fp16"
        )

        path = OUTPUT / f"{precision}.yaml"

        path.write_text(
            yaml.safe_dump(
                config,
                sort_keys=False,
            ),
            encoding="utf-8",
        )

        paths[precision] = path

        print(
            f"[PASS] {precision}: {path}"
        )

    return paths


def read_shutdown_statistics(log_path):

    text = log_path.read_text(
        encoding="utf-8",
        errors="replace",
    )

    matches = re.findall(
        r"YOLO shutdown statistics:\s*(\{[^\n]+\})",
        text,
    )

    assert len(matches) == 1, (
        "Expected one YOLO shutdown report"
    )

    counters = json.loads(matches[0])

    accounted = sum(
        counters[key]
        for key in (
            "replaced",
            "processed",
            "skipped",
            "failed",
            "discarded",
            "stale_frames",
            "stale_results",
            "invalid_timestamps",
        )
    )

    assert accounted == counters["received"]

    assert counters["failed"] == 0

    assert counters["annotation_failures"] == 0

    return counters


def validate_precision(directory, precision):

    records = json.loads(
        (directory / "yolo_results.json").read_text(
            encoding="utf-8"
        )
    )

    assert records

    for record in records:

        assert record["precision"] == precision

        assert record["device"] == "cuda:0"

        assert record["inference_size"] == 640

        age = record["frame_age_seconds"]

        latency = record["result_latency_seconds"]

        assert math.isfinite(age)

        assert math.isfinite(latency)

        assert 0 <= age <= 0.150

        assert 0 <= latency <= 0.200

    print(
        f"[PASS] {len(records)} results: "
        f"{precision}, valid freshness"
    )

    return len(records)


def run_configuration(index, precision, config):

    name = f"run_{index:02d}_{precision}"

    real_popen = subprocess.Popen

    launch_calls = []

    def launch_with_config(command, *args, **kwargs):

        if (
            isinstance(command, (list, tuple))
            and list(command[:2]) == ["ros2", "launch"]
        ):

            command = list(command)

            assert not any(
                str(value).startswith("yolo_config:=")
                for value in command
            )

            command.append(
                f"yolo_config:={config}"
            )

            launch_calls.append(command)

            print(
                "Launch command:",
                command,
                flush=True,
            )

        return real_popen(
            command,
            *args,
            **kwargs,
        )

    with patch.object(
        validator.subprocess,
        "Popen",
        side_effect=launch_with_config,
    ):

        result = validator.run_test(
            name,
            combined=True,
            duration=DURATION,
        )

    assert len(launch_calls) == 1

    assert result["status"] == "PASS", result

    assert result["clean_shutdown"]

    assert result["launch_log_check"]

    directory = OUTPUT / name

    count = validate_precision(
        directory,
        precision,
    )

    counters = read_shutdown_statistics(
        directory / "launch.log"
    )

    result["precision"] = precision

    result["verified_result_count"] = count

    result["shutdown_counters"] = counters

    result["launch_command"] = launch_calls[0]

    result["directory"] = str(directory)

    write_json(
        directory / "comparison_run.json",
        result,
    )

    return result


def aggregate(runs, precision):

    selected = [
        run
        for run in runs
        if run["precision"] == precision
    ]

    assert len(selected) == 2

    rates = {}

    for key in (
        "camera",
        "yolo_results",
        "yolo_image",
        "ocr_results",
        "ocr_image",
    ):

        rates[key] = statistics.mean(
            run["rates_hz"][key]
            for run in selected
        )

    timings = {}

    for key in (
        "yolo_frame_age_seconds",
        "yolo_inference_seconds",
        "yolo_processing_seconds",
        "yolo_result_latency_seconds",
        "ocr_inference_seconds",
        "ocr_result_latency_seconds",
    ):

        values = [
            run["timings_ms"][key]
            for run in selected
        ]

        timings[key] = {
            "mean_of_run_averages": statistics.mean(
                value["average"]
                for value in values
            ),
            "worst_run_p95": max(
                value["p95"]
                for value in values
            ),
            "maximum": max(
                value["maximum"]
                for value in values
            ),
        }

    counters = {}

    for key in (
        "received",
        "replaced",
        "processed",
        "skipped",
        "failed",
        "discarded",
        "stale_frames",
        "stale_results",
        "invalid_timestamps",
        "annotation_failures",
    ):

        counters[key] = sum(
            run["shutdown_counters"][key]
            for run in selected
        )

    received = counters["received"]

    assert received > 0

    return {
        "run_count": len(selected),
        "rates_hz": rates,
        "timings_ms": timings,
        "shutdown_counters": counters,
        "processed_percent": (
            counters["processed"]
            / received
            * 100
        ),
        "replaced_percent": (
            counters["replaced"]
            / received
            * 100
        ),
        "stale_percent": (
            (
                counters["stale_frames"]
                + counters["stale_results"]
            )
            / received
            * 100
        ),
    }


def print_comparison(aggregates):

    print()
    print("=" * 65)
    print("COMBINED PERCEPTION PRECISION COMPARISON")
    print("=" * 65)

    print(
        f"{'METRIC':<39}"
        f"{'FP32':>12}"
        f"{'FP16':>12}"
    )

    print("-" * 65)

    for key in (
        "camera",
        "yolo_results",
        "yolo_image",
        "ocr_results",
        "ocr_image",
    ):

        a = aggregates["fp32"]["rates_hz"][key]

        b = aggregates["fp16"]["rates_hz"][key]

        print(
            f"{key + ' Hz':<39}"
            f"{a:>12.2f}"
            f"{b:>12.2f}"
        )

    for key in (
        "yolo_inference_seconds",
        "yolo_frame_age_seconds",
        "yolo_result_latency_seconds",
        "ocr_inference_seconds",
        "ocr_result_latency_seconds",
    ):

        a = aggregates["fp32"]["timings_ms"][key]

        b = aggregates["fp16"]["timings_ms"][key]

        for metric, label in (
            ("mean_of_run_averages", "avg"),
            ("worst_run_p95", "p95"),
            ("maximum", "max"),
        ):

            name = key.replace(
                "_seconds",
                "",
            )

            print(
                f"{name + ' ' + label + ' ms':<39}"
                f"{a[metric]:>12.2f}"
                f"{b[metric]:>12.2f}"
            )

    for key in (
        "processed_percent",
        "replaced_percent",
        "stale_percent",
    ):

        a = aggregates["fp32"][key]

        b = aggregates["fp16"][key]

        print(
            f"{key:<39}"
            f"{a:>12.2f}"
            f"{b:>12.2f}"
        )

    for key in (
        "failed",
        "stale_frames",
        "stale_results",
        "invalid_timestamps",
        "annotation_failures",
    ):

        a = aggregates[
            "fp32"
        ]["shutdown_counters"][key]

        b = aggregates[
            "fp16"
        ]["shutdown_counters"][key]

        print(
            f"{key:<39}"
            f"{a:>12}"
            f"{b:>12}"
        )


def main():

    verify_network()

    original_hash = sha256(CONFIG)

    OUTPUT.mkdir(
        parents=True,
        exist_ok=False,
    )

    print("Output:", OUTPUT)

    paths = create_configs()

    validator.OUTPUT = OUTPUT

    report = {
        "status": "IN_PROGRESS",
        "network_isolated": True,
        "run_order": list(RUN_ORDER),
        "duration_per_run": DURATION,
        "runs": [],
    }

    report_path = OUTPUT / "comparison.json"

    write_json(report_path, report)

    rclpy.init()

    try:

        for index, precision in enumerate(
            RUN_ORDER,
            start=1,
        ):

            result = run_configuration(
                index,
                precision,
                paths[precision],
            )

            report["runs"].append(result)

            write_json(
                report_path,
                report,
            )

            if index < len(RUN_ORDER):

                print(
                    f"Cooldown: {COOLDOWN}s",
                    flush=True,
                )

                time.sleep(COOLDOWN)

        aggregates = {
            precision: aggregate(
                report["runs"],
                precision,
            )
            for precision in ("fp32", "fp16")
        }

        report["aggregates"] = aggregates

        assert sha256(CONFIG) == original_hash

        report["production_config_unchanged"] = True

        print_comparison(aggregates)

        report["status"] = "PASS"

    except BaseException as error:

        report["status"] = "FAIL"

        report["error"] = repr(error)

        raise

    finally:

        if rclpy.ok():

            rclpy.shutdown()

        write_json(
            report_path,
            report,
        )

        print("Report:", report_path)

    print("[PASS] Production configuration unchanged")

    print("[PASS] Four combined regression runs")

    print("[PASS] PRECISION COMPARISON COMPLETED")

    return 0


if __name__ == "__main__":

    raise SystemExit(main())
