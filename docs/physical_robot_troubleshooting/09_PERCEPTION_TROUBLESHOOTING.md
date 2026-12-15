# Perception troubleshooting

Stage raw image transport and a local model fixture before optional GPU inference. Measure frame delivery, preprocessing, model load and expected detection quality as separate evidence, and treat OCR or YOLO outputs as advisory.

## Fault guides

- [PER-001 CUDA inference backend incompatible with JetPack](faults/PER-001_CUDA_INFERENCE_BACKEND_INCOMPATIBLE_WITH_JETPACK.md) (P1)
- [PER-002 YOLO or OCR wired to wrong RGB source](faults/PER-002_YOLO_OR_OCR_WIRED_TO_WRONG_RGB_SOURCE.md) (P2)
- [PER-003 Model starts but detections remain empty or mislabeled](faults/PER-003_MODEL_STARTS_BUT_DETECTIONS_REMAIN_EMPTY_OR_MISLABELED.md) (P2)
- [OFF-001 Offline apt bundle missing dependency closure](faults/OFF-001_OFFLINE_APT_BUNDLE_MISSING_DEPENDENCY_CLOSURE.md) (P1)
- [OFF-002 Offline models or calibration files omitted](faults/OFF-002_OFFLINE_MODELS_OR_CALIBRATION_FILES_OMITTED.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

[NVIDIA Jetson platform downloads](https://developer.nvidia.com/embedded/downloads)
