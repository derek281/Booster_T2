"""Real CPU and CUDA inference regression tests."""

import json
import math
import os
import subprocess
import sys

from pathlib import Path

import pytest


pytestmark = pytest.mark.inference

ROOT = Path(__file__).resolve().parents[3]

WORKER = (
    ROOT
    / "03_validation"
    / "yolo"
    / "inference_regression_worker.py"
)

REPORT = (
    ROOT
    / "03_validation"
    / "yolo"
    / "reports"
    / "inference_regression.json"
)

CONFIGURATIONS = {
    "cpu_fp32": ("cpu", False, "fp32"),
    "cuda_fp32": ("cuda:0", False, "fp32"),
    "cuda_fp16": ("cuda:0", True, "fp16"),
    "cpu_fallback": ("cpu", True, "fp32"),
}

CONFIG_NAMES = tuple(CONFIGURATIONS)


# =================================================
# EXECUTE EACH CONFIGURATION IN A FRESH PROCESS
# =================================================

@pytest.fixture(scope="module")
def regression_reports(tmp_path_factory):

    output_dir = tmp_path_factory.mktemp(
        "yolo_real_inference"
    )

    reports = {}

    environment = os.environ.copy()

    environment.pop(
        "CUDA_VISIBLE_DEVICES",
        None,
    )

    environment["YOLO_OFFLINE"] = "true"

    environment["PYTHONUNBUFFERED"] = "1"

    for name, configuration in (
        CONFIGURATIONS.items()
    ):

        device, half, precision = configuration

        output = output_dir / f"{name}.json"

        command = [
            sys.executable,
            "-u",
            str(WORKER),
            "--device",
            device,
            "--half",
            str(half).lower(),
            "--output",
            str(output),
        ]

        completed = subprocess.run(
            command,
            cwd=ROOT,
            env=environment,
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )

        assert completed.returncode == 0, (
            f"Configuration failed: {name}\n"
            f"{completed.stdout}\n"
            f"{completed.stderr}"
        )

        assert output.is_file()

        reports[name] = json.loads(
            output.read_text(
                encoding="utf-8"
            )
        )

    return reports


# =================================================
# CATEGORY 01. CONFIGURATION EXECUTION
# =================================================

@pytest.mark.parametrize("name", CONFIG_NAMES)
def test_configuration_execution(
    regression_reports,
    name,
):

    report = regression_reports[name]

    assert report["status"] == "PASS"

    assert report["warmup_count"] == 3

    assert report["measured_count"] == 12

    assert len(report["records"]) == 12


# =================================================
# CATEGORY 02. ACTUAL DEVICE
# =================================================

@pytest.mark.parametrize("name", CONFIG_NAMES)
def test_actual_device(
    regression_reports,
    name,
):

    device, _, _ = CONFIGURATIONS[name]

    for record in regression_reports[name]["records"]:

        assert record["result"]["device"] == device


# =================================================
# CATEGORY 03. ACTUAL PRECISION
# =================================================

@pytest.mark.parametrize("name", CONFIG_NAMES)
def test_actual_precision(
    regression_reports,
    name,
):

    _, _, precision = CONFIGURATIONS[name]

    for record in regression_reports[name]["records"]:

        assert (
            record["result"]["precision"]
            == precision
        )


# =================================================
# CATEGORY 04. REQUIRED OBJECT DETECTION
# =================================================

@pytest.mark.parametrize("name", CONFIG_NAMES)
def test_required_classes(
    regression_reports,
    name,
):

    records = regression_reports[name]["records"]

    bus_records = [
        record
        for record in records
        if record["image"] == "yolo_02_bus.jpg"
    ]

    people_records = [
        record
        for record in records
        if record["image"] == "yolo_03_people.jpg"
    ]

    assert len(bus_records) == 3

    assert len(people_records) == 3

    for record in bus_records:

        assert {"bus", "person"} <= set(
            record["classes"]
        )

    for record in people_records:

        assert "person" in record["classes"]


# =================================================
# CATEGORY 05. DETECTION AND JSON VALIDATION
# =================================================

@pytest.mark.parametrize("name", CONFIG_NAMES)
def test_detection_structure(
    regression_reports,
    name,
):

    for record in regression_reports[name]["records"]:

        result = record["result"]

        assert result["width"] == 640

        assert result["height"] == 480

        assert result["detection_count"] == len(
            result["detections"]
        )

        for detection in result["detections"]:

            assert 0.25 <= detection["confidence"] <= 1

            x1, y1, x2, y2 = detection["bbox_xyxy"]

            assert 0 <= x1 < x2 <= 640

            assert 0 <= y1 < y2 <= 480

        encoded = json.dumps(
            result,
            allow_nan=False,
        )

        assert json.loads(encoded) == result


