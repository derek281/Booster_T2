from pathlib import Path
import sys
import json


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

OUTPUT_DIR = (
    ROOT
    / "03_validation"
    / "ocr"
    / "static_results"
)


print("===== INITIALIZE OCR ENGINE =====")

engine = OCREngine()

print(
    "Initialization time:",
    round(engine.initialization_time, 3),
    "seconds"
)


images = sorted(
    IMAGE_DIR.glob("*.jpg")
)

if not images:
    raise SystemExit("[FAIL] No test photographs")


print()
print("Photographs found:", len(images))

summary = []

failed = 0


for index, image_path in enumerate(images, 1):

    print()
    print("=" * 60)
    print(f"IMAGE {index}/{len(images)}")
    print("Filename:", image_path.name)
    print("=" * 60)

    try:

        result, raw_results = (
            engine.recognize_file(image_path)
        )

        print(
            "Resolution:",
            result["width"],
            "x",
            result["height"]
        )

        print(
            "Inference time:",
            round(result["inference_seconds"], 3),
            "seconds"
        )

        print(
            "Recognized text count:",
            result["text_count"]
        )

        print()
        print("----- RECOGNIZED TEXT -----")

        for item in result["detections"]:

            print(
                f'{item["text"]} | '
                f'{item["confidence"]:.4f}'
            )

        output = OUTPUT_DIR / image_path.stem

        engine.save_results(
            raw_results,
            output
        )

        result["filename"] = image_path.name

        with (output / "recognition.json").open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                result,
                file,
                ensure_ascii=False,
                indent=2
            )

        summary.append(result)

        if result["text_count"] > 0:
            print("[PASS] Text detected")
        else:
            failed += 1
            print("[FAIL] No text detected")

    except Exception as error:

        failed += 1

        print("[FAIL]", error)


print()
print("===== STATIC OCR SUMMARY =====")

for result in summary:

    print(
        f'{result["filename"]}: '
        f'{result["text_count"]} text regions, '
        f'{result["inference_seconds"]:.3f} seconds'
    )

print()
print("Total photographs:", len(images))
print("Passed:", len(images) - failed)
print("Failed:", failed)

if failed == 0:
    print("[PASS] STATIC OCR SMOKE TEST")
else:
    print("[FAIL] STATIC OCR SMOKE TEST")
    raise SystemExit(1)
