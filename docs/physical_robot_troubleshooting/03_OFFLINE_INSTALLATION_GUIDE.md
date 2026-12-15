# Offline installation guide

Use a matching ARM64 Ubuntu staging environment. Create a versioned local apt and wheel manifest with checksums. Inventory the deb dependency closure, installed SDK archive and target inference runtime independently. Stage rclpy with ROS rather than an unrelated pip wheel. Keep models and camera calibration alongside the deployment manifest.

## Fault guides

- [OFF-001 Offline apt bundle missing dependency closure](faults/OFF-001_OFFLINE_APT_BUNDLE_MISSING_DEPENDENCY_CLOSURE.md) (P1)
- [OFF-002 Offline models or calibration files omitted](faults/OFF-002_OFFLINE_MODELS_OR_CALIBRATION_FILES_OMITTED.md) (P1)
- [ENV-001 Wrong CPU or OS target](faults/ENV-001_WRONG_CPU_OR_OS_TARGET.md) (P1)
- [ENV-002 Python extension or wheel ABI mismatch](faults/ENV-002_PYTHON_EXTENSION_OR_WHEEL_ABI_MISMATCH.md) (P1)
- [BLD-001 Sourced overlay selects stale package](faults/BLD-001_SOURCED_OVERLAY_SELECTS_STALE_PACKAGE.md) (P1)
- [BLD-002 SDK archive or loader dependency mismatch](faults/BLD-002_SDK_ARCHIVE_OR_LOADER_DEPENDENCY_MISMATCH.md) (P1)
- [PER-001 CUDA inference backend incompatible with JetPack](faults/PER-001_CUDA_INFERENCE_BACKEND_INCOMPATIBLE_WITH_JETPACK.md) (P1)
- [PER-002 YOLO or OCR wired to wrong RGB source](faults/PER-002_YOLO_OR_OCR_WIRED_TO_WRONG_RGB_SOURCE.md) (P2)
- [PER-003 Model starts but detections remain empty or mislabeled](faults/PER-003_MODEL_STARTS_BUT_DETECTIONS_REMAIN_EMPTY_OR_MISLABELED.md) (P2)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

## Staging and transfer

1. On matching online ARM64 Noble staging, capture OS, ROS and JetPack fingerprints. Pin versions and resolve the required apt dependency closure for the chosen profile.
2. Build the project and native SDK components against the intended target. Capture wheel tags and manifests, calibration/model assets and build provenance. Include a separate approved rollback image or overlay.
3. Produce a cryptographic manifest over the transfer bundle and check it again after copying to the offline destination. Recheck deb metadata, wheel ABI and optional ML import prerequisites.
4. Under separate approval, simulate the install with downloads disabled. Use a new virtual environment with pip index access disabled for approved wheels. Leave the previous environment intact until passive validation passes.

A read-only name scan under `Booster_T2/revo2_setup` found **434 visible debs** (384 amd64, 50 architecture-independent, zero filenames ending in arm64) and **22 wheels**, four with aarch64 in their filenames. This scan establishes neither a complete workstation bundle nor a target ARM64 dependency closure. The onboarding procedure is in the [ARM64 installation guide](../../Booster_T2/docs/physical_t2_onboard.md) and [offline deployment guide](../../Booster_T2/docs/physical_t2_offline.md).
