"""Offline TUM RGB-D dataset loading and association."""

from dataclasses import dataclass
from pathlib import Path
import argparse
import math

import cv2
import numpy as np


@dataclass(frozen=True)
class Frame:
    timestamp: float
    path: Path


@dataclass(frozen=True)
class RGBDPair:
    rgb: Frame
    depth: Frame

    @property
    def difference_seconds(self):
        return abs(
            self.rgb.timestamp - self.depth.timestamp
        )


def read_index(dataset_root, filename):
    root = Path(dataset_root).resolve()
    frames = []

    with (root / filename).open(
        "r", encoding="utf-8"
    ) as stream:

        for line in stream:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            timestamp, relative_path = line.split()

            timestamp = float(timestamp)

            if not math.isfinite(timestamp):
                raise ValueError("Invalid timestamp")

            path = (root / relative_path).resolve()

            if not path.is_relative_to(root):
                raise ValueError(
                    f"Path outside dataset: {path}"
                )

            if not path.is_file():
                raise FileNotFoundError(path)

            frames.append(Frame(timestamp, path))

    frames.sort(key=lambda frame: frame.timestamp)

    if not frames:
        raise RuntimeError(
            f"No frames found in {filename}"
        )

    return frames


def associate_frames(
    rgb_frames,
    depth_frames,
    max_difference=0.020,
):
    if not math.isfinite(max_difference):
        raise ValueError("Invalid association tolerance")

    if max_difference <= 0:
        raise ValueError(
            "Association tolerance must be positive"
        )

    candidates = []

    for rgb_index, rgb in enumerate(rgb_frames):
        for depth_index, depth in enumerate(depth_frames):

            difference = abs(
                rgb.timestamp - depth.timestamp
            )

            if difference <= max_difference:
                candidates.append(
                    (
                        difference,
                        rgb_index,
                        depth_index,
                    )
                )

    candidates.sort()

    used_rgb = set()
    used_depth = set()
    pairs = []

    for _, rgb_index, depth_index in candidates:

        if rgb_index in used_rgb:
            continue

        if depth_index in used_depth:
            continue

        pairs.append(
            RGBDPair(
                rgb_frames[rgb_index],
                depth_frames[depth_index],
            )
        )

        used_rgb.add(rgb_index)
        used_depth.add(depth_index)

    pairs.sort(
        key=lambda pair: pair.rgb.timestamp
    )

    if not pairs:
        raise RuntimeError(
            "No synchronized RGB-D pairs found"
        )

    return pairs


def load_pair(pair):
    rgb = cv2.imread(
        str(pair.rgb.path),
        cv2.IMREAD_COLOR,
    )

    raw_depth = cv2.imread(
        str(pair.depth.path),
        cv2.IMREAD_UNCHANGED,
    )

    if rgb is None:
        raise RuntimeError(
            f"Cannot load RGB: {pair.rgb.path}"
        )

    if raw_depth is None:
        raise RuntimeError(
            f"Cannot load depth: {pair.depth.path}"
        )

    if rgb.shape != (480, 640, 3):
        raise ValueError(
            f"Unexpected RGB shape: {rgb.shape}"
        )

    if raw_depth.shape != (480, 640):
        raise ValueError(
            f"Unexpected depth shape: {raw_depth.shape}"
        )

    if raw_depth.dtype != np.uint16:
        raise ValueError(
            f"Unexpected depth type: {raw_depth.dtype}"
        )

    depth_mm = (
        (raw_depth.astype(np.uint32) + 2) // 5
    ).astype(np.uint16)

    # Preserve zero as invalid depth.
    depth_mm[
        (raw_depth > 0) & (depth_mm == 0)
    ] = 1

    return rgb, depth_mm


def load_dataset(
    dataset_root,
    max_difference=0.020,
):
    rgb_frames = read_index(
        dataset_root, "rgb.txt"
    )

    depth_frames = read_index(
        dataset_root, "depth.txt"
    )

    pairs = associate_frames(
        rgb_frames,
        depth_frames,
        max_difference,
    )

    return rgb_frames, depth_frames, pairs


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("dataset_root")

    parser.add_argument(
        "--max-difference",
        type=float,
        default=0.020,
    )

    args = parser.parse_args()

    rgb_frames, depth_frames, pairs = load_dataset(
        args.dataset_root,
        args.max_difference,
    )

    differences_ms = np.array([
        pair.difference_seconds * 1000.0
        for pair in pairs
    ])

    duration = (
        pairs[-1].rgb.timestamp
        - pairs[0].rgb.timestamp
    )

    print(f"RGB frames: {len(rgb_frames)}")
    print(f"Depth frames: {len(depth_frames)}")
    print(f"Associated pairs: {len(pairs)}")

    print(
        f"Unmatched RGB: "
        f"{len(rgb_frames) - len(pairs)}"
    )

    print(
        f"Unmatched depth: "
        f"{len(depth_frames) - len(pairs)}"
    )

    print(f"Duration: {duration:.3f} s")

    if duration > 0:
        print(
            f"Average paired FPS: "
            f"{(len(pairs) - 1) / duration:.2f}"
        )

    print(
        f"Mean timestamp difference: "
        f"{differences_ms.mean():.3f} ms"
    )

    print(
        f"Maximum timestamp difference: "
        f"{differences_ms.max():.3f} ms"
    )

    print(
        f"95th percentile difference: "
        f"{np.percentile(differences_ms, 95):.3f} ms"
    )

    rgb, depth = load_pair(pairs[0])

    valid_depth = depth[depth > 0]

    if valid_depth.size == 0:
        raise RuntimeError("No valid depth pixels")

    print(f"RGB shape: {rgb.shape}")
    print(f"RGB dtype: {rgb.dtype}")
    print(f"Depth shape: {depth.shape}")
    print(f"Depth dtype: {depth.dtype}")

    print(
        f"Minimum valid depth: "
        f"{valid_depth.min()} mm"
    )

    print(
        f"Maximum valid depth: "
        f"{valid_depth.max()} mm"
    )

    print(
        f"Valid depth pixels: "
        f"{100.0 * valid_depth.size / depth.size:.2f}%"
    )

    print("[PASS] TUM RGB-D DATASET ASSOCIATION")


if __name__ == "__main__":
    main()
