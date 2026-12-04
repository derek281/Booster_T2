from pathlib import Path
import sys
import json
import statistics

import cv2
import numpy as np


ROOT = Path(__file__).resolve().parents[2]

PACKAGE = (
    ROOT
    / "perception_ws"
    / "src"
    / "booster_t2_perception"
)

sys.path.insert(0, str(PACKAGE))

from booster_t2_perception.ocr_engine import OCREngine


IMAGE_DIR = (
    ROOT
    / "perception_ws"
    / "fixtures"
    / "images"
    / "ocr"
)

OUTPUT = (
    ROOT
    / "03_validation"
    / "ocr"
    / "benchmark"
)

OUTPUT.mkdir(parents=True, exist_ok=True)

RESOLUTIONS = [
    (1280, 960),
    (960, 720),
    (640, 480),
    (480, 360),
    (320, 240),
]

REPEATS = 3

EXPECTED = {
    "小心地滑",
    "CAUTION",
    "WET FLOOR",
}


def resize_letterbox(image, width, height):

    original_h, original_w = image.shape[:2]

    scale = min(
        width / original_w,
        height / original_h
    )

    new_w = max(1, int(original_w * scale))
    new_h = max(1, int(original_h * scale))

    interpolation = (
        cv2.INTER_AREA
        if scale < 1.0
        else cv2.INTER_LINEAR
    )

    resized = cv2.resize(
        image,
        (new_w, new_h),
        interpolation=interpolation
    )

    canvas = np.full(
        (height, width, 3),
        114,
        dtype=np.uint8
    )

    x = (width - new_w) // 2
    y = (height - new_h) // 2

    canvas[
        y:y + new_h,
        x:x + new_w
    ] = resized

    return canvas


print("===== INITIALIZE OCR ENGINE =====")

engine = OCREngine(
    min_confidence=0.70
)

print(
    "Initialization:",
    round(engine.initialization_time, 3),
    "seconds"
)


image_path = (
    IMAGE_DIR
    / "ocr_02_bilingual.jpg"
)

image = cv2.imread(str(image_path))

if image is None:
    raise RuntimeError(
        f"Cannot read {image_path}"
    )


print()
print("===== BENCHMARK CONFIGURATION =====")

print("Image:", image_path.name)
print("Original resolution:", image.shape)
print("Repeats per resolution:", REPEATS)
print("Confidence threshold: 0.70")


summary = []


for width, height in RESOLUTIONS:

    print()
    print("=" * 50)
    print(f"RESOLUTION: {width} x {height}")
    print("=" * 50)

    frame = resize_letterbox(
        image,
        width,
        height
    )

    filename = f"input_{width}x{height}.jpg"

    if not cv2.imwrite(
        str(OUTPUT / filename),
        frame
    ):
        raise RuntimeError("Cannot save image")

    # Warm up this resolution.
    engine.recognize(frame)

    durations = []
    phrase_counts = []
    region_counts = []
    confidence_scores = []

    for run in range(REPEATS):

        result, raw = engine.recognize(frame)

        duration = result["inference_seconds"]

        durations.append(duration)

        detections = result["detections"]

        region_counts.append(len(detections))

        recognized = {
            " ".join(item["text"].split())
            for item in detections
        }

        matched = EXPECTED & recognized

        phrase_counts.append(len(matched))

        confidence_scores.extend(
            item["confidence"]
            for item in detections
        )

        print(
            f"Run {run + 1}: "
            f"{duration:.3f}s | "
            f"Regions: {len(detections)} | "
            f"Expected: {len(matched)}/3"
        )

        for item in detections:

            print(
                f'  {item["text"]} | '
                f'{item["confidence"]:.4f}'
            )

    mean_time = statistics.mean(durations)

    record = {
        "width": width,
        "height": height,
        "average_seconds": mean_time,
        "estimated_fps": 1.0 / mean_time,
        "average_text_count":
            statistics.mean(region_counts),
        "minimum_expected_matches":
            min(phrase_counts),
        "average_confidence": (
            statistics.mean(confidence_scores)
            if confidence_scores
            else 0.0
        ),
    }

    summary.append(record)


print()
print("===== OCR BENCHMARK SUMMARY =====")

for item in summary:

    print(
        f'{item["width"]}x{item["height"]} | '
        f'{item["average_seconds"]:.3f}s | '
        f'{item["estimated_fps"]:.2f} FPS | '
        f'Expected: '
        f'{item["minimum_expected_matches"]}/3 | '
        f'Confidence: '
        f'{item["average_confidence"]:.4f}'
    )


with (OUTPUT / "benchmark.json").open(
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        summary,
        file,
        ensure_ascii=False,
        indent=2
    )


qualified = [
    item for item in summary
    if item["minimum_expected_matches"] == 3
]

print()

if qualified:

    best = min(
        qualified,
        key=lambda item: item["average_seconds"]
    )

    print("===== FASTEST QUALIFIED RESOLUTION =====")

    print(
        f'{best["width"]}x{best["height"]}'
    )

    print(
        "Average inference:",
        round(best["average_seconds"], 3),
        "seconds"
    )

    print(
        "Estimated FPS:",
        round(best["estimated_fps"], 3)
    )

    print("[PASS] OCR BENCHMARK")

else:

    print("[FAIL] No resolution recognized all phrases")
    raise SystemExit(1)
