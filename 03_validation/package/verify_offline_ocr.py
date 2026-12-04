import sys
import os
import json
import time
import socket
import subprocess

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

PACKAGE = (
    ROOT
    / "perception_ws"
    / "src"
    / "booster_t2_perception"
)

FIXTURE = (
    ROOT
    / "perception_ws"
    / "fixtures"
    / "images"
    / "ocr"
    / "ocr_02_bilingual.jpg"
)

REPORT = (
    ROOT
    / "03_validation"
    / "package"
    / "reports"
    / "offline_ocr_result.json"
)

os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"

sys.path.insert(0, str(PACKAGE))

passed = 0
failed = 0


def check(condition, description):

    global passed, failed

    if condition:
        passed += 1
        print(f"[PASS] {description}")
    else:
        failed += 1
        print(f"[FAIL] {description}")


def summary():

    print("\n==========================================")
    print(" OFFLINE OCR VERIFICATION SUMMARY")
    print("==========================================")

    print("Passed:", passed)
    print("Failed:", failed)
    print("Total checks:", passed + failed)

    if passed == 10 and failed == 0:
        print("[PASS] OFFLINE OCR VERIFICATION")
        return 0

    print("[FAIL] OFFLINE OCR VERIFICATION")
    return 1


def main():

    print("===== 01. NETWORK ISOLATION =====")

    print(
        "Namespace:",
        os.readlink("/proc/self/ns/net"),
    )

    interfaces = {
        name
        for _, name in socket.if_nameindex()
    }

    ipv4_routes = subprocess.check_output(
        ["ip", "route", "show"],
        text=True,
    ).strip()

    ipv6_default = subprocess.check_output(
        ["ip", "-6", "route", "show", "default"],
        text=True,
    ).strip()

    check(
        interfaces == {"lo"},
        f"Loopback only: {interfaces}",
    )

    check(
        not ipv4_routes,
        "No IPv4 routes",
    )

    check(
        not ipv6_default,
        "No IPv6 default route",
    )

    if failed:
        return summary()

    print("\n===== 02. OCR ENGINE INITIALIZATION =====")

    try:

        import cv2

        from booster_t2_perception.ocr_engine import OCREngine

        start = time.perf_counter()

        engine = OCREngine(
            min_confidence=0.70,
        )

        initialization = time.perf_counter() - start

        check(True, "Local OCR engine initialized")

        print(
            f"Initialization time: {initialization:.3f}s"
        )

    except Exception as error:

        check(False, f"OCR initialization: {error}")
        return summary()

    print("\n===== 03. TEST IMAGE LOADING =====")

    image = cv2.imread(str(FIXTURE))

    check(
        image is not None,
        f"Test image: {FIXTURE.name}",
    )

    if image is None:
        return summary()

    image = cv2.resize(
        image,
        (480, 360),
        interpolation=cv2.INTER_AREA,
    )

    print("Image shape:", image.shape)

    print("\n===== 04. OFFLINE OCR INFERENCE =====")

    try:

        start = time.perf_counter()

        result, _ = engine.recognize(image)

        elapsed = time.perf_counter() - start

        check(True, "Offline inference completed")

        print(f"Inference time: {elapsed:.3f}s")

    except Exception as error:

        check(False, f"Inference: {error}")
        return summary()

    print("\n===== 05. RECOGNITION VERIFICATION =====")

    detections = result["detections"]

    texts = {
        item["text"].strip().upper()
        for item in detections
    }

    for expected in [
        "小心地滑",
        "CAUTION",
        "WET FLOOR",
    ]:

        check(
            expected in texts,
            f"Recognized: {expected}",
        )

    check(
        bool(detections)
        and all(
            0.70 <= item["confidence"] <= 1.0
            for item in detections
        ),
        "Recognition confidence range",
    )

    print("\n===== 06. RECOGNITION RESULTS =====")

    for item in detections:

        print(
            f"{item['text']} | "
            f"{item['confidence']:.4f}"
        )

    print("\n===== 07. SAVE REPORT =====")

    report = {
        "network_interfaces": sorted(interfaces),
        "ipv4_routes": ipv4_routes,
        "ipv6_default_route": ipv6_default,
        "initialization_seconds": initialization,
        "elapsed_seconds": elapsed,
        "recognition": result,
        "passed": passed,
        "failed": failed,
    }

    REPORT.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2,
            allow_nan=False,
        ),
        encoding="utf-8",
    )

    print("Report:", REPORT)

    return summary()


if __name__ == "__main__":

    sys.exit(main())
