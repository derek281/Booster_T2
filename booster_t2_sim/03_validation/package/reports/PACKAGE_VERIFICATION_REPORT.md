# Booster T2 Perception
## Final Package Verification Report

Verification date: 2026-12-03
Project: Booster T2 Simulation and Perception
Package: booster_t2_perception
Section: 03.04.06

Functional package verification: PASS
Target hardware certification: PENDING

## 1. Development Environment

- Host architecture: x86_64
- Host environment: WSL2
- Operating system: Ubuntu 22.04.5 LTS
- ROS 2 distribution: Humble
- Python: 3.10.12
- OpenCV: 4.10.0
- NumPy: 1.26.4
- PaddlePaddle: 3.3.1
- PaddleOCR: 3.7.0
- PaddleX: 3.7.2
- Pillow: 9.0.1
- OCR execution device: CPU

## 2. Production Package Components

Python modules:

- fake_camera_node.py
- extended_camera_node.py
- opencv_perception_node.py
- ocr_engine.py
- ocr_node.py
- ocr_visualizer.py

Configuration files:

- config/camera.yaml
- config/ocr.yaml

Launch file:

- launch/ocr_perception.launch.py

Package metadata:

- package.xml
- setup.py
- setup.cfg

## 3. Production ROS 2 Interfaces

Nodes:

- /fake_camera_node
- /ocr_node

Topics:

- /camera/image_raw
  Type: sensor_msgs/msg/Image

- /ocr/results
  Type: std_msgs/msg/String

- /ocr/image
  Type: sensor_msgs/msg/Image

The OpenCV perception node remains an independent
package component.

## 4. Camera Configuration

- Resolution: 640x480
- Encoding: BGR8
- Target frequency: 10 Hz
- Synthetic image mode
- Static image mode
- Image sequence mode
- Video playback mode

## 5. OCR Configuration

- Detection model: PP-OCRv5_mobile_det
- Recognition model: PP-OCRv5_mobile_rec
- Model source: Local storage
- Processing resolution: 480x360
- Minimum confidence: 0.70
- Maximum processing frequency: 2 Hz
- MKLDNN acceleration: Disabled
- Latest-frame buffering: Enabled
- Annotated image publishing: Enabled
- Duplicate suppression: Disabled in baseline

## 6. Verification Results

| Verification suite | Passed | Failed |
|---|---:|---:|
| Static package verification | 42 | 0 |
| Dependency and model verification | 22 | 0 |
| Runtime communication verification | 11 | 0 |
| JSON recognition verification | 280 | 0 |
| Annotated image verification | 200 | 0 |
| Strict offline pipeline verification | 491 | 0 |
| Git exclusion verification | 20 | 0 |
| Total | 1066 | 0 |

The total includes repeated verification checks
under different network conditions.

It does not represent 1066 distinct test cases.

## 7. Offline Performance Baseline

| Parameter | Measured result |
|---|---:|
| Camera frequency | 9.917 Hz |
| OCR result frequency | 1.445 Hz |
| Annotated image frequency | 1.395 Hz |
| Average inference | 0.652 s |
| Maximum inference | 0.728 s |
| Average processing | 0.654 s |
| Maximum processing | 0.730 s |
| Average result latency | 0.785 s |
| Maximum result latency | 2.050 s |
| Average confidence | 97.43% |
| Minimum confidence | 93.51% |
| Production startup | 5.510 s |
| Graceful shutdown | 1.402 s |

Confidence values are model-reported confidence
scores, not independently measured accuracy.

## 8. Recognition Verification

Expected text:

- 小心地滑
- CAUTION
- WET FLOOR

All three expected text strings were recognized
in all 20 verified offline JSON messages.

Result: PASS

## 9. Annotation Verification

- Verified matched frame sets: 20
- Passed checks: 200
- Failed checks: 0
- Source timestamp matching: PASS
- Image dimensions: PASS
- Image encoding: PASS
- Annotation pixel presence: PASS

Result: PASS

## 10. Strict Offline Operation

- Isolated Linux network namespace
- Loopback interface only
- No external IP routes
- ROS_DOMAIN_ID: 91
- ROS_LOCALHOST_ONLY: 1
- Local OCR models
- Adaptive production startup
- Sequential automated verification
- Bounded automatic process shutdown

Result: PASS

See STRICT_OFFLINE_VERIFICATION_REPORT.md
for detailed offline verification evidence.

## 11. Production Shutdown

- Camera node terminated cleanly.
- OCR node terminated cleanly.
- Launch exit code: 0
- Process group termination: PASS
- Forced termination required: No
- Reported child process failures: None

Result: PASS

## 12. Git Repository Policy

Tracked:

- Production source code
- Verification scripts
- ROS 2 configuration files
- ROS 2 launch files
- Package metadata
- Final Markdown reports
- Selected Docker build configurations

Excluded:

- Downloaded external repositories
- Offline installation payloads
- Downloaded AI model weights
- Generated build directories
- Generated annotation images
- Temporary verification logs
- Local source backups
- Python cache files

Git exclusion verification: 20/20 PASS

## 13. Evidence References

- STRICT_OFFLINE_VERIFICATION_REPORT.md
- offline_launch_20261203_221736.log
- annotation/original.png
- annotation/annotated.png

Generated logs and images remain locally stored
and are excluded from Git by default.

## 14. Remaining Limitations

- Physical Booster T2 hardware not tested.
- ARM64 Jetson deployment not tested.
- ROS 2 Kilted compatibility not verified.
- Offline dependency installation not certified.
- General industrial OCR accuracy not established.
- Detailed nameplate recognition requires improvement.
- Maximum observed result latency was 2.050 seconds.
- Duplicate suppression requires dedicated testing.
- Visual annotation quality requires manual inspection.
- Ctrl+C interruption cleanup requires further testing.
- Continuous integration is not implemented.
- Offline installation manifests require tracking review.
- Final offline supervisor shell exit-code line was
  absent from the submitted full-test transcript.

## 15. Final Conclusion

The Booster T2 OCR perception package has passed
functional package verification on WSL2 Ubuntu 22.04
with ROS 2 Humble and Python 3.10.

The production pipeline successfully performs
camera image acquisition, OCR recognition,
structured JSON publishing, annotated image
publishing and network-isolated operation.

Functional package verification: PASS

Target hardware deployment certification: PENDING

Git milestone checkpoint: v0.3.0-ocr-offline (intended milestone)
