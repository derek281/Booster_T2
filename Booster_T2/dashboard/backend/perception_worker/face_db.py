"""The known-people database (SQLite) of face recognition.

    people   one row per person: name ("Person 3" until renamed), auto flag, seen stats
    samples  face samples of a person: embedding (float32 bytes) + aligned face crop (JPEG)
    meta     version (bumped on every change of names / samples), auto-person counter, settings
    imports  photo files already imported from the faces folder

The worker writes: unknown faces become "Person N" (auto), and samples are
added while Face Names runs. The API writes: rename, merge, delete, settings.
Both re-read when ``version()`` changes. Standard library only: the API
process imports this module, never the worker's image stack.
"""

from __future__ import annotations

import sqlite3
import time
import unicodedata
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator, Optional

AUTO_PREFIX = "Person"
MAX_NAME = 40
SCHEMA = """
CREATE TABLE IF NOT EXISTS people (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE COLLATE NOCASE,
    auto INTEGER NOT NULL DEFAULT 0,
    created_at REAL NOT NULL,
    updated_at REAL NOT NULL,
    last_seen REAL,
    seen_count INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS samples (
    id INTEGER PRIMARY KEY,
    person_id INTEGER NOT NULL REFERENCES people(id) ON DELETE CASCADE,
    embedding BLOB NOT NULL,
    thumbnail BLOB,
    source TEXT NOT NULL DEFAULT 'auto',
    created_at REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS samples_person ON samples(person_id);
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS imports (key TEXT PRIMARY KEY, imported_at REAL NOT NULL);
"""


class FaceDbError(ValueError):
    """A request the database refuses (bad name, duplicate, unknown id)."""

    def __init__(self, message: str, code: str = "invalid") -> None:
        super().__init__(message)
        self.code = code  # "invalid" | "duplicate" | "not_found"


def clean_name(name: str) -> str:
    text = " ".join(str(name).split())
    if not text:
        raise FaceDbError("The name is empty")
    if len(text) > MAX_NAME:
        raise FaceDbError(f"The name is longer than {MAX_NAME} characters")
    if any(unicodedata.category(c).startswith("C") for c in text) or "/" in text or "\\" in text:
        raise FaceDbError("The name contains a control character or a slash")
    return text


