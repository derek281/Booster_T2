import os
import sys
import platform
import importlib
import importlib.metadata
import hashlib
from pathlib import Path

os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"

ROOT = Path(__file__).resolve().parents[2]

PACKAGE = (
    ROOT
    / "perception_ws"
    / "src"
    / "booster_t2_perception"
)

MODEL_ROOT = (
    Path.home()
    / ".paddlex"
    / "official_models"
)

passed = 0
failed = 0


def check(condition, message):
    global passed, failed

    if condition:
        passed += 1
        print(f"[PASS] {message}")
    else:
        failed += 1
        print(f"[FAIL] {message}")


def sha256_file(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for block in iter(
            lambda: file.read(1024 * 1024),
            b"",
        ):
            digest.update(block)

    return digest.hexdigest()


print("=" * 50)
print(" BOOSTER T2 DEPENDENCY VERIFICATION")
print("=" * 50)

print("\n===== 01. PYTHON ENVIRONMENT =====")

print("Architecture:", platform.machine())
print("Platform:", platform.platform())
print("Python:", platform.python_version())
print("Interpreter:", sys.executable)
print("ROS_DISTRO:", os.getenv("ROS_DISTRO", "unknown"))

print("\n===== 02. PYTHON DEPENDENCIES =====")

modules = [
    "numpy",
    "cv2",
    "paddle",
    "paddleocr",
    "paddlex",
    "PIL",
    "yaml",
    "rclpy",
    "cv_bridge",
    "sensor_msgs.msg",
    "std_msgs.msg",
    "launch",
    "launch_ros",
    "ament_index_python",
]

distributions = {
    "PIL": "Pillow",
    "yaml": "PyYAML",
    "paddle": "paddlepaddle",
}

for name in modules:

    try:
        module = importlib.import_module(name)

        version = getattr(module, "__version__", None)

        if version is None:
            try:
                version = importlib.metadata.version(
                    distributions.get(name, name)
                )
            except importlib.metadata.PackageNotFoundError:
                version = "not exposed"

        check(True, f"{name}: {version}")

    except Exception as error:
        check(False, f"{name}: {error}")


print("\n===== 03. LOCAL OCR MODELS =====")

models = [
    "PP-OCRv5_mobile_det",
    "PP-OCRv5_mobile_rec",
]

filenames = [
    "inference.json",
    "inference.pdiparams",
    "inference.yml",
]

total_bytes = 0

for model in models:

    print(f"\nModel: {model}")

    for filename in filenames:

        path = MODEL_ROOT / model / filename

        try:
            valid = (
                path.is_file()
                and path.stat().st_size > 0
            )

            check(valid, str(path))

            if valid:
                size = path.stat().st_size
                total_bytes += size

                print(f"  Size: {size:,} bytes")
                print(f"  SHA256: {sha256_file(path)}")

        except Exception as error:
            check(False, f"{path}: {error}")

print(
    "\nTotal required model file size:",
    f"{total_bytes / 1024**2:.2f} MiB",
)


print("\n===== 04. YAML CONFIGURATION =====")

configs = [
    ("camera.yaml", "fake_camera_node"),
    ("ocr.yaml", "ocr_node"),
]

for filename, node_name in configs:

    path = PACKAGE / "config" / filename

    try:
        import yaml

        with path.open(encoding="utf-8") as file:
            data = yaml.safe_load(file)

        params = data[node_name]["ros__parameters"]

        check(
            isinstance(params, dict) and bool(params),
            f"YAML structure: {filename}",
        )

        print("  Parameters:", len(params))

    except Exception as error:
        check(False, f"{filename}: {error}")


# BEGIN UNIFIED YOLO DEPENDENCY VERIFICATION

print("\n===== 05. YOLO PYTHON DEPENDENCIES =====")

for name in ("torch", "ultralytics"):

    try:

        module = importlib.import_module(name)

        version = getattr(
            module,
            "__version__",
            "not exposed",
        )

        check(True, f"{name}: {version}")

    except Exception as error:

        check(False, f"{name}: {error}")


print("\n===== 06. CUDA COMPUTATION =====")

try:

    import torch

    cuda_available = torch.cuda.is_available()

    check(
        cuda_available,
        "PyTorch CUDA available",
    )

    if cuda_available:

        print(
            "CUDA runtime:",
            torch.version.cuda,
        )

        print(
            "GPU:",
            torch.cuda.get_device_name(0),
        )

        print(
            "Compute capability:",
            torch.cuda.get_device_capability(0),
        )

        for dtype in (
            torch.float32,
            torch.float16,
        ):

            tensor = torch.tensor(
                [1.0, 2.0, 3.0, 4.0],
                device="cuda:0",
                dtype=dtype,
            )

            result = tensor.sum()

            torch.cuda.synchronize()

            check(
                tensor.is_cuda
                and tensor.dtype == dtype
                and result.item() == 10.0,
                f"CUDA computation: {dtype}",
            )

except Exception as error:

    check(False, f"CUDA computation: {error}")


print("\n===== 07. LOCAL YOLO MODEL =====")

yolo_model_dir = (
    ROOT
    / "02_offline"
    / "models"
    / "yolo"
)

yolo_model = yolo_model_dir / "yolo11n.pt"

checksum_file = yolo_model_dir / "SHA256SUMS"

model_exists = (
    yolo_model.is_file()
    and yolo_model.stat().st_size > 0
)

check(
    model_exists,
    f"Local YOLO model: {yolo_model}",
)

checksum_exists = (
    checksum_file.is_file()
    and checksum_file.stat().st_size > 0
)

check(
    checksum_exists,
    f"Checksum manifest: {checksum_file}",
)

if model_exists and checksum_exists:

    try:

        entries = []

        for line in checksum_file.read_text(
            encoding="utf-8"
        ).splitlines():

            parts = line.split(maxsplit=1)

            if len(parts) != 2:
                continue

            digest, filename = parts

            filename = filename.lstrip("*")

            if filename in (
                "yolo11n.pt",
                "./yolo11n.pt",
            ):

                entries.append(digest.lower())

        if len(entries) != 1:

            raise ValueError(
                "Expected exactly one YOLO11n checksum"
            )

        expected_hash = entries[0]

        if (
            len(expected_hash) != 64
            or any(
                char not in "0123456789abcdef"
                for char in expected_hash
            )
        ):

            raise ValueError(
                "Invalid SHA256 checksum format"
            )

        actual_hash = sha256_file(yolo_model)

        print("Expected SHA256:", expected_hash)

        print("Actual SHA256:  ", actual_hash)

        print(
            "Model size:",
            f"{yolo_model.stat().st_size:,} bytes",
        )

        check(
            actual_hash == expected_hash,
            "YOLO11n SHA256 integrity",
        )

    except Exception as error:

        check(False, f"YOLO checksum: {error}")


print("\n===== 08. YOLO PRODUCTION CONFIGURATION =====")

try:

    import yaml

    path = PACKAGE / "config" / "yolo.yaml"

    config = yaml.safe_load(
        path.read_text(encoding="utf-8")
    )

    params = config["yolo_node"]["ros__parameters"]

    expected = {
        "image_topic": "/camera/image_raw",
        "result_topic": "/yolo/results",
        "annotated_image_topic": "/yolo/image",
        "device": "cuda:0",
        "half_precision": True,
        "image_size": 640,
        "min_confidence": 0.25,
        "iou_threshold": 0.45,
        "max_detections": 100,
        "max_processing_hz": 10.0,
        "max_frame_age_ms": 150.0,
        "max_result_age_ms": 200.0,
        "future_stamp_tolerance_ms": 50.0,
        "publish_annotated_image": True,
        "skip_duplicates": False,
    }

    for key, expected_value in expected.items():

        actual = params.get(key)

        check(
            type(actual) is type(expected_value)
            and actual == expected_value,
            f"YOLO {key}: {actual!r}",
        )

except Exception as error:

    check(False, f"YOLO configuration: {error}")


print("\n===== 09. ROS 2 RUNTIME DEPENDENCIES =====")

try:

    import xml.etree.ElementTree as ET

    metadata = ET.parse(
        PACKAGE / "package.xml"
    ).getroot()

    dependencies = {
        item.text.strip()
        for item in metadata
        if item.tag in ("depend", "exec_depend")
        and item.text
    }

    for name in (
        "rclpy",
        "sensor_msgs",
        "std_msgs",
        "cv_bridge",
        "launch",
        "launch_ros",
        "ament_index_python",
    ):

        check(
            name in dependencies,
            f"package.xml dependency: {name}",
        )

except Exception as error:

    check(False, f"ROS package metadata: {error}")


print("\n===== 10. VALIDATION IMAGE FIXTURES =====")

try:

    import cv2

    fixtures = (
        ROOT
        / "perception_ws"
        / "fixtures"
        / "images"
    )

    paths = [
        fixtures / "ocr/ocr_02_bilingual.jpg",
        fixtures / "yolo/yolo_01_office.jpg",
        fixtures / "yolo/yolo_02_bus.jpg",
        fixtures / "yolo/yolo_03_people.jpg",
        fixtures / "yolo/yolo_05_fasteners.jpg",
        ROOT / "03_validation/yolo/combined_fixtures/01_bilingual.jpg",
        ROOT / "03_validation/yolo/combined_fixtures/02_bus.jpg",
    ]

    for path in paths:

        image = cv2.imread(str(path))

        valid = (
            image is not None
            and image.size > 0
            and image.ndim == 3
            and image.shape[2] == 3
            and str(image.dtype) == "uint8"
        )

        check(
            valid,
            f"Image decode: {path.name}",
        )

except Exception as error:

    check(False, f"Image fixture verification: {error}")

# END UNIFIED YOLO DEPENDENCY VERIFICATION

print("\n===== 11. VERIFICATION SUMMARY =====")

print("Passed:", passed)
print("Failed:", failed)
print("Total checks:", passed + failed)

if failed == 0:
    print("[PASS] DEPENDENCY AND MODEL FILE VERIFICATION")
else:
    print("[FAIL] DEPENDENCY AND MODEL FILE VERIFICATION")

sys.exit(0 if failed == 0 else 1)
