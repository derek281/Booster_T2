# Booster T2 Perception
## Strict Offline Verification Report

Verification date: 2026-12-03
Project: Booster T2 Simulation and Perception
Section: 03.04.06.06

Overall functional result: PASS

## 1. Development Environment

- Host: WSL2 Ubuntu 22.04 x86_64
- ROS 2: Humble
- Python: 3.10.12
- PaddlePaddle: 3.3.1
- PaddleOCR: 3.7.0
- PaddleX: 3.7.2
- OpenCV: 4.10.0
- NumPy: 1.26.4
- OCR execution device: CPU

## 2. Offline Environment

- Linux isolated network namespace
- Loopback interface only
- No external IP routes
- ROS_DOMAIN_ID: 91
- ROS_LOCALHOST_ONLY: 1
- Local OCR models
- External model source checking disabled

Result: PASS

## 3. Production Configuration

- Camera resolution: 640x480
- Camera target frequency: 10 Hz
- OCR resolution: 480x360
- OCR maximum processing frequency: 2 Hz
- Minimum recognition confidence: 0.70
- Duplicate suppression: disabled
- Annotated image publishing: enabled

## 4. OCR Models

- PP-OCRv5_mobile_det
- PP-OCRv5_mobile_rec

Both models loaded from local storage.

Result: PASS

## 5. Automated Verification

| Verification | Passed | Failed |
|---|---:|---:|
| Runtime communication | 11 | 0 |
| JSON recognition | 280 | 0 |
| Annotated images | 200 | 0 |
| Total | 491 | 0 |

Result: PASS

## 6. Runtime Performance

- Camera frequency: 9.917 Hz
- OCR result frequency: 1.445 Hz
- Annotated image frequency: 1.395 Hz
- Runtime measurement duration: 20.066 seconds
- Camera messages: 199
- OCR result messages: 29
- Annotated messages: 28

## 7. JSON Recognition

- Verified messages: 20
- Average confidence: 97.43%
- Minimum confidence: 93.51%
- Average inference: 0.652 seconds
- Maximum inference: 0.728 seconds
- Average processing: 0.654 seconds
- Maximum processing: 0.730 seconds
- Average result latency: 0.785 seconds
- Maximum result latency: 2.050 seconds

Expected recognition:

- 小心地滑
- CAUTION
- WET FLOOR

All expected text strings were recognized.

Result: PASS

## 8. Annotated Image Verification

- Matched frame sets: 20
- Passed checks: 200
- Failed checks: 0
- Green annotation pixels per frame: 2538
- Source timestamp matching: PASS
- Image resolution: PASS
- Image encoding: PASS

Result: PASS

## 9. Production Shutdown

- Shutdown duration: 1.402 seconds
- Launch exit code: 0
- Process group terminated: True
- Signal escalation required: False
- Camera node clean termination: PASS
- OCR node clean termination: PASS
- Reported child process failure: False

Result: PASS

## 10. Production OCR Statistics

- Received frames: 181
- Replaced frames: 105
- Processed frames: 74
- Skipped duplicates: 0
- Failed frames: 0
- Average processing: 0.666 seconds

## 11. Verification Duration

- Startup readiness: 5.510 seconds
- Runtime verification: 21.718 seconds
- JSON verification: 13.898 seconds
- Annotation verification: 14.601 seconds
- Graceful shutdown: 1.402 seconds
- Combined measured duration: 57.129 seconds

## 12. Evidence

Production log:

03_validation/package/reports/offline_launch_20261203_221736.log

Annotation evidence directory:

03_validation/package/reports/annotation/

Verification programs:

- verify_runtime.py
- verify_json.py
- verify_annotation.py
- verify_offline_ocr.py
- verify_offline_production.sh
- offline_process_supervisor.py

## 13. Remaining Limitations

- Physical Booster T2 integration not tested.
- ARM64 Jetson deployment not tested.
- Offline dependency installation not certified.
- General industrial OCR accuracy not established.
- Detailed nameplate recognition requires improvement.
- Maximum observed result latency was 2.050 seconds.
- Duplicate suppression requires dedicated verification.
- Visual annotation quality requires manual inspection.
- Ctrl+C interruption cleanup requires further testing.
- Final supervisor exit code was not included in the
  submitted transcript, although the final PASS marker
  and individual verification exit codes were recorded.

## 14. Final Conclusion

The current Booster T2 OCR perception pipeline
successfully operates in a network-isolated WSL2
environment using locally installed dependencies
and locally stored OCR models.

All 491 automated runtime, JSON and annotation
verification checks passed.

Automatic graceful production shutdown passed.

Functional offline verification: PASS

Target hardware deployment certification: PENDING