class FaceDb:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path).expanduser()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._db() as db:
            db.executescript(SCHEMA)
            db.execute("INSERT OR IGNORE INTO meta VALUES ('version', '0'), ('next_auto', '1'), ('auto_save', '1')")

    @contextmanager
    def _db(self) -> Iterator[sqlite3.Connection]:
        """One connection per operation (API threads and the worker process share the file)."""
        db = sqlite3.connect(self.path, timeout=10)
        try:
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA foreign_keys = ON")
            db.execute("PRAGMA journal_mode = WAL")
            with db:
                yield db
        finally:
            db.close()

    @staticmethod
    def _meta(db: sqlite3.Connection, key: str) -> str:
        row = db.execute("SELECT value FROM meta WHERE key = ?", (key,)).fetchone()
        return row["value"] if row else ""

    @staticmethod
    def _bump(db: sqlite3.Connection) -> None:
        db.execute("UPDATE meta SET value = CAST(value AS INTEGER) + 1 WHERE key = 'version'")

    # ---- reads -------------------------------------------------------------------------------

    def version(self) -> int:
        with self._db() as db:
            return int(self._meta(db, "version") or 0)

    def auto_save(self) -> bool:
        with self._db() as db:
            return self._meta(db, "auto_save") == "1"

    def count(self) -> int:
        with self._db() as db:
            return int(db.execute("SELECT COUNT(*) FROM people").fetchone()[0])

    def people(self) -> list[dict[str, Any]]:
        """Every person with their sample ids (newest last seen first)."""
        with self._db() as db:
            people = [dict(r) for r in db.execute("SELECT * FROM people ORDER BY last_seen IS NULL, last_seen DESC, id DESC")]
            samples: dict[int, list[dict[str, Any]]] = {}
            for r in db.execute("SELECT id, person_id, source, created_at FROM samples ORDER BY id"):
                samples.setdefault(r["person_id"], []).append({"id": r["id"], "source": r["source"], "created_at": r["created_at"]})
        for p in people:
            p["auto"] = bool(p["auto"])
            p["samples"] = samples.get(p["id"], [])
        return people

    def person(self, person_id: int) -> dict[str, Any]:
        for p in self.people():
            if p["id"] == person_id:
                return p
        raise FaceDbError(f"No person {person_id}", "not_found")

    def gallery(self) -> list[tuple[int, str, bytes]]:
        """(person id, name, embedding) of every sample, for matching."""
        with self._db() as db:
            return [(r["person_id"], r["name"], r["embedding"]) for r in
                    db.execute("SELECT s.person_id, p.name, s.embedding FROM samples s JOIN people p ON p.id = s.person_id ORDER BY s.id")]

    def thumbnail(self, sample_id: int) -> Optional[bytes]:
        with self._db() as db:
            row = db.execute("SELECT thumbnail FROM samples WHERE id = ?", (sample_id,)).fetchone()
            return row["thumbnail"] if row else None

    def sample_count(self, person_id: int) -> int:
        with self._db() as db:
            return int(db.execute("SELECT COUNT(*) FROM samples WHERE person_id = ?", (person_id,)).fetchone()[0])

    def imported(self, key: str) -> bool:
        with self._db() as db:
            return db.execute("SELECT 1 FROM imports WHERE key = ?", (key,)).fetchone() is not None

    # ---- worker writes -----------------------------------------------------------------------

    def add_auto_person(self, samples: list[tuple[bytes, Optional[bytes]]]) -> tuple[int, str]:
        """A new unknown person: the next free "Person N" with these samples."""
        now = time.time()
        with self._db() as db:
            n = int(self._meta(db, "next_auto") or 1)
            while db.execute("SELECT 1 FROM people WHERE name = ?", (f"{AUTO_PREFIX} {n}",)).fetchone():
                n += 1
            name = f"{AUTO_PREFIX} {n}"
            cur = db.execute("INSERT INTO people (name, auto, created_at, updated_at, last_seen, seen_count) VALUES (?, 1, ?, ?, ?, 1)",
                             (name, now, now, now))
            pid = int(cur.lastrowid or 0)
            db.executemany("INSERT INTO samples (person_id, embedding, thumbnail, source, created_at) VALUES (?, ?, ?, 'auto', ?)",
                           [(pid, emb, thumb, now) for emb, thumb in samples])
            db.execute("UPDATE meta SET value = ? WHERE key = 'next_auto'", (str(n + 1),))
            self._bump(db)
        return pid, name

    def person_named(self, name: str) -> int:
        """The id of the person with this name, created (not auto) when missing."""
        name = clean_name(name)
        now = time.time()
        with self._db() as db:
            row = db.execute("SELECT id FROM people WHERE name = ?", (name,)).fetchone()
            if row:
                return int(row["id"])
            cur = db.execute("INSERT INTO people (name, auto, created_at, updated_at) VALUES (?, 0, ?, ?)", (name, now, now))
            self._bump(db)
            return int(cur.lastrowid or 0)

    def add_sample(self, person_id: int, embedding: bytes, thumbnail: Optional[bytes], source: str = "auto") -> int:
        with self._db() as db:
            if not db.execute("SELECT 1 FROM people WHERE id = ?", (person_id,)).fetchone():
                raise FaceDbError(f"No person {person_id}", "not_found")
            cur = db.execute("INSERT INTO samples (person_id, embedding, thumbnail, source, created_at) VALUES (?, ?, ?, ?, ?)",
                             (person_id, embedding, thumbnail, source, time.time()))
            self._bump(db)
            return int(cur.lastrowid or 0)

    def seen(self, person_id: int, when: Optional[float] = None) -> None:
        """Last seen / seen count (no version bump: names and samples are unchanged)."""
        with self._db() as db:
            db.execute("UPDATE people SET last_seen = ?, seen_count = seen_count + 1 WHERE id = ?", (when or time.time(), person_id))

    def mark_imported(self, key: str) -> None:
        with self._db() as db:
            db.execute("INSERT OR REPLACE INTO imports VALUES (?, ?)", (key, time.time()))

    # ---- API writes --------------------------------------------------------------------------

    def rename(self, person_id: int, name: str) -> dict[str, Any]:
        name = clean_name(name)
        with self._db() as db:
            if not db.execute("SELECT 1 FROM people WHERE id = ?", (person_id,)).fetchone():
                raise FaceDbError(f"No person {person_id}", "not_found")
            other = db.execute("SELECT id, name FROM people WHERE name = ? AND id != ?", (name, person_id)).fetchone()
            if other:
                raise FaceDbError(f"{other['name']} already exists: merge the two instead", "duplicate")
            db.execute("UPDATE people SET name = ?, auto = 0, updated_at = ? WHERE id = ?", (name, time.time(), person_id))
            self._bump(db)
        return self.person(person_id)

    def merge(self, source_id: int, target_id: int) -> dict[str, Any]:
        """Moves every sample of ``source_id`` to ``target_id`` and deletes the source person."""
        if source_id == target_id:
            raise FaceDbError("A person cannot be merged into themselves")
        with self._db() as db:
            rows = {r["id"]: r for r in db.execute("SELECT * FROM people WHERE id IN (?, ?)", (source_id, target_id))}
            for pid in (source_id, target_id):
                if pid not in rows:
                    raise FaceDbError(f"No person {pid}", "not_found")
            src, dst = rows[source_id], rows[target_id]
            last = max(x for x in (src["last_seen"], dst["last_seen"], 0.0) if x is not None)
            db.execute("UPDATE samples SET person_id = ? WHERE person_id = ?", (target_id, source_id))
            db.execute("UPDATE people SET seen_count = seen_count + ?, last_seen = ?, updated_at = ? WHERE id = ?",
                       (src["seen_count"], last or None, time.time(), target_id))
            db.execute("DELETE FROM people WHERE id = ?", (source_id,))
            self._bump(db)
        return self.person(target_id)

    def delete_person(self, person_id: int) -> None:
        with self._db() as db:
            if db.execute("DELETE FROM people WHERE id = ?", (person_id,)).rowcount == 0:
                raise FaceDbError(f"No person {person_id}", "not_found")
            self._bump(db)

    def delete_sample(self, sample_id: int) -> Optional[int]:
        """Deletes one sample; a person left without samples is deleted too. Returns the person id kept, if any."""
        with self._db() as db:
            row = db.execute("SELECT person_id FROM samples WHERE id = ?", (sample_id,)).fetchone()
            if not row:
                raise FaceDbError(f"No sample {sample_id}", "not_found")
            pid = int(row["person_id"])
            db.execute("DELETE FROM samples WHERE id = ?", (sample_id,))
            left = db.execute("SELECT COUNT(*) FROM samples WHERE person_id = ?", (pid,)).fetchone()[0]
            if not left:
                db.execute("DELETE FROM people WHERE id = ?", (pid,))
            self._bump(db)
            return pid if left else None

    def set_auto_save(self, on: bool) -> None:
        with self._db() as db:
            db.execute("UPDATE meta SET value = ? WHERE key = 'auto_save'", ("1" if on else "0",))
            self._bump(db)
