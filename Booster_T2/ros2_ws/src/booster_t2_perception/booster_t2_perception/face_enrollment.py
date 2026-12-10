"""Collect reference photos for unknown faces and save named galleries."""

from dataclasses import dataclass, field
from pathlib import Path
from tempfile import TemporaryDirectory
import time

import cv2
import numpy as np


IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png'}


def reference_files(folder):
    """List the image files that can be used as references for one person."""
    return [
        path for path in sorted(folder.iterdir())
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    ]


@dataclass
class FaceSample:
    """One reference image and the corresponding recognition embedding."""

    photo: np.ndarray
    embedding: np.ndarray


@dataclass
class PendingFace:
    """A group of recent samples awaiting a name."""

    samples: list[FaceSample] = field(default_factory=list)
    last_sample: float = 0.0


class FaceEnrollment:
    """Keep a bounded set of unknown identities for the playback operator."""

    MAX_PEOPLE = 24
    MAX_SAMPLES = 5
    MIN_FACE_PIXELS = 48
    MIN_DETECTION_SCORE = 0.80
    SAMPLE_INTERVAL = 0.60
    DUPLICATE_SIMILARITY = 0.98

    def __init__(self, gallery, threshold):
        self.gallery = gallery
        self.threshold = max(threshold, 0.60)
        self.pending: dict[int, PendingFace] = {}
        self.next_id = 1

    def observe(self, frame, box, embedding, score, used_ids):
        """Associate one unknown detection and capture occasional distinct samples."""
        x1, y1, x2, y2 = box
        width, height = x2 - x1, y2 - y1
        if embedding is None or min(width, height) < self.MIN_FACE_PIXELS:
            return None

        best_id, best = None, -1.0
        for person_id, person in self.pending.items():
            if person_id in used_ids:
                continue
            if person.samples[0].embedding @ embedding < self.threshold:
                continue
            score_for_person = max(sample.embedding @ embedding for sample in person.samples)
            if score_for_person > best:
                best_id, best = person_id, score_for_person

        matched = best_id is not None and best >= self.threshold
        if score < self.MIN_DETECTION_SCORE:
            return best_id if matched else None

        now = time.monotonic()
        if matched:
            person = self.pending[best_id]
            if (
                now - person.last_sample >= self.SAMPLE_INTERVAL
                and len(person.samples) < self.MAX_SAMPLES
                and best < self.DUPLICATE_SIMILARITY
            ):
                person.samples.append(self.crop(frame, box, embedding))
                person.last_sample = now
            return best_id

        if len(self.pending) >= self.MAX_PEOPLE:
            return None
        person_id = self.next_id
        self.next_id += 1
        self.pending[person_id] = PendingFace([self.crop(frame, box, embedding)], now)
        return person_id

    @staticmethod
    def crop(frame, box, embedding):
        """Keep enough surrounding pixels for YuNet to redetect a saved reference."""
        x1, y1, x2, y2 = box
        pad = 0.25 * max(x2 - x1, y2 - y1)
        height, width = frame.shape[:2]
        x1, y1 = max(0, int(x1 - pad)), max(0, int(y1 - pad))
        x2, y2 = min(width, int(np.ceil(x2 + pad))), min(height, int(np.ceil(y2 + pad)))
        return FaceSample(frame[y1:y2, x1:x2].copy(), embedding.copy())

    def snapshot(self):
        """Return immutable photo sets for rendering on the Tk thread."""
        return {
            person_id: tuple(sample.photo for sample in person.samples)
            for person_id, person in self.pending.items()
        }

    def validate_name(self, name, current_name=None):
        """Normalize a name and reject a collision with another gallery entry."""
        name = name.strip()
        if (
            not name or len(name) > 80 or name.startswith('.')
            or '/' in name or '\\' in name or not name.isprintable()
        ):
            raise ValueError('Enter a visible name up to 80 characters, without path separators.')
        if any(
            entry.name != current_name and entry.name.casefold() == name.casefold()
            for entry in self.gallery.iterdir()
        ):
            raise ValueError('That gallery name already exists. Enter a distinct name.')
        return name

    def rename(self, current_name, name):
        """Rename the reference folder and preserve all enrolled photos."""
        name = self.validate_name(name, current_name)
        if name != current_name:
            (self.gallery / current_name).rename(self.gallery / name)
        return name

    def save(self, person_id, name):
        """Save a selected group as a new gallery identity."""
        name = self.validate_name(name)
        person = self.pending.get(person_id)
        if person is None:
            raise ValueError('Select an unknown person with captured photos.')

        with TemporaryDirectory(prefix='.enrollment-', dir=self.gallery) as temporary:
            folder = Path(temporary) / 'photos'
            folder.mkdir()
            for i, sample in enumerate(person.samples, start=1):
                if not cv2.imwrite(str(folder / f'sample_{i:02}.png'), sample.photo):
                    raise OSError('OpenCV could not save a reference photo.')
            folder.rename(self.gallery / name)
        del self.pending[person_id]
        return name, np.stack([sample.embedding for sample in person.samples])
