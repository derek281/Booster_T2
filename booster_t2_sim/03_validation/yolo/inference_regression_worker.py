"""Execute one real YOLO inference configuration."""

import argparse
import json
import math
import statistics
import sys

from pathlib import Path

import cv2
import numpy as np


ROOT = Path(__file__).resolve().parents[2]

MODULE_ROOT = (
    ROOT
    / "perception_ws"
    / "src"
    / "booster_t2_perception"
)

sys.path.insert(0, str(MODULE_ROOT))

from booster_t2_perception.yolo_engine import YOLOEngine


MODEL_PATH = (
    ROOT
    / "02_offline"
    / "models"
    / "yolo"
    / "yolo11n.pt"
)

IMAGE_ROOT = (
    ROOT
    / "perception_ws"
    / "fixtures"
    / "images"
    / "yolo"
)

IMAGE_NAMES = (
    "yolo_01_office.jpg",
    "yolo_02_bus.jpg",
    "yolo_03_people.jpg",
    "yolo_05_fasteners.jpg",
)


def letterbox(image):

    height, width = image.shape[:2]

    scale = min(
        640 / width,
        480 / height,
    )

    new_width = max(
        1,
        round(width * scale),
    )

    new_height = max(
        1,
        round(height * scale),
    )

    resized = cv2.resize(
        image,
        (new_width, new_height),
        interpolation=cv2.INTER_AREA,
    )

    canvas = np.full(
        (480, 640, 3),
        114,
        dtype=np.uint8,
    )

    x = (640 - new_width) // 2

    y = (480 - new_height) // 2

    canvas[
        y:y + new_height,
        x:x + new_width,
    ] = resized

    return canvas


def validate_result(result):

    assert result["width"] == 640

    assert result["height"] == 480

    assert result["inference_size"] == 640

    assert result["bbox_format"] == "xyxy"

    assert (
        result["bbox_coordinate_space"]
        == "input_image"
    )

    detections = result["detections"]

    assert result["detection_count"] == len(
        detections
    )

    assert len(detections) <= 100

    assert math.isfinite(
        result["inference_seconds"]
    )

    assert result["inference_seconds"] > 0

    for detection in detections:

        assert isinstance(
            detection["class_id"],
            int,
        )

        assert 0 <= detection["class_id"] < 80

        assert isinstance(
            detection["class_name"],
            str,
        )

        assert detection["class_name"]

        confidence = detection["confidence"]

        assert math.isfinite(confidence)

        assert 0.25 <= confidence <= 1.0

        box = detection["bbox_xyxy"]

        assert len(box) == 4

        assert all(
            math.isfinite(value)
            for value in box
        )

        x1, y1, x2, y2 = box

        assert 0 <= x1 < x2 <= 640

        assert 0 <= y1 < y2 <= 480

    encoded = json.dumps(
        result,
        allow_nan=False,
    )

    assert json.loads(encoded) == result


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--device",
        choices=("cpu", "cuda:0"),
        required=True,
    )

    parser.add_argument(
        "--half",
        choices=("true", "false"),
        required=True,
    )

    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )

    args = parser.parse_args()

    requested_half = args.half == "true"

    expected_precision = (
        "fp16"
        if args.device == "cuda:0"
        and requested_half
        else "fp32"
    )

    engine = YOLOEngine(
        model_path=MODEL_PATH,
        device=args.device,
        image_size=640,
        min_confidence=0.25,
        iou_threshold=0.45,
        max_detections=100,
        half_precision=requested_half,
    )

    assert engine.half_precision == (
        expected_precision == "fp16"
    )

    images = {}

    for name in IMAGE_NAMES:

        path = IMAGE_ROOT / name

        assert path.is_file(), path

        image = cv2.imread(str(path))

        assert image is not None, path

        images[name] = letterbox(image)

    print(
        "Configuration:",
        args.device,
        expected_precision,
        flush=True,
    )

    print(
        "Initialization:",
        engine.initialization_time,
        "seconds",
        flush=True,
    )

    # Three warm-up inferences.

    for _ in range(3):

        result, _ = engine.detect(
            images["yolo_02_bus.jpg"]
        )

        assert result["device"] == args.device

        assert (
            result["precision"]
            == expected_precision
        )

    records = []

    for name, image in images.items():

        original = image.copy()

        for iteration in range(3):

            result, raw = engine.detect(image)

            validate_result(result)

            assert (
                result["device"]
                == args.device
            )

            assert (
                result["precision"]
                == expected_precision
            )

            assert np.array_equal(
                image,
                original,
            )

            annotated = engine.annotate(raw)

            assert isinstance(
                annotated,
                np.ndarray,
            )

            assert annotated.shape == image.shape

            assert annotated.dtype == np.uint8

            if result["detection_count"] > 0:

                assert not np.array_equal(
                    annotated,
                    original,
                )

            classes = sorted({
                detection["class_name"]
                for detection in result["detections"]
            })

            if name == "yolo_02_bus.jpg":

                assert {"bus", "person"} <= set(
                    classes
                )

            if name == "yolo_03_people.jpg":

                assert "person" in classes

            records.append({
                "image": name,
                "iteration": iteration + 1,
                "result": result,
                "classes": classes,
                "annotation_valid": True,
                "input_unchanged": True,
            })

            print(
                f"[PASS] {name} "
                f"run={iteration + 1} "
                f"precision={result['precision']} "
                f"detections={result['detection_count']} "
                f"inference="
                f"{result['inference_seconds'] * 1000:.2f} ms "
                f"classes={classes}",
                flush=True,
            )

    timings = [
        record["result"]["inference_seconds"] * 1000
        for record in records
    ]

    report = {
        "status": "PASS",
        "requested_device": args.device,
        "requested_half": requested_half,
        "expected_precision": expected_precision,
        "initialization_seconds": (
            engine.initialization_time
        ),
        "warmup_count": 3,
        "measured_count": len(records),
        "average_inference_ms": (
            statistics.mean(timings)
        ),
        "minimum_inference_ms": min(timings),
        "maximum_inference_ms": max(timings),
        "records": records,
    }

    args.output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    args.output.write_text(
        json.dumps(
            report,
            indent=2,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )

    print(
        f"[PASS] {len(records)} measured inferences",
        flush=True,
    )


if __name__ == "__main__":

    main()
