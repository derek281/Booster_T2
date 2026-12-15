# catalog.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/catalog.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Discover local CMU BVH files and group them by documented actions.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | from dataclasses import dataclass | Loads dependency and binds names | module |
| 4 | from pathlib import Path | Loads dependency and binds names | module |
| 5 | import re | Loads dependency and binds names | module |
| 6 |  | Separator | module |
| 7 |  | Separator | module |
| 8 | CATEGORY_WORDS = { | Assigns from {'Walking': 'walk\\w*\|stroll\\w*\|stride\\w*', 'Running': 'run\\w*\|jog\\w*\|sprint\\w*', 'Jumping': 'jump\\w*\|hop\\w*\|leap\\w*', 'Squats and exercise': 'squat\\w*\|stretch\\ | module |
| 9 |     'Walking': r'walk\w*\|stroll\w*\|stride\w*', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 10 |     'Running': r'run\w*\|jog\w*\|sprint\w*', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 11 |     'Jumping': r'jump\w*\|hop\w*\|leap\w*', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 12 |     'Squats and exercise': r'squat\w*\|stretch\w*\|exercise\w*\|lunge\w*', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 13 |     'Stairs and climbing': r'stairs?\|climb\w*\|steps?', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 14 |     'Sitting and standing': r'sit\w*\|seat\w*\|stand up', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 15 |     'Dance and sports': r'danc\w*\|soccer\|basketball\|tennis\|kick\w*\|golf', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 16 | } | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 17 |  | Separator | module |
| 18 |  | Separator | module |
| 19 | @dataclass(frozen=True) | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 20 | class Action: | Defines class Action. | Action |
| 21 |     """A local clip with a human-readable label.""" | Continuing expression, declaration or block. Inspect adjoining lines. | Action |
| 22 |  | Separator | Action |
| 23 |     path: Path | Assigns from a type annotation | Action |
| 24 |     label: str | Assigns from a type annotation | Action |
| 25 |  | Separator | module |
| 26 |  | Separator | module |
| 27 | def read_catalog(root): | Defines read_catalog(root). Build category lists using the optional official conversion index. | read_catalog |
| 28 |     """Build category lists using the optional official conversion index.""" | Continuing expression, declaration or block. Inspect adjoining lines. | read_catalog |
| 29 |     labels = {} | Assigns from {} | read_catalog |
| 30 |     index = root / 'cmu-mocap-index-text.txt' | Assigns from root / 'cmu-mocap-index-text.txt' | read_catalog |
| 31 |     if index.is_file(): | Branches when index.is_file() | read_catalog |
| 32 |         for line in index.read_text(encoding='utf-8-sig', errors='replace').splitlines(): | Iterates index.read_text(encoding='utf-8-sig', errors='replace').splitlines() as line | read_catalog |
| 33 |             match = re.match(r'\s*(\d{2,3}_\d+)\s+(.+)', line) | Assigns from re.match('\\s*(\\d{2,3}_\\d+)\\s+(.+)', line) | read_catalog |
| 34 |             if match: | Branches when match | read_catalog |
| 35 |                 labels[match[1]] = match[2].strip() | Assigns from match[2].strip() | read_catalog |
| 36 |  | Separator | read_catalog |
| 37 |     categories = {name: [] for name in ('All actions', *CATEGORY_WORDS, 'Other')} | Assigns from {name: [] for name in ('All actions', *CATEGORY_WORDS, 'Other')} | read_catalog |
| 38 |     for path in sorted(root.rglob('*')): | Iterates sorted(root.rglob('*')) as path | read_catalog |
| 39 |         if path.suffix.lower() != '.bvh' or not path.is_file(): | Branches when path.suffix.lower() != '.bvh' or not path.is_file() | read_catalog |
| 40 |             continue | Continuing expression, declaration or block. Inspect adjoining lines. | read_catalog |
| 41 |         description = labels.get(path.stem) | Assigns from labels.get(path.stem) | read_catalog |
| 42 |         label = f'{path.stem} · {description}' if description else str(path.relative_to(root)) | Assigns from f'{path.stem} · {description}' if description else str(path.relative_to(root)) | read_catalog |
| 43 |         action = Action(path, label) | Assigns from Action(path, label) | read_catalog |
| 44 |         search = f'{path.relative_to(root)} {description or ""}'.lower().replace('_', ' ') | Assigns from f'{path.relative_to(root)} {description or ''}'.lower().replace('_', ' ') | read_catalog |
| 45 |         matching = [ | Assigns from [name for name, words in CATEGORY_WORDS.items() if re.search(f'\\b(?:{words})\\b', search)] | read_catalog |
| 46 |             name for name, words in CATEGORY_WORDS.items() | Continuing expression, declaration or block. Inspect adjoining lines. | read_catalog |
| 47 |             if re.search(rf'\b(?:{words})\b', search) | Continuing expression, declaration or block. Inspect adjoining lines. | read_catalog |
| 48 |         ] | Continuing expression, declaration or block. Inspect adjoining lines. | read_catalog |
| 49 |         categories['All actions'].append(action) | Invokes categories['All actions'].append | read_catalog |
| 50 |         for name in matching or ['Other']: | Iterates matching or ['Other'] as name | read_catalog |
| 51 |             categories[name].append(action) | Invokes categories[name].append | read_catalog |
| 52 |     return {name: actions for name, actions in categories.items() if actions} | Returns {name: actions for name, actions in categories.items() if actions} | read_catalog |
