# Final OCR Continuous Integration Report

Milestone: v0.3.1-ocr-complete

## Verified CI profiles

| Profile | Status | Stages | Duration |
|---|---|---:|---:|
| quick | PASS | 3 | 14.63s |
| offline | PASS | 5 | 79.75s |

## Quick stages

Started: 2026-12-03T23:09:02.290113-08:00

| Stage | Status | Duration |
|---|---|---:|
| 01_dependencies | PASS | 8.43s |
| 03_static_verification | PASS | 2.17s |
| 04_regression_tests | PASS | 4.02s |

## Offline stages

Started: 2026-12-03T23:09:19.468497-08:00

| Stage | Status | Duration |
|---|---|---:|
| 01_dependencies | PASS | 4.32s |
| 02_package_build | PASS | 3.52s |
| 03_static_verification | PASS | 1.82s |
| 04_regression_tests | PASS | 6.98s |
| 05_production_verification | PASS | 63.10s |

## Regression baseline

- 86 unit regression tests
- 8 real OCR inference tests
- 94 total pytest tests

## Limitations

- Full profile not independently executed.
- Forced-failure recovery not verified.
- ARM64 and ROS 2 Kilted deployment pending.
- Physical robot integration pending.
- Raw execution logs retained locally.
