from pathlib import Path

import cv2
import numpy as np

from PIL import Image as PILImage
from PIL import ImageDraw, ImageFont


class OCRVisualizer:

    def __init__(self, font_path="", font_size=18):

        self.font_size = font_size
        self.font = None
        self.font_path = None

        # 01. Locate a Unicode-compatible font.

        candidates = []

        if font_path:
            candidates.append(Path(font_path))

        candidates.extend([
            Path(
                "/usr/share/fonts/opentype/noto/"
                "NotoSansCJK-Regular.ttc"
            ),
            Path(
                "/usr/share/fonts/opentype/noto/"
                "NotoSansCJKsc-Regular.otf"
            ),
            Path(
                "/usr/share/fonts/truetype/wqy/"
                "wqy-zenhei.ttc"
            ),
        ])

        # 02. Load the first available font.

        for candidate in candidates:

            if not candidate.is_file():
                continue

            try:

                self.font = ImageFont.truetype(
                    str(candidate),
                    self.font_size,
                )

                self.font_path = str(candidate)
                break

            except OSError:

                continue

    def annotate(self, image, result):

        # 03. Preserve the original camera image.

        annotated = image.copy()

        camera_height, camera_width = (
            annotated.shape[:2]
        )

        ocr_width = result["width"]
        ocr_height = result["height"]

        if ocr_width <= 0 or ocr_height <= 0:
            raise ValueError("Invalid OCR dimensions")

        scale_x = camera_width / ocr_width
        scale_y = camera_height / ocr_height

        labels = []

        # 04. Draw every accepted detection polygon.

        for index, detection in enumerate(
            result["detections"],
            start=1,
        ):

            polygon = np.asarray(
                detection["polygon"],
                dtype=np.float32,
            )

            if (
                polygon.ndim != 2
                or polygon.shape[1] != 2
                or len(polygon) < 3
            ):
                continue

            if not np.isfinite(polygon).all():
                continue

            polygon[:, 0] *= scale_x
            polygon[:, 1] *= scale_y

            polygon = np.rint(
                polygon
            ).astype(np.int32)

            polygon[:, 0] = np.clip(
                polygon[:, 0],
                0,
                camera_width - 1,
            )

            polygon[:, 1] = np.clip(
                polygon[:, 1],
                0,
                camera_height - 1,
            )

            cv2.polylines(
                annotated,
                [polygon],
                isClosed=True,
                color=(0, 255, 0),
                thickness=2,
                lineType=cv2.LINE_AA,
            )

            # 05. Prepare the recognition label.

            text = detection["text"]

            confidence = (
                detection["confidence"] * 100.0
            )

            label = (
                f"#{index} {text} "
                f"{confidence:.1f}%"
            )

            x = int(polygon[:, 0].min())
            y = int(polygon[:, 1].min())

            labels.append((x, y, label))

        # 06. Draw recognition labels.

        if self.font is not None:

            rgb = cv2.cvtColor(
                annotated,
                cv2.COLOR_BGR2RGB,
            )

            pil_image = PILImage.fromarray(rgb)

            draw = ImageDraw.Draw(pil_image)

            for x, y, label in labels:

                bounds = draw.textbbox(
                    (0, 0),
                    label,
                    font=self.font,
                )

                text_width = bounds[2] - bounds[0]
                text_height = bounds[3] - bounds[1]

                box_width = text_width + 8
                box_height = text_height + 8

                x = max(
                    0,
                    min(
                        x,
                        camera_width - box_width,
                    ),
                )

                y = max(0, y - box_height)

                draw.rectangle(
                    (
                        x,
                        y,
                        x + box_width,
                        y + box_height,
                    ),
                    fill=(0, 110, 40),
                )

                draw.text(
                    (
                        x + 4 - bounds[0],
                        y + 4 - bounds[1],
                    ),
                    label,
                    font=self.font,
                    fill=(255, 255, 255),
                )

            annotated = cv2.cvtColor(
                np.asarray(pil_image),
                cv2.COLOR_RGB2BGR,
            )

        else:

            # ASCII fallback when no CJK font exists.

            for x, y, label in labels:

                ascii_label = (
                    label.encode("ascii", "replace")
                    .decode("ascii")
                )

                cv2.putText(
                    annotated,
                    ascii_label,
                    (x, max(18, y - 5)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.45,
                    (0, 255, 0),
                    1,
                    cv2.LINE_AA,
                )

        # 07. Draw the performance information.

        inference_ms = (
            result["inference_seconds"] * 1000.0
        )

        summary = (
            f"OCR: {result['text_count']} texts | "
            f"{inference_ms:.0f} ms"
        )

        cv2.rectangle(
            annotated,
            (0, 0),
            (camera_width - 1, 28),
            (30, 30, 30),
            -1,
        )

        cv2.putText(
            annotated,
            summary,
            (8, 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 255),
            1,
            cv2.LINE_AA,
        )

        return annotated
