# Final OCR Validation Report

- Status: PASS
- Network: isolated
- Inference runs: 9
- Bilingual validation: 3/3
- Confidence threshold: 0.70

| Image | Resolution | Texts | Confidence | Inference | Bilingual |
|---|---|---:|---:|---:|---|
| ocr_01_nameplate.jpg | 480x360 | 3 | 96.62% | 1.829s | N/A |
| ocr_01_nameplate.jpg | 960x720 | 3 | 94.38% | 1.650s | N/A |
| ocr_01_nameplate.jpg | 1280x960 | 6 | 95.83% | 3.742s | N/A |
| ocr_02_bilingual.jpg | 480x360 | 3 | 97.29% | 0.662s | PASS |
| ocr_02_bilingual.jpg | 960x720 | 3 | 98.58% | 1.327s | PASS |
| ocr_02_bilingual.jpg | 1280x960 | 3 | 98.33% | 2.074s | PASS |
| ocr_05_nameplate.jpg | 480x360 | 24 | 80.00% | 13.569s | N/A |
| ocr_05_nameplate.jpg | 960x720 | 37 | 85.70% | 15.761s | N/A |
| ocr_05_nameplate.jpg | 1280x960 | 40 | 83.97% | 17.932s | N/A |

## Limitations

- Nameplate accuracy is not ground-truth verified.
- Confidence is not equivalent to accuracy.
- Each resolution is measured once.
- Results apply to these local fixtures.
- Chinese glyph rendering requires visual inspection.
