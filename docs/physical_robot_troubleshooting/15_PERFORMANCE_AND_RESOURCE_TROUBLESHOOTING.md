# Performance and resource troubleshooting

Measure CPU, memory, storage, thermal observations, camera arrival rate and end-to-end freshness before increasing load. Use the ARM64 target as the performance reference and keep optional services separate during diagnosis.

## Fault guides

- [PERF-001 SLAM plus perception saturation degrades freshness](faults/PERF-001_SLAM_PLUS_PERCEPTION_SATURATION_DEGRADES_FRESHNESS.md) (P2)
- [PERF-002 Disk exhaustion or permissions prevent map persistence](faults/PERF-002_DISK_EXHAUSTION_OR_PERMISSIONS_PREVENT_MAP_PERSISTENCE.md) (P1)
- [PER-001 CUDA inference backend incompatible with JetPack](faults/PER-001_CUDA_INFERENCE_BACKEND_INCOMPATIBLE_WITH_JETPACK.md) (P1)
- [PER-002 YOLO or OCR wired to wrong RGB source](faults/PER-002_YOLO_OR_OCR_WIRED_TO_WRONG_RGB_SOURCE.md) (P2)
- [PER-003 Model starts but detections remain empty or mislabeled](faults/PER-003_MODEL_STARTS_BUT_DETECTIONS_REMAIN_EMPTY_OR_MISLABELED.md) (P2)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)
