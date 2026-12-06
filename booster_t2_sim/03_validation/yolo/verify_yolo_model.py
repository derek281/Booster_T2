"""Verify local YOLO11n CPU and CUDA inference."""

import math
import socket
import time

from pathlib import Path

import cv2
import torch

from ultralytics import YOLO


ROOT = Path(__file__).resolve().parents[2]

MODEL = (
    ROOT / "02_offline/models/yolo/yolo11n.pt"
)

IMAGE = (
    ROOT
    / "perception_ws/fixtures/images/yolo"
    / "yolo_02_bus.jpg"
)


def verify(device, image):

    print(f"\n===== DEVICE: {device} =====")

    model = YOLO(str(MODEL), task="detect")

    assert model.task == "detect"
    assert len(model.names) == 80

    print("[PASS] Model loaded")

    options = {
        "source": image,
        "imgsz": 640,
        "conf": 0.25,
        "device": device,
        "verbose": False,
        "save": False,
    }

    # Warm up the inference engine.
    model.predict(**options)

    if device == 0:
        torch.cuda.synchronize()

    start = time.perf_counter()

    results = model.predict(**options)

    if device == 0:
        torch.cuda.synchronize()

    elapsed = time.perf_counter() - start

    assert len(results) == 1

    result = results[0]

    assert result.boxes is not None
    assert len(result.boxes) > 0

    height, width = image.shape[:2]

    classes = set()

    for box in result.boxes:

        class_id = int(box.cls.item())
        name = result.names[class_id]
        confidence = float(box.conf.item())

        coordinates = (
            box.xyxy[0].cpu().tolist()
        )

        x1, y1, x2, y2 = coordinates

        assert math.isfinite(confidence)
        assert 0.25 <= confidence <= 1.0

        assert all(
            math.isfinite(v)
            for v in coordinates
        )

        assert 0 <= x1 < x2 <= width
        assert 0 <= y1 < y2 <= height

        classes.add(name)

        print(
            f"{name:15s} "
            f"confidence={confidence:.3f} "
            f"box={[round(v, 1) for v in coordinates]}"
        )

    assert "person" in classes
    assert "bus" in classes

    print("Detected objects:", len(result.boxes))
    print("Detected classes:", sorted(classes))
    print(f"Prediction time: {elapsed:.4f}s")
    print(f"Estimated FPS: {1 / elapsed:.2f}")
    print("Internal timing:", result.speed)

    print(f"[PASS] Inference on {device}")

    return elapsed


def main():

    print("===== NETWORK VERIFICATION =====")

    interfaces = {
        name
        for _, name in socket.if_nameindex()
    }

    assert interfaces == {"lo"}

    print("[PASS] Network isolation")

    print("\n===== LOCAL MODEL VERIFICATION =====")

    assert MODEL.is_file()
    assert MODEL.stat().st_size > 0

    print("Model:", MODEL)

    print(
        "Size:",
        round(MODEL.stat().st_size / 1024**2, 2),
        "MiB",
    )

    image = cv2.imread(str(IMAGE))

    assert image is not None

    print("Image shape:", image.shape)

    cpu_time = verify("cpu", image)

    assert torch.cuda.is_available()

    print("\nGPU:", torch.cuda.get_device_name(0))

    gpu_time = verify(0, image)

    print("\n===== PERFORMANCE COMPARISON =====")

    print(f"CPU: {cpu_time * 1000:.2f} ms")
    print(f"GPU: {gpu_time * 1000:.2f} ms")
    print(f"GPU speedup: {cpu_time / gpu_time:.2f}x")

    print("\n========================================")
    print("[PASS] LOCAL YOLO MODEL")
    print("[PASS] CPU INFERENCE")
    print("[PASS] CUDA INFERENCE")
    print("[PASS] OBJECT DETECTION")
    print("[PASS] BOUNDING BOX VALIDATION")
    print("[PASS] STRICT OFFLINE OPERATION")
    print("========================================")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
