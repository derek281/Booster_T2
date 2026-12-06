# Booster T2 Unified Local CI

## Scope

Camera, OCR and YOLO perception verification
on the WSL2 Ubuntu 22.04 development PC.

## Profiles

| Profile | Stages | Regression baseline |
|---|---:|---:|
| quick | 4 | 174 unit tests |
| full | 7 | 213 tests |
| offline | 7 | 213 tests |

## Execution

From the project root:

    bash 03_validation/ci/run_ci.sh quick

    bash 03_validation/ci/run_ci.sh full

    bash 03_validation/ci/run_ci.sh offline

The quick profile requires an existing built workspace.

The full profile builds the workspace and executes
all regression and production verification stages.

The offline profile isolates the entire CI workflow.

Both production stages use dedicated network,
IPC and PID namespaces.

## Production stages

- OCR-only runtime, JSON and annotation verification.
- YOLO-only production verification.
- Combined OCR and YOLO production verification.

The YOLO production validator executes the last
two tests within one CI stage.

## Local dependencies

- ROS 2 Humble
- Python 3.10
- OpenCV and NumPy
- PaddlePaddle, PaddleOCR and PaddleX
- PyTorch and Ultralytics
- CUDA-compatible GPU
- Pytest and PyYAML

## Local models

- PP-OCRv5_mobile_det
- PP-OCRv5_mobile_rec
- 02_offline/models/yolo/yolo11n.pt

The selected YOLO production configuration is
CUDA device 0, FP16 and image size 640.

## Fixtures

prepare_fixtures.py validates five original images
and prepares two combined test images.

No automatic downloads are performed.

## Reports

CI reports are generated under:

    03_validation/ci/reports/

Each execution generates:

- summary.json
- SUMMARY.md
- pytest_results.xml
- Individual stage logs

Production validators also retain their own reports.

## Policies

- No automatic package installation.
- No automatic model downloads.
- Stop on verification failure.
- Prevent overlapping CI executions.
- Preserve production network isolation.
- Keep generated reports out of Git.

## Limitations

The current configuration targets the development PC.

ARM64 deployment requires separate validation.

Physical Booster T2 operation is not verified.

The FP32/FP16 performance comparison is maintained
as a separate benchmark, not a routine CI stage.
