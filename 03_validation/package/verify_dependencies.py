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


print("\n===== 05. VERIFICATION SUMMARY =====")

print("Passed:", passed)
print("Failed:", failed)
print("Total checks:", passed + failed)

if failed == 0:
    print("[PASS] DEPENDENCY AND MODEL FILE VERIFICATION")
else:
    print("[FAIL] DEPENDENCY AND MODEL FILE VERIFICATION")

sys.exit(0 if failed == 0 else 1)
