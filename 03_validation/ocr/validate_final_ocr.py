"""Final offline OCR resolution and bilingual validation."""

import csv
import json
import math
import socket
import time

from pathlib import Path
from datetime import datetime

import cv2
import numpy as np

from booster_t2_perception.ocr_engine import OCREngine
from booster_t2_perception.ocr_visualizer import OCRVisualizer


ROOT = Path(__file__).resolve().parents[2]

IMAGE_DIR = (
    ROOT
    / "perception_ws"
    / "fixtures"
    / "images"
    / "ocr"
)

OUTPUT_ROOT = (
    ROOT
    / "03_validation"
    / "ocr"
    / "final_results"
)

IMAGES = [
    "ocr_01_nameplate.jpg",
    "ocr_02_bilingual.jpg",
    "ocr_05_nameplate.jpg",
]

RESOLUTIONS = [
    (480, 360),
    (960, 720),
    (1280, 960),
]

EXPECTED_TEXTS = {
    "小心地滑",
    "CAUTION",
    "WET FLOOR",
}


def letterbox(image, width, height):

    source_height, source_width = image.shape[:2]

    scale = min(
        width / source_width,
        height / source_height,
    )

    resized_width = max(
        1, round(source_width * scale)
    )

    resized_height = max(
        1, round(source_height * scale)
    )

    interpolation = (
        cv2.INTER_AREA
        if scale < 1
        else cv2.INTER_LINEAR
    )

    resized = cv2.resize(
        image,
        (resized_width, resized_height),
        interpolation=interpolation,
    )

    canvas = np.full(
        (height, width, 3),
        114,
        dtype=np.uint8,
    )

    x = (width - resized_width) // 2
    y = (height - resized_height) // 2

    canvas[
        y:y + resized_height,
        x:x + resized_width,
    ] = resized

    return canvas


def verify_result(result):

    assert result["text_count"] == len(
        result["detections"]
    )

    assert math.isfinite(
        result["inference_seconds"]
    )

    assert result["inference_seconds"] >= 0

    for detection in result["detections"]:

        confidence = detection["confidence"]

        assert math.isfinite(confidence)
        assert 0.70 <= confidence <= 1.0

        polygon = np.asarray(
            detection["polygon"]
        )

        assert polygon.ndim == 2
        assert polygon.shape[1] == 2
        assert len(polygon) >= 3
        assert np.isfinite(polygon).all()

    json.dumps(
        result,
        ensure_ascii=False,
        allow_nan=False,
    )


def main():

    start = time.monotonic()

    interfaces = {
        name
        for _, name in socket.if_nameindex()
    }

    if interfaces != {"lo"}:
        raise RuntimeError(
            f"Network is not isolated: {interfaces}"
        )

    print("[PASS] Loopback-only network")

    run_id = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    output_dir = OUTPUT_ROOT / run_id

    output_dir.mkdir(
        parents=True,
        exist_ok=False,
    )

    print("Output directory:", output_dir)

    print("\n===== INITIALIZE OCR ENGINE =====")

    engine = OCREngine(
        min_confidence=0.70
    )

    visualizer = OCRVisualizer()

    print(
        "Initialization:",
        f"{engine.initialization_time:.3f}s",
    )

    print(
        "Visualization font:",
        visualizer.font_path,
    )

    rows = []

    bilingual_passed = 0
    bilingual_total = 0

    for filename in IMAGES:

        path = IMAGE_DIR / filename

        if not path.is_file():
            raise FileNotFoundError(path)

        original = cv2.imread(str(path))

        if original is None:
            raise RuntimeError(
                f"Cannot decode {path}"
            )

        print(f"\n===== IMAGE: {filename} =====")

        print(
            "Original dimensions:",
            original.shape[1],
            "x",
            original.shape[0],
        )

        for width, height in RESOLUTIONS:

            resolution = f"{width}x{height}"

            case_dir = (
                output_dir
                / path.stem
                / resolution
            )

            case_dir.mkdir(
                parents=True,
                exist_ok=True,
            )

            image = letterbox(
                original,
                width,
                height,
            )

            result, _ = engine.recognize(image)

            verify_result(result)

            assert result["width"] == width
            assert result["height"] == height

            annotated = visualizer.annotate(
                image,
                result,
            )

            assert annotated.shape == image.shape
            assert annotated.dtype == np.uint8

            assert cv2.imwrite(
                str(case_dir / "input.png"),
                image,
            )

            assert cv2.imwrite(
                str(case_dir / "annotated.png"),
                annotated,
            )

            (case_dir / "recognition.json").write_text(
                json.dumps(
                    result,
                    ensure_ascii=False,
                    indent=2,
                    allow_nan=False,
                ) + "\n",
                encoding="utf-8",
            )

            detections = result["detections"]

            scores = [
                item["confidence"]
                for item in detections
            ]

            texts = [
                item["text"]
                for item in detections
            ]

            normalized = {
                " ".join(text.split())
                for text in texts
            }

            average_confidence = (
                sum(scores) / len(scores)
                if scores
                else None
            )

            bilingual_matches = None
            bilingual_status = "N/A"

            if filename == "ocr_02_bilingual.jpg":

                bilingual_total += 1

                bilingual_matches = len(
                    EXPECTED_TEXTS & normalized
                )

                if bilingual_matches == 3:

                    bilingual_passed += 1
                    bilingual_status = "PASS"

                else:

                    bilingual_status = "FAIL"

            elapsed = result[
                "inference_seconds"
            ]

            row = {
                "image": filename,
                "resolution": resolution,
                "text_count": len(detections),
                "average_confidence": (
                    round(average_confidence, 4)
                    if average_confidence is not None
                    else None
                ),
                "inference_seconds": round(
                    elapsed, 3
                ),
                "estimated_inference_fps": (
                    round(1 / elapsed, 3)
                    if elapsed > 0
                    else None
                ),
                "bilingual_matches": (
                    bilingual_matches
                ),
                "bilingual_status": (
                    bilingual_status
                ),
                "recognized_text": " | ".join(
                    texts
                ),
            }

            rows.append(row)

            print(
                f"\nResolution: {resolution}"
            )

            print(
                f"Text count: {len(detections)}"
            )

            print(
                "Average confidence:",
                (
                    f"{average_confidence:.2%}"
                    if average_confidence is not None
                    else "N/A"
                ),
            )

            print(
                f"Inference: {elapsed:.3f}s"
            )

            print(
                "Bilingual validation:",
                bilingual_status,
            )

            for detection in detections[:10]:

                print(
                    f"  {detection['text']} | "
                    f"{detection['confidence']:.2%}"
                )

    csv_path = output_dir / "benchmark.csv"

    with csv_path.open(
        "w",
        encoding="utf-8-sig",
        newline="",
    ) as stream:

        writer = csv.DictWriter(
            stream,
            fieldnames=list(rows[0]),
        )

        writer.writeheader()
        writer.writerows(rows)

    success = (
        len(rows) == 9
        and bilingual_total == 3
        and bilingual_passed == 3
    )

    summary = {
        "status": "PASS" if success else "FAIL",
        "network_isolated": True,
        "total_inference_runs": len(rows),
        "bilingual_passed": bilingual_passed,
        "bilingual_total": bilingual_total,
        "initialization_seconds": (
            engine.initialization_time
        ),
        "total_seconds": (
            time.monotonic() - start
        ),
        "visualization_font": visualizer.font_path,
        "results": rows,
    }

    (output_dir / "summary.json").write_text(
        json.dumps(
            summary,
            ensure_ascii=False,
            indent=2,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Final OCR Validation Report",
        "",
        f"- Status: {summary['status']}",
        "- Network: isolated",
        f"- Inference runs: {len(rows)}",
        (
            f"- Bilingual validation: "
            f"{bilingual_passed}/{bilingual_total}"
        ),
        "- Confidence threshold: 0.70",
        "",
        "| Image | Resolution | Texts | "
        "Confidence | Inference | Bilingual |",
        "|---|---|---:|---:|---:|---|",
    ]

    for row in rows:

        confidence = row["average_confidence"]

        confidence_text = (
            f"{confidence:.2%}"
            if confidence is not None
            else "N/A"
        )

        lines.append(
            f"| {row['image']} "
            f"| {row['resolution']} "
            f"| {row['text_count']} "
            f"| {confidence_text} "
            f"| {row['inference_seconds']:.3f}s "
            f"| {row['bilingual_status']} |"
        )

    lines.extend([
        "",
        "## Limitations",
        "",
        "- Nameplate accuracy is not ground-truth verified.",
        "- Confidence is not equivalent to accuracy.",
        "- Each resolution is measured once.",
        "- Results apply to these local fixtures.",
        "- Chinese glyph rendering requires visual inspection.",
    ])

    (output_dir / "SUMMARY.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    print("\n========================================")
    print(" FINAL OCR VALIDATION SUMMARY")
    print("========================================")

    print("Inference runs:", len(rows))

    print(
        "Bilingual validation:",
        f"{bilingual_passed}/{bilingual_total}",
    )

    print(
        "Total duration:",
        f"{summary['total_seconds']:.2f}s",
    )

    print("Reports:", output_dir)

    if success:

        print("[PASS] FINAL OCR VALIDATION")
        return 0

    print("[FAIL] FINAL OCR VALIDATION")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
