# Production Precision Selection

## Decision

Selected production precision: FP16.

Target environment:
- WSL2 Ubuntu 22.04
- ROS 2 Humble
- Python 3.10
- NVIDIA GeForce RTX 2060
- YOLO11n
- CUDA device 0

## Benchmark

Four combined OCR and YOLO production runs:

1. FP32
2. FP16
3. FP16
4. FP32

All four runs passed under strict network isolation.

## Performance

| Metric | FP32 | FP16 |
|---|---:|---:|
| YOLO frequency (Hz) | 9.24 | 9.41 |
| Average inference (ms) | 33.97 | 28.09 |
| Average input age (ms) | 22.15 | 3.05 |
| Average result latency (ms) | 57.17 | 32.24 |
| Worst run P95 latency (ms) | 126.55 | 49.60 |
| Maximum result latency (ms) | 144.69 | 80.05 |
| OCR frequency (Hz) | 1.62 | 1.67 |
| OCR average result latency (ms) | 415.95 | 416.84 |
| Processed frames (%) | 96.81 | 91.07 |
| Replaced frames (%) | 2.69 | 8.62 |
| Invalid timestamps | 2 | 1 |
| Processing failures | 0 | 0 |
| Stale frames | 0 | 0 |
| Stale results | 0 | 0 |
| Annotation failures | 0 | 0 |

## Rationale

FP16 reduced average YOLO result latency by 43.61%.
FP16 reduced average YOLO inference time by 17.31%.
FP16 reduced average input age by 86.23%.

FP16 is selected for fresher production perception
results and slightly higher measured throughput.

## Verified configuration

- device: cuda:0
- half_precision: True
- image_size: 640
- min_confidence: 0.25
- iou_threshold: 0.45
- max_detections: 100
- max_processing_hz: 10.0
- max_frame_age_ms: 150.0
- max_result_age_ms: 200.0
- future_stamp_tolerance_ms: 50.0
- publish_annotated_image: True
- skip_duplicates: False


## Regression status

- 213 automated regression tests passed.
- Independent YOLO production verification passed.
- Combined OCR and YOLO verification passed.
- Four precision comparison runs passed.
- Strict offline runtime verification passed.

## Limitations

- FP16 replaced more pending frames.
- FP16 maximum inference time was higher.
- Invalid timestamps were observed and rejected.
- The underlying clock discrepancy is unconfirmed.
- Benchmark results apply to the development PC.
- ARM64 deployment requires independent validation.
- Physical Booster T2 operation is not verified.
- Object detection accuracy is not established by
  these limited benchmark fixtures.

## Source benchmark

03_validation/yolo/production_results/precision_comparison_20261206_052020_992482/comparison.json
