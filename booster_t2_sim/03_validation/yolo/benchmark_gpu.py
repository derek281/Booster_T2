"""Benchmark YOLO inference size and precision offline."""

import argparse
import csv
import json
import math
import socket
import statistics
import subprocess
import sys
import time

from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

MODEL = (
    ROOT / "02_offline/models/yolo/yolo11n.pt"
)

FIXTURES = (
    ROOT
    / "perception_ws/fixtures/images/yolo"
)

OUTPUT = (
    ROOT
    / "03_validation/yolo/benchmark_results"
)

IMAGES = (
    "yolo_01_office.jpg",
    "yolo_02_bus.jpg",
    "yolo_03_people.jpg",
    "yolo_05_fasteners.jpg",
)

CONFIGURATIONS = (
    (640, False),
    (640, True),
    (480, False),
    (480, True),
    (320, False),
    (320, True),
)

WARMUP = 5

REPETITIONS = 20


def check_network():

    interfaces = {
        name
        for _, name in socket.if_nameindex()
    }

    assert interfaces == {"lo"}, interfaces


def worker(args):

    check_network()

    import cv2
    import numpy as np
    import torch

    assert torch.cuda.is_available()

    torch.cuda.init()

    from ultralytics import YOLO

    half = args.precision == "fp16"

    model = YOLO(
        str(MODEL),
        task="detect",
    )

    output_dir = Path(args.output)

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    print(
        "GPU:",
        torch.cuda.get_device_name(0),
    )

    print(
        f"Configuration: "
        f"{args.size} / {args.precision}"
    )

    results = []

    all_timings = []

    torch.cuda.reset_peak_memory_stats(0)

    def predict(image):

        return model.predict(
            source=image,
            imgsz=args.size,
            conf=0.25,
            iou=0.45,
            max_det=100,
            device="cuda:0",
            half=half,
            verbose=False,
            save=False,
        )[0]

    for filename in IMAGES:

        source = cv2.imread(
            str(FIXTURES / filename)
        )

        assert source is not None, filename

        height, width = source.shape[:2]

        scale = min(
            640 / width,
            480 / height,
        )

        new_width = max(
            1, round(width * scale)
        )

        new_height = max(
            1, round(height * scale)
        )

        resized = cv2.resize(
            source,
            (new_width, new_height),
            interpolation=cv2.INTER_AREA,
        )

        image = np.zeros(
            (480, 640, 3),
            dtype=np.uint8,
        )

        x = (640 - new_width) // 2

        y = (480 - new_height) // 2

        image[
            y:y + new_height,
            x:x + new_width,
        ] = resized

        for _ in range(WARMUP):

            predict(image)

        torch.cuda.synchronize(0)

        parameter = next(
            model.model.parameters()
        )

        expected_dtype = (
            torch.float16
            if half
            else torch.float32
        )

        assert parameter.device.type == "cuda"

        assert parameter.dtype == expected_dtype, (
            parameter.dtype,
            expected_dtype,
        )

        timings = []

        for _ in range(REPETITIONS):

            torch.cuda.synchronize(0)

            start = time.perf_counter()

            raw = predict(image)

            torch.cuda.synchronize(0)

            elapsed = (
                time.perf_counter() - start
            ) * 1000

            assert math.isfinite(elapsed)
            assert elapsed > 0

            timings.append(elapsed)

        all_timings.extend(timings)

        detections = []

        boxes = raw.boxes

        if boxes is not None:

            coordinates = (
                boxes.xyxy.detach().cpu().numpy()
            )

            scores = (
                boxes.conf.detach().cpu().numpy()
            )

            classes = (
                boxes.cls.detach().cpu().numpy()
            )

            assert (
                len(coordinates)
                == len(scores)
                == len(classes)
            )

            for box, score, class_id in zip(
                coordinates,
                scores,
                classes,
            ):

                confidence = float(score)

                class_id = int(class_id)

                x1, y1, x2, y2 = map(
                    float,
                    box,
                )

                assert 0 <= x1 < x2 <= 640

                assert 0 <= y1 < y2 <= 480

                assert 0.25 <= confidence <= 1.0

                assert 0 <= class_id < 80

                detections.append({
                    "class_id": class_id,
                    "class_name": raw.names[class_id],
                    "confidence": confidence,
                    "bbox_xyxy": [
                        x1, y1, x2, y2
                    ],
                })

        detected_classes = {
            item["class_name"]
            for item in detections
        }

        required_classes = set()

        if filename == "yolo_02_bus.jpg":

            required_classes = {
                "bus",
                "person",
            }

        elif filename == "yolo_03_people.jpg":

            required_classes = {
                "person",
            }

        quality_pass = (
            required_classes <= detected_classes
        )

        annotated = raw.plot()

        assert annotated.shape == image.shape

        assert cv2.imwrite(
            str(
                output_dir
                / f"{Path(filename).stem}.jpg"
            ),
            annotated,
        )

        result = {
            "image": filename,
            "prediction_count": len(timings),
            "average_ms": statistics.mean(timings),
            "median_ms": statistics.median(timings),
            "p95_ms": float(
                np.percentile(timings, 95)
            ),
            "maximum_ms": max(timings),
            "detection_count": len(detections),
            "classes": sorted(detected_classes),
            "required_classes": sorted(
                required_classes
            ),
            "quality_pass": quality_pass,
            "detections": detections,
            "timings_ms": timings,
        }

        results.append(result)

        print(
            f"{filename} | "
            f"avg={result['average_ms']:.2f} ms | "
            f"p95={result['p95_ms']:.2f} ms | "
            f"objects={len(detections)} | "
            f"classes={sorted(detected_classes)} | "
            f"quality={'PASS' if quality_pass else 'FAIL'}",
            flush=True,
        )

    average = statistics.mean(all_timings)

    summary = {
        "status": "PASS",
        "size": args.size,
        "precision": args.precision,
        "device": "cuda:0",
        "actual_dtype": str(parameter.dtype),
        "prediction_count": len(all_timings),
        "average_ms": average,
        "median_ms": statistics.median(
            all_timings
        ),
        "p95_ms": float(
            np.percentile(all_timings, 95)
        ),
        "maximum_ms": max(all_timings),
        "estimated_prediction_fps": (
            1000 / average
        ),
        "peak_allocated_mib": (
            torch.cuda.max_memory_allocated(0)
            / 1024 ** 2
        ),
        "peak_reserved_mib": (
            torch.cuda.max_memory_reserved(0)
            / 1024 ** 2
        ),
        "quality_pass": all(
            item["quality_pass"]
            for item in results
        ),
        "images": results,
    }

    (output_dir / "summary.json").write_text(
        json.dumps(
            summary,
            indent=2,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )

    print(
        f"Average prediction: {average:.2f} ms"
    )

    print(
        "Estimated prediction FPS:",
        f"{1000 / average:.2f}",
    )

    print(
        "Peak allocated CUDA memory:",
        f"{summary['peak_allocated_mib']:.2f} MiB",
    )

    print("[PASS] Configuration benchmark")

    return 0


def supervisor():

    check_network()

    assert MODEL.is_file()

    for filename in IMAGES:

        assert (
            FIXTURES / filename
        ).is_file(), filename

    run_id = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    directory = OUTPUT / run_id

    directory.mkdir(
        parents=True,
        exist_ok=False,
    )

    results = []

    for size, half in CONFIGURATIONS:

        precision = (
            "fp16" if half else "fp32"
        )

        name = f"{size}_{precision}"

        config_dir = directory / name

        config_dir.mkdir()

        command = [
            sys.executable,
            "-u",
            str(Path(__file__).resolve()),
            "--worker",
            "--size", str(size),
            "--precision", precision,
            "--output", str(config_dir),
        ]

        print("\n========================================")
        print("BENCHMARK:", name)
        print("========================================")

        with (
            config_dir / "benchmark.log"
        ).open("w") as log:

            try:

                completed = subprocess.run(
                    command,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    timeout=180,
                    check=False,
                )

                returncode = completed.returncode

            except subprocess.TimeoutExpired:

                returncode = 124

        print(
            (config_dir / "benchmark.log")
            .read_text(errors="replace")
        )

        if returncode != 0:

            print(
                f"[FAIL] {name}: "
                f"exit={returncode}"
            )

            results.append({
                "status": "FAIL",
                "size": size,
                "precision": precision,
                "returncode": returncode,
            })

            continue

        result = json.loads(
            (config_dir / "summary.json")
            .read_text()
        )

        results.append(result)

    successful = [
        item
        for item in results
        if item["status"] == "PASS"
    ]

    baseline = next(
        (
            item
            for item in successful
            if item["size"] == 640
            and item["precision"] == "fp32"
        ),
        None,
    )

    assert baseline is not None, (
        "FP32 baseline failed"
    )

    print("\n========================================")
    print(" GPU BENCHMARK SUMMARY")
    print("========================================")

    header = (
        f"{'Size':>6} "
        f"{'Mode':>6} "
        f"{'Avg ms':>9} "
        f"{'P95 ms':>9} "
        f"{'Est FPS':>9} "
        f"{'MiB':>9} "
        f"{'Quality':>8}"
    )

    print(header)

    print("-" * len(header))

    rows = []

    for item in successful:

        speedup = (
            baseline["average_ms"]
            / item["average_ms"]
        )

        row = {
            "size": item["size"],
            "precision": item["precision"],
            "average_ms": item["average_ms"],
            "p95_ms": item["p95_ms"],
            "maximum_ms": item["maximum_ms"],
            "estimated_prediction_fps": (
                item["estimated_prediction_fps"]
            ),
            "peak_allocated_mib": (
                item["peak_allocated_mib"]
            ),
            "speedup": speedup,
            "quality_pass": item["quality_pass"],
        }

        rows.append(row)

        quality = (
            "PASS"
            if item["quality_pass"]
            else "FAIL"
        )

        print(
            f"{item['size']:>6} "
            f"{item['precision']:>6} "
            f"{item['average_ms']:>9.2f} "
            f"{item['p95_ms']:>9.2f} "
            f"{item['estimated_prediction_fps']:>9.2f} "
            f"{item['peak_allocated_mib']:>9.2f} "
            f"{quality:>8}"
        )

    candidates = [
        item
        for item in successful
        if item["quality_pass"]
    ]

    fastest = min(
        candidates,
        key=lambda item: item["average_ms"],
        default=None,
    )

    same_resolution = [
        item
        for item in candidates
        if item["size"] == 640
    ]

    preferred = min(
        same_resolution,
        key=lambda item: item["average_ms"],
        default=None,
    )

    if fastest:

        print("\n===== FASTEST QUALIFIED CONFIGURATION =====")

        print(
            f"{fastest['size']} / "
            f"{fastest['precision']}"
        )

        print(
            f"Average: "
            f"{fastest['average_ms']:.2f} ms"
        )

    if preferred:

        print("\n===== BEST 640-PIXEL CONFIGURATION =====")

        print(
            f"{preferred['size']} / "
            f"{preferred['precision']}"
        )

        print(
            f"Average: "
            f"{preferred['average_ms']:.2f} ms"
        )

    success = (
        len(successful) == len(CONFIGURATIONS)
        and baseline["quality_pass"]
        and all(
            item["prediction_count"]
            == len(IMAGES) * REPETITIONS
            for item in successful
        )
    )

    summary = {
        "status": "PASS" if success else "FAIL",
        "network_isolated": True,
        "configurations_tested": len(results),
        "configurations_completed": len(successful),
        "total_timed_predictions": sum(
            item["prediction_count"]
            for item in successful
        ),
        "baseline": baseline,
        "fastest_qualified": fastest,
        "best_640": preferred,
        "results": results,
    }

    (directory / "summary.json").write_text(
        json.dumps(
            summary,
            indent=2,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )

    with (
        directory / "benchmark.csv"
    ).open("w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0]),
        )

        writer.writeheader()

        writer.writerows(rows)

    lines = [
        "# YOLO GPU Benchmark",
        "",
        f"- Status: {summary['status']}",
        "- Network: isolated",
        "- Model: YOLO11n",
        "- Input: 640 x 480",
        "",
        "| Size | Precision | Average ms | P95 ms | Est. FPS | Quality |",
        "|---:|---|---:|---:|---:|---|",
    ]

    for row in rows:

        lines.append(
            f"| {row['size']} "
            f"| {row['precision']} "
            f"| {row['average_ms']:.2f} "
            f"| {row['p95_ms']:.2f} "
            f"| {row['estimated_prediction_fps']:.2f} "
            f"| {'PASS' if row['quality_pass'] else 'FAIL'} |"
        )

    lines.extend([
        "",
        "## Limitations",
        "",
        "- Quality checks verify required class presence only.",
        "- Estimated FPS is not ROS 2 runtime throughput.",
        "- CUDA allocator memory is not total GPU memory usage.",
        "- Production configuration remains unchanged.",
    ])

    (directory / "SUMMARY.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    print("\n===== GENERATED REPORTS =====")

    print(directory)

    print(
        "Timed predictions:",
        summary["total_timed_predictions"],
    )

    print(
        "[PASS] GPU BENCHMARK"
        if success
        else "[FAIL] GPU BENCHMARK"
    )

    return 0 if success else 1


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--worker",
        action="store_true",
    )

    parser.add_argument(
        "--size",
        type=int,
        choices=(320, 480, 640),
    )

    parser.add_argument(
        "--precision",
        choices=("fp32", "fp16"),
    )

    parser.add_argument("--output")

    args = parser.parse_args()

    if args.worker:

        assert args.size is not None
        assert args.precision is not None
        assert args.output is not None

        return worker(args)

    return supervisor()


if __name__ == "__main__":
    raise SystemExit(main())
