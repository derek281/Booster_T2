"""Discover local CMU BVH files and group them by documented actions."""

from dataclasses import dataclass
from pathlib import Path
import re


CATEGORY_WORDS = {
    'Walking': r'walk\w*|stroll\w*|stride\w*',
    'Running': r'run\w*|jog\w*|sprint\w*',
    'Jumping': r'jump\w*|hop\w*|leap\w*',
    'Squats and exercise': r'squat\w*|stretch\w*|exercise\w*|lunge\w*',
    'Stairs and climbing': r'stairs?|climb\w*|steps?',
    'Sitting and standing': r'sit\w*|seat\w*|stand up',
    'Dance and sports': r'danc\w*|soccer|basketball|tennis|kick\w*|golf',
}


@dataclass(frozen=True)
class Action:
    """A local clip with a human-readable label."""

    path: Path
    label: str


def read_catalog(root):
    """Build category lists using the optional official conversion index."""
    labels = {}
    index = root / 'cmu-mocap-index-text.txt'
    if index.is_file():
        for line in index.read_text(encoding='utf-8-sig', errors='replace').splitlines():
            match = re.match(r'\s*(\d{2,3}_\d+)\s+(.+)', line)
            if match:
                labels[match[1]] = match[2].strip()

    categories = {name: [] for name in ('All actions', *CATEGORY_WORDS, 'Other')}
    for path in sorted(root.rglob('*')):
        if path.suffix.lower() != '.bvh' or not path.is_file():
            continue
        description = labels.get(path.stem)
        label = f'{path.stem} · {description}' if description else str(path.relative_to(root))
        action = Action(path, label)
        search = f'{path.relative_to(root)} {description or ""}'.lower().replace('_', ' ')
        matching = [
            name for name, words in CATEGORY_WORDS.items()
            if re.search(rf'\b(?:{words})\b', search)
        ]
        categories['All actions'].append(action)
        for name in matching or ['Other']:
            categories[name].append(action)
    return {name: actions for name, actions in categories.items() if actions}