# =================================================
# CATEGORY 06. ANNOTATION VALIDATION
# =================================================

@pytest.mark.parametrize("name", CONFIG_NAMES)
def test_annotation(
    regression_reports,
    name,
):

    for record in regression_reports[name]["records"]:

        assert record["annotation_valid"] is True

        assert record["input_unchanged"] is True


# =================================================
# CATEGORY 07. INFERENCE TIMING
# =================================================

@pytest.mark.parametrize("name", CONFIG_NAMES)
def test_inference_timing(
    regression_reports,
    name,
):

    report = regression_reports[name]

    for record in report["records"]:

        elapsed = record["result"]["inference_seconds"]

        assert math.isfinite(elapsed)

        assert elapsed > 0

    assert (
        0
        < report["minimum_inference_ms"]
        <= report["average_inference_ms"]
        <= report["maximum_inference_ms"]
    )


# =================================================
# CATEGORY 08. CROSS-PRECISION CONSISTENCY
# =================================================

def intersection_over_union(a, b):

    x1 = max(a[0], b[0])

    y1 = max(a[1], b[1])

    x2 = min(a[2], b[2])

    y2 = min(a[3], b[3])

    intersection = (
        max(0, x2 - x1)
        * max(0, y2 - y1)
    )

    area_a = (
        (a[2] - a[0])
        * (a[3] - a[1])
    )

    area_b = (
        (b[2] - b[0])
        * (b[3] - b[1])
    )

    union = area_a + area_b - intersection

    return intersection / union if union > 0 else 0


def compare_required_objects(
    reference,
    candidate,
):

    comparisons = []

    required = {
        "yolo_02_bus.jpg": {"bus", "person"},
        "yolo_03_people.jpg": {"person"},
    }

    for source, target in zip(
        reference["records"],
        candidate["records"],
    ):

        assert source["image"] == target["image"]

        assert source["iteration"] == target["iteration"]

        classes = required.get(
            source["image"],
            set(),
        )

        for class_name in sorted(classes):

            reference_objects = [
                detection
                for detection in source["result"]["detections"]
                if detection["class_name"] == class_name
            ]

            candidate_objects = [
                detection
                for detection in target["result"]["detections"]
                if detection["class_name"] == class_name
            ]

            assert reference_objects

            assert candidate_objects

            reference_object = max(
                reference_objects,
                key=lambda item: item["confidence"],
            )

            candidate_object = max(
                candidate_objects,
                key=lambda item: intersection_over_union(
                    reference_object["bbox_xyxy"],
                    item["bbox_xyxy"],
                ),
            )

            overlap = intersection_over_union(
                reference_object["bbox_xyxy"],
                candidate_object["bbox_xyxy"],
            )

            confidence_difference = abs(
                reference_object["confidence"]
                - candidate_object["confidence"]
            )

            assert overlap >= 0.80

            assert confidence_difference <= 0.15

            comparisons.append({
                "image": source["image"],
                "iteration": source["iteration"],
                "class_name": class_name,
                "iou": overlap,
                "confidence_difference": (
                    confidence_difference
                ),
            })

    assert len(comparisons) == 9

    return comparisons


@pytest.mark.parametrize(
    "candidate",
    [
        "cuda_fp32",
        "cuda_fp16",
        "cpu_fallback",
    ],
)
def test_cross_precision_consistency(
    regression_reports,
    candidate,
):

    compare_required_objects(
        regression_reports["cpu_fp32"],
        regression_reports[candidate],
    )


# =================================================
# WRITE CONSOLIDATED REPORT AFTER ALL TESTS PASS
# =================================================

@pytest.fixture(scope="module", autouse=True)
def write_regression_report(
    regression_reports,
    request,
):

    yield

    # Do not mark a failed pytest session as PASS.

    if request.session.testsfailed:

        return

    comparisons = {}

    for name in (
        "cuda_fp32",
        "cuda_fp16",
        "cpu_fallback",
    ):

        comparisons[name] = compare_required_objects(
            regression_reports["cpu_fp32"],
            regression_reports[name],
        )

    fp32 = regression_reports[
        "cuda_fp32"
    ]["average_inference_ms"]

    fp16 = regression_reports[
        "cuda_fp16"
    ]["average_inference_ms"]

    report = {
        "status": "PASS",
        "configuration_count": 4,
        "measured_inferences": 48,
        "warmup_inferences": 12,
        "minimum_required_iou": 0.80,
        "maximum_confidence_difference": 0.15,
        "gpu_fp16_latency_reduction_percent": (
            (fp32 - fp16) / fp32 * 100
        ),
        "configurations": regression_reports,
        "comparisons": comparisons,
    }

    REPORT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    REPORT.write_text(
        json.dumps(
            report,
            indent=2,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )
