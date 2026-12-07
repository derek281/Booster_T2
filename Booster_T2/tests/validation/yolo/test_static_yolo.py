"""Validate the reusable YOLO engine on local images."""

import argparse
import json
import math
import socket
import statistics

from datetime import datetime
from pathlib import Path

import cv2
import numpy as np

from booster_t2_perception.yolo_engine import YOLOEngine


ROOT = Path(__file__).resolve().parents[3]

IMAGE_DIR = (
    ROOT
    / "ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo"
)

MODEL_PATH = (
    ROOT
    / "ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt"
)

OUTPUT_ROOT = (
    Path.home()
    / "booster_t2_validation/yolo/static_results"
)

IMAGES = [
    "yolo_01_office.jpg",
    "yolo_02_bus.jpg",
    "yolo_03_people.jpg",
    "yolo_05_fasteners.jpg",
]


def verify_result(result, image):

    height, width = image.shape[:2]

    assert result["width"] == width
    assert result["height"] == height

    assert result["bbox_format"] == "xyxy"

    assert (
        result["bbox_coordinate_space"]
        == "input_image"
    )

    assert result["detection_count"] == len(
        result["detections"]
    )

    assert math.isfinite(
        result["inference_seconds"]
    )

    assert result["inference_seconds"] >= 0

    for detection in result["detections"]:

        assert 0 <= detection["class_id"] < 80

        assert isinstance(
            detection["class_name"], str
        )

        assert (
            0.25 <= detection["confidence"] <= 1.0
        )

        x1, y1, x2, y2 = (
            detection["bbox_xyxy"]
        )

        assert 0 <= x1 < x2 <= width

        assert 0 <= y1 < y2 <= height

    json.dumps(
        result,
        allow_nan=False,
    )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--device",
        choices=["cpu", "cuda:0"],
        default="cuda:0",
    )

    args = parser.parse_args()

    interfaces = {
        name
        for _, name in socket.if_nameindex()
    }

    assert interfaces == {"lo"}

    print("[PASS] Strict network isolation")

    run_id = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    output_dir = OUTPUT_ROOT / run_id

    output_dir.mkdir(
        parents=True,
        exist_ok=False,
    )

    print("\n===== INITIALIZE YOLO ENGINE =====")

    engine = YOLOEngine(
        model_path=MODEL_PATH,
        device=args.device,
        image_size=640,
        min_confidence=0.25,
        iou_threshold=0.45,
        max_detections=100,
    )

    assert len(engine.class_names) == 80

    print("Model:", engine.model_path)
    print("Device:", engine.device)
    print("Classes:", len(engine.class_names))

    print(
        "Initialization:",
        f"{engine.initialization_time:.3f}s",
    )

    print("\n===== WARM-UP =====")

    warmup_image = cv2.imread(
        str(IMAGE_DIR / "yolo_02_bus.jpg")
    )

    assert warmup_image is not None

    for index in range(3):

        engine.detect(warmup_image)

        print(f"Warm-up {index + 1}/3")

    rows = []

    for filename in IMAGES:

        print(f"\n===== IMAGE: {filename} =====")

        path = IMAGE_DIR / filename

        image = cv2.imread(str(path))

        assert image is not None

        original = image.copy()

        result, raw_result = engine.detect(
            image
        )

        verify_result(result, image)

        assert np.array_equal(
            original,
            image,
        )

        annotated = engine.annotate(
            raw_result
        )

        assert annotated.shape == image.shape

        assert annotated.dtype == np.uint8

        assert np.array_equal(
            original,
            image,
        )

        classes = {
            item["class_name"]
            for item in result["detections"]
        }

        if filename == "yolo_02_bus.jpg":

            assert "bus" in classes
            assert "person" in classes

        if filename == "yolo_03_people.jpg":

            assert "person" in classes

        case_dir = output_dir / path.stem

        case_dir.mkdir()

        assert cv2.imwrite(
            str(case_dir / "annotated.jpg"),
            annotated,
        )

        (case_dir / "detections.json").write_text(
            json.dumps(
                result,
                indent=2,
                ensure_ascii=False,
                allow_nan=False,
            ) + "\n",
            encoding="utf-8",
        )

        elapsed_ms = (
            result["inference_seconds"] * 1000
        )

        rows.append({
            "image": filename,
            "width": result["width"],
            "height": result["height"],
            "detection_count": (
                result["detection_count"]
            ),
            "classes": sorted(classes),
            "prediction_ms": elapsed_ms,
            "status": "PASS",
        })

        print("Dimensions:", image.shape)

        print(
            "Detections:",
            result["detection_count"],
        )

        print("Classes:", sorted(classes))

        print(
            f"Prediction: {elapsed_ms:.2f} ms"
        )

        for detection in result["detections"]:

            print(
                f"  {detection['class_name']:15s} "
                f"{detection['confidence']:.2%}"
            )

        print("[PASS]", filename)

    average_ms = statistics.mean(
        row["prediction_ms"]
        for row in rows
    )

    summary = {
        "status": "PASS",
        "device": args.device,
        "network_isolated": True,
        "images_tested": len(rows),
        "images_passed": len(rows),
        "average_prediction_ms": average_ms,
        "results": rows,
    }

    (output_dir / "summary.json").write_text(
        json.dumps(
            summary,
            indent=2,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Static YOLO Validation",
        "",
        "- Status: PASS",
        f"- Device: {args.device}",
        "- Network: isolated",
        f"- Images tested: {len(rows)}",
        "",
        "| Image | Objects | Classes | Time |",
        "|---|---:|---|---:|",
    ]

    for row in rows:

        classes = ", ".join(row["classes"])

        lines.append(
            f"| {row['image']} "
            f"| {row['detection_count']} "
            f"| {classes or 'None'} "
            f"| {row['prediction_ms']:.2f} ms |"
        )

    lines.extend([
        "",
        "## Limitations",
        "",
        "- No complete ground-truth annotations.",
        "- Fastener detection is exploratory.",
        "- Single measured prediction per image.",
        "- COCO weights have no dedicated fastener classes.",
    ])

    (output_dir / "SUMMARY.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    print("\n========================================")
    print(" STATIC YOLO VALIDATION SUMMARY")
    print("========================================")

    print("Device:", args.device)

    print(
        f"Images passed: {len(rows)}/{len(IMAGES)}"
    )

    print(
        f"Average prediction: {average_ms:.2f} ms"
    )

    print("Reports:", output_dir)

    assert len(rows) == len(IMAGES)

    print("[PASS] STATIC YOLO VALIDATION")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
