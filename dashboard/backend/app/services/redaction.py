"""Server-side redaction of secrets before anything reaches a log reader (Stage 30).

Applied to every log message and (recursively) to structured details when the
entry is recorded, so no API or WebSocket reader can see the raw value.
Keys whose name looks sensitive have their value replaced; in text, values
following a sensitive name (``password=...``, ``"token": "..."``), bearer /
basic credentials and PEM private-key blocks are replaced. Nothing else is
changed.
"""

from __future__ import annotations

import re
from typing import Any

REDACTED = "[REDACTED]"
_SENSITIVE = r"pass(?:word|wd|phrase)?|token|api[_-]?key|secret|authorization|private[_-]?key|credentials?|session[_-]?key|access[_-]?key|cookie"
SENSITIVE_KEY = re.compile(rf"(?i)({_SENSITIVE})")
_PAIR = re.compile(rf"""(?ix)
    (["']?\b[\w-]*(?:{_SENSITIVE})[\w-]*["']?)   # a sensitive name, maybe quoted, maybe prefixed (db_password)
    (\s*[:=]\s*)                                  # separator
    ("[^"]*"|'[^']*'|[^\s,;&}}\]]+)               # the value
""")
_AUTH = re.compile(r"(?i)\b(bearer|basic|token)\s+[A-Za-z0-9._~+/=-]{6,}")
_PEM = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(-----END [A-Z ]*PRIVATE KEY-----|$)", re.S)
MAX_DEPTH = 8


def redact_text(text: str) -> str:
    text = _PEM.sub(REDACTED, text)
    text = _AUTH.sub(lambda m: f"{m.group(1)} {REDACTED}", text)
    return _PAIR.sub(lambda m: f"{m.group(1)}{m.group(2)}{REDACTED}", text)


def redact(value: Any, depth: int = 0) -> Any:
    """A copy of ``value`` with sensitive keys and values replaced (dicts, lists, strings)."""
    if depth > MAX_DEPTH:
        return "[TRUNCATED]"
    if isinstance(value, dict):
        return {str(k): (REDACTED if SENSITIVE_KEY.search(str(k)) else redact(v, depth + 1)) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [redact(v, depth + 1) for v in value]
    if isinstance(value, str):
        return redact_text(value)
    if value is None or isinstance(value, (bool, int, float)):
        return value
    return redact_text(str(value))
