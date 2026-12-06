"""Prepare local perception fixtures without network access."""

import hashlib
import shutil
from pathlib import Path

import cv2


ROOT = Path(__file__).resolve().parents[2]

IMAGE_ROOT = (
    ROOT
    / "perception_ws"
    / "fixtures"
    / "images"
)

COMBINED_ROOT = (
    ROOT
    / "03_validation"
    / "yolo"
    / "combined_fixtures"
)


def sha256_file(path):

    digest = hashlib.sha256()

    with path.open("rb") as stream:

        for block in iter(
            lambda: stream.read(1024 * 1024),
            b"",
        ):

            digest.update(block)

    return digest.hexdigest()


def verify_image(path):

    if not path.is_file():

        raise FileNotFoundError(path)

    image = cv2.imread(str(path))

    if (
        image is None
        or image.size == 0
        or image.ndim != 3
        or image.shape[2] != 3
        or str(image.dtype) != "uint8"
    ):

        raise ValueError(
            f"Invalid BGR image: {path}"
        )

    print(
        f"[PASS] Image: {path.name} | "
        f"{image.shape[1]}x{image.shape[0]}"
    )


def main():

    print("===== LOCAL FIXTURE PREPARATION =====")

    required_images = [
        IMAGE_ROOT / "ocr/ocr_02_bilingual.jpg",
        IMAGE_ROOT / "yolo/yolo_01_office.jpg",
        IMAGE_ROOT / "yolo/yolo_02_bus.jpg",
        IMAGE_ROOT / "yolo/yolo_03_people.jpg",
        IMAGE_ROOT / "yolo/yolo_05_fasteners.jpg",
    ]

    for path in required_images:

        verify_image(path)

    COMBINED_ROOT.mkdir(
        parents=True,
        exist_ok=True,
    )

    mappings = {
        IMAGE_ROOT / "ocr/ocr_02_bilingual.jpg":
            COMBINED_ROOT / "01_bilingual.jpg",

        IMAGE_ROOT / "yolo/yolo_02_bus.jpg":
            COMBINED_ROOT / "02_bus.jpg",
    }

    for source, destination in mappings.items():

        source_hash = sha256_file(source)

        if (
            destination.is_file()
            and sha256_file(destination)
            == source_hash
        ):

            print(
                f"[PASS] Existing fixture: "
                f"{destination.name}"
            )

        else:

            temporary = destination.with_suffix(
                ".jpg.tmp"
            )

            shutil.copyfile(
                source,
                temporary,
            )

            if sha256_file(temporary) != source_hash:

                temporary.unlink(
                    missing_ok=True
                )

                raise RuntimeError(
                    f"Fixture copy failed: {source}"
                )

            temporary.replace(destination)

            print(
                f"[PASS] Prepared fixture: "
                f"{destination.name}"
            )

        verify_image(destination)

        if sha256_file(destination) != source_hash:

            raise RuntimeError(
                f"Fixture checksum mismatch: "
                f"{destination}"
            )

        print("SHA256:", source_hash)

    expected_names = {
        path.name
        for path in mappings.values()
    }

    actual_names = {
        path.name
        for path in COMBINED_ROOT.iterdir()
        if path.is_file()
        and path.suffix.lower() in {
            ".jpg",
            ".jpeg",
            ".png",
            ".bmp",
            ".webp",
        }
    }

    if actual_names != expected_names:

        raise RuntimeError(
            "Unexpected combined fixture images: "
            f"{actual_names - expected_names}"
        )

    print("[PASS] Combined fixture inventory")

    print("Source images:", len(required_images))

    print("Combined images:", len(mappings))

    print("[PASS] LOCAL FIXTURE PREPARATION")

    return 0


if __name__ == "__main__":

    raise SystemExit(main())
