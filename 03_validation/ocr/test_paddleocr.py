import os

os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"

from pathlib import Path
import time

import cv2
import numpy as np
import paddle

from paddleocr import PaddleOCR


OUTPUT = Path(__file__).resolve().parent

MODEL_ROOT = (
    Path.home()
    / ".paddlex"
    / "official_models"
)

DET_MODEL = MODEL_ROOT / "PP-OCRv5_mobile_det"
REC_MODEL = MODEL_ROOT / "PP-OCRv5_mobile_rec"


print("===== ENVIRONMENT =====")

print("PaddlePaddle:", paddle.__version__)
print("OpenCV:", cv2.__version__)
print("NumPy:", np.__version__)


print()
print("===== MODEL VERIFICATION =====")

for model in (DET_MODEL, REC_MODEL):

    for filename in (
        "inference.json",
        "inference.pdiparams",
        "inference.yml"
    ):

        path = model / filename

        if not path.is_file():
            raise FileNotFoundError(path)

    print("[PASS]", model.name)


print()
print("===== INITIALIZE PADDLEOCR =====")

start = time.perf_counter()

ocr = PaddleOCR(
    text_detection_model_name="PP-OCRv5_mobile_det",
    text_detection_model_dir=str(DET_MODEL),
    text_recognition_model_name="PP-OCRv5_mobile_rec",
    text_recognition_model_dir=str(REC_MODEL),
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
    device="cpu",
    enable_mkldnn=False,
)

print(
    "Initialization time:",
    round(time.perf_counter() - start, 3),
    "seconds"
)


print()
print("===== GENERATE TEST IMAGE =====")

image = np.full(
    (320, 800, 3),
    255,
    dtype=np.uint8
)

expected = [
    "BOOSTER T2",
    "MODEL: T2-001",
    "VOLTAGE: 48V",
]

positions = [90, 190, 280]

for text, y in zip(expected, positions):

    cv2.putText(
        image,
        text,
        (40, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.8,
        (0, 0, 0),
        3,
        cv2.LINE_AA
    )

input_file = OUTPUT / "synthetic_ocr.jpg"

if not cv2.imwrite(str(input_file), image):
    raise RuntimeError("Cannot save test image")

print("[PASS] Test image created")


print()
print("===== EXECUTE OCR =====")

start = time.perf_counter()

results = list(
    ocr.predict(str(input_file))
)

elapsed = time.perf_counter() - start

recognized = []

for result in results:

    texts = result["rec_texts"]
    scores = result["rec_scores"]

    for text, score in zip(texts, scores):

        recognized.append(text)

        print(
            f"Text: {text} | "
            f"Confidence: {float(score):.4f}"
        )

    result.save_to_img(str(OUTPUT))
    result.save_to_json(str(OUTPUT))


print()
print("===== FINAL RESULT =====")

print(
    "Inference time:",
    round(elapsed, 3),
    "seconds"
)

print("Recognized text count:", len(recognized))

import re

def normalize_text(value):
    value = " ".join(value.split())
    return re.sub(r"\s*:\s*", ":", value)

normalized_recognized = {
    normalize_text(value)
    for value in recognized
}

missing = [
    text for text in expected
    if normalize_text(text) not in normalized_recognized
]

if not missing:

    print("[PASS] PADDLEOCR INFERENCE")

else:

    print("Missing text:", missing)
    print("[FAIL] PADDLEOCR INFERENCE")

    raise SystemExit(1)
