# Source atlas · Part 44

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_043.md) · [Next part](part_045.md)

<a id="f-a6d0878ecd76cd"></a>

#### 10.374 Booster_T2/dashboard/backend/perception_worker/__main__.py

- Package and format — · python · dashboard Python service. 66 lines.
- Role Perception worker process: ``python -m perception_worker``..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/perception_worker/functions.py](#f-6a2e0f490b1551), [Booster_T2/dashboard/backend/perception_worker/protocol.py](#f-f5d0398378a04d).
- Referenced by No incoming static filename match.
- Definitions main L19.

**Original source with line numbers**

```python
    1  """Perception worker process: ``python -m perception_worker``.
    2  
    3  Reads messages on stdin and answers on stdout (``protocol``):
    4  
    5      configure {functions, model_dirs, faces_dir, confidence, image_size}  -> configured
    6      process   {seq, color, depth} + frame blobs                          -> result + JPEG blobs
    7      quit
    8  
    9  stdout is the message channel only: file descriptor 1 is pointed at stderr
   10  before anything is imported, so library prints cannot corrupt it.
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  import os
   16  import sys
   17  
   18  
   19  def main() -> int:
   20      channel = os.fdopen(os.dup(1), "wb")
   21      os.dup2(2, 1)
   22      sys.stdout = sys.stderr
   23      try:
   24          os.nice(int(os.environ.get("DASHBOARD_PERCEPTION_NICE", "10")))
   25      except OSError:
   26          pass
   27  
   28      from perception_worker.protocol import ProtocolError, read_message, stream_reader, write_message
   29  
   30      threads = int(os.environ.get("DASHBOARD_PERCEPTION_THREADS", "4"))
   31      import cv2
   32  
   33      cv2.setNumThreads(threads)
   34      try:
   35          import torch
   36  
   37          torch.set_num_threads(threads)
   38      except ImportError:
   39          pass
   40      from perception_worker.functions import Engine
   41  
   42      engine = Engine()
   43      read = stream_reader(sys.stdin.buffer)
   44      write_message(channel, {"op": "ready", "pid": os.getpid(), "threads": threads})
   45      while True:
   46          try:
   47              header, blobs = read_message(read)
   48          except ProtocolError:
   49              return 0
   50          op = header.get("op")
   51          if op == "configure":
   52              write_message(channel, engine.configure(header))
   53          elif op == "process":
   54              reply, out = engine.process(header, blobs)
   55              write_message(channel, reply, out)
   56          elif op == "quit":
   57              return 0
   58          else:
   59              write_message(channel, {"op": "error", "error": f"unknown op {op!r}"})
   60  
   61  
   62  if __name__ == "__main__":
   63      # os._exit: library threads (torch, OpenMP) can keep a normal interpreter exit waiting.
   64      code = main()
   65      sys.stderr.flush()
   66      os._exit(code)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Perception worker process: ``python -m perception_worker``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Reads messages on stdin and answers on stdout (``protocol``): | Statement / continuation | Contributes Reads messages on stdin and answers on stdout (``protocol``): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | configure {functions, model_dirs, faces_dir, confidence, image_size}  -&gt; configured | Statement / continuation | Contributes configure {functions, model_dirs, faces_dir, confidence, image_size} -&gt; configured to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | process   {seq, color, depth} + frame blobs                          -&gt; result + JPEG blobs | Statement / continuation | Contributes process {seq, color, depth} + frame blobs -&gt; result + JPEG blobs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | quit | Statement / continuation | Contributes quit to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | stdout is the message channel only: file descriptor 1 is pointed at stderr | Statement / continuation | Contributes stdout is the message channel only: file descriptor 1 is pointed at stderr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | before anything is imported, so library prints cannot corrupt it. | Statement / continuation | Contributes before anything is imported, so library prints cannot corrupt it. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def main() -&gt; int: | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 20 | channel = os.fdopen(os.dup(1), "wb") | Assignment / annotation | Updates channel from os.fdopen(os.dup(1), 'wb'). | Evaluated in main; state changes may affect later calls. | channel |
| 21 | os.dup2(2, 1) | Function or method call | Applies os.dup2 to 2, 1. | Runs when main reaches the expression. | os.dup2 |
| 22 | sys.stdout = sys.stderr | Assignment / annotation | Updates sys.stdout from sys.stderr. | Evaluated in main; state changes may affect later calls. | sys.stdout |
| 23 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 24 | os.nice(int(os.environ.get("DASHBOARD_PERCEPTION_NICE", "10"))) | Function or method call | Applies os.nice to int(os.environ.get('DASHBOARD_PERCEPTION_NICE', '10')). | Runs when main reaches the expression. | os.nice |
| 25 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 26 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | from perception_worker.protocol import ProtocolError, read_message, stream_reader, write_message | Python import | from perception_worker.protocol import ProtocolError, read_message, stream_reader, write_message | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | threads = int(os.environ.get("DASHBOARD_PERCEPTION_THREADS", "4")) | Assignment / annotation | Updates threads from int(os.environ.get('DASHBOARD_PERCEPTION_THREADS', '4')). | Evaluated in main; state changes may affect later calls. | threads |
| 31 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | cv2.setNumThreads(threads) | Function or method call | Applies cv2.setNumThreads to threads. | Runs when main reaches the expression. | cv2.setNumThreads |
| 34 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 35 | import torch | Python import | import torch | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | torch.set_num_threads(threads) | Function or method call | Applies torch.set_num_threads to threads. | Runs when main reaches the expression. | torch.set_num_threads |
| 38 | except ImportError: | Statement / continuation | Contributes except ImportError: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 39 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | from perception_worker.functions import Engine | Python import | from perception_worker.functions import Engine | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | engine = Engine() | Assignment / annotation | Updates engine from Engine(). | Evaluated in main; state changes may affect later calls. | engine |
| 43 | read = stream_reader(sys.stdin.buffer) | Assignment / annotation | Updates read from stream_reader(sys.stdin.buffer). | Evaluated in main; state changes may affect later calls. | read |
| 44 | write_message(channel, {"op": "ready", "pid": os.getpid(), "threads": threads}) | Function or method call | Applies write_message to channel, {'op': 'ready', 'pid': os.getpid(), 'threads': threads}. | Runs when main reaches the expression. | write_message |
| 45 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 46 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 47 | header, blobs = read_message(read) | Assignment / annotation | Updates (header, blobs) from read_message(read). | Evaluated in main; state changes may affect later calls. | (header, blobs) |
| 48 | except ProtocolError: | Statement / continuation | Contributes except ProtocolError: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 49 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 50 | op = header.get("op") | Assignment / annotation | Updates op from header.get('op'). | Evaluated in main; state changes may affect later calls. | op |
| 51 | if op == "configure": | Conditional | Checks op == 'configure'. | Only the matching branch executes in main. | Branch body |
| 52 | write_message(channel, engine.configure(header)) | Function or method call | Applies write_message to channel, engine.configure(header). | Runs when main reaches the expression. | write_message |
| 53 | elif op == "process": | Conditional | Checks op == 'process'. | Only the matching branch executes in main. | Branch body |
| 54 | reply, out = engine.process(header, blobs) | Assignment / annotation | Updates (reply, out) from engine.process(header, blobs). | Evaluated in main; state changes may affect later calls. | (reply, out) |
| 55 | write_message(channel, reply, out) | Function or method call | Applies write_message to channel, reply, out. | Runs when main reaches the expression. | write_message |
| 56 | elif op == "quit": | Conditional | Checks op == 'quit'. | Only the matching branch executes in main. | Branch body |
| 57 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 58 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 59 | write_message(channel, {"op": "error", "error": f"unknown op {op!r}"}) | Function or method call | Applies write_message to channel, {'op': 'error', 'error': f'unknown op {op!r}'}. | Runs when main reaches the expression. | write_message |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 63 | # os._exit: library threads (torch, OpenMP) can keep a normal interpreter exit waiting. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | code = main() | Assignment / annotation | Updates code from main(). | Evaluated in module / file scope; state changes may affect later calls. | code |
| 65 | sys.stderr.flush() | Function or method call | Applies sys.stderr.flush to the configured arguments. | Runs when module / file scope reaches the expression. | sys.stderr.flush |
| 66 | os._exit(code) | Function or method call | Applies os._exit to code. | Runs when module / file scope reaches the expression. | os._exit |

<a id="f-c5b25afecdaaf7"></a>

#### 10.375 Booster_T2/dashboard/backend/perception_worker/face_db.py

- Package and format — · python · dashboard Python service. 253 lines.
- Role The known-people database (SQLite) of face recognition..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/services/faces_service.py](part_041.md#f-b0fda48646630d), [Booster_T2/dashboard/backend/perception_worker/functions.py](#f-6a2e0f490b1551), [Booster_T2/dashboard/backend/tests/test_faces.py](part_046.md#f-ca7c0f7e2297ba).
- Definitions FaceDbError L49, clean_name L57, FaceDb L68, __init__ L52, __init__ L69, _db L77, _meta L90, _bump L95, version L100, auto_save L104, count L108, people L112, person L124, gallery L130, thumbnail L136, sample_count L141, imported L145, add_auto_person L151, person_named L168, add_sample L180, seen L189, mark_imported L194, rename L200, merge L212, delete_person L230, delete_sample L236, set_auto_save L250.

**Original source with line numbers**

```python
    1  """The known-people database (SQLite) of face recognition.
    2  
    3      people   one row per person: name ("Person 3" until renamed), auto flag, seen stats
    4      samples  face samples of a person: embedding (float32 bytes) + aligned face crop (JPEG)
    5      meta     version (bumped on every change of names / samples), auto-person counter, settings
    6      imports  photo files already imported from the faces folder
    7  
    8  The worker writes: unknown faces become "Person N" (auto), and samples are
    9  added while Face Names runs. The API writes: rename, merge, delete, settings.
   10  Both re-read when ``version()`` changes. Standard library only: the API
   11  process imports this module, never the worker's image stack.
   12  """
   13  
   14  from __future__ import annotations
   15  
   16  import sqlite3
   17  import time
   18  import unicodedata
   19  from contextlib import contextmanager
   20  from pathlib import Path
   21  from typing import Any, Iterator, Optional
   22  
   23  AUTO_PREFIX = "Person"
   24  MAX_NAME = 40
   25  SCHEMA = """
   26  CREATE TABLE IF NOT EXISTS people (
   27      id INTEGER PRIMARY KEY,
   28      name TEXT NOT NULL UNIQUE COLLATE NOCASE,
   29      auto INTEGER NOT NULL DEFAULT 0,
   30      created_at REAL NOT NULL,
   31      updated_at REAL NOT NULL,
   32      last_seen REAL,
   33      seen_count INTEGER NOT NULL DEFAULT 0
   34  );
   35  CREATE TABLE IF NOT EXISTS samples (
   36      id INTEGER PRIMARY KEY,
   37      person_id INTEGER NOT NULL REFERENCES people(id) ON DELETE CASCADE,
   38      embedding BLOB NOT NULL,
   39      thumbnail BLOB,
   40      source TEXT NOT NULL DEFAULT 'auto',
   41      created_at REAL NOT NULL
   42  );
   43  CREATE INDEX IF NOT EXISTS samples_person ON samples(person_id);
   44  CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
   45  CREATE TABLE IF NOT EXISTS imports (key TEXT PRIMARY KEY, imported_at REAL NOT NULL);
   46  """
   47  
   48  
   49  class FaceDbError(ValueError):
   50      """A request the database refuses (bad name, duplicate, unknown id)."""
   51  
   52      def __init__(self, message: str, code: str = "invalid") -> None:
   53          super().__init__(message)
   54          self.code = code  # "invalid" | "duplicate" | "not_found"
   55  
   56  
   57  def clean_name(name: str) -> str:
   58      text = " ".join(str(name).split())
   59      if not text:
   60          raise FaceDbError("The name is empty")
   61      if len(text) > MAX_NAME:
   62          raise FaceDbError(f"The name is longer than {MAX_NAME} characters")
   63      if any(unicodedata.category(c).startswith("C") for c in text) or "/" in text or "\\" in text:
   64          raise FaceDbError("The name contains a control character or a slash")
   65      return text
   66  
   67  
   68  class FaceDb:
   69      def __init__(self, path: str | Path) -> None:
   70          self.path = Path(path).expanduser()
   71          self.path.parent.mkdir(parents=True, exist_ok=True)
   72          with self._db() as db:
   73              db.executescript(SCHEMA)
   74              db.execute("INSERT OR IGNORE INTO meta VALUES ('version', '0'), ('next_auto', '1'), ('auto_save', '1')")
   75  
   76      @contextmanager
   77      def _db(self) -> Iterator[sqlite3.Connection]:
   78          """One connection per operation (API threads and the worker process share the file)."""
   79          db = sqlite3.connect(self.path, timeout=10)
   80          try:
   81              db.row_factory = sqlite3.Row
   82              db.execute("PRAGMA foreign_keys = ON")
   83              db.execute("PRAGMA journal_mode = WAL")
   84              with db:
   85                  yield db
   86          finally:
   87              db.close()
   88  
   89      @staticmethod
   90      def _meta(db: sqlite3.Connection, key: str) -> str:
   91          row = db.execute("SELECT value FROM meta WHERE key = ?", (key,)).fetchone()
   92          return row["value"] if row else ""
   93  
   94      @staticmethod
   95      def _bump(db: sqlite3.Connection) -> None:
   96          db.execute("UPDATE meta SET value = CAST(value AS INTEGER) + 1 WHERE key = 'version'")
   97  
   98      # ---- reads -------------------------------------------------------------------------------
   99  
  100      def version(self) -> int:
  101          with self._db() as db:
  102              return int(self._meta(db, "version") or 0)
  103  
  104      def auto_save(self) -> bool:
  105          with self._db() as db:
  106              return self._meta(db, "auto_save") == "1"
  107  
  108      def count(self) -> int:
  109          with self._db() as db:
  110              return int(db.execute("SELECT COUNT(*) FROM people").fetchone()[0])
  111  
  112      def people(self) -> list[dict[str, Any]]:
  113          """Every person with their sample ids (newest last seen first)."""
  114          with self._db() as db:
  115              people = [dict(r) for r in db.execute("SELECT * FROM people ORDER BY last_seen IS NULL, last_seen DESC, id DESC")]
  116              samples: dict[int, list[dict[str, Any]]] = {}
  117              for r in db.execute("SELECT id, person_id, source, created_at FROM samples ORDER BY id"):
  118                  samples.setdefault(r["person_id"], []).append({"id": r["id"], "source": r["source"], "created_at": r["created_at"]})
  119          for p in people:
  120              p["auto"] = bool(p["auto"])
  121              p["samples"] = samples.get(p["id"], [])
  122          return people
  123  
  124      def person(self, person_id: int) -> dict[str, Any]:
  125          for p in self.people():
  126              if p["id"] == person_id:
  127                  return p
  128          raise FaceDbError(f"No person {person_id}", "not_found")
  129  
  130      def gallery(self) -> list[tuple[int, str, bytes]]:
  131          """(person id, name, embedding) of every sample, for matching."""
  132          with self._db() as db:
  133              return [(r["person_id"], r["name"], r["embedding"]) for r in
  134                      db.execute("SELECT s.person_id, p.name, s.embedding FROM samples s JOIN people p ON p.id = s.person_id ORDER BY s.id")]
  135  
  136      def thumbnail(self, sample_id: int) -> Optional[bytes]:
  137          with self._db() as db:
  138              row = db.execute("SELECT thumbnail FROM samples WHERE id = ?", (sample_id,)).fetchone()
  139              return row["thumbnail"] if row else None
  140  
  141      def sample_count(self, person_id: int) -> int:
  142          with self._db() as db:
  143              return int(db.execute("SELECT COUNT(*) FROM samples WHERE person_id = ?", (person_id,)).fetchone()[0])
  144  
  145      def imported(self, key: str) -> bool:
  146          with self._db() as db:
  147              return db.execute("SELECT 1 FROM imports WHERE key = ?", (key,)).fetchone() is not None
  148  
  149      # ---- worker writes -----------------------------------------------------------------------
  150  
  151      def add_auto_person(self, samples: list[tuple[bytes, Optional[bytes]]]) -> tuple[int, str]:
  152          """A new unknown person: the next free "Person N" with these samples."""
  153          now = time.time()
  154          with self._db() as db:
  155              n = int(self._meta(db, "next_auto") or 1)
  156              while db.execute("SELECT 1 FROM people WHERE name = ?", (f"{AUTO_PREFIX} {n}",)).fetchone():
  157                  n += 1
  158              name = f"{AUTO_PREFIX} {n}"
  159              cur = db.execute("INSERT INTO people (name, auto, created_at, updated_at, last_seen, seen_count) VALUES (?, 1, ?, ?, ?, 1)",
  160                               (name, now, now, now))
  161              pid = int(cur.lastrowid or 0)
  162              db.executemany("INSERT INTO samples (person_id, embedding, thumbnail, source, created_at) VALUES (?, ?, ?, 'auto', ?)",
  163                             [(pid, emb, thumb, now) for emb, thumb in samples])
  164              db.execute("UPDATE meta SET value = ? WHERE key = 'next_auto'", (str(n + 1),))
  165              self._bump(db)
  166          return pid, name
  167  
  168      def person_named(self, name: str) -> int:
  169          """The id of the person with this name, created (not auto) when missing."""
  170          name = clean_name(name)
  171          now = time.time()
  172          with self._db() as db:
  173              row = db.execute("SELECT id FROM people WHERE name = ?", (name,)).fetchone()
  174              if row:
  175                  return int(row["id"])
  176              cur = db.execute("INSERT INTO people (name, auto, created_at, updated_at) VALUES (?, 0, ?, ?)", (name, now, now))
  177              self._bump(db)
  178              return int(cur.lastrowid or 0)
  179  
  180      def add_sample(self, person_id: int, embedding: bytes, thumbnail: Optional[bytes], source: str = "auto") -> int:
  181          with self._db() as db:
  182              if not db.execute("SELECT 1 FROM people WHERE id = ?", (person_id,)).fetchone():
  183                  raise FaceDbError(f"No person {person_id}", "not_found")
  184              cur = db.execute("INSERT INTO samples (person_id, embedding, thumbnail, source, created_at) VALUES (?, ?, ?, ?, ?)",
  185                               (person_id, embedding, thumbnail, source, time.time()))
  186              self._bump(db)
  187              return int(cur.lastrowid or 0)
  188  
  189      def seen(self, person_id: int, when: Optional[float] = None) -> None:
  190          """Last seen / seen count (no version bump: names and samples are unchanged)."""
  191          with self._db() as db:
  192              db.execute("UPDATE people SET last_seen = ?, seen_count = seen_count + 1 WHERE id = ?", (when or time.time(), person_id))
  193  
  194      def mark_imported(self, key: str) -> None:
  195          with self._db() as db:
  196              db.execute("INSERT OR REPLACE INTO imports VALUES (?, ?)", (key, time.time()))
  197  
  198      # ---- API writes --------------------------------------------------------------------------
  199  
  200      def rename(self, person_id: int, name: str) -> dict[str, Any]:
  201          name = clean_name(name)
  202          with self._db() as db:
  203              if not db.execute("SELECT 1 FROM people WHERE id = ?", (person_id,)).fetchone():
  204                  raise FaceDbError(f"No person {person_id}", "not_found")
  205              other = db.execute("SELECT id, name FROM people WHERE name = ? AND id != ?", (name, person_id)).fetchone()
  206              if other:
  207                  raise FaceDbError(f"{other['name']} already exists: merge the two instead", "duplicate")
  208              db.execute("UPDATE people SET name = ?, auto = 0, updated_at = ? WHERE id = ?", (name, time.time(), person_id))
  209              self._bump(db)
  210          return self.person(person_id)
  211  
  212      def merge(self, source_id: int, target_id: int) -> dict[str, Any]:
  213          """Moves every sample of ``source_id`` to ``target_id`` and deletes the source person."""
  214          if source_id == target_id:
  215              raise FaceDbError("A person cannot be merged into themselves")
  216          with self._db() as db:
  217              rows = {r["id"]: r for r in db.execute("SELECT * FROM people WHERE id IN (?, ?)", (source_id, target_id))}
  218              for pid in (source_id, target_id):
  219                  if pid not in rows:
  220                      raise FaceDbError(f"No person {pid}", "not_found")
  221              src, dst = rows[source_id], rows[target_id]
  222              last = max(x for x in (src["last_seen"], dst["last_seen"], 0.0) if x is not None)
  223              db.execute("UPDATE samples SET person_id = ? WHERE person_id = ?", (target_id, source_id))
  224              db.execute("UPDATE people SET seen_count = seen_count + ?, last_seen = ?, updated_at = ? WHERE id = ?",
  225                         (src["seen_count"], last or None, time.time(), target_id))
  226              db.execute("DELETE FROM people WHERE id = ?", (source_id,))
  227              self._bump(db)
  228          return self.person(target_id)
  229  
  230      def delete_person(self, person_id: int) -> None:
  231          with self._db() as db:
  232              if db.execute("DELETE FROM people WHERE id = ?", (person_id,)).rowcount == 0:
  233                  raise FaceDbError(f"No person {person_id}", "not_found")
  234              self._bump(db)
  235  
  236      def delete_sample(self, sample_id: int) -> Optional[int]:
  237          """Deletes one sample; a person left without samples is deleted too. Returns the person id kept, if any."""
  238          with self._db() as db:
  239              row = db.execute("SELECT person_id FROM samples WHERE id = ?", (sample_id,)).fetchone()
  240              if not row:
  241                  raise FaceDbError(f"No sample {sample_id}", "not_found")
  242              pid = int(row["person_id"])
  243              db.execute("DELETE FROM samples WHERE id = ?", (sample_id,))
  244              left = db.execute("SELECT COUNT(*) FROM samples WHERE person_id = ?", (pid,)).fetchone()[0]
  245              if not left:
  246                  db.execute("DELETE FROM people WHERE id = ?", (pid,))
  247              self._bump(db)
  248              return pid if left else None
  249  
  250      def set_auto_save(self, on: bool) -> None:
  251          with self._db() as db:
  252              db.execute("UPDATE meta SET value = ? WHERE key = 'auto_save'", ("1" if on else "0",))
  253              self._bump(db)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The known-people database (SQLite) of face recognition. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | people   one row per person: name ("Person 3" until renamed), auto flag, seen stats | Statement / continuation | Contributes people one row per person: name ("Person 3" until renamed), auto flag, seen stats to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | samples  face samples of a person: embedding (float32 bytes) + aligned face crop (JPEG) | Statement / continuation | Contributes samples face samples of a person: embedding (float32 bytes) + aligned face crop (JPEG) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | meta     version (bumped on every change of names / samples), auto-person counter, settings | Statement / continuation | Contributes meta version (bumped on every change of names / samples), auto-person counter, settings to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | imports  photo files already imported from the faces folder | Statement / continuation | Contributes imports photo files already imported from the faces folder to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | The worker writes: unknown faces become "Person N" (auto), and samples are | Statement / continuation | Contributes The worker writes: unknown faces become "Person N" (auto), and samples are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | added while Face Names runs. The API writes: rename, merge, delete, settings. | Statement / continuation | Contributes added while Face Names runs. The API writes: rename, merge, delete, settings. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | Both re-read when ``version()`` changes. Standard library only: the API | Statement / continuation | Contributes Both re-read when ``version()`` changes. Standard library only: the API to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | process imports this module, never the worker's image stack. | Statement / continuation | Contributes process imports this module, never the worker's image stack. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import sqlite3 | Python import | import sqlite3 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import unicodedata | Python import | import unicodedata | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from contextlib import contextmanager | Python import | from contextlib import contextmanager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from typing import Any, Iterator, Optional | Python import | from typing import Any, Iterator, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | AUTO_PREFIX = "Person" | Assignment / annotation | Updates AUTO_PREFIX from 'Person'. | Evaluated in module / file scope; state changes may affect later calls. | AUTO_PREFIX |
| 24 | MAX_NAME = 40 | Assignment / annotation | Updates MAX_NAME from 40. | Evaluated in module / file scope; state changes may affect later calls. | MAX_NAME |
| 25 | SCHEMA = """ | Assignment / annotation | Updates SCHEMA from "\\nCREATE TABLE IF NOT EXISTS people (\\n id INTEGER PRIMARY KEY,\\n name TEXT NOT NULL UNIQUE COLLATE NOCASE,\\n auto INTEGER NOT NULL DEFAULT 0,\\n created_at RE…. | Evaluated in module / file scope; state changes may affect later calls. | SCHEMA |
| 26 | CREATE TABLE IF NOT EXISTS people ( | Statement / continuation | Contributes CREATE TABLE IF NOT EXISTS people ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | id INTEGER PRIMARY KEY, | Statement / continuation | Contributes id INTEGER PRIMARY KEY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | name TEXT NOT NULL UNIQUE COLLATE NOCASE, | Statement / continuation | Contributes name TEXT NOT NULL UNIQUE COLLATE NOCASE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | auto INTEGER NOT NULL DEFAULT 0, | Statement / continuation | Contributes auto INTEGER NOT NULL DEFAULT 0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | created_at REAL NOT NULL, | Statement / continuation | Contributes created_at REAL NOT NULL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | updated_at REAL NOT NULL, | Statement / continuation | Contributes updated_at REAL NOT NULL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | last_seen REAL, | Statement / continuation | Contributes last_seen REAL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | seen_count INTEGER NOT NULL DEFAULT 0 | Statement / continuation | Contributes seen_count INTEGER NOT NULL DEFAULT 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | CREATE TABLE IF NOT EXISTS samples ( | Statement / continuation | Contributes CREATE TABLE IF NOT EXISTS samples ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | id INTEGER PRIMARY KEY, | Statement / continuation | Contributes id INTEGER PRIMARY KEY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | person_id INTEGER NOT NULL REFERENCES people(id) ON DELETE CASCADE, | Statement / continuation | Contributes person_id INTEGER NOT NULL REFERENCES people(id) ON DELETE CASCADE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | embedding BLOB NOT NULL, | Statement / continuation | Contributes embedding BLOB NOT NULL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | thumbnail BLOB, | Statement / continuation | Contributes thumbnail BLOB, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | source TEXT NOT NULL DEFAULT 'auto', | Statement / continuation | Contributes source TEXT NOT NULL DEFAULT 'auto', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | created_at REAL NOT NULL | Statement / continuation | Contributes created_at REAL NOT NULL to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | CREATE INDEX IF NOT EXISTS samples_person ON samples(person_id); | Statement / continuation | Contributes CREATE INDEX IF NOT EXISTS samples_person ON samples(person_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL); | Statement / continuation | Contributes CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | CREATE TABLE IF NOT EXISTS imports (key TEXT PRIMARY KEY, imported_at REAL NOT NULL); | Statement / continuation | Contributes CREATE TABLE IF NOT EXISTS imports (key TEXT PRIMARY KEY, imported_at REAL NOT NULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | class FaceDbError(ValueError): | Class definition | Binds FaceDbError with bases ValueError. | Class body is evaluated when the definition is reached. | FaceDbError |
| 50 | """A request the database refuses (bad name, duplicate, unknown id).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def __init__(self, message: str, code: str = "invalid") -&gt; None: | Function definition | Binds __init__ with arguments self, message: str, code: str='invalid' . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 53 | super().__init__(message) | Function or method call | Applies super().__init__ to message. | Runs when FaceDbError.__init__ reaches the expression. | super().__init__ |
| 54 | self.code = code  # "invalid" \| "duplicate" \| "not_found" | Assignment / annotation | Updates self.code from code. | Evaluated in FaceDbError.__init__; state changes may affect later calls. | self.code |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def clean_name(name: str) -&gt; str: | Function definition | Binds clean_name with arguments name: str . | Defines the callable during module or class initialization; body runs on invocation. | clean_name |
| 58 | text = " ".join(str(name).split()) | Assignment / annotation | Updates text from ' '.join(str(name).split()). | Evaluated in clean_name; state changes may affect later calls. | text |
| 59 | if not text: | Conditional | Checks not text. | Only the matching branch executes in clean_name. | Branch body |
| 60 | raise FaceDbError("The name is empty") | Exception | Raises FaceDbError('The name is empty'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 61 | if len(text) &gt; MAX_NAME: | Conditional | Checks len(text) &gt; MAX_NAME. | Only the matching branch executes in clean_name. | Branch body |
| 62 | raise FaceDbError(f"The name is longer than {MAX_NAME} characters") | Exception | Raises FaceDbError(f'The name is longer than {MAX_NAME} characters'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 63 | if any(unicodedata.category(c).startswith("C") for c in text) or "/" in text or "\\\\" in text: | Conditional | Checks any((unicodedata.category(c).startswith('C') for c in text)) or '/' in text or '\\\\' in text. | Only the matching branch executes in clean_name. | Branch body |
| 64 | raise FaceDbError("The name contains a control character or a slash") | Exception | Raises FaceDbError('The name contains a control character or a slash'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 65 | return text | Return | Exits with text. | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | class FaceDb: | Class definition | Binds FaceDb with bases object. | Class body is evaluated when the definition is reached. | FaceDb |
| 69 | def __init__(self, path: str \| Path) -&gt; None: | Function definition | Binds __init__ with arguments self, path: str \| Path . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 70 | self.path = Path(path).expanduser() | Assignment / annotation | Updates self.path from Path(path).expanduser(). | Evaluated in FaceDb.__init__; state changes may affect later calls. | self.path |
| 71 | self.path.parent.mkdir(parents=True, exist_ok=True) | Function or method call | Applies self.path.parent.mkdir to the configured arguments. | Runs when FaceDb.__init__ reaches the expression. | self.path.parent.mkdir |
| 72 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 73 | db.executescript(SCHEMA) | Function or method call | Applies db.executescript to SCHEMA. | Runs when FaceDb.__init__ reaches the expression. | db.executescript |
| 74 | db.execute("INSERT OR IGNORE INTO meta VALUES ('version', '0'), ('next_auto', '1'), ('auto_save', '1')") | Function or method call | Applies db.execute to "INSERT OR IGNORE INTO meta VALUES ('version', '0'), ('next_auto', '1'), ('auto_save', '1')". | Runs when FaceDb.__init__ reaches the expression. | db.execute |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | @contextmanager | Statement / continuation | Contributes @contextmanager to the surrounding expression, declaration or configuration. | Interpreted in FaceDb; effects depend on adjacent lines. | Enclosing construct |
| 77 | def _db(self) -&gt; Iterator[sqlite3.Connection]: | Function definition | Binds _db with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _db |
| 78 | """One connection per operation (API threads and the worker process share the file).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 79 | db = sqlite3.connect(self.path, timeout=10) | Assignment / annotation | Updates db from sqlite3.connect(self.path, timeout=10). | Evaluated in FaceDb._db; state changes may affect later calls. | db |
| 80 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FaceDb._db; effects depend on adjacent lines. | Enclosing construct |
| 81 | db.row_factory = sqlite3.Row | Assignment / annotation | Updates db.row_factory from sqlite3.Row. | Evaluated in FaceDb._db; state changes may affect later calls. | db.row_factory |
| 82 | db.execute("PRAGMA foreign_keys = ON") | Function or method call | Applies db.execute to 'PRAGMA foreign_keys = ON'. | Runs when FaceDb._db reaches the expression. | db.execute |
| 83 | db.execute("PRAGMA journal_mode = WAL") | Function or method call | Applies db.execute to 'PRAGMA journal_mode = WAL'. | Runs when FaceDb._db reaches the expression. | db.execute |
| 84 | with db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 85 | yield db | Statement / continuation | Contributes yield db to the surrounding expression, declaration or configuration. | Interpreted in FaceDb._db; effects depend on adjacent lines. | Enclosing construct |
| 86 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in FaceDb._db; effects depend on adjacent lines. | Enclosing construct |
| 87 | db.close() | Function or method call | Applies db.close to the configured arguments. | Runs when FaceDb._db reaches the expression. | db.close |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in FaceDb; effects depend on adjacent lines. | Enclosing construct |
| 90 | def _meta(db: sqlite3.Connection, key: str) -&gt; str: | Function definition | Binds _meta with arguments db: sqlite3.Connection, key: str . | Defines the callable during module or class initialization; body runs on invocation. | _meta |
| 91 | row = db.execute("SELECT value FROM meta WHERE key = ?", (key,)).fetchone() | Assignment / annotation | Updates row from db.execute('SELECT value FROM meta WHERE key = ?', (key,)).fetchone(). | Evaluated in FaceDb._meta; state changes may affect later calls. | row |
| 92 | return row["value"] if row else "" | Return | Exits with row['value'] if row else ''. | Control and any result return to the caller. | Caller |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in FaceDb; effects depend on adjacent lines. | Enclosing construct |
| 95 | def _bump(db: sqlite3.Connection) -&gt; None: | Function definition | Binds _bump with arguments db: sqlite3.Connection . | Defines the callable during module or class initialization; body runs on invocation. | _bump |
| 96 | db.execute("UPDATE meta SET value = CAST(value AS INTEGER) + 1 WHERE key = 'version'") | Function or method call | Applies db.execute to "UPDATE meta SET value = CAST(value AS INTEGER) + 1 WHERE key = 'version'". | Runs when FaceDb._bump reaches the expression. | db.execute |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | # ---- reads ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | def version(self) -&gt; int: | Function definition | Binds version with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | version |
| 101 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 102 | return int(self._meta(db, "version") or 0) | Return | Exits with int(self._meta(db, 'version') or 0). | Control and any result return to the caller. | Caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def auto_save(self) -&gt; bool: | Function definition | Binds auto_save with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | auto_save |
| 105 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 106 | return self._meta(db, "auto_save") == "1" | Return | Exits with self._meta(db, 'auto_save') == '1'. | Control and any result return to the caller. | Caller |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def count(self) -&gt; int: | Function definition | Binds count with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | count |
| 109 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 110 | return int(db.execute("SELECT COUNT(*) FROM people").fetchone()[0]) | Return | Exits with int(db.execute('SELECT COUNT(*) FROM people').fetchone()[0]). | Control and any result return to the caller. | Caller |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def people(self) -&gt; list[dict[str, Any]]: | Function definition | Binds people with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | people |
| 113 | """Every person with their sample ids (newest last seen first).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 114 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 115 | people = [dict(r) for r in db.execute("SELECT * FROM people ORDER BY last_seen IS NULL, last_seen DESC, id DESC")] | Assignment / annotation | Updates people from [dict(r) for r in db.execute('SELECT * FROM people ORDER BY last_seen IS NULL, last_seen DESC, id DESC')]. | Evaluated in FaceDb.people; state changes may affect later calls. | people |
| 116 | samples: dict[int, list[dict[str, Any]]] = {} | Assignment / annotation | Updates samples from {}. | Evaluated in FaceDb.people; state changes may affect later calls. | samples |
| 117 | for r in db.execute("SELECT id, person_id, source, created_at FROM samples ORDER BY id"): | Iteration | Binds r for members of db.execute('SELECT id, person_id, source, created_at FROM samples ORDER BY id'). | Repeats the enclosed operations in FaceDb.people. | Loop body |
| 118 | samples.setdefault(r["person_id"], []).append({"id": r["id"], "source": r["source"], "created_at": r["created_at"]}) | Function or method call | Applies samples.setdefault(r['person_id'], []).append to {'id': r['id'], 'source': r['source'], 'created_at': r['created_at']}. | Runs when FaceDb.people reaches the expression. | samples.setdefault(r['person_id'], []).append |
| 119 | for p in people: | Iteration | Binds p for members of people. | Repeats the enclosed operations in FaceDb.people. | Loop body |
| 120 | p["auto"] = bool(p["auto"]) | Assignment / annotation | Updates p['auto'] from bool(p['auto']). | Evaluated in FaceDb.people; state changes may affect later calls. | p['auto'] |
| 121 | p["samples"] = samples.get(p["id"], []) | Assignment / annotation | Updates p['samples'] from samples.get(p['id'], []). | Evaluated in FaceDb.people; state changes may affect later calls. | p['samples'] |
| 122 | return people | Return | Exits with people. | Control and any result return to the caller. | Caller |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def person(self, person_id: int) -&gt; dict[str, Any]: | Function definition | Binds person with arguments self, person_id: int . | Defines the callable during module or class initialization; body runs on invocation. | person |
| 125 | for p in self.people(): | Iteration | Binds p for members of self.people(). | Repeats the enclosed operations in FaceDb.person. | Loop body |
| 126 | if p["id"] == person_id: | Conditional | Checks p['id'] == person_id. | Only the matching branch executes in FaceDb.person. | Branch body |
| 127 | return p | Return | Exits with p. | Control and any result return to the caller. | Caller |
| 128 | raise FaceDbError(f"No person {person_id}", "not_found") | Exception | Raises FaceDbError(f'No person {person_id}', 'not_found'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | def gallery(self) -&gt; list[tuple[int, str, bytes]]: | Function definition | Binds gallery with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | gallery |
| 131 | """(person id, name, embedding) of every sample, for matching.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 132 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 133 | return [(r["person_id"], r["name"], r["embedding"]) for r in | Return | Exits with [(r['person_id'], r['name'], r['embedding']) for r in db.execute('SELECT s.person_id, p.name, s.embedding FROM samples s JOIN people p ON p.id =…. | Control and any result return to the caller. | Caller |
| 134 | db.execute("SELECT s.person_id, p.name, s.embedding FROM samples s JOIN people p ON p.id = s.person_id ORDER BY s.id")] | Function or method call | Applies db.execute to 'SELECT s.person_id, p.name, s.embedding FROM samples s JOIN people p ON p.id = s.person_id ORDER BY s.id'. | Runs when FaceDb.gallery reaches the expression. | db.execute |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | def thumbnail(self, sample_id: int) -&gt; Optional[bytes]: | Function definition | Binds thumbnail with arguments self, sample_id: int . | Defines the callable during module or class initialization; body runs on invocation. | thumbnail |
| 137 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 138 | row = db.execute("SELECT thumbnail FROM samples WHERE id = ?", (sample_id,)).fetchone() | Assignment / annotation | Updates row from db.execute('SELECT thumbnail FROM samples WHERE id = ?', (sample_id,)).fetchone(). | Evaluated in FaceDb.thumbnail; state changes may affect later calls. | row |
| 139 | return row["thumbnail"] if row else None | Return | Exits with row['thumbnail'] if row else None. | Control and any result return to the caller. | Caller |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | def sample_count(self, person_id: int) -&gt; int: | Function definition | Binds sample_count with arguments self, person_id: int . | Defines the callable during module or class initialization; body runs on invocation. | sample_count |
| 142 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 143 | return int(db.execute("SELECT COUNT(*) FROM samples WHERE person_id = ?", (person_id,)).fetchone()[0]) | Return | Exits with int(db.execute('SELECT COUNT(*) FROM samples WHERE person_id = ?', (person_id,)).fetchone()[0]). | Control and any result return to the caller. | Caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | def imported(self, key: str) -&gt; bool: | Function definition | Binds imported with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | imported |
| 146 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 147 | return db.execute("SELECT 1 FROM imports WHERE key = ?", (key,)).fetchone() is not None | Return | Exits with db.execute('SELECT 1 FROM imports WHERE key = ?', (key,)).fetchone() is not None. | Control and any result return to the caller. | Caller |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | # ---- worker writes ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | def add_auto_person(self, samples: list[tuple[bytes, Optional[bytes]]]) -&gt; tuple[int, str]: | Function definition | Binds add_auto_person with arguments self, samples: list[tuple[bytes, Optional[bytes]]] . | Defines the callable during module or class initialization; body runs on invocation. | add_auto_person |
| 152 | """A new unknown person: the next free "Person N" with these samples.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 153 | now = time.time() | Assignment / annotation | Updates now from time.time(). | Evaluated in FaceDb.add_auto_person; state changes may affect later calls. | now |
| 154 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 155 | n = int(self._meta(db, "next_auto") or 1) | Assignment / annotation | Updates n from int(self._meta(db, 'next_auto') or 1). | Evaluated in FaceDb.add_auto_person; state changes may affect later calls. | n |
| 156 | while db.execute("SELECT 1 FROM people WHERE name = ?", (f"{AUTO_PREFIX} {n}",)).fetchone(): | Conditional loop | Repeats while db.execute('SELECT 1 FROM people WHERE name = ?', (f'{AUTO_PREFIX} {n}',)).fetchone() is true. | Runs until the guard changes or control exits. | Loop body |
| 157 | n += 1 | Assignment / annotation | Updates n from 1. | Evaluated in FaceDb.add_auto_person; state changes may affect later calls. | n |
| 158 | name = f"{AUTO_PREFIX} {n}" | Assignment / annotation | Updates name from f'{AUTO_PREFIX} {n}'. | Evaluated in FaceDb.add_auto_person; state changes may affect later calls. | name |
| 159 | cur = db.execute("INSERT INTO people (name, auto, created_at, updated_at, last_seen, seen_count) VALUES (?, 1, ?, ?, ?, 1)", | Assignment / annotation | Updates cur from db.execute('INSERT INTO people (name, auto, created_at, updated_at, last_seen, seen_count) VALUES (?, 1, ?, ?, ?, 1)', (name, now, now, now)). | Evaluated in FaceDb.add_auto_person; state changes may affect later calls. | cur |
| 160 | (name, now, now, now)) | Statement / continuation | Contributes (name, now, now, now)) to the surrounding expression, declaration or configuration. | Interpreted in FaceDb.add_auto_person; effects depend on adjacent lines. | Enclosing construct |
| 161 | pid = int(cur.lastrowid or 0) | Assignment / annotation | Updates pid from int(cur.lastrowid or 0). | Evaluated in FaceDb.add_auto_person; state changes may affect later calls. | pid |
| 162 | db.executemany("INSERT INTO samples (person_id, embedding, thumbnail, source, created_at) VALUES (?, ?, ?, 'auto', ?)", | Function or method call | Applies db.executemany to "INSERT INTO samples (person_id, embedding, thumbnail, source, created_at) VALUES (?, ?, ?, 'auto', ?)", [(pid, emb, thumb, now) for emb, thumb …. | Runs when FaceDb.add_auto_person reaches the expression. | db.executemany |
| 163 | [(pid, emb, thumb, now) for emb, thumb in samples]) | Statement / continuation | Contributes [(pid, emb, thumb, now) for emb, thumb in samples]) to the surrounding expression, declaration or configuration. | Interpreted in FaceDb.add_auto_person; effects depend on adjacent lines. | Enclosing construct |
| 164 | db.execute("UPDATE meta SET value = ? WHERE key = 'next_auto'", (str(n + 1),)) | Function or method call | Applies db.execute to "UPDATE meta SET value = ? WHERE key = 'next_auto'", (str(n + 1),). | Runs when FaceDb.add_auto_person reaches the expression. | db.execute |
| 165 | self._bump(db) | Function or method call | Applies self._bump to db. | Runs when FaceDb.add_auto_person reaches the expression. | self._bump |
| 166 | return pid, name | Return | Exits with (pid, name). | Control and any result return to the caller. | Caller |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | def person_named(self, name: str) -&gt; int: | Function definition | Binds person_named with arguments self, name: str . | Defines the callable during module or class initialization; body runs on invocation. | person_named |
| 169 | """The id of the person with this name, created (not auto) when missing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 170 | name = clean_name(name) | Assignment / annotation | Updates name from clean_name(name). | Evaluated in FaceDb.person_named; state changes may affect later calls. | name |
| 171 | now = time.time() | Assignment / annotation | Updates now from time.time(). | Evaluated in FaceDb.person_named; state changes may affect later calls. | now |
| 172 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 173 | row = db.execute("SELECT id FROM people WHERE name = ?", (name,)).fetchone() | Assignment / annotation | Updates row from db.execute('SELECT id FROM people WHERE name = ?', (name,)).fetchone(). | Evaluated in FaceDb.person_named; state changes may affect later calls. | row |
| 174 | if row: | Conditional | Checks row. | Only the matching branch executes in FaceDb.person_named. | Branch body |
| 175 | return int(row["id"]) | Return | Exits with int(row['id']). | Control and any result return to the caller. | Caller |
| 176 | cur = db.execute("INSERT INTO people (name, auto, created_at, updated_at) VALUES (?, 0, ?, ?)", (name, now, now)) | Assignment / annotation | Updates cur from db.execute('INSERT INTO people (name, auto, created_at, updated_at) VALUES (?, 0, ?, ?)', (name, now, now)). | Evaluated in FaceDb.person_named; state changes may affect later calls. | cur |
| 177 | self._bump(db) | Function or method call | Applies self._bump to db. | Runs when FaceDb.person_named reaches the expression. | self._bump |
| 178 | return int(cur.lastrowid or 0) | Return | Exits with int(cur.lastrowid or 0). | Control and any result return to the caller. | Caller |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def add_sample(self, person_id: int, embedding: bytes, thumbnail: Optional[bytes], source: str = "auto") -&gt; int: | Function definition | Binds add_sample with arguments self, person_id: int, embedding: bytes, thumbnail: Optional[bytes], source: str='auto' . | Defines the callable during module or class initialization; body runs on invocation. | add_sample |
| 181 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 182 | if not db.execute("SELECT 1 FROM people WHERE id = ?", (person_id,)).fetchone(): | Conditional | Checks not db.execute('SELECT 1 FROM people WHERE id = ?', (person_id,)).fetchone(). | Only the matching branch executes in FaceDb.add_sample. | Branch body |
| 183 | raise FaceDbError(f"No person {person_id}", "not_found") | Exception | Raises FaceDbError(f'No person {person_id}', 'not_found'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 184 | cur = db.execute("INSERT INTO samples (person_id, embedding, thumbnail, source, created_at) VALUES (?, ?, ?, ?, ?)", | Assignment / annotation | Updates cur from db.execute('INSERT INTO samples (person_id, embedding, thumbnail, source, created_at) VALUES (?, ?, ?, ?, ?)', (person_id, embedding, thumbnail, source, time.t…. | Evaluated in FaceDb.add_sample; state changes may affect later calls. | cur |
| 185 | (person_id, embedding, thumbnail, source, time.time())) | Function or method call | Applies time.time to the configured arguments. | Runs when FaceDb.add_sample reaches the expression. | time.time |
| 186 | self._bump(db) | Function or method call | Applies self._bump to db. | Runs when FaceDb.add_sample reaches the expression. | self._bump |
| 187 | return int(cur.lastrowid or 0) | Return | Exits with int(cur.lastrowid or 0). | Control and any result return to the caller. | Caller |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | def seen(self, person_id: int, when: Optional[float] = None) -&gt; None: | Function definition | Binds seen with arguments self, person_id: int, when: Optional[float]=None . | Defines the callable during module or class initialization; body runs on invocation. | seen |
| 190 | """Last seen / seen count (no version bump: names and samples are unchanged).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 191 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 192 | db.execute("UPDATE people SET last_seen = ?, seen_count = seen_count + 1 WHERE id = ?", (when or time.time(), person_id)) | Function or method call | Applies db.execute to 'UPDATE people SET last_seen = ?, seen_count = seen_count + 1 WHERE id = ?', (when or time.time(), person_id). | Runs when FaceDb.seen reaches the expression. | db.execute |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | def mark_imported(self, key: str) -&gt; None: | Function definition | Binds mark_imported with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | mark_imported |
| 195 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 196 | db.execute("INSERT OR REPLACE INTO imports VALUES (?, ?)", (key, time.time())) | Function or method call | Applies db.execute to 'INSERT OR REPLACE INTO imports VALUES (?, ?)', (key, time.time()). | Runs when FaceDb.mark_imported reaches the expression. | db.execute |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | # ---- API writes -------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | def rename(self, person_id: int, name: str) -&gt; dict[str, Any]: | Function definition | Binds rename with arguments self, person_id: int, name: str . | Defines the callable during module or class initialization; body runs on invocation. | rename |
| 201 | name = clean_name(name) | Assignment / annotation | Updates name from clean_name(name). | Evaluated in FaceDb.rename; state changes may affect later calls. | name |
| 202 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 203 | if not db.execute("SELECT 1 FROM people WHERE id = ?", (person_id,)).fetchone(): | Conditional | Checks not db.execute('SELECT 1 FROM people WHERE id = ?', (person_id,)).fetchone(). | Only the matching branch executes in FaceDb.rename. | Branch body |
| 204 | raise FaceDbError(f"No person {person_id}", "not_found") | Exception | Raises FaceDbError(f'No person {person_id}', 'not_found'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 205 | other = db.execute("SELECT id, name FROM people WHERE name = ? AND id != ?", (name, person_id)).fetchone() | Assignment / annotation | Updates other from db.execute('SELECT id, name FROM people WHERE name = ? AND id != ?', (name, person_id)).fetchone(). | Evaluated in FaceDb.rename; state changes may affect later calls. | other |
| 206 | if other: | Conditional | Checks other. | Only the matching branch executes in FaceDb.rename. | Branch body |
| 207 | raise FaceDbError(f"{other['name']} already exists: merge the two instead", "duplicate") | Exception | Raises FaceDbError(f'{other['name']} already exists: merge the two instead', 'duplicate'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 208 | db.execute("UPDATE people SET name = ?, auto = 0, updated_at = ? WHERE id = ?", (name, time.time(), person_id)) | Function or method call | Applies db.execute to 'UPDATE people SET name = ?, auto = 0, updated_at = ? WHERE id = ?', (name, time.time(), person_id). | Runs when FaceDb.rename reaches the expression. | db.execute |
| 209 | self._bump(db) | Function or method call | Applies self._bump to db. | Runs when FaceDb.rename reaches the expression. | self._bump |
| 210 | return self.person(person_id) | Return | Exits with self.person(person_id). | Control and any result return to the caller. | Caller |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | def merge(self, source_id: int, target_id: int) -&gt; dict[str, Any]: | Function definition | Binds merge with arguments self, source_id: int, target_id: int . | Defines the callable during module or class initialization; body runs on invocation. | merge |
| 213 | """Moves every sample of ``source_id`` to ``target_id`` and deletes the source person.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 214 | if source_id == target_id: | Conditional | Checks source_id == target_id. | Only the matching branch executes in FaceDb.merge. | Branch body |
| 215 | raise FaceDbError("A person cannot be merged into themselves") | Exception | Raises FaceDbError('A person cannot be merged into themselves'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 216 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 217 | rows = {r["id"]: r for r in db.execute("SELECT * FROM people WHERE id IN (?, ?)", (source_id, target_id))} | Assignment / annotation | Updates rows from {r['id']: r for r in db.execute('SELECT * FROM people WHERE id IN (?, ?)', (source_id, target_id))}. | Evaluated in FaceDb.merge; state changes may affect later calls. | rows |
| 218 | for pid in (source_id, target_id): | Iteration | Binds pid for members of (source_id, target_id). | Repeats the enclosed operations in FaceDb.merge. | Loop body |
| 219 | if pid not in rows: | Conditional | Checks pid not in rows. | Only the matching branch executes in FaceDb.merge. | Branch body |
| 220 | raise FaceDbError(f"No person {pid}", "not_found") | Exception | Raises FaceDbError(f'No person {pid}', 'not_found'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 221 | src, dst = rows[source_id], rows[target_id] | Assignment / annotation | Updates (src, dst) from (rows[source_id], rows[target_id]). | Evaluated in FaceDb.merge; state changes may affect later calls. | (src, dst) |
| 222 | last = max(x for x in (src["last_seen"], dst["last_seen"], 0.0) if x is not None) | Assignment / annotation | Updates last from max((x for x in (src['last_seen'], dst['last_seen'], 0.0) if x is not None)). | Evaluated in FaceDb.merge; state changes may affect later calls. | last |
| 223 | db.execute("UPDATE samples SET person_id = ? WHERE person_id = ?", (target_id, source_id)) | Function or method call | Applies db.execute to 'UPDATE samples SET person_id = ? WHERE person_id = ?', (target_id, source_id). | Runs when FaceDb.merge reaches the expression. | db.execute |
| 224 | db.execute("UPDATE people SET seen_count = seen_count + ?, last_seen = ?, updated_at = ? WHERE id = ?", | Function or method call | Applies db.execute to 'UPDATE people SET seen_count = seen_count + ?, last_seen = ?, updated_at = ? WHERE id = ?', (src['seen_count'], last or None, time.time(), targ…. | Runs when FaceDb.merge reaches the expression. | db.execute |
| 225 | (src["seen_count"], last or None, time.time(), target_id)) | Function or method call | Applies time.time to the configured arguments. | Runs when FaceDb.merge reaches the expression. | time.time |
| 226 | db.execute("DELETE FROM people WHERE id = ?", (source_id,)) | Function or method call | Applies db.execute to 'DELETE FROM people WHERE id = ?', (source_id,). | Runs when FaceDb.merge reaches the expression. | db.execute |
| 227 | self._bump(db) | Function or method call | Applies self._bump to db. | Runs when FaceDb.merge reaches the expression. | self._bump |
| 228 | return self.person(target_id) | Return | Exits with self.person(target_id). | Control and any result return to the caller. | Caller |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | def delete_person(self, person_id: int) -&gt; None: | Function definition | Binds delete_person with arguments self, person_id: int . | Defines the callable during module or class initialization; body runs on invocation. | delete_person |
| 231 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 232 | if db.execute("DELETE FROM people WHERE id = ?", (person_id,)).rowcount == 0: | Conditional | Checks db.execute('DELETE FROM people WHERE id = ?', (person_id,)).rowcount == 0. | Only the matching branch executes in FaceDb.delete_person. | Branch body |
| 233 | raise FaceDbError(f"No person {person_id}", "not_found") | Exception | Raises FaceDbError(f'No person {person_id}', 'not_found'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 234 | self._bump(db) | Function or method call | Applies self._bump to db. | Runs when FaceDb.delete_person reaches the expression. | self._bump |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | def delete_sample(self, sample_id: int) -&gt; Optional[int]: | Function definition | Binds delete_sample with arguments self, sample_id: int . | Defines the callable during module or class initialization; body runs on invocation. | delete_sample |
| 237 | """Deletes one sample; a person left without samples is deleted too. Returns the person id kept, if any.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 238 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 239 | row = db.execute("SELECT person_id FROM samples WHERE id = ?", (sample_id,)).fetchone() | Assignment / annotation | Updates row from db.execute('SELECT person_id FROM samples WHERE id = ?', (sample_id,)).fetchone(). | Evaluated in FaceDb.delete_sample; state changes may affect later calls. | row |
| 240 | if not row: | Conditional | Checks not row. | Only the matching branch executes in FaceDb.delete_sample. | Branch body |
| 241 | raise FaceDbError(f"No sample {sample_id}", "not_found") | Exception | Raises FaceDbError(f'No sample {sample_id}', 'not_found'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 242 | pid = int(row["person_id"]) | Assignment / annotation | Updates pid from int(row['person_id']). | Evaluated in FaceDb.delete_sample; state changes may affect later calls. | pid |
| 243 | db.execute("DELETE FROM samples WHERE id = ?", (sample_id,)) | Function or method call | Applies db.execute to 'DELETE FROM samples WHERE id = ?', (sample_id,). | Runs when FaceDb.delete_sample reaches the expression. | db.execute |
| 244 | left = db.execute("SELECT COUNT(*) FROM samples WHERE person_id = ?", (pid,)).fetchone()[0] | Assignment / annotation | Updates left from db.execute('SELECT COUNT(*) FROM samples WHERE person_id = ?', (pid,)).fetchone()[0]. | Evaluated in FaceDb.delete_sample; state changes may affect later calls. | left |
| 245 | if not left: | Conditional | Checks not left. | Only the matching branch executes in FaceDb.delete_sample. | Branch body |
| 246 | db.execute("DELETE FROM people WHERE id = ?", (pid,)) | Function or method call | Applies db.execute to 'DELETE FROM people WHERE id = ?', (pid,). | Runs when FaceDb.delete_sample reaches the expression. | db.execute |
| 247 | self._bump(db) | Function or method call | Applies self._bump to db. | Runs when FaceDb.delete_sample reaches the expression. | self._bump |
| 248 | return pid if left else None | Return | Exits with pid if left else None. | Control and any result return to the caller. | Caller |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | def set_auto_save(self, on: bool) -&gt; None: | Function definition | Binds set_auto_save with arguments self, on: bool . | Defines the callable during module or class initialization; body runs on invocation. | set_auto_save |
| 251 | with self._db() as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 252 | db.execute("UPDATE meta SET value = ? WHERE key = 'auto_save'", ("1" if on else "0",)) | Function or method call | Applies db.execute to "UPDATE meta SET value = ? WHERE key = 'auto_save'", ('1' if on else '0',). | Runs when FaceDb.set_auto_save reaches the expression. | db.execute |
| 253 | self._bump(db) | Function or method call | Applies self._bump to db. | Runs when FaceDb.set_auto_save reaches the expression. | self._bump |

<a id="f-6a2e0f490b1551"></a>

#### 10.376 Booster_T2/dashboard/backend/perception_worker/functions.py

- Package and format — · python · dashboard Python service. 538 lines.
- Role The perception functions the worker runs, one class each..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/perception_worker/face_db.py](#f-c5b25afecdaaf7).
- Referenced by [Booster_T2/dashboard/backend/perception_worker/__main__.py](#f-a6d0878ecd76cd), [Booster_T2/dashboard/backend/tests/test_faces.py](part_046.md#f-ca7c0f7e2297ba), [Booster_T2/dashboard/backend/tests/test_perception_runtime.py](part_047.md#f-324632eb29fb07).
- Definitions find_model L69, decode L86, to_bgr L105, to_metres L122, jpeg L133, colorize_depth L143, box L153, Detections L160, _iou L177, IouTracker L186, Poses L213, Enroller L235, Faces L264, Obstacles L403, Engine L455, __init__ L161, run L168, __init__ L189, update L194, __init__ L214, run L222, __init__ L239, observe L243, __init__ L273, _detect L297, _embed L303, _reload L310, _import_folder L329, people L351, run L356, __init__ L412, run L415, __init__ L458, configure L463, process L503.

**Original source with line numbers**

```python
    1  """The perception functions the worker runs, one class each.
    2  
    3  Only the functions switched on are loaded: a model is created when its
    4  function is enabled and dropped when it is disabled (Engine.configure).
    5  
    6      detections  YOLO object detection (ultralytics, yolov8n.pt)         colour frame
    7      faces       YuNet face detection + SFace recognition (OpenCV DNN)   colour frame
    8                  names come from the known-people database (face_db); unknown faces are saved as "Person N"
    9      poses       YOLO pose estimation (yolov8n-pose.pt) + IoU track ids  colour frame
   10      obstacles   obstacles from the depth image (no model)               depth frame
   11  
   12  Coordinates are pixels of the frame as received; the JPEG sent back may be
   13  smaller (MAX_JPEG_WIDTH) but keeps the aspect ratio.
   14  """
   15  
   16  from __future__ import annotations
   17  
   18  import base64
   19  import gc
   20  import time
   21  from pathlib import Path
   22  from typing import Any, Optional
   23  
   24  import cv2
   25  import numpy as np
   26  
   27  FUNCTIONS = ("detections", "faces", "poses", "obstacles")
   28  MODEL_FILES = {
   29      "detections": ("yolov8n.pt",),
   30      "faces": ("face_detection_yunet_2023mar.onnx", "face_recognition_sface_2021dec.onnx"),
   31      "poses": ("yolov8n-pose.pt",),
   32      "obstacles": (),
   33  }
   34  # Frames sent back are at most this wide (boxes stay in frame pixels).
   35  MAX_JPEG_WIDTH = 1280
   36  JPEG_QUALITY = 80
   37  
   38  # Obstacle zones (metres) and depth range drawn / analysed; the backend sends its own (``zones``).
   39  ZONES = {"warning_m": 1.0, "caution_m": 2.0, "min_m": 0.2, "max_m": 5.0}
   40  # Pixels nearer than this can form an obstacle.
   41  OBSTACLE_RANGE_M = 3.0
   42  # A depth step larger than this between neighbouring (downscaled) pixels separates two surfaces.
   43  DEPTH_EDGE_M = 0.12
   44  # Analysis width of the depth image (downscaled by striding).
   45  DEPTH_WORK_WIDTH = 160
   46  
   47  # Cosine similarity (SFace) at or above which a face is a known person. OpenCV suggests 0.363,
   48  # but different people scored 0.39-0.48 on the robot's camera images (2026-10-07), so a wrong
   49  # merge was common; a stricter threshold may split one person in two, which the Face
   50  # Recognition tab can merge. The backend may send its own (``face_match``).
   51  FACE_MATCH = 0.55
   52  FACE_SCORE = 0.7
   53  MAX_THUMBS = 8
   54  # Saving faces: only clear faces (detection score, size in pixels) are saved.
   55  ENROLL_SCORE = 0.85
   56  ENROLL_MIN_PX = 60
   57  # A known person gets another sample only for a confident but not identical match
   58  # (AUGMENT_MIN <= similarity < AUGMENT_MAX), at most every AUGMENT_EVERY_S: a doubtful
   59  # match must never become a sample (it would make the person match everyone).
   60  AUGMENT_MIN = 0.65
   61  AUGMENT_MAX = 0.9
   62  AUGMENT_EVERY_S = 20.0
   63  MAX_SAMPLES = 8
   64  SEEN_EVERY_S = 2.0
   65  # The database is checked for renames / merges / deletes this often.
   66  GALLERY_CHECK_S = 0.5
   67  
   68  
   69  def find_model(name: str, dirs: list[str]) -> Path:
   70      for d in dirs:
   71          p = Path(d).expanduser() / name
   72          if p.is_file():
   73              return p
   74      raise FileNotFoundError(f"{name} not found in {', '.join(dirs) or 'no model folder'}")
   75  
   76  
   77  # ---- frames ----------------------------------------------------------------------------------
   78  
   79  _RAW = {
   80      "rgb8": (np.uint8, 3), "bgr8": (np.uint8, 3), "rgba8": (np.uint8, 4), "bgra8": (np.uint8, 4),
   81      "mono8": (np.uint8, 1), "8uc1": (np.uint8, 1), "16uc1": (np.uint16, 1), "mono16": (np.uint16, 1),
   82      "32fc1": (np.float32, 1),
   83  }
   84  
   85  
   86  def decode(meta: dict[str, Any], data: bytes) -> np.ndarray:
   87      """The frame's pixels: compressed (JPEG / PNG) or raw sensor_msgs/Image bytes."""
   88      if meta.get("media") == "COMPRESSED":
   89          img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_UNCHANGED)
   90          if img is None:
   91              raise ValueError("compressed frame could not be decoded")
   92          return img
   93      enc = str(meta.get("encoding", "")).lower()
   94      if enc not in _RAW:
   95          raise ValueError(f"unsupported encoding {enc}")
   96      dtype, ch = _RAW[enc]
   97      w, h, step = int(meta["width"]), int(meta["height"]), int(meta["step"])
   98      item = np.dtype(dtype).itemsize
   99      rows = np.frombuffer(data, np.uint8, count=h * step).reshape(h, step)[:, : w * ch * item]
  100      dt = np.dtype(dtype).newbyteorder(">" if meta.get("big_endian") else "<")
  101      arr = np.ascontiguousarray(rows).view(dt).reshape((h, w, ch) if ch > 1 else (h, w))
  102      return arr.astype(dtype, copy=False)
  103  
  104  
  105  def to_bgr(img: np.ndarray, meta: dict[str, Any]) -> np.ndarray:
  106      enc = str(meta.get("encoding", "")).lower()
  107      if img.ndim == 2:
  108          if img.dtype != np.uint8:
  109              img = cv2.convertScaleAbs(img, alpha=255.0 / max(1.0, float(img.max())))
  110          return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
  111      if meta.get("media") == "COMPRESSED":
  112          return img[:, :, :3] if img.shape[2] == 4 else img
  113      if enc == "rgb8":
  114          return cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
  115      if enc == "rgba8":
  116          return cv2.cvtColor(img, cv2.COLOR_RGBA2BGR)
  117      if enc == "bgra8":
  118          return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
  119      return img
  120  
  121  
  122  def to_metres(img: np.ndarray) -> np.ndarray:
  123      """Depth in metres: 16-bit images are millimetres, float images metres; 0 / NaN = no depth."""
  124      if img.ndim == 3:
  125          img = img[:, :, 0]
  126      if img.dtype == np.uint16:
  127          return img.astype(np.float32) / 1000.0
  128      d = img.astype(np.float32)
  129      d[~np.isfinite(d)] = 0.0
  130      return d
  131  
  132  
  133  def jpeg(img: np.ndarray) -> bytes:
  134      h, w = img.shape[:2]
  135      if w > MAX_JPEG_WIDTH:
  136          img = cv2.resize(img, (MAX_JPEG_WIDTH, round(h * MAX_JPEG_WIDTH / w)), interpolation=cv2.INTER_AREA)
  137      ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, JPEG_QUALITY])
  138      if not ok:
  139          raise ValueError("JPEG encoding failed")
  140      return buf.tobytes()
  141  
  142  
  143  def colorize_depth(depth: np.ndarray, zones: dict[str, float]) -> np.ndarray:
  144      """Near = red, far = blue (zones min_m..max_m); no depth = black."""
  145      valid = depth > 0
  146      lo, hi = zones["min_m"], zones["max_m"]
  147      norm = np.clip((depth - lo) / (hi - lo), 0.0, 1.0)
  148      img = cv2.applyColorMap(((1.0 - norm) * 255).astype(np.uint8), cv2.COLORMAP_JET)
  149      img[~valid] = 0
  150      return img
  151  
  152  
  153  def box(x1: float, y1: float, x2: float, y2: float) -> dict[str, float]:
  154      return {"x": round(x1, 1), "y": round(y1, 1), "width": round(max(0.0, x2 - x1), 1), "height": round(max(0.0, y2 - y1), 1)}
  155  
  156  
  157  # ---- functions -------------------------------------------------------------------------------
  158  
  159  
  160  class Detections:
  161      def __init__(self, dirs: list[str], conf: float, imgsz: int) -> None:
  162          from ultralytics import YOLO
  163  
  164          self.path = find_model(MODEL_FILES["detections"][0], dirs)
  165          self.model = YOLO(str(self.path))
  166          self.conf, self.imgsz = conf, imgsz
  167  
  168      def run(self, bgr: np.ndarray) -> list[dict[str, Any]]:
  169          r = self.model.predict(bgr, imgsz=self.imgsz, conf=self.conf, verbose=False)[0]
  170          names = r.names
  171          return [
  172              {"label": str(names[int(k)]), "confidence": round(float(c), 3), "box": box(*xyxy)}
  173              for xyxy, c, k in zip(r.boxes.xyxy.tolist(), r.boxes.conf.tolist(), r.boxes.cls.tolist())
  174          ]
  175  
  176  
  177  def _iou(a: dict[str, float], b: dict[str, float]) -> float:
  178      ax2, ay2, bx2, by2 = a["x"] + a["width"], a["y"] + a["height"], b["x"] + b["width"], b["y"] + b["height"]
  179      iw = max(0.0, min(ax2, bx2) - max(a["x"], b["x"]))
  180      ih = max(0.0, min(ay2, by2) - max(a["y"], b["y"]))
  181      inter = iw * ih
  182      union = a["width"] * a["height"] + b["width"] * b["height"] - inter
  183      return inter / union if union > 0 else 0.0
  184  
  185  
  186  class IouTracker:
  187      """Track ids that follow a box from frame to frame (greedy best overlap)."""
  188  
  189      def __init__(self, min_iou: float = 0.3, max_age_s: float = 1.5) -> None:
  190          self.min_iou, self.max_age_s = min_iou, max_age_s
  191          self.tracks: dict[int, tuple[dict[str, float], float]] = {}
  192          self.next_id = 1
  193  
  194      def update(self, boxes: list[dict[str, float]], now: float) -> list[int]:
  195          self.tracks = {i: t for i, t in self.tracks.items() if now - t[1] <= self.max_age_s}
  196          pairs = sorted(((_iou(b, t[0]), bi, ti) for bi, b in enumerate(boxes) for ti, t in self.tracks.items()), reverse=True)
  197          ids: list[Optional[int]] = [None] * len(boxes)
  198          used: set[int] = set()
  199          for iou, bi, ti in pairs:
  200              if iou < self.min_iou:
  201                  break
  202              if ids[bi] is None and ti not in used:
  203                  ids[bi] = ti
  204                  used.add(ti)
  205          for bi, b in enumerate(boxes):
  206              if ids[bi] is None:
  207                  ids[bi] = self.next_id
  208                  self.next_id += 1
  209              self.tracks[ids[bi]] = (b, now)  # type: ignore[index]
  210          return [i for i in ids if i is not None]
  211  
  212  
  213  class Poses:
  214      def __init__(self, dirs: list[str], conf: float, imgsz: int) -> None:
  215          from ultralytics import YOLO
  216  
  217          self.path = find_model(MODEL_FILES["poses"][0], dirs)
  218          self.model = YOLO(str(self.path))
  219          self.conf, self.imgsz = conf, imgsz
  220          self.tracker = IouTracker()
  221  
  222      def run(self, bgr: np.ndarray) -> list[dict[str, Any]]:
  223          r = self.model.predict(bgr, imgsz=self.imgsz, conf=self.conf, verbose=False)[0]
  224          boxes = [box(*xyxy) for xyxy in r.boxes.xyxy.tolist()]
  225          confs = r.boxes.conf.tolist()
  226          kps = r.keypoints.data.tolist() if r.keypoints is not None else [[] for _ in boxes]
  227          ids = self.tracker.update(boxes, time.monotonic())
  228          return [
  229              {"track_id": tid, "confidence": round(float(c), 3), "box": b,
  230               "keypoints": [{"x": round(p[0], 1), "y": round(p[1], 1), "confidence": round(p[2], 3)} for p in k]}
  231              for tid, c, b, k in zip(ids, confs, boxes, kps)
  232          ]
  233  
  234  
  235  class Enroller:
  236      """Unknown faces become a new person only after they were seen clearly HITS times
  237      within WINDOW_S (one blurry frame never creates a person)."""
  238  
  239      def __init__(self, hits: int = 3, window_s: float = 4.0, same: float = FACE_MATCH, keep: int = 3) -> None:
  240          self.hits, self.window_s, self.same, self.keep = hits, window_s, same, keep
  241          self.candidates: list[dict[str, Any]] = []
  242  
  243      def observe(self, emb: np.ndarray, thumb: Optional[bytes], now: float) -> Optional[list[tuple[np.ndarray, Optional[bytes]]]]:
  244          """``emb`` is L2-normalized. Returns the samples of a new person when one is confirmed."""
  245          self.candidates = [c for c in self.candidates if now - c["last"] <= self.window_s]
  246          best, score = None, -1.0
  247          for c in self.candidates:
  248              s = float(np.dot(c["mean"], emb))
  249              if s > score:
  250                  best, score = c, s
  251          if best is None or score < self.same:
  252              best = {"samples": [], "mean": emb, "last": now}
  253              self.candidates.append(best)
  254          best["samples"].append((emb, thumb))
  255          best["last"] = now
  256          mean = np.mean([e for e, _ in best["samples"]], axis=0)
  257          best["mean"] = mean / (np.linalg.norm(mean) or 1.0)
  258          if len(best["samples"]) >= self.hits:
  259              self.candidates.remove(best)
  260              return best["samples"][-self.keep:]
  261          return None
  262  
  263  
  264  class Faces:
  265      """Face detection (YuNet) + recognition (SFace) against the known-people database.
  266  
  267      While auto-save is on, a clearly seen unknown face becomes "Person N" (``FaceDb``),
  268      and a known person's samples grow (up to MAX_SAMPLES) on confident, not identical
  269      matches, so recognition improves while it runs. Photos in the faces folder
  270      (``<faces_dir>/<Name>/*.jpg``) are imported once as samples of that name.
  271      """
  272  
  273      def __init__(self, dirs: list[str], faces_dir: str, db_path: str, match: float = FACE_MATCH) -> None:
  274          from perception_worker.face_db import FaceDb
  275  
  276          det_name, rec_name = MODEL_FILES["faces"]
  277          self.path = find_model(det_name, dirs)
  278          self.detector = cv2.FaceDetectorYN.create(str(self.path), "", (320, 320), FACE_SCORE, 0.3, 5000)
  279          self.recognizer = cv2.FaceRecognizerSF.create(str(find_model(rec_name, dirs)), "")
  280          self.db = FaceDb(db_path)
  281          self.match = match
  282          self.enroller = Enroller(same=match)
  283          self.version = -1
  284          self.checked = 0.0
  285          self.auto_save = True
  286          self.ids = np.zeros(0, np.int64)
  287          self.names: dict[int, str] = {}
  288          self.counts: dict[int, int] = {}
  289          self.matrix = np.zeros((0, 128), np.float32)
  290          self.last_seen: dict[int, float] = {}
  291          self.last_added: dict[int, float] = {}
  292          self._import_folder(Path(faces_dir).expanduser())
  293          self._reload(force=True)
  294  
  295      # -- gallery --
  296  
  297      def _detect(self, bgr: np.ndarray) -> np.ndarray:
  298          h, w = bgr.shape[:2]
  299          self.detector.setInputSize((w, h))
  300          _, faces = self.detector.detect(bgr)
  301          return faces if faces is not None else np.zeros((0, 15), np.float32)
  302  
  303      def _embed(self, bgr: np.ndarray, face: np.ndarray) -> tuple[np.ndarray, Optional[bytes]]:
  304          aligned = self.recognizer.alignCrop(bgr, face)
  305          emb = self.recognizer.feature(aligned).reshape(-1).astype(np.float32)
  306          emb /= np.linalg.norm(emb) or 1.0
  307          ok, buf = cv2.imencode(".jpg", aligned, [cv2.IMWRITE_JPEG_QUALITY, 85])
  308          return emb, (buf.tobytes() if ok else None)
  309  
  310      def _reload(self, force: bool = False) -> None:
  311          now = time.monotonic()
  312          if not force and now - self.checked < GALLERY_CHECK_S:
  313              return
  314          self.checked = now
  315          version = self.db.version()
  316          if version == self.version and not force:
  317              return
  318          rows = self.db.gallery()
  319          self.version = version
  320          self.auto_save = self.db.auto_save()
  321          self.ids = np.array([pid for pid, _, _ in rows], np.int64)
  322          self.names = {pid: name for pid, name, _ in rows}
  323          self.counts = {}
  324          for pid, _, _ in rows:
  325              self.counts[pid] = self.counts.get(pid, 0) + 1
  326          vecs = [np.frombuffer(emb, np.float32) for _, _, emb in rows]
  327          self.matrix = np.stack(vecs) if vecs else np.zeros((0, 128), np.float32)
  328  
  329      def _import_folder(self, folder: Path) -> None:
  330          """<folder>/<Name>/*.jpg|png (or <folder>/<Name>.jpg): the largest face of each new photo."""
  331          if not folder.is_dir():
  332              return
  333          images: list[tuple[str, Path]] = []
  334          for entry in sorted(folder.iterdir()):
  335              if entry.is_dir():
  336                  images += [(entry.name, p) for p in sorted(entry.iterdir()) if p.suffix.lower() in (".jpg", ".jpeg", ".png")]
  337              elif entry.suffix.lower() in (".jpg", ".jpeg", ".png"):
  338                  images.append((entry.stem, entry))
  339          for name, path in images:
  340              key = f"{path.relative_to(folder)}:{path.stat().st_mtime_ns}"
  341              if self.db.imported(key):
  342                  continue
  343              img = cv2.imread(str(path))
  344              faces = self._detect(img) if img is not None else []
  345              if len(faces):
  346                  emb, thumb = self._embed(img, max(faces, key=lambda f: f[2] * f[3]))
  347                  self.db.add_sample(self.db.person_named(name.replace("_", " ")), emb.tobytes(), thumb, source="photo")
  348              self.db.mark_imported(key)
  349  
  350      @property
  351      def people(self) -> int:
  352          return self.db.count()
  353  
  354      # -- one frame --
  355  
  356      def run(self, bgr: np.ndarray) -> list[dict[str, Any]]:
  357          self._reload()
  358          now, wall = time.monotonic(), time.time()
  359          out = []
  360          changed = False
  361          for f in self._detect(bgr):
  362              x, y, fw, fh = (float(v) for v in f[:4])
  363              score = float(f[14])
  364              emb, thumb = self._embed(bgr, f)
  365              clear = score >= ENROLL_SCORE and min(fw, fh) >= ENROLL_MIN_PX
  366              person, similarity, new = None, None, False
  367              if len(self.matrix):
  368                  sims = self.matrix @ emb
  369                  i = int(np.argmax(sims))
  370                  similarity = round(float(sims[i]), 3)
  371                  if sims[i] >= self.match:
  372                      person = int(self.ids[i])
  373              if person is not None:
  374                  if now - self.last_seen.get(person, 0.0) >= SEEN_EVERY_S:
  375                      self.last_seen[person] = now
  376                      self.db.seen(person, wall)
  377                  if (self.auto_save and clear and similarity is not None and AUGMENT_MIN <= similarity < AUGMENT_MAX
  378                          and self.counts.get(person, 0) < MAX_SAMPLES and now - self.last_added.get(person, 0.0) >= AUGMENT_EVERY_S):
  379                      self.last_added[person] = now
  380                      self.db.add_sample(person, emb.tobytes(), thumb)
  381                      changed = True
  382              elif self.auto_save and clear:
  383                  confirmed = self.enroller.observe(emb, thumb, now)
  384                  if confirmed:
  385                      person, name = self.db.add_auto_person([(e.tobytes(), t) for e, t in confirmed])
  386                      self.names[person] = name
  387                      self.last_seen[person] = self.last_added[person] = now
  388                      new = changed = True
  389              out.append({
  390                  "name": self.names.get(person) if person is not None else None,
  391                  "person_id": person,
  392                  "new": new,
  393                  "similarity": similarity,
  394                  "confidence": round(score, 3),
  395                  "box": box(x, y, x + fw, y + fh),
  396                  "thumbnail": "data:image/jpeg;base64," + base64.b64encode(thumb).decode() if thumb and len(out) < MAX_THUMBS else None,
  397              })
  398          if changed:
  399              self._reload(force=True)
  400          return out
  401  
  402  
  403  class Obstacles:
  404      """Obstacles from a depth image: near surfaces, split at depth steps, floor bands left out.
  405  
  406      A heuristic without camera intrinsics or mounting pose: distances are the depth the
  407      camera measured (10th percentile of the surface), zones follow ``zones``.
  408      """
  409  
  410      path = None
  411  
  412      def __init__(self, zones: dict[str, float]) -> None:
  413          self.zones = zones
  414  
  415      def run(self, depth: np.ndarray) -> dict[str, Any]:
  416          h, w = depth.shape
  417          s = max(1, w // DEPTH_WORK_WIDTH)
  418          d = depth[::s, ::s]
  419          z = self.zones
  420          valid = (d > z["min_m"]) & (d < z["max_m"])
  421          gy, gx = np.gradient(np.where(valid, d, 0.0))
  422          edges = (np.abs(gx) > DEPTH_EDGE_M) | (np.abs(gy) > DEPTH_EDGE_M)
  423          mask = (valid & (d < OBSTACLE_RANGE_M) & ~edges).astype(np.uint8)
  424          mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
  425          n, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
  426          mh, mw = mask.shape
  427          min_area = max(12, int(0.003 * mask.size))
  428          found = []
  429          for i in range(1, n):
  430              x, y, bw, bh, area = (int(v) for v in stats[i])
  431              if area < min_area:
  432                  continue
  433              # Floor: a wide, flat band (a wall in front is wide but tall, and stays).
  434              if bw >= 0.6 * mw and (bh <= 0.2 * mh or y + bh >= mh - 1 and bh <= 0.5 * mh):
  435                  continue
  436              dist = float(np.percentile(d[labels == i], 10))
  437              zone = "warning" if dist < z["warning_m"] else "caution" if dist < z["caution_m"] else "safe"
  438              found.append({"type": "obstacle", "distance_m": round(dist, 2), "zone": zone,
  439                            "box": box(x * s, y * s, min(w, (x + bw) * s), min(h, (y + bh) * s))})
  440          found.sort(key=lambda o: o["distance_m"])
  441          for i, o in enumerate(found, 1):
  442              o["id"] = i
  443          return {
  444              "obstacles": found,
  445              "warning": sum(o["zone"] == "warning" for o in found),
  446              "caution": sum(o["zone"] == "caution" for o in found),
  447              "safe": sum(o["zone"] == "safe" for o in found),
  448              "closest_m": found[0]["distance_m"] if found else None,
  449          }
  450  
  451  
  452  # ---- engine ----------------------------------------------------------------------------------
  453  
  454  
  455  class Engine:
  456      """The loaded functions and one frame's processing."""
  457  
  458      def __init__(self) -> None:
  459          self.loaded: dict[str, Any] = {}
  460          self.errors: dict[str, str] = {}
  461          self.zones = dict(ZONES)
  462  
  463      def configure(self, header: dict[str, Any]) -> dict[str, Any]:
  464          wanted = [f for f in header.get("functions", []) if f in FUNCTIONS]
  465          dirs = [str(d) for d in header.get("model_dirs", [])]
  466          conf = float(header.get("confidence", 0.4))
  467          imgsz = int(header.get("image_size", 640))
  468          self.zones = {**ZONES, **{k: float(v) for k, v in (header.get("zones") or {}).items() if k in ZONES}}
  469          if "obstacles" in self.loaded:
  470              self.loaded["obstacles"].zones = self.zones
  471          for key in list(self.loaded):
  472              if key not in wanted:
  473                  del self.loaded[key]
  474          self.errors = {k: v for k, v in self.errors.items() if k in wanted}
  475          gc.collect()
  476          for key in wanted:
  477              if key in self.loaded:
  478                  continue
  479              try:
  480                  if key == "detections":
  481                      self.loaded[key] = Detections(dirs, conf, imgsz)
  482                  elif key == "poses":
  483                      self.loaded[key] = Poses(dirs, conf, imgsz)
  484                  elif key == "faces":
  485                      self.loaded[key] = Faces(dirs, str(header.get("faces_dir", "")), str(header["faces_db"]),
  486                                              float(header.get("face_match") or FACE_MATCH))
  487                  else:
  488                      self.loaded[key] = Obstacles(self.zones)
  489                  self.errors.pop(key, None)
  490              except Exception as exc:  # a missing model or library is reported, the others still run
  491                  self.errors[key] = f"{type(exc).__name__}: {exc}"
  492          faces = self.loaded.get("faces")
  493          return {
  494              "op": "configured",
  495              "functions": {
  496                  k: {"loaded": k in self.loaded, "error": self.errors.get(k),
  497                      "model": getattr(self.loaded.get(k), "path", None) and Path(self.loaded[k].path).name}
  498                  for k in wanted
  499              },
  500              "gallery_people": faces.people if faces else None,
  501          }
  502  
  503      def process(self, header: dict[str, Any], blobs: list[bytes]) -> tuple[dict[str, Any], list[bytes]]:
  504          out: dict[str, Any] = {"op": "result", "seq": header.get("seq"), "timings_ms": {}, "errors": {}}
  505          out_blobs: list[bytes] = []
  506          color_meta, depth_meta = header.get("color"), header.get("depth")
  507          bgr = depth = None
  508          t0 = time.perf_counter()
  509          if color_meta is not None:
  510              try:
  511                  bgr = to_bgr(decode(color_meta, blobs[color_meta["blob"]]), color_meta)
  512              except Exception as exc:
  513                  out["errors"]["color"] = f"colour frame: {exc}"
  514          if depth_meta is not None and "obstacles" in self.loaded:
  515              try:
  516                  depth = to_metres(decode(depth_meta, blobs[depth_meta["blob"]]))
  517              except Exception as exc:
  518                  out["errors"]["depth"] = f"depth frame: {exc}"
  519          out["timings_ms"]["decode"] = round((time.perf_counter() - t0) * 1000, 1)
  520          for key, fn in self.loaded.items():
  521              frame = depth if key == "obstacles" else bgr
  522              if frame is None:
  523                  continue
  524              t = time.perf_counter()
  525              try:
  526                  out[key] = fn.run(frame)
  527              except Exception as exc:
  528                  out["errors"][key] = f"{type(exc).__name__}: {exc}"
  529              out["timings_ms"][key] = round((time.perf_counter() - t) * 1000, 1)
  530          t = time.perf_counter()
  531          if bgr is not None:
  532              out["color_blob"] = len(out_blobs)
  533              out_blobs.append(jpeg(bgr))
  534          if depth is not None:
  535              out["depth_blob"] = len(out_blobs)
  536              out_blobs.append(jpeg(colorize_depth(depth, self.zones)))
  537          out["timings_ms"]["encode"] = round((time.perf_counter() - t) * 1000, 1)
  538          return out, out_blobs
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The perception functions the worker runs, one class each. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Only the functions switched on are loaded: a model is created when its | Statement / continuation | Contributes Only the functions switched on are loaded: a model is created when its to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | function is enabled and dropped when it is disabled (Engine.configure). | Statement / continuation | Contributes function is enabled and dropped when it is disabled (Engine.configure). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | detections  YOLO object detection (ultralytics, yolov8n.pt)         colour frame | Statement / continuation | Contributes detections YOLO object detection (ultralytics, yolov8n.pt) colour frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | faces       YuNet face detection + SFace recognition (OpenCV DNN)   colour frame | Statement / continuation | Contributes faces YuNet face detection + SFace recognition (OpenCV DNN) colour frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | names come from the known-people database (face_db); unknown faces are saved as "Person N" | Statement / continuation | Contributes names come from the known-people database (face_db); unknown faces are saved as "Person N" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | poses       YOLO pose estimation (yolov8n-pose.pt) + IoU track ids  colour frame | Statement / continuation | Contributes poses YOLO pose estimation (yolov8n-pose.pt) + IoU track ids colour frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | obstacles   obstacles from the depth image (no model)               depth frame | Statement / continuation | Contributes obstacles obstacles from the depth image (no model) depth frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | Coordinates are pixels of the frame as received; the JPEG sent back may be | Statement / continuation | Contributes Coordinates are pixels of the frame as received; the JPEG sent back may be to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | smaller (MAX_JPEG_WIDTH) but keeps the aspect ratio. | Statement / continuation | Contributes smaller (MAX_JPEG_WIDTH) but keeps the aspect ratio. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | import base64 | Python import | import base64 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | import gc | Python import | import gc | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | FUNCTIONS = ("detections", "faces", "poses", "obstacles") | Assignment / annotation | Updates FUNCTIONS from ('detections', 'faces', 'poses', 'obstacles'). | Evaluated in module / file scope; state changes may affect later calls. | FUNCTIONS |
| 28 | MODEL_FILES = { | Assignment / annotation | Updates MODEL_FILES from {'detections': ('yolov8n.pt',), 'faces': ('face_detection_yunet_2023mar.onnx', 'face_recognition_sface_2021dec.onnx'), 'poses': ('yolov8n-pose.pt',), 'obstacle…. | Evaluated in module / file scope; state changes may affect later calls. | MODEL_FILES |
| 29 | "detections": ("yolov8n.pt",), | Statement / continuation | Contributes "detections": ("yolov8n.pt",), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | "faces": ("face_detection_yunet_2023mar.onnx", "face_recognition_sface_2021dec.onnx"), | Statement / continuation | Contributes "faces": ("face_detection_yunet_2023mar.onnx", "face_recognition_sface_2021dec.onnx"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "poses": ("yolov8n-pose.pt",), | Statement / continuation | Contributes "poses": ("yolov8n-pose.pt",), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | "obstacles": (), | Statement / continuation | Contributes "obstacles": (), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | # Frames sent back are at most this wide (boxes stay in frame pixels). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | MAX_JPEG_WIDTH = 1280 | Assignment / annotation | Updates MAX_JPEG_WIDTH from 1280. | Evaluated in module / file scope; state changes may affect later calls. | MAX_JPEG_WIDTH |
| 36 | JPEG_QUALITY = 80 | Assignment / annotation | Updates JPEG_QUALITY from 80. | Evaluated in module / file scope; state changes may affect later calls. | JPEG_QUALITY |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | # Obstacle zones (metres) and depth range drawn / analysed; the backend sends its own (``zones``). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | ZONES = {"warning_m": 1.0, "caution_m": 2.0, "min_m": 0.2, "max_m": 5.0} | Assignment / annotation | Updates ZONES from {'warning_m': 1.0, 'caution_m': 2.0, 'min_m': 0.2, 'max_m': 5.0}. | Evaluated in module / file scope; state changes may affect later calls. | ZONES |
| 40 | # Pixels nearer than this can form an obstacle. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | OBSTACLE_RANGE_M = 3.0 | Assignment / annotation | Updates OBSTACLE_RANGE_M from 3.0. | Evaluated in module / file scope; state changes may affect later calls. | OBSTACLE_RANGE_M |
| 42 | # A depth step larger than this between neighbouring (downscaled) pixels separates two surfaces. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | DEPTH_EDGE_M = 0.12 | Assignment / annotation | Updates DEPTH_EDGE_M from 0.12. | Evaluated in module / file scope; state changes may affect later calls. | DEPTH_EDGE_M |
| 44 | # Analysis width of the depth image (downscaled by striding). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | DEPTH_WORK_WIDTH = 160 | Assignment / annotation | Updates DEPTH_WORK_WIDTH from 160. | Evaluated in module / file scope; state changes may affect later calls. | DEPTH_WORK_WIDTH |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | # Cosine similarity (SFace) at or above which a face is a known person. OpenCV suggests 0.363, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | # but different people scored 0.39-0.48 on the robot's camera images (2026-10-07), so a wrong | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | # merge was common; a stricter threshold may split one person in two, which the Face | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | # Recognition tab can merge. The backend may send its own (``face_match``). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | FACE_MATCH = 0.55 | Assignment / annotation | Updates FACE_MATCH from 0.55. | Evaluated in module / file scope; state changes may affect later calls. | FACE_MATCH |
| 52 | FACE_SCORE = 0.7 | Assignment / annotation | Updates FACE_SCORE from 0.7. | Evaluated in module / file scope; state changes may affect later calls. | FACE_SCORE |
| 53 | MAX_THUMBS = 8 | Assignment / annotation | Updates MAX_THUMBS from 8. | Evaluated in module / file scope; state changes may affect later calls. | MAX_THUMBS |
| 54 | # Saving faces: only clear faces (detection score, size in pixels) are saved. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | ENROLL_SCORE = 0.85 | Assignment / annotation | Updates ENROLL_SCORE from 0.85. | Evaluated in module / file scope; state changes may affect later calls. | ENROLL_SCORE |
| 56 | ENROLL_MIN_PX = 60 | Assignment / annotation | Updates ENROLL_MIN_PX from 60. | Evaluated in module / file scope; state changes may affect later calls. | ENROLL_MIN_PX |
| 57 | # A known person gets another sample only for a confident but not identical match | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | # (AUGMENT_MIN &lt;= similarity &lt; AUGMENT_MAX), at most every AUGMENT_EVERY_S: a doubtful | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | # match must never become a sample (it would make the person match everyone). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | AUGMENT_MIN = 0.65 | Assignment / annotation | Updates AUGMENT_MIN from 0.65. | Evaluated in module / file scope; state changes may affect later calls. | AUGMENT_MIN |
| 61 | AUGMENT_MAX = 0.9 | Assignment / annotation | Updates AUGMENT_MAX from 0.9. | Evaluated in module / file scope; state changes may affect later calls. | AUGMENT_MAX |
| 62 | AUGMENT_EVERY_S = 20.0 | Assignment / annotation | Updates AUGMENT_EVERY_S from 20.0. | Evaluated in module / file scope; state changes may affect later calls. | AUGMENT_EVERY_S |
| 63 | MAX_SAMPLES = 8 | Assignment / annotation | Updates MAX_SAMPLES from 8. | Evaluated in module / file scope; state changes may affect later calls. | MAX_SAMPLES |
| 64 | SEEN_EVERY_S = 2.0 | Assignment / annotation | Updates SEEN_EVERY_S from 2.0. | Evaluated in module / file scope; state changes may affect later calls. | SEEN_EVERY_S |
| 65 | # The database is checked for renames / merges / deletes this often. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | GALLERY_CHECK_S = 0.5 | Assignment / annotation | Updates GALLERY_CHECK_S from 0.5. | Evaluated in module / file scope; state changes may affect later calls. | GALLERY_CHECK_S |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def find_model(name: str, dirs: list[str]) -&gt; Path: | Function definition | Binds find_model with arguments name: str, dirs: list[str] . | Defines the callable during module or class initialization; body runs on invocation. | find_model |
| 70 | for d in dirs: | Iteration | Binds d for members of dirs. | Repeats the enclosed operations in find_model. | Loop body |
| 71 | p = Path(d).expanduser() / name | Assignment / annotation | Updates p from Path(d).expanduser() / name. | Evaluated in find_model; state changes may affect later calls. | p |
| 72 | if p.is_file(): | Conditional | Checks p.is_file(). | Only the matching branch executes in find_model. | Branch body |
| 73 | return p | Return | Exits with p. | Control and any result return to the caller. | Caller |
| 74 | raise FileNotFoundError(f"{name} not found in {', '.join(dirs) or 'no model folder'}") | Exception | Raises FileNotFoundError(f'{name} not found in {', '.join(dirs) or 'no model folder'}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | # ---- frames ---------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | _RAW = { | Assignment / annotation | Updates _RAW from {'rgb8': (np.uint8, 3), 'bgr8': (np.uint8, 3), 'rgba8': (np.uint8, 4), 'bgra8': (np.uint8, 4), 'mono8': (np.uint8, 1), '8uc1': (np.uint8, 1), '16uc1': (np.uint…. | Evaluated in module / file scope; state changes may affect later calls. | _RAW |
| 80 | "rgb8": (np.uint8, 3), "bgr8": (np.uint8, 3), "rgba8": (np.uint8, 4), "bgra8": (np.uint8, 4), | Statement / continuation | Contributes "rgb8": (np.uint8, 3), "bgr8": (np.uint8, 3), "rgba8": (np.uint8, 4), "bgra8": (np.uint8, 4), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | "mono8": (np.uint8, 1), "8uc1": (np.uint8, 1), "16uc1": (np.uint16, 1), "mono16": (np.uint16, 1), | Statement / continuation | Contributes "mono8": (np.uint8, 1), "8uc1": (np.uint8, 1), "16uc1": (np.uint16, 1), "mono16": (np.uint16, 1), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | "32fc1": (np.float32, 1), | Statement / continuation | Contributes "32fc1": (np.float32, 1), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def decode(meta: dict[str, Any], data: bytes) -&gt; np.ndarray: | Function definition | Binds decode with arguments meta: dict[str, Any], data: bytes . | Defines the callable during module or class initialization; body runs on invocation. | decode |
| 87 | """The frame's pixels: compressed (JPEG / PNG) or raw sensor_msgs/Image bytes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 88 | if meta.get("media") == "COMPRESSED": | Conditional | Checks meta.get('media') == 'COMPRESSED'. | Only the matching branch executes in decode. | Branch body |
| 89 | img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_UNCHANGED) | Assignment / annotation | Updates img from cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_UNCHANGED). | Evaluated in decode; state changes may affect later calls. | img |
| 90 | if img is None: | Conditional | Checks img is None. | Only the matching branch executes in decode. | Branch body |
| 91 | raise ValueError("compressed frame could not be decoded") | Exception | Raises ValueError('compressed frame could not be decoded'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 92 | return img | Return | Exits with img. | Control and any result return to the caller. | Caller |
| 93 | enc = str(meta.get("encoding", "")).lower() | Assignment / annotation | Updates enc from str(meta.get('encoding', '')).lower(). | Evaluated in decode; state changes may affect later calls. | enc |
| 94 | if enc not in _RAW: | Conditional | Checks enc not in _RAW. | Only the matching branch executes in decode. | Branch body |
| 95 | raise ValueError(f"unsupported encoding {enc}") | Exception | Raises ValueError(f'unsupported encoding {enc}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 96 | dtype, ch = _RAW[enc] | Assignment / annotation | Updates (dtype, ch) from _RAW[enc]. | Evaluated in decode; state changes may affect later calls. | (dtype, ch) |
| 97 | w, h, step = int(meta["width"]), int(meta["height"]), int(meta["step"]) | Assignment / annotation | Updates (w, h, step) from (int(meta['width']), int(meta['height']), int(meta['step'])). | Evaluated in decode; state changes may affect later calls. | (w, h, step) |
| 98 | item = np.dtype(dtype).itemsize | Assignment / annotation | Updates item from np.dtype(dtype).itemsize. | Evaluated in decode; state changes may affect later calls. | item |
| 99 | rows = np.frombuffer(data, np.uint8, count=h * step).reshape(h, step)[:, : w * ch * item] | Assignment / annotation | Updates rows from np.frombuffer(data, np.uint8, count=h * step).reshape(h, step)[:, :w * ch * item]. | Evaluated in decode; state changes may affect later calls. | rows |
| 100 | dt = np.dtype(dtype).newbyteorder("&gt;" if meta.get("big_endian") else "&lt;") | Assignment / annotation | Updates dt from np.dtype(dtype).newbyteorder('&gt;' if meta.get('big_endian') else '&lt;'). | Evaluated in decode; state changes may affect later calls. | dt |
| 101 | arr = np.ascontiguousarray(rows).view(dt).reshape((h, w, ch) if ch &gt; 1 else (h, w)) | Assignment / annotation | Updates arr from np.ascontiguousarray(rows).view(dt).reshape((h, w, ch) if ch &gt; 1 else (h, w)). | Evaluated in decode; state changes may affect later calls. | arr |
| 102 | return arr.astype(dtype, copy=False) | Return | Exits with arr.astype(dtype, copy=False). | Control and any result return to the caller. | Caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def to_bgr(img: np.ndarray, meta: dict[str, Any]) -&gt; np.ndarray: | Function definition | Binds to_bgr with arguments img: np.ndarray, meta: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | to_bgr |
| 106 | enc = str(meta.get("encoding", "")).lower() | Assignment / annotation | Updates enc from str(meta.get('encoding', '')).lower(). | Evaluated in to_bgr; state changes may affect later calls. | enc |
| 107 | if img.ndim == 2: | Conditional | Checks img.ndim == 2. | Only the matching branch executes in to_bgr. | Branch body |
| 108 | if img.dtype != np.uint8: | Conditional | Checks img.dtype != np.uint8. | Only the matching branch executes in to_bgr. | Branch body |
| 109 | img = cv2.convertScaleAbs(img, alpha=255.0 / max(1.0, float(img.max()))) | Assignment / annotation | Updates img from cv2.convertScaleAbs(img, alpha=255.0 / max(1.0, float(img.max()))). | Evaluated in to_bgr; state changes may affect later calls. | img |
| 110 | return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR) | Return | Exits with cv2.cvtColor(img, cv2.COLOR_GRAY2BGR). | Control and any result return to the caller. | Caller |
| 111 | if meta.get("media") == "COMPRESSED": | Conditional | Checks meta.get('media') == 'COMPRESSED'. | Only the matching branch executes in to_bgr. | Branch body |
| 112 | return img[:, :, :3] if img.shape[2] == 4 else img | Return | Exits with img[:, :, :3] if img.shape[2] == 4 else img. | Control and any result return to the caller. | Caller |
| 113 | if enc == "rgb8": | Conditional | Checks enc == 'rgb8'. | Only the matching branch executes in to_bgr. | Branch body |
| 114 | return cv2.cvtColor(img, cv2.COLOR_RGB2BGR) | Return | Exits with cv2.cvtColor(img, cv2.COLOR_RGB2BGR). | Control and any result return to the caller. | Caller |
| 115 | if enc == "rgba8": | Conditional | Checks enc == 'rgba8'. | Only the matching branch executes in to_bgr. | Branch body |
| 116 | return cv2.cvtColor(img, cv2.COLOR_RGBA2BGR) | Return | Exits with cv2.cvtColor(img, cv2.COLOR_RGBA2BGR). | Control and any result return to the caller. | Caller |
| 117 | if enc == "bgra8": | Conditional | Checks enc == 'bgra8'. | Only the matching branch executes in to_bgr. | Branch body |
| 118 | return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR) | Return | Exits with cv2.cvtColor(img, cv2.COLOR_BGRA2BGR). | Control and any result return to the caller. | Caller |
| 119 | return img | Return | Exits with img. | Control and any result return to the caller. | Caller |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | def to_metres(img: np.ndarray) -&gt; np.ndarray: | Function definition | Binds to_metres with arguments img: np.ndarray . | Defines the callable during module or class initialization; body runs on invocation. | to_metres |
| 123 | """Depth in metres: 16-bit images are millimetres, float images metres; 0 / NaN = no depth.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 124 | if img.ndim == 3: | Conditional | Checks img.ndim == 3. | Only the matching branch executes in to_metres. | Branch body |
| 125 | img = img[:, :, 0] | Assignment / annotation | Updates img from img[:, :, 0]. | Evaluated in to_metres; state changes may affect later calls. | img |
| 126 | if img.dtype == np.uint16: | Conditional | Checks img.dtype == np.uint16. | Only the matching branch executes in to_metres. | Branch body |
| 127 | return img.astype(np.float32) / 1000.0 | Return | Exits with img.astype(np.float32) / 1000.0. | Control and any result return to the caller. | Caller |
| 128 | d = img.astype(np.float32) | Assignment / annotation | Updates d from img.astype(np.float32). | Evaluated in to_metres; state changes may affect later calls. | d |
| 129 | d[~np.isfinite(d)] = 0.0 | Assignment / annotation | Updates d[~np.isfinite(d)] from 0.0. | Evaluated in to_metres; state changes may affect later calls. | d[~np.isfinite(d)] |
| 130 | return d | Return | Exits with d. | Control and any result return to the caller. | Caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def jpeg(img: np.ndarray) -&gt; bytes: | Function definition | Binds jpeg with arguments img: np.ndarray . | Defines the callable during module or class initialization; body runs on invocation. | jpeg |
| 134 | h, w = img.shape[:2] | Assignment / annotation | Updates (h, w) from img.shape[:2]. | Evaluated in jpeg; state changes may affect later calls. | (h, w) |
| 135 | if w &gt; MAX_JPEG_WIDTH: | Conditional | Checks w &gt; MAX_JPEG_WIDTH. | Only the matching branch executes in jpeg. | Branch body |
| 136 | img = cv2.resize(img, (MAX_JPEG_WIDTH, round(h * MAX_JPEG_WIDTH / w)), interpolation=cv2.INTER_AREA) | Assignment / annotation | Updates img from cv2.resize(img, (MAX_JPEG_WIDTH, round(h * MAX_JPEG_WIDTH / w)), interpolation=cv2.INTER_AREA). | Evaluated in jpeg; state changes may affect later calls. | img |
| 137 | ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, JPEG_QUALITY]) | Assignment / annotation | Updates (ok, buf) from cv2.imencode('.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, JPEG_QUALITY]). | Evaluated in jpeg; state changes may affect later calls. | (ok, buf) |
| 138 | if not ok: | Conditional | Checks not ok. | Only the matching branch executes in jpeg. | Branch body |
| 139 | raise ValueError("JPEG encoding failed") | Exception | Raises ValueError('JPEG encoding failed'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 140 | return buf.tobytes() | Return | Exits with buf.tobytes(). | Control and any result return to the caller. | Caller |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def colorize_depth(depth: np.ndarray, zones: dict[str, float]) -&gt; np.ndarray: | Function definition | Binds colorize_depth with arguments depth: np.ndarray, zones: dict[str, float] . | Defines the callable during module or class initialization; body runs on invocation. | colorize_depth |
| 144 | """Near = red, far = blue (zones min_m..max_m); no depth = black.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 145 | valid = depth &gt; 0 | Assignment / annotation | Updates valid from depth &gt; 0. | Evaluated in colorize_depth; state changes may affect later calls. | valid |
| 146 | lo, hi = zones["min_m"], zones["max_m"] | Assignment / annotation | Updates (lo, hi) from (zones['min_m'], zones['max_m']). | Evaluated in colorize_depth; state changes may affect later calls. | (lo, hi) |
| 147 | norm = np.clip((depth - lo) / (hi - lo), 0.0, 1.0) | Assignment / annotation | Updates norm from np.clip((depth - lo) / (hi - lo), 0.0, 1.0). | Evaluated in colorize_depth; state changes may affect later calls. | norm |
| 148 | img = cv2.applyColorMap(((1.0 - norm) * 255).astype(np.uint8), cv2.COLORMAP_JET) | Assignment / annotation | Updates img from cv2.applyColorMap(((1.0 - norm) * 255).astype(np.uint8), cv2.COLORMAP_JET). | Evaluated in colorize_depth; state changes may affect later calls. | img |
| 149 | img[~valid] = 0 | Assignment / annotation | Updates img[~valid] from 0. | Evaluated in colorize_depth; state changes may affect later calls. | img[~valid] |
| 150 | return img | Return | Exits with img. | Control and any result return to the caller. | Caller |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def box(x1: float, y1: float, x2: float, y2: float) -&gt; dict[str, float]: | Function definition | Binds box with arguments x1: float, y1: float, x2: float, y2: float . | Defines the callable during module or class initialization; body runs on invocation. | box |
| 154 | return {"x": round(x1, 1), "y": round(y1, 1), "width": round(max(0.0, x2 - x1), 1), "height": round(max(0.0, y2 - y1), 1)} | Return | Exits with {'x': round(x1, 1), 'y': round(y1, 1), 'width': round(max(0.0, x2 - x1), 1), 'height': round(max(0.0, y2 - y1), 1)}. | Control and any result return to the caller. | Caller |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | # ---- functions ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | class Detections: | Class definition | Binds Detections with bases object. | Class body is evaluated when the definition is reached. | Detections |
| 161 | def __init__(self, dirs: list[str], conf: float, imgsz: int) -&gt; None: | Function definition | Binds __init__ with arguments self, dirs: list[str], conf: float, imgsz: int . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 162 | from ultralytics import YOLO | Python import | from ultralytics import YOLO | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | self.path = find_model(MODEL_FILES["detections"][0], dirs) | Assignment / annotation | Updates self.path from find_model(MODEL_FILES['detections'][0], dirs). | Evaluated in Detections.__init__; state changes may affect later calls. | self.path |
| 165 | self.model = YOLO(str(self.path)) | Assignment / annotation | Updates self.model from YOLO(str(self.path)). | Evaluated in Detections.__init__; state changes may affect later calls. | self.model |
| 166 | self.conf, self.imgsz = conf, imgsz | Assignment / annotation | Updates (self.conf, self.imgsz) from (conf, imgsz). | Evaluated in Detections.__init__; state changes may affect later calls. | (self.conf, self.imgsz) |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | def run(self, bgr: np.ndarray) -&gt; list[dict[str, Any]]: | Function definition | Binds run with arguments self, bgr: np.ndarray . | Defines the callable during module or class initialization; body runs on invocation. | run |
| 169 | r = self.model.predict(bgr, imgsz=self.imgsz, conf=self.conf, verbose=False)[0] | Assignment / annotation | Updates r from self.model.predict(bgr, imgsz=self.imgsz, conf=self.conf, verbose=False)[0]. | Evaluated in Detections.run; state changes may affect later calls. | r |
| 170 | names = r.names | Assignment / annotation | Updates names from r.names. | Evaluated in Detections.run; state changes may affect later calls. | names |
| 171 | return [ | Return | Exits with [{'label': str(names[int(k)]), 'confidence': round(float(c), 3), 'box': box(*xyxy)} for xyxy, c, k in zip(r.boxes.xyxy.tolist(), r.boxes.conf.to…. | Control and any result return to the caller. | Caller |
| 172 | {"label": str(names[int(k)]), "confidence": round(float(c), 3), "box": box(*xyxy)} | Function or method call | Applies str to names[int(k)]. | Runs when Detections.run reaches the expression. | str |
| 173 | for xyxy, c, k in zip(r.boxes.xyxy.tolist(), r.boxes.conf.tolist(), r.boxes.cls.tolist()) | Function or method call | Applies zip to r.boxes.xyxy.tolist(), r.boxes.conf.tolist(), r.boxes.cls.tolist(). | Runs when Detections.run reaches the expression. | zip |
| 174 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def _iou(a: dict[str, float], b: dict[str, float]) -&gt; float: | Function definition | Binds _iou with arguments a: dict[str, float], b: dict[str, float] . | Defines the callable during module or class initialization; body runs on invocation. | _iou |
| 178 | ax2, ay2, bx2, by2 = a["x"] + a["width"], a["y"] + a["height"], b["x"] + b["width"], b["y"] + b["height"] | Assignment / annotation | Updates (ax2, ay2, bx2, by2) from (a['x'] + a['width'], a['y'] + a['height'], b['x'] + b['width'], b['y'] + b['height']). | Evaluated in _iou; state changes may affect later calls. | (ax2, ay2, bx2, by2) |
| 179 | iw = max(0.0, min(ax2, bx2) - max(a["x"], b["x"])) | Assignment / annotation | Updates iw from max(0.0, min(ax2, bx2) - max(a['x'], b['x'])). | Evaluated in _iou; state changes may affect later calls. | iw |
| 180 | ih = max(0.0, min(ay2, by2) - max(a["y"], b["y"])) | Assignment / annotation | Updates ih from max(0.0, min(ay2, by2) - max(a['y'], b['y'])). | Evaluated in _iou; state changes may affect later calls. | ih |
| 181 | inter = iw * ih | Assignment / annotation | Updates inter from iw * ih. | Evaluated in _iou; state changes may affect later calls. | inter |
| 182 | union = a["width"] * a["height"] + b["width"] * b["height"] - inter | Assignment / annotation | Updates union from a['width'] * a['height'] + b['width'] * b['height'] - inter. | Evaluated in _iou; state changes may affect later calls. | union |
| 183 | return inter / union if union &gt; 0 else 0.0 | Return | Exits with inter / union if union &gt; 0 else 0.0. | Control and any result return to the caller. | Caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | class IouTracker: | Class definition | Binds IouTracker with bases object. | Class body is evaluated when the definition is reached. | IouTracker |
| 187 | """Track ids that follow a box from frame to frame (greedy best overlap).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | def __init__(self, min_iou: float = 0.3, max_age_s: float = 1.5) -&gt; None: | Function definition | Binds __init__ with arguments self, min_iou: float=0.3, max_age_s: float=1.5 . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 190 | self.min_iou, self.max_age_s = min_iou, max_age_s | Assignment / annotation | Updates (self.min_iou, self.max_age_s) from (min_iou, max_age_s). | Evaluated in IouTracker.__init__; state changes may affect later calls. | (self.min_iou, self.max_age_s) |
| 191 | self.tracks: dict[int, tuple[dict[str, float], float]] = {} | Assignment / annotation | Updates self.tracks from {}. | Evaluated in IouTracker.__init__; state changes may affect later calls. | self.tracks |
| 192 | self.next_id = 1 | Assignment / annotation | Updates self.next_id from 1. | Evaluated in IouTracker.__init__; state changes may affect later calls. | self.next_id |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | def update(self, boxes: list[dict[str, float]], now: float) -&gt; list[int]: | Function definition | Binds update with arguments self, boxes: list[dict[str, float]], now: float . | Defines the callable during module or class initialization; body runs on invocation. | update |
| 195 | self.tracks = {i: t for i, t in self.tracks.items() if now - t[1] &lt;= self.max_age_s} | Assignment / annotation | Updates self.tracks from {i: t for i, t in self.tracks.items() if now - t[1] &lt;= self.max_age_s}. | Evaluated in IouTracker.update; state changes may affect later calls. | self.tracks |
| 196 | pairs = sorted(((_iou(b, t[0]), bi, ti) for bi, b in enumerate(boxes) for ti, t in self.tracks.items()), reverse=True) | Assignment / annotation | Updates pairs from sorted(((_iou(b, t[0]), bi, ti) for bi, b in enumerate(boxes) for ti, t in self.tracks.items()), reverse=True). | Evaluated in IouTracker.update; state changes may affect later calls. | pairs |
| 197 | ids: list[Optional[int]] = [None] * len(boxes) | Assignment / annotation | Updates ids from [None] * len(boxes). | Evaluated in IouTracker.update; state changes may affect later calls. | ids |
| 198 | used: set[int] = set() | Assignment / annotation | Updates used from set(). | Evaluated in IouTracker.update; state changes may affect later calls. | used |
| 199 | for iou, bi, ti in pairs: | Iteration | Binds (iou, bi, ti) for members of pairs. | Repeats the enclosed operations in IouTracker.update. | Loop body |
| 200 | if iou &lt; self.min_iou: | Conditional | Checks iou &lt; self.min_iou. | Only the matching branch executes in IouTracker.update. | Branch body |
| 201 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in IouTracker.update; effects depend on adjacent lines. | Enclosing construct |
| 202 | if ids[bi] is None and ti not in used: | Conditional | Checks ids[bi] is None and ti not in used. | Only the matching branch executes in IouTracker.update. | Branch body |
| 203 | ids[bi] = ti | Assignment / annotation | Updates ids[bi] from ti. | Evaluated in IouTracker.update; state changes may affect later calls. | ids[bi] |
| 204 | used.add(ti) | Function or method call | Applies used.add to ti. | Runs when IouTracker.update reaches the expression. | used.add |
| 205 | for bi, b in enumerate(boxes): | Iteration | Binds (bi, b) for members of enumerate(boxes). | Repeats the enclosed operations in IouTracker.update. | Loop body |
| 206 | if ids[bi] is None: | Conditional | Checks ids[bi] is None. | Only the matching branch executes in IouTracker.update. | Branch body |
| 207 | ids[bi] = self.next_id | Assignment / annotation | Updates ids[bi] from self.next_id. | Evaluated in IouTracker.update; state changes may affect later calls. | ids[bi] |
| 208 | self.next_id += 1 | Assignment / annotation | Updates self.next_id from 1. | Evaluated in IouTracker.update; state changes may affect later calls. | self.next_id |
| 209 | self.tracks[ids[bi]] = (b, now)  # type: ignore[index] | Assignment / annotation | Updates self.tracks[ids[bi]] from (b, now). | Evaluated in IouTracker.update; state changes may affect later calls. | self.tracks[ids[bi]] |
| 210 | return [i for i in ids if i is not None] | Return | Exits with [i for i in ids if i is not None]. | Control and any result return to the caller. | Caller |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | class Poses: | Class definition | Binds Poses with bases object. | Class body is evaluated when the definition is reached. | Poses |
| 214 | def __init__(self, dirs: list[str], conf: float, imgsz: int) -&gt; None: | Function definition | Binds __init__ with arguments self, dirs: list[str], conf: float, imgsz: int . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 215 | from ultralytics import YOLO | Python import | from ultralytics import YOLO | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | self.path = find_model(MODEL_FILES["poses"][0], dirs) | Assignment / annotation | Updates self.path from find_model(MODEL_FILES['poses'][0], dirs). | Evaluated in Poses.__init__; state changes may affect later calls. | self.path |
| 218 | self.model = YOLO(str(self.path)) | Assignment / annotation | Updates self.model from YOLO(str(self.path)). | Evaluated in Poses.__init__; state changes may affect later calls. | self.model |
| 219 | self.conf, self.imgsz = conf, imgsz | Assignment / annotation | Updates (self.conf, self.imgsz) from (conf, imgsz). | Evaluated in Poses.__init__; state changes may affect later calls. | (self.conf, self.imgsz) |
| 220 | self.tracker = IouTracker() | Assignment / annotation | Updates self.tracker from IouTracker(). | Evaluated in Poses.__init__; state changes may affect later calls. | self.tracker |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | def run(self, bgr: np.ndarray) -&gt; list[dict[str, Any]]: | Function definition | Binds run with arguments self, bgr: np.ndarray . | Defines the callable during module or class initialization; body runs on invocation. | run |
| 223 | r = self.model.predict(bgr, imgsz=self.imgsz, conf=self.conf, verbose=False)[0] | Assignment / annotation | Updates r from self.model.predict(bgr, imgsz=self.imgsz, conf=self.conf, verbose=False)[0]. | Evaluated in Poses.run; state changes may affect later calls. | r |
| 224 | boxes = [box(*xyxy) for xyxy in r.boxes.xyxy.tolist()] | Assignment / annotation | Updates boxes from [box(*xyxy) for xyxy in r.boxes.xyxy.tolist()]. | Evaluated in Poses.run; state changes may affect later calls. | boxes |
| 225 | confs = r.boxes.conf.tolist() | Assignment / annotation | Updates confs from r.boxes.conf.tolist(). | Evaluated in Poses.run; state changes may affect later calls. | confs |
| 226 | kps = r.keypoints.data.tolist() if r.keypoints is not None else [[] for _ in boxes] | Assignment / annotation | Updates kps from r.keypoints.data.tolist() if r.keypoints is not None else [[] for _ in boxes]. | Evaluated in Poses.run; state changes may affect later calls. | kps |
| 227 | ids = self.tracker.update(boxes, time.monotonic()) | Assignment / annotation | Updates ids from self.tracker.update(boxes, time.monotonic()). | Evaluated in Poses.run; state changes may affect later calls. | ids |
| 228 | return [ | Return | Exits with [{'track_id': tid, 'confidence': round(float(c), 3), 'box': b, 'keypoints': [{'x': round(p[0], 1), 'y': round(p[1], 1), 'confidence': round(p[2]…. | Control and any result return to the caller. | Caller |
| 229 | {"track_id": tid, "confidence": round(float(c), 3), "box": b, | Function or method call | Applies round to float(c), 3. | Runs when Poses.run reaches the expression. | round |
| 230 | "keypoints": [{"x": round(p[0], 1), "y": round(p[1], 1), "confidence": round(p[2], 3)} for p in k]} | Function or method call | Applies round to p[0], 1. | Runs when Poses.run reaches the expression. | round |
| 231 | for tid, c, b, k in zip(ids, confs, boxes, kps) | Function or method call | Applies zip to ids, confs, boxes, kps. | Runs when Poses.run reaches the expression. | zip |
| 232 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | class Enroller: | Class definition | Binds Enroller with bases object. | Class body is evaluated when the definition is reached. | Enroller |
| 236 | """Unknown faces become a new person only after they were seen clearly HITS times | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 237 | within WINDOW_S (one blurry frame never creates a person).""" | Statement / continuation | Contributes within WINDOW_S (one blurry frame never creates a person).""" to the surrounding expression, declaration or configuration. | Interpreted in Enroller; effects depend on adjacent lines. | Enclosing construct |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | def __init__(self, hits: int = 3, window_s: float = 4.0, same: float = FACE_MATCH, keep: int = 3) -&gt; None: | Function definition | Binds __init__ with arguments self, hits: int=3, window_s: float=4.0, same: float=FACE_MATCH, keep: int=3 . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 240 | self.hits, self.window_s, self.same, self.keep = hits, window_s, same, keep | Assignment / annotation | Updates (self.hits, self.window_s, self.same, self.keep) from (hits, window_s, same, keep). | Evaluated in Enroller.__init__; state changes may affect later calls. | (self.hits, self.window_s, self.same, self.keep) |
| 241 | self.candidates: list[dict[str, Any]] = [] | Assignment / annotation | Updates self.candidates from []. | Evaluated in Enroller.__init__; state changes may affect later calls. | self.candidates |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | def observe(self, emb: np.ndarray, thumb: Optional[bytes], now: float) -&gt; Optional[list[tuple[np.ndarray, Optional[bytes]]]]: | Function definition | Binds observe with arguments self, emb: np.ndarray, thumb: Optional[bytes], now: float . | Defines the callable during module or class initialization; body runs on invocation. | observe |
| 244 | """``emb`` is L2-normalized. Returns the samples of a new person when one is confirmed.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 245 | self.candidates = [c for c in self.candidates if now - c["last"] &lt;= self.window_s] | Assignment / annotation | Updates self.candidates from [c for c in self.candidates if now - c['last'] &lt;= self.window_s]. | Evaluated in Enroller.observe; state changes may affect later calls. | self.candidates |
| 246 | best, score = None, -1.0 | Assignment / annotation | Updates (best, score) from (None, -1.0). | Evaluated in Enroller.observe; state changes may affect later calls. | (best, score) |
| 247 | for c in self.candidates: | Iteration | Binds c for members of self.candidates. | Repeats the enclosed operations in Enroller.observe. | Loop body |
| 248 | s = float(np.dot(c["mean"], emb)) | Assignment / annotation | Updates s from float(np.dot(c['mean'], emb)). | Evaluated in Enroller.observe; state changes may affect later calls. | s |
| 249 | if s &gt; score: | Conditional | Checks s &gt; score. | Only the matching branch executes in Enroller.observe. | Branch body |
| 250 | best, score = c, s | Assignment / annotation | Updates (best, score) from (c, s). | Evaluated in Enroller.observe; state changes may affect later calls. | (best, score) |
| 251 | if best is None or score &lt; self.same: | Conditional | Checks best is None or score &lt; self.same. | Only the matching branch executes in Enroller.observe. | Branch body |
| 252 | best = {"samples": [], "mean": emb, "last": now} | Assignment / annotation | Updates best from {'samples': [], 'mean': emb, 'last': now}. | Evaluated in Enroller.observe; state changes may affect later calls. | best |
| 253 | self.candidates.append(best) | Function or method call | Applies self.candidates.append to best. | Runs when Enroller.observe reaches the expression. | self.candidates.append |
| 254 | best["samples"].append((emb, thumb)) | Function or method call | Applies best['samples'].append to (emb, thumb). | Runs when Enroller.observe reaches the expression. | best['samples'].append |
| 255 | best["last"] = now | Assignment / annotation | Updates best['last'] from now. | Evaluated in Enroller.observe; state changes may affect later calls. | best['last'] |
| 256 | mean = np.mean([e for e, _ in best["samples"]], axis=0) | Assignment / annotation | Updates mean from np.mean([e for e, _ in best['samples']], axis=0). | Evaluated in Enroller.observe; state changes may affect later calls. | mean |
| 257 | best["mean"] = mean / (np.linalg.norm(mean) or 1.0) | Assignment / annotation | Updates best['mean'] from mean / (np.linalg.norm(mean) or 1.0). | Evaluated in Enroller.observe; state changes may affect later calls. | best['mean'] |
| 258 | if len(best["samples"]) &gt;= self.hits: | Conditional | Checks len(best['samples']) &gt;= self.hits. | Only the matching branch executes in Enroller.observe. | Branch body |
| 259 | self.candidates.remove(best) | Function or method call | Applies self.candidates.remove to best. | Runs when Enroller.observe reaches the expression. | self.candidates.remove |
| 260 | return best["samples"][-self.keep:] | Return | Exits with best['samples'][-self.keep:]. | Control and any result return to the caller. | Caller |
| 261 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | class Faces: | Class definition | Binds Faces with bases object. | Class body is evaluated when the definition is reached. | Faces |
| 265 | """Face detection (YuNet) + recognition (SFace) against the known-people database. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | While auto-save is on, a clearly seen unknown face becomes "Person N" (``FaceDb``), | Statement / continuation | Contributes While auto-save is on, a clearly seen unknown face becomes "Person N" (``FaceDb``), to the surrounding expression, declaration or configuration. | Interpreted in Faces; effects depend on adjacent lines. | Enclosing construct |
| 268 | and a known person's samples grow (up to MAX_SAMPLES) on confident, not identical | Statement / continuation | Contributes and a known person's samples grow (up to MAX_SAMPLES) on confident, not identical to the surrounding expression, declaration or configuration. | Interpreted in Faces; effects depend on adjacent lines. | Enclosing construct |
| 269 | matches, so recognition improves while it runs. Photos in the faces folder | Statement / continuation | Contributes matches, so recognition improves while it runs. Photos in the faces folder to the surrounding expression, declaration or configuration. | Interpreted in Faces; effects depend on adjacent lines. | Enclosing construct |
| 270 | (``&lt;faces_dir&gt;/&lt;Name&gt;/*.jpg``) are imported once as samples of that name. | Statement / continuation | Contributes (``&lt;faces_dir&gt;/&lt;Name&gt;/*.jpg``) are imported once as samples of that name. to the surrounding expression, declaration or configuration. | Interpreted in Faces; effects depend on adjacent lines. | Enclosing construct |
| 271 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in Faces; effects depend on adjacent lines. | Enclosing construct |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | def __init__(self, dirs: list[str], faces_dir: str, db_path: str, match: float = FACE_MATCH) -&gt; None: | Function definition | Binds __init__ with arguments self, dirs: list[str], faces_dir: str, db_path: str, match: float=FACE_MATCH . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 274 | from perception_worker.face_db import FaceDb | Python import | from perception_worker.face_db import FaceDb | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | det_name, rec_name = MODEL_FILES["faces"] | Assignment / annotation | Updates (det_name, rec_name) from MODEL_FILES['faces']. | Evaluated in Faces.__init__; state changes may affect later calls. | (det_name, rec_name) |
| 277 | self.path = find_model(det_name, dirs) | Assignment / annotation | Updates self.path from find_model(det_name, dirs). | Evaluated in Faces.__init__; state changes may affect later calls. | self.path |
| 278 | self.detector = cv2.FaceDetectorYN.create(str(self.path), "", (320, 320), FACE_SCORE, 0.3, 5000) | Assignment / annotation | Updates self.detector from cv2.FaceDetectorYN.create(str(self.path), '', (320, 320), FACE_SCORE, 0.3, 5000). | Evaluated in Faces.__init__; state changes may affect later calls. | self.detector |
| 279 | self.recognizer = cv2.FaceRecognizerSF.create(str(find_model(rec_name, dirs)), "") | Assignment / annotation | Updates self.recognizer from cv2.FaceRecognizerSF.create(str(find_model(rec_name, dirs)), ''). | Evaluated in Faces.__init__; state changes may affect later calls. | self.recognizer |
| 280 | self.db = FaceDb(db_path) | Assignment / annotation | Updates self.db from FaceDb(db_path). | Evaluated in Faces.__init__; state changes may affect later calls. | self.db |
| 281 | self.match = match | Assignment / annotation | Updates self.match from match. | Evaluated in Faces.__init__; state changes may affect later calls. | self.match |
| 282 | self.enroller = Enroller(same=match) | Assignment / annotation | Updates self.enroller from Enroller(same=match). | Evaluated in Faces.__init__; state changes may affect later calls. | self.enroller |
| 283 | self.version = -1 | Assignment / annotation | Updates self.version from -1. | Evaluated in Faces.__init__; state changes may affect later calls. | self.version |
| 284 | self.checked = 0.0 | Assignment / annotation | Updates self.checked from 0.0. | Evaluated in Faces.__init__; state changes may affect later calls. | self.checked |
| 285 | self.auto_save = True | Assignment / annotation | Updates self.auto_save from True. | Evaluated in Faces.__init__; state changes may affect later calls. | self.auto_save |
| 286 | self.ids = np.zeros(0, np.int64) | Assignment / annotation | Updates self.ids from np.zeros(0, np.int64). | Evaluated in Faces.__init__; state changes may affect later calls. | self.ids |
| 287 | self.names: dict[int, str] = {} | Assignment / annotation | Updates self.names from {}. | Evaluated in Faces.__init__; state changes may affect later calls. | self.names |
| 288 | self.counts: dict[int, int] = {} | Assignment / annotation | Updates self.counts from {}. | Evaluated in Faces.__init__; state changes may affect later calls. | self.counts |
| 289 | self.matrix = np.zeros((0, 128), np.float32) | Assignment / annotation | Updates self.matrix from np.zeros((0, 128), np.float32). | Evaluated in Faces.__init__; state changes may affect later calls. | self.matrix |
| 290 | self.last_seen: dict[int, float] = {} | Assignment / annotation | Updates self.last_seen from {}. | Evaluated in Faces.__init__; state changes may affect later calls. | self.last_seen |
| 291 | self.last_added: dict[int, float] = {} | Assignment / annotation | Updates self.last_added from {}. | Evaluated in Faces.__init__; state changes may affect later calls. | self.last_added |
| 292 | self._import_folder(Path(faces_dir).expanduser()) | Function or method call | Applies self._import_folder to Path(faces_dir).expanduser(). | Runs when Faces.__init__ reaches the expression. | self._import_folder |
| 293 | self._reload(force=True) | Function or method call | Applies self._reload to the configured arguments. | Runs when Faces.__init__ reaches the expression. | self._reload |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | # -- gallery -- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | def _detect(self, bgr: np.ndarray) -&gt; np.ndarray: | Function definition | Binds _detect with arguments self, bgr: np.ndarray . | Defines the callable during module or class initialization; body runs on invocation. | _detect |
| 298 | h, w = bgr.shape[:2] | Assignment / annotation | Updates (h, w) from bgr.shape[:2]. | Evaluated in Faces._detect; state changes may affect later calls. | (h, w) |
| 299 | self.detector.setInputSize((w, h)) | Function or method call | Applies self.detector.setInputSize to (w, h). | Runs when Faces._detect reaches the expression. | self.detector.setInputSize |
| 300 | _, faces = self.detector.detect(bgr) | Assignment / annotation | Updates (_, faces) from self.detector.detect(bgr). | Evaluated in Faces._detect; state changes may affect later calls. | (_, faces) |
| 301 | return faces if faces is not None else np.zeros((0, 15), np.float32) | Return | Exits with faces if faces is not None else np.zeros((0, 15), np.float32). | Control and any result return to the caller. | Caller |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | def _embed(self, bgr: np.ndarray, face: np.ndarray) -&gt; tuple[np.ndarray, Optional[bytes]]: | Function definition | Binds _embed with arguments self, bgr: np.ndarray, face: np.ndarray . | Defines the callable during module or class initialization; body runs on invocation. | _embed |
| 304 | aligned = self.recognizer.alignCrop(bgr, face) | Assignment / annotation | Updates aligned from self.recognizer.alignCrop(bgr, face). | Evaluated in Faces._embed; state changes may affect later calls. | aligned |
| 305 | emb = self.recognizer.feature(aligned).reshape(-1).astype(np.float32) | Assignment / annotation | Updates emb from self.recognizer.feature(aligned).reshape(-1).astype(np.float32). | Evaluated in Faces._embed; state changes may affect later calls. | emb |
| 306 | emb /= np.linalg.norm(emb) or 1.0 | Assignment / annotation | Updates emb from np.linalg.norm(emb) or 1.0. | Evaluated in Faces._embed; state changes may affect later calls. | emb |
| 307 | ok, buf = cv2.imencode(".jpg", aligned, [cv2.IMWRITE_JPEG_QUALITY, 85]) | Assignment / annotation | Updates (ok, buf) from cv2.imencode('.jpg', aligned, [cv2.IMWRITE_JPEG_QUALITY, 85]). | Evaluated in Faces._embed; state changes may affect later calls. | (ok, buf) |
| 308 | return emb, (buf.tobytes() if ok else None) | Return | Exits with (emb, buf.tobytes() if ok else None). | Control and any result return to the caller. | Caller |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | def _reload(self, force: bool = False) -&gt; None: | Function definition | Binds _reload with arguments self, force: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | _reload |
| 311 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in Faces._reload; state changes may affect later calls. | now |
| 312 | if not force and now - self.checked &lt; GALLERY_CHECK_S: | Conditional | Checks not force and now - self.checked &lt; GALLERY_CHECK_S. | Only the matching branch executes in Faces._reload. | Branch body |
| 313 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 314 | self.checked = now | Assignment / annotation | Updates self.checked from now. | Evaluated in Faces._reload; state changes may affect later calls. | self.checked |
| 315 | version = self.db.version() | Assignment / annotation | Updates version from self.db.version(). | Evaluated in Faces._reload; state changes may affect later calls. | version |
| 316 | if version == self.version and not force: | Conditional | Checks version == self.version and (not force). | Only the matching branch executes in Faces._reload. | Branch body |
| 317 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 318 | rows = self.db.gallery() | Assignment / annotation | Updates rows from self.db.gallery(). | Evaluated in Faces._reload; state changes may affect later calls. | rows |
| 319 | self.version = version | Assignment / annotation | Updates self.version from version. | Evaluated in Faces._reload; state changes may affect later calls. | self.version |
| 320 | self.auto_save = self.db.auto_save() | Assignment / annotation | Updates self.auto_save from self.db.auto_save(). | Evaluated in Faces._reload; state changes may affect later calls. | self.auto_save |
| 321 | self.ids = np.array([pid for pid, _, _ in rows], np.int64) | Assignment / annotation | Updates self.ids from np.array([pid for pid, _, _ in rows], np.int64). | Evaluated in Faces._reload; state changes may affect later calls. | self.ids |
| 322 | self.names = {pid: name for pid, name, _ in rows} | Assignment / annotation | Updates self.names from {pid: name for pid, name, _ in rows}. | Evaluated in Faces._reload; state changes may affect later calls. | self.names |
| 323 | self.counts = {} | Assignment / annotation | Updates self.counts from {}. | Evaluated in Faces._reload; state changes may affect later calls. | self.counts |
| 324 | for pid, _, _ in rows: | Iteration | Binds (pid, _, _) for members of rows. | Repeats the enclosed operations in Faces._reload. | Loop body |
| 325 | self.counts[pid] = self.counts.get(pid, 0) + 1 | Assignment / annotation | Updates self.counts[pid] from self.counts.get(pid, 0) + 1. | Evaluated in Faces._reload; state changes may affect later calls. | self.counts[pid] |
| 326 | vecs = [np.frombuffer(emb, np.float32) for _, _, emb in rows] | Assignment / annotation | Updates vecs from [np.frombuffer(emb, np.float32) for _, _, emb in rows]. | Evaluated in Faces._reload; state changes may affect later calls. | vecs |
| 327 | self.matrix = np.stack(vecs) if vecs else np.zeros((0, 128), np.float32) | Assignment / annotation | Updates self.matrix from np.stack(vecs) if vecs else np.zeros((0, 128), np.float32). | Evaluated in Faces._reload; state changes may affect later calls. | self.matrix |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | def _import_folder(self, folder: Path) -&gt; None: | Function definition | Binds _import_folder with arguments self, folder: Path . | Defines the callable during module or class initialization; body runs on invocation. | _import_folder |
| 330 | """&lt;folder&gt;/&lt;Name&gt;/*.jpg\|png (or &lt;folder&gt;/&lt;Name&gt;.jpg): the largest face of each new photo.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 331 | if not folder.is_dir(): | Conditional | Checks not folder.is_dir(). | Only the matching branch executes in Faces._import_folder. | Branch body |
| 332 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 333 | images: list[tuple[str, Path]] = [] | Assignment / annotation | Updates images from []. | Evaluated in Faces._import_folder; state changes may affect later calls. | images |
| 334 | for entry in sorted(folder.iterdir()): | Iteration | Binds entry for members of sorted(folder.iterdir()). | Repeats the enclosed operations in Faces._import_folder. | Loop body |
| 335 | if entry.is_dir(): | Conditional | Checks entry.is_dir(). | Only the matching branch executes in Faces._import_folder. | Branch body |
| 336 | images += [(entry.name, p) for p in sorted(entry.iterdir()) if p.suffix.lower() in (".jpg", ".jpeg", ".png")] | Assignment / annotation | Updates images from [(entry.name, p) for p in sorted(entry.iterdir()) if p.suffix.lower() in ('.jpg', '.jpeg', '.png')]. | Evaluated in Faces._import_folder; state changes may affect later calls. | images |
| 337 | elif entry.suffix.lower() in (".jpg", ".jpeg", ".png"): | Conditional | Checks entry.suffix.lower() in ('.jpg', '.jpeg', '.png'). | Only the matching branch executes in Faces._import_folder. | Branch body |
| 338 | images.append((entry.stem, entry)) | Function or method call | Applies images.append to (entry.stem, entry). | Runs when Faces._import_folder reaches the expression. | images.append |
| 339 | for name, path in images: | Iteration | Binds (name, path) for members of images. | Repeats the enclosed operations in Faces._import_folder. | Loop body |
| 340 | key = f"{path.relative_to(folder)}:{path.stat().st_mtime_ns}" | Assignment / annotation | Updates key from f'{path.relative_to(folder)}:{path.stat().st_mtime_ns}'. | Evaluated in Faces._import_folder; state changes may affect later calls. | key |
| 341 | if self.db.imported(key): | Conditional | Checks self.db.imported(key). | Only the matching branch executes in Faces._import_folder. | Branch body |
| 342 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in Faces._import_folder; effects depend on adjacent lines. | Enclosing construct |
| 343 | img = cv2.imread(str(path)) | Assignment / annotation | Updates img from cv2.imread(str(path)). | Evaluated in Faces._import_folder; state changes may affect later calls. | img |
| 344 | faces = self._detect(img) if img is not None else [] | Assignment / annotation | Updates faces from self._detect(img) if img is not None else []. | Evaluated in Faces._import_folder; state changes may affect later calls. | faces |
| 345 | if len(faces): | Conditional | Checks len(faces). | Only the matching branch executes in Faces._import_folder. | Branch body |
| 346 | emb, thumb = self._embed(img, max(faces, key=lambda f: f[2] * f[3])) | Assignment / annotation | Updates (emb, thumb) from self._embed(img, max(faces, key=lambda f: f[2] * f[3])). | Evaluated in Faces._import_folder; state changes may affect later calls. | (emb, thumb) |
| 347 | self.db.add_sample(self.db.person_named(name.replace("_", " ")), emb.tobytes(), thumb, source="photo") | Function or method call | Applies self.db.add_sample to self.db.person_named(name.replace('_', ' ')), emb.tobytes(), thumb. | Runs when Faces._import_folder reaches the expression. | self.db.add_sample |
| 348 | self.db.mark_imported(key) | Function or method call | Applies self.db.mark_imported to key. | Runs when Faces._import_folder reaches the expression. | self.db.mark_imported |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in Faces; effects depend on adjacent lines. | Enclosing construct |
| 351 | def people(self) -&gt; int: | Function definition | Binds people with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | people |
| 352 | return self.db.count() | Return | Exits with self.db.count(). | Control and any result return to the caller. | Caller |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | # -- one frame -- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | def run(self, bgr: np.ndarray) -&gt; list[dict[str, Any]]: | Function definition | Binds run with arguments self, bgr: np.ndarray . | Defines the callable during module or class initialization; body runs on invocation. | run |
| 357 | self._reload() | Function or method call | Applies self._reload to the configured arguments. | Runs when Faces.run reaches the expression. | self._reload |
| 358 | now, wall = time.monotonic(), time.time() | Assignment / annotation | Updates (now, wall) from (time.monotonic(), time.time()). | Evaluated in Faces.run; state changes may affect later calls. | (now, wall) |
| 359 | out = [] | Assignment / annotation | Updates out from []. | Evaluated in Faces.run; state changes may affect later calls. | out |
| 360 | changed = False | Assignment / annotation | Updates changed from False. | Evaluated in Faces.run; state changes may affect later calls. | changed |
| 361 | for f in self._detect(bgr): | Iteration | Binds f for members of self._detect(bgr). | Repeats the enclosed operations in Faces.run. | Loop body |
| 362 | x, y, fw, fh = (float(v) for v in f[:4]) | Assignment / annotation | Updates (x, y, fw, fh) from (float(v) for v in f[:4]). | Evaluated in Faces.run; state changes may affect later calls. | (x, y, fw, fh) |
| 363 | score = float(f[14]) | Assignment / annotation | Updates score from float(f[14]). | Evaluated in Faces.run; state changes may affect later calls. | score |
| 364 | emb, thumb = self._embed(bgr, f) | Assignment / annotation | Updates (emb, thumb) from self._embed(bgr, f). | Evaluated in Faces.run; state changes may affect later calls. | (emb, thumb) |
| 365 | clear = score &gt;= ENROLL_SCORE and min(fw, fh) &gt;= ENROLL_MIN_PX | Assignment / annotation | Updates clear from score &gt;= ENROLL_SCORE and min(fw, fh) &gt;= ENROLL_MIN_PX. | Evaluated in Faces.run; state changes may affect later calls. | clear |
| 366 | person, similarity, new = None, None, False | Assignment / annotation | Updates (person, similarity, new) from (None, None, False). | Evaluated in Faces.run; state changes may affect later calls. | (person, similarity, new) |
| 367 | if len(self.matrix): | Conditional | Checks len(self.matrix). | Only the matching branch executes in Faces.run. | Branch body |
| 368 | sims = self.matrix @ emb | Assignment / annotation | Updates sims from self.matrix @ emb. | Evaluated in Faces.run; state changes may affect later calls. | sims |
| 369 | i = int(np.argmax(sims)) | Assignment / annotation | Updates i from int(np.argmax(sims)). | Evaluated in Faces.run; state changes may affect later calls. | i |
| 370 | similarity = round(float(sims[i]), 3) | Assignment / annotation | Updates similarity from round(float(sims[i]), 3). | Evaluated in Faces.run; state changes may affect later calls. | similarity |
| 371 | if sims[i] &gt;= self.match: | Conditional | Checks sims[i] &gt;= self.match. | Only the matching branch executes in Faces.run. | Branch body |
| 372 | person = int(self.ids[i]) | Assignment / annotation | Updates person from int(self.ids[i]). | Evaluated in Faces.run; state changes may affect later calls. | person |
| 373 | if person is not None: | Conditional | Checks person is not None. | Only the matching branch executes in Faces.run. | Branch body |
| 374 | if now - self.last_seen.get(person, 0.0) &gt;= SEEN_EVERY_S: | Conditional | Checks now - self.last_seen.get(person, 0.0) &gt;= SEEN_EVERY_S. | Only the matching branch executes in Faces.run. | Branch body |
| 375 | self.last_seen[person] = now | Assignment / annotation | Updates self.last_seen[person] from now. | Evaluated in Faces.run; state changes may affect later calls. | self.last_seen[person] |
| 376 | self.db.seen(person, wall) | Function or method call | Applies self.db.seen to person, wall. | Runs when Faces.run reaches the expression. | self.db.seen |
| 377 | if (self.auto_save and clear and similarity is not None and AUGMENT_MIN &lt;= similarity &lt; AUGMENT_MAX | Conditional | Checks self.auto_save and clear and (similarity is not None) and (AUGMENT_MIN &lt;= similarity &lt; AUGMENT_MAX) and (self.counts.get(person, 0) &lt; MAX_SAMPLES) and (now - s…. | Only the matching branch executes in Faces.run. | Branch body |
| 378 | and self.counts.get(person, 0) &lt; MAX_SAMPLES and now - self.last_added.get(person, 0.0) &gt;= AUGMENT_EVERY_S): | Function or method call | Applies self.counts.get to person, 0. | Runs when Faces.run reaches the expression. | self.counts.get |
| 379 | self.last_added[person] = now | Assignment / annotation | Updates self.last_added[person] from now. | Evaluated in Faces.run; state changes may affect later calls. | self.last_added[person] |
| 380 | self.db.add_sample(person, emb.tobytes(), thumb) | Function or method call | Applies self.db.add_sample to person, emb.tobytes(), thumb. | Runs when Faces.run reaches the expression. | self.db.add_sample |
| 381 | changed = True | Assignment / annotation | Updates changed from True. | Evaluated in Faces.run; state changes may affect later calls. | changed |
| 382 | elif self.auto_save and clear: | Conditional | Checks self.auto_save and clear. | Only the matching branch executes in Faces.run. | Branch body |
| 383 | confirmed = self.enroller.observe(emb, thumb, now) | Assignment / annotation | Updates confirmed from self.enroller.observe(emb, thumb, now). | Evaluated in Faces.run; state changes may affect later calls. | confirmed |
| 384 | if confirmed: | Conditional | Checks confirmed. | Only the matching branch executes in Faces.run. | Branch body |
| 385 | person, name = self.db.add_auto_person([(e.tobytes(), t) for e, t in confirmed]) | Assignment / annotation | Updates (person, name) from self.db.add_auto_person([(e.tobytes(), t) for e, t in confirmed]). | Evaluated in Faces.run; state changes may affect later calls. | (person, name) |
| 386 | self.names[person] = name | Assignment / annotation | Updates self.names[person] from name. | Evaluated in Faces.run; state changes may affect later calls. | self.names[person] |
| 387 | self.last_seen[person] = self.last_added[person] = now | Assignment / annotation | Updates self.last_seen[person], self.last_added[person] from now. | Evaluated in Faces.run; state changes may affect later calls. | self.last_seen[person], self.last_added[person] |
| 388 | new = changed = True | Assignment / annotation | Updates new, changed from True. | Evaluated in Faces.run; state changes may affect later calls. | new, changed |
| 389 | out.append({ | Function or method call | Applies out.append to {'name': self.names.get(person) if person is not None else None, 'person_id': person, 'new': new, 'similarity': similarity, 'confidence': round(…. | Runs when Faces.run reaches the expression. | out.append |
| 390 | "name": self.names.get(person) if person is not None else None, | Function or method call | Applies self.names.get to person. | Runs when Faces.run reaches the expression. | self.names.get |
| 391 | "person_id": person, | Statement / continuation | Contributes "person_id": person, to the surrounding expression, declaration or configuration. | Interpreted in Faces.run; effects depend on adjacent lines. | Enclosing construct |
| 392 | "new": new, | Statement / continuation | Contributes "new": new, to the surrounding expression, declaration or configuration. | Interpreted in Faces.run; effects depend on adjacent lines. | Enclosing construct |
| 393 | "similarity": similarity, | Statement / continuation | Contributes "similarity": similarity, to the surrounding expression, declaration or configuration. | Interpreted in Faces.run; effects depend on adjacent lines. | Enclosing construct |
| 394 | "confidence": round(score, 3), | Function or method call | Applies round to score, 3. | Runs when Faces.run reaches the expression. | round |
| 395 | "box": box(x, y, x + fw, y + fh), | Function or method call | Applies box to x, y, x + fw, y + fh. | Runs when Faces.run reaches the expression. | box |
| 396 | "thumbnail": "data:image/jpeg;base64," + base64.b64encode(thumb).decode() if thumb and len(out) &lt; MAX_THUMBS else None, | Function or method call | Applies base64.b64encode(thumb).decode to the configured arguments. | Runs when Faces.run reaches the expression. | base64.b64encode(thumb).decode |
| 397 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in Faces.run; effects depend on adjacent lines. | Enclosing construct |
| 398 | if changed: | Conditional | Checks changed. | Only the matching branch executes in Faces.run. | Branch body |
| 399 | self._reload(force=True) | Function or method call | Applies self._reload to the configured arguments. | Runs when Faces.run reaches the expression. | self._reload |
| 400 | return out | Return | Exits with out. | Control and any result return to the caller. | Caller |
| 401 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 | class Obstacles: | Class definition | Binds Obstacles with bases object. | Class body is evaluated when the definition is reached. | Obstacles |
| 404 | """Obstacles from a depth image: near surfaces, split at depth steps, floor bands left out. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 | A heuristic without camera intrinsics or mounting pose: distances are the depth the | Statement / continuation | Contributes A heuristic without camera intrinsics or mounting pose: distances are the depth the to the surrounding expression, declaration or configuration. | Interpreted in Obstacles; effects depend on adjacent lines. | Enclosing construct |
| 407 | camera measured (10th percentile of the surface), zones follow ``zones``. | Statement / continuation | Contributes camera measured (10th percentile of the surface), zones follow ``zones``. to the surrounding expression, declaration or configuration. | Interpreted in Obstacles; effects depend on adjacent lines. | Enclosing construct |
| 408 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in Obstacles; effects depend on adjacent lines. | Enclosing construct |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | path = None | Assignment / annotation | Updates path from None. | Evaluated in Obstacles; state changes may affect later calls. | path |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | def __init__(self, zones: dict[str, float]) -&gt; None: | Function definition | Binds __init__ with arguments self, zones: dict[str, float] . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 413 | self.zones = zones | Assignment / annotation | Updates self.zones from zones. | Evaluated in Obstacles.__init__; state changes may affect later calls. | self.zones |
| 414 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 415 | def run(self, depth: np.ndarray) -&gt; dict[str, Any]: | Function definition | Binds run with arguments self, depth: np.ndarray . | Defines the callable during module or class initialization; body runs on invocation. | run |
| 416 | h, w = depth.shape | Assignment / annotation | Updates (h, w) from depth.shape. | Evaluated in Obstacles.run; state changes may affect later calls. | (h, w) |
| 417 | s = max(1, w // DEPTH_WORK_WIDTH) | Assignment / annotation | Updates s from max(1, w // DEPTH_WORK_WIDTH). | Evaluated in Obstacles.run; state changes may affect later calls. | s |
| 418 | d = depth[::s, ::s] | Assignment / annotation | Updates d from depth[::s, ::s]. | Evaluated in Obstacles.run; state changes may affect later calls. | d |
| 419 | z = self.zones | Assignment / annotation | Updates z from self.zones. | Evaluated in Obstacles.run; state changes may affect later calls. | z |
| 420 | valid = (d &gt; z["min_m"]) & (d &lt; z["max_m"]) | Assignment / annotation | Updates valid from (d &gt; z['min_m']) & (d &lt; z['max_m']). | Evaluated in Obstacles.run; state changes may affect later calls. | valid |
| 421 | gy, gx = np.gradient(np.where(valid, d, 0.0)) | Assignment / annotation | Updates (gy, gx) from np.gradient(np.where(valid, d, 0.0)). | Evaluated in Obstacles.run; state changes may affect later calls. | (gy, gx) |
| 422 | edges = (np.abs(gx) &gt; DEPTH_EDGE_M) \| (np.abs(gy) &gt; DEPTH_EDGE_M) | Assignment / annotation | Updates edges from (np.abs(gx) &gt; DEPTH_EDGE_M) \| (np.abs(gy) &gt; DEPTH_EDGE_M). | Evaluated in Obstacles.run; state changes may affect later calls. | edges |
| 423 | mask = (valid & (d &lt; OBSTACLE_RANGE_M) & ~edges).astype(np.uint8) | Assignment / annotation | Updates mask from (valid & (d &lt; OBSTACLE_RANGE_M) & ~edges).astype(np.uint8). | Evaluated in Obstacles.run; state changes may affect later calls. | mask |
| 424 | mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) | Assignment / annotation | Updates mask from cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)). | Evaluated in Obstacles.run; state changes may affect later calls. | mask |
| 425 | n, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8) | Assignment / annotation | Updates (n, labels, stats, _) from cv2.connectedComponentsWithStats(mask, connectivity=8). | Evaluated in Obstacles.run; state changes may affect later calls. | (n, labels, stats, _) |
| 426 | mh, mw = mask.shape | Assignment / annotation | Updates (mh, mw) from mask.shape. | Evaluated in Obstacles.run; state changes may affect later calls. | (mh, mw) |
| 427 | min_area = max(12, int(0.003 * mask.size)) | Assignment / annotation | Updates min_area from max(12, int(0.003 * mask.size)). | Evaluated in Obstacles.run; state changes may affect later calls. | min_area |
| 428 | found = [] | Assignment / annotation | Updates found from []. | Evaluated in Obstacles.run; state changes may affect later calls. | found |
| 429 | for i in range(1, n): | Iteration | Binds i for members of range(1, n). | Repeats the enclosed operations in Obstacles.run. | Loop body |
| 430 | x, y, bw, bh, area = (int(v) for v in stats[i]) | Assignment / annotation | Updates (x, y, bw, bh, area) from (int(v) for v in stats[i]). | Evaluated in Obstacles.run; state changes may affect later calls. | (x, y, bw, bh, area) |
| 431 | if area &lt; min_area: | Conditional | Checks area &lt; min_area. | Only the matching branch executes in Obstacles.run. | Branch body |
| 432 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in Obstacles.run; effects depend on adjacent lines. | Enclosing construct |
| 433 | # Floor: a wide, flat band (a wall in front is wide but tall, and stays). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 434 | if bw &gt;= 0.6 * mw and (bh &lt;= 0.2 * mh or y + bh &gt;= mh - 1 and bh &lt;= 0.5 * mh): | Conditional | Checks bw &gt;= 0.6 * mw and (bh &lt;= 0.2 * mh or (y + bh &gt;= mh - 1 and bh &lt;= 0.5 * mh)). | Only the matching branch executes in Obstacles.run. | Branch body |
| 435 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in Obstacles.run; effects depend on adjacent lines. | Enclosing construct |
| 436 | dist = float(np.percentile(d[labels == i], 10)) | Assignment / annotation | Updates dist from float(np.percentile(d[labels == i], 10)). | Evaluated in Obstacles.run; state changes may affect later calls. | dist |
| 437 | zone = "warning" if dist &lt; z["warning_m"] else "caution" if dist &lt; z["caution_m"] else "safe" | Assignment / annotation | Updates zone from 'warning' if dist &lt; z['warning_m'] else 'caution' if dist &lt; z['caution_m'] else 'safe'. | Evaluated in Obstacles.run; state changes may affect later calls. | zone |
| 438 | found.append({"type": "obstacle", "distance_m": round(dist, 2), "zone": zone, | Function or method call | Applies found.append to {'type': 'obstacle', 'distance_m': round(dist, 2), 'zone': zone, 'box': box(x * s, y * s, min(w, (x + bw) * s), min(h, (y + bh) * s))}. | Runs when Obstacles.run reaches the expression. | found.append |
| 439 | "box": box(x * s, y * s, min(w, (x + bw) * s), min(h, (y + bh) * s))}) | Function or method call | Applies box to x * s, y * s, min(w, (x + bw) * s), min(h, (y + bh) * s). | Runs when Obstacles.run reaches the expression. | box |
| 440 | found.sort(key=lambda o: o["distance_m"]) | Function or method call | Applies found.sort to the configured arguments. | Runs when Obstacles.run reaches the expression. | found.sort |
| 441 | for i, o in enumerate(found, 1): | Iteration | Binds (i, o) for members of enumerate(found, 1). | Repeats the enclosed operations in Obstacles.run. | Loop body |
| 442 | o["id"] = i | Assignment / annotation | Updates o['id'] from i. | Evaluated in Obstacles.run; state changes may affect later calls. | o['id'] |
| 443 | return { | Return | Exits with {'obstacles': found, 'warning': sum((o['zone'] == 'warning' for o in found)), 'caution': sum((o['zone'] == 'caution' for o in found)), 'safe': s…. | Control and any result return to the caller. | Caller |
| 444 | "obstacles": found, | Statement / continuation | Contributes "obstacles": found, to the surrounding expression, declaration or configuration. | Interpreted in Obstacles.run; effects depend on adjacent lines. | Enclosing construct |
| 445 | "warning": sum(o["zone"] == "warning" for o in found), | Function or method call | Applies sum to (o['zone'] == 'warning' for o in found). | Runs when Obstacles.run reaches the expression. | sum |
| 446 | "caution": sum(o["zone"] == "caution" for o in found), | Function or method call | Applies sum to (o['zone'] == 'caution' for o in found). | Runs when Obstacles.run reaches the expression. | sum |
| 447 | "safe": sum(o["zone"] == "safe" for o in found), | Function or method call | Applies sum to (o['zone'] == 'safe' for o in found). | Runs when Obstacles.run reaches the expression. | sum |
| 448 | "closest_m": found[0]["distance_m"] if found else None, | Statement / continuation | Contributes "closest_m": found[0]["distance_m"] if found else None, to the surrounding expression, declaration or configuration. | Interpreted in Obstacles.run; effects depend on adjacent lines. | Enclosing construct |
| 449 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 452 | # ---- engine ---------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 453 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 454 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 455 | class Engine: | Class definition | Binds Engine with bases object. | Class body is evaluated when the definition is reached. | Engine |
| 456 | """The loaded functions and one frame's processing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 457 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 458 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 459 | self.loaded: dict[str, Any] = {} | Assignment / annotation | Updates self.loaded from {}. | Evaluated in Engine.__init__; state changes may affect later calls. | self.loaded |
| 460 | self.errors: dict[str, str] = {} | Assignment / annotation | Updates self.errors from {}. | Evaluated in Engine.__init__; state changes may affect later calls. | self.errors |
| 461 | self.zones = dict(ZONES) | Assignment / annotation | Updates self.zones from dict(ZONES). | Evaluated in Engine.__init__; state changes may affect later calls. | self.zones |
| 462 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 463 | def configure(self, header: dict[str, Any]) -&gt; dict[str, Any]: | Function definition | Binds configure with arguments self, header: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | configure |
| 464 | wanted = [f for f in header.get("functions", []) if f in FUNCTIONS] | Assignment / annotation | Updates wanted from [f for f in header.get('functions', []) if f in FUNCTIONS]. | Evaluated in Engine.configure; state changes may affect later calls. | wanted |
| 465 | dirs = [str(d) for d in header.get("model_dirs", [])] | Assignment / annotation | Updates dirs from [str(d) for d in header.get('model_dirs', [])]. | Evaluated in Engine.configure; state changes may affect later calls. | dirs |
| 466 | conf = float(header.get("confidence", 0.4)) | Assignment / annotation | Updates conf from float(header.get('confidence', 0.4)). | Evaluated in Engine.configure; state changes may affect later calls. | conf |
| 467 | imgsz = int(header.get("image_size", 640)) | Assignment / annotation | Updates imgsz from int(header.get('image_size', 640)). | Evaluated in Engine.configure; state changes may affect later calls. | imgsz |
| 468 | self.zones = {**ZONES, **{k: float(v) for k, v in (header.get("zones") or {}).items() if k in ZONES}} | Assignment / annotation | Updates self.zones from {**ZONES, **{k: float(v) for k, v in (header.get('zones') or {}).items() if k in ZONES}}. | Evaluated in Engine.configure; state changes may affect later calls. | self.zones |
| 469 | if "obstacles" in self.loaded: | Conditional | Checks 'obstacles' in self.loaded. | Only the matching branch executes in Engine.configure. | Branch body |
| 470 | self.loaded["obstacles"].zones = self.zones | Assignment / annotation | Updates self.loaded['obstacles'].zones from self.zones. | Evaluated in Engine.configure; state changes may affect later calls. | self.loaded['obstacles'].zones |
| 471 | for key in list(self.loaded): | Iteration | Binds key for members of list(self.loaded). | Repeats the enclosed operations in Engine.configure. | Loop body |
| 472 | if key not in wanted: | Conditional | Checks key not in wanted. | Only the matching branch executes in Engine.configure. | Branch body |
| 473 | del self.loaded[key] | Statement / continuation | Contributes del self.loaded[key] to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 474 | self.errors = {k: v for k, v in self.errors.items() if k in wanted} | Assignment / annotation | Updates self.errors from {k: v for k, v in self.errors.items() if k in wanted}. | Evaluated in Engine.configure; state changes may affect later calls. | self.errors |
| 475 | gc.collect() | Function or method call | Applies gc.collect to the configured arguments. | Runs when Engine.configure reaches the expression. | gc.collect |
| 476 | for key in wanted: | Iteration | Binds key for members of wanted. | Repeats the enclosed operations in Engine.configure. | Loop body |
| 477 | if key in self.loaded: | Conditional | Checks key in self.loaded. | Only the matching branch executes in Engine.configure. | Branch body |
| 478 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 479 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 480 | if key == "detections": | Conditional | Checks key == 'detections'. | Only the matching branch executes in Engine.configure. | Branch body |
| 481 | self.loaded[key] = Detections(dirs, conf, imgsz) | Assignment / annotation | Updates self.loaded[key] from Detections(dirs, conf, imgsz). | Evaluated in Engine.configure; state changes may affect later calls. | self.loaded[key] |
| 482 | elif key == "poses": | Conditional | Checks key == 'poses'. | Only the matching branch executes in Engine.configure. | Branch body |
| 483 | self.loaded[key] = Poses(dirs, conf, imgsz) | Assignment / annotation | Updates self.loaded[key] from Poses(dirs, conf, imgsz). | Evaluated in Engine.configure; state changes may affect later calls. | self.loaded[key] |
| 484 | elif key == "faces": | Conditional | Checks key == 'faces'. | Only the matching branch executes in Engine.configure. | Branch body |
| 485 | self.loaded[key] = Faces(dirs, str(header.get("faces_dir", "")), str(header["faces_db"]), | Assignment / annotation | Updates self.loaded[key] from Faces(dirs, str(header.get('faces_dir', '')), str(header['faces_db']), float(header.get('face_match') or FACE_MATCH)). | Evaluated in Engine.configure; state changes may affect later calls. | self.loaded[key] |
| 486 | float(header.get("face_match") or FACE_MATCH)) | Function or method call | Applies float to header.get('face_match') or FACE_MATCH. | Runs when Engine.configure reaches the expression. | float |
| 487 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 488 | self.loaded[key] = Obstacles(self.zones) | Assignment / annotation | Updates self.loaded[key] from Obstacles(self.zones). | Evaluated in Engine.configure; state changes may affect later calls. | self.loaded[key] |
| 489 | self.errors.pop(key, None) | Function or method call | Applies self.errors.pop to key, None. | Runs when Engine.configure reaches the expression. | self.errors.pop |
| 490 | except Exception as exc:  # a missing model or library is reported, the others still run | Statement / continuation | Contributes except Exception as exc: # a missing model or library is reported, the others still run to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 491 | self.errors[key] = f"{type(exc).__name__}: {exc}" | Assignment / annotation | Updates self.errors[key] from f'{type(exc).__name__}: {exc}'. | Evaluated in Engine.configure; state changes may affect later calls. | self.errors[key] |
| 492 | faces = self.loaded.get("faces") | Assignment / annotation | Updates faces from self.loaded.get('faces'). | Evaluated in Engine.configure; state changes may affect later calls. | faces |
| 493 | return { | Return | Exits with {'op': 'configured', 'functions': {k: {'loaded': k in self.loaded, 'error': self.errors.get(k), 'model': getattr(self.loaded.get(k), 'path', Non…. | Control and any result return to the caller. | Caller |
| 494 | "op": "configured", | Statement / continuation | Contributes "op": "configured", to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 495 | "functions": { | Statement / continuation | Contributes "functions": { to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 496 | k: {"loaded": k in self.loaded, "error": self.errors.get(k), | Function or method call | Applies self.errors.get to k. | Runs when Engine.configure reaches the expression. | self.errors.get |
| 497 | "model": getattr(self.loaded.get(k), "path", None) and Path(self.loaded[k].path).name} | Function or method call | Applies getattr to self.loaded.get(k), 'path', None. | Runs when Engine.configure reaches the expression. | getattr |
| 498 | for k in wanted | Statement / continuation | Contributes for k in wanted to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 499 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 500 | "gallery_people": faces.people if faces else None, | Statement / continuation | Contributes "gallery_people": faces.people if faces else None, to the surrounding expression, declaration or configuration. | Interpreted in Engine.configure; effects depend on adjacent lines. | Enclosing construct |
| 501 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 502 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 503 | def process(self, header: dict[str, Any], blobs: list[bytes]) -&gt; tuple[dict[str, Any], list[bytes]]: | Function definition | Binds process with arguments self, header: dict[str, Any], blobs: list[bytes] . | Defines the callable during module or class initialization; body runs on invocation. | process |
| 504 | out: dict[str, Any] = {"op": "result", "seq": header.get("seq"), "timings_ms": {}, "errors": {}} | Assignment / annotation | Updates out from {'op': 'result', 'seq': header.get('seq'), 'timings_ms': {}, 'errors': {}}. | Evaluated in Engine.process; state changes may affect later calls. | out |
| 505 | out_blobs: list[bytes] = [] | Assignment / annotation | Updates out_blobs from []. | Evaluated in Engine.process; state changes may affect later calls. | out_blobs |
| 506 | color_meta, depth_meta = header.get("color"), header.get("depth") | Assignment / annotation | Updates (color_meta, depth_meta) from (header.get('color'), header.get('depth')). | Evaluated in Engine.process; state changes may affect later calls. | (color_meta, depth_meta) |
| 507 | bgr = depth = None | Assignment / annotation | Updates bgr, depth from None. | Evaluated in Engine.process; state changes may affect later calls. | bgr, depth |
| 508 | t0 = time.perf_counter() | Assignment / annotation | Updates t0 from time.perf_counter(). | Evaluated in Engine.process; state changes may affect later calls. | t0 |
| 509 | if color_meta is not None: | Conditional | Checks color_meta is not None. | Only the matching branch executes in Engine.process. | Branch body |
| 510 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Engine.process; effects depend on adjacent lines. | Enclosing construct |
| 511 | bgr = to_bgr(decode(color_meta, blobs[color_meta["blob"]]), color_meta) | Assignment / annotation | Updates bgr from to_bgr(decode(color_meta, blobs[color_meta['blob']]), color_meta). | Evaluated in Engine.process; state changes may affect later calls. | bgr |
| 512 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in Engine.process; effects depend on adjacent lines. | Enclosing construct |
| 513 | out["errors"]["color"] = f"colour frame: {exc}" | Assignment / annotation | Updates out['errors']['color'] from f'colour frame: {exc}'. | Evaluated in Engine.process; state changes may affect later calls. | out['errors']['color'] |
| 514 | if depth_meta is not None and "obstacles" in self.loaded: | Conditional | Checks depth_meta is not None and 'obstacles' in self.loaded. | Only the matching branch executes in Engine.process. | Branch body |
| 515 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Engine.process; effects depend on adjacent lines. | Enclosing construct |
| 516 | depth = to_metres(decode(depth_meta, blobs[depth_meta["blob"]])) | Assignment / annotation | Updates depth from to_metres(decode(depth_meta, blobs[depth_meta['blob']])). | Evaluated in Engine.process; state changes may affect later calls. | depth |
| 517 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in Engine.process; effects depend on adjacent lines. | Enclosing construct |
| 518 | out["errors"]["depth"] = f"depth frame: {exc}" | Assignment / annotation | Updates out['errors']['depth'] from f'depth frame: {exc}'. | Evaluated in Engine.process; state changes may affect later calls. | out['errors']['depth'] |
| 519 | out["timings_ms"]["decode"] = round((time.perf_counter() - t0) * 1000, 1) | Assignment / annotation | Updates out['timings_ms']['decode'] from round((time.perf_counter() - t0) * 1000, 1). | Evaluated in Engine.process; state changes may affect later calls. | out['timings_ms']['decode'] |
| 520 | for key, fn in self.loaded.items(): | Iteration | Binds (key, fn) for members of self.loaded.items(). | Repeats the enclosed operations in Engine.process. | Loop body |
| 521 | frame = depth if key == "obstacles" else bgr | Assignment / annotation | Updates frame from depth if key == 'obstacles' else bgr. | Evaluated in Engine.process; state changes may affect later calls. | frame |
| 522 | if frame is None: | Conditional | Checks frame is None. | Only the matching branch executes in Engine.process. | Branch body |
| 523 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in Engine.process; effects depend on adjacent lines. | Enclosing construct |
| 524 | t = time.perf_counter() | Assignment / annotation | Updates t from time.perf_counter(). | Evaluated in Engine.process; state changes may affect later calls. | t |
| 525 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Engine.process; effects depend on adjacent lines. | Enclosing construct |
| 526 | out[key] = fn.run(frame) | API call | Invokes fn.run with the resolved arguments. | frame. Runs in Engine.process. | fn.run |
| 527 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in Engine.process; effects depend on adjacent lines. | Enclosing construct |
| 528 | out["errors"][key] = f"{type(exc).__name__}: {exc}" | Assignment / annotation | Updates out['errors'][key] from f'{type(exc).__name__}: {exc}'. | Evaluated in Engine.process; state changes may affect later calls. | out['errors'][key] |
| 529 | out["timings_ms"][key] = round((time.perf_counter() - t) * 1000, 1) | Assignment / annotation | Updates out['timings_ms'][key] from round((time.perf_counter() - t) * 1000, 1). | Evaluated in Engine.process; state changes may affect later calls. | out['timings_ms'][key] |
| 530 | t = time.perf_counter() | Assignment / annotation | Updates t from time.perf_counter(). | Evaluated in Engine.process; state changes may affect later calls. | t |
| 531 | if bgr is not None: | Conditional | Checks bgr is not None. | Only the matching branch executes in Engine.process. | Branch body |
| 532 | out["color_blob"] = len(out_blobs) | Assignment / annotation | Updates out['color_blob'] from len(out_blobs). | Evaluated in Engine.process; state changes may affect later calls. | out['color_blob'] |
| 533 | out_blobs.append(jpeg(bgr)) | Function or method call | Applies out_blobs.append to jpeg(bgr). | Runs when Engine.process reaches the expression. | out_blobs.append |
| 534 | if depth is not None: | Conditional | Checks depth is not None. | Only the matching branch executes in Engine.process. | Branch body |
| 535 | out["depth_blob"] = len(out_blobs) | Assignment / annotation | Updates out['depth_blob'] from len(out_blobs). | Evaluated in Engine.process; state changes may affect later calls. | out['depth_blob'] |
| 536 | out_blobs.append(jpeg(colorize_depth(depth, self.zones))) | Function or method call | Applies out_blobs.append to jpeg(colorize_depth(depth, self.zones)). | Runs when Engine.process reaches the expression. | out_blobs.append |
| 537 | out["timings_ms"]["encode"] = round((time.perf_counter() - t) * 1000, 1) | Assignment / annotation | Updates out['timings_ms']['encode'] from round((time.perf_counter() - t) * 1000, 1). | Evaluated in Engine.process; state changes may affect later calls. | out['timings_ms']['encode'] |
| 538 | return out, out_blobs | Return | Exits with (out, out_blobs). | Control and any result return to the caller. | Caller |

<a id="f-f5d0398378a04d"></a>

#### 10.377 Booster_T2/dashboard/backend/perception_worker/protocol.py

- Package and format — · python · dashboard Python service. 64 lines.
- Role Framing between the dashboard backend and its perception worker process..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/perception_worker/__main__.py](#f-a6d0878ecd76cd), [Booster_T2/dashboard/backend/tests/fake_perception_worker.py](#f-117ba3a6b21fcc).
- Definitions ProtocolError L21, encode L25, write_message L30, read_message L35, stream_reader L50, read L53.

**Original source with line numbers**

```python
    1  """Framing between the dashboard backend and its perception worker process.
    2  
    3  One message = a 4-byte big-endian length, a UTF-8 JSON header of that length,
    4  then the binary blobs the header lists (``"blobs": [len, ...]``) back to back.
    5  Frames go to the worker this way; results (with JPEGs) come back the same way.
    6  Pure standard library: the backend imports this module, never the worker's
    7  image stack.
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  import json
   13  import struct
   14  from typing import Any, BinaryIO, Callable, Optional
   15  
   16  HEADER = struct.Struct(">I")
   17  # A header larger than this is a broken stream, not a message.
   18  MAX_HEADER = 4 * 1024 * 1024
   19  
   20  
   21  class ProtocolError(RuntimeError):
   22      """The stream broke (peer gone, or bytes that are not a message)."""
   23  
   24  
   25  def encode(header: dict[str, Any], blobs: tuple[bytes, ...] | list[bytes] = ()) -> bytes:
   26      head = json.dumps({**header, "blobs": [len(b) for b in blobs]}, separators=(",", ":")).encode()
   27      return HEADER.pack(len(head)) + head + b"".join(blobs)
   28  
   29  
   30  def write_message(out: BinaryIO, header: dict[str, Any], blobs: tuple[bytes, ...] | list[bytes] = ()) -> None:
   31      out.write(encode(header, blobs))
   32      out.flush()
   33  
   34  
   35  def read_message(read: Callable[[int], bytes]) -> tuple[dict[str, Any], list[bytes]]:
   36      """One message; ``read(n)`` returns exactly n bytes or raises ProtocolError."""
   37      (size,) = HEADER.unpack(read(HEADER.size))
   38      if size > MAX_HEADER:
   39          raise ProtocolError(f"message header of {size} bytes")
   40      try:
   41          header = json.loads(read(size))
   42      except ValueError as exc:
   43          raise ProtocolError(f"message header is not JSON: {exc}") from exc
   44      if not isinstance(header, dict):
   45          raise ProtocolError("message header is not an object")
   46      blobs = [read(int(n)) for n in header.pop("blobs", [])]
   47      return header, blobs
   48  
   49  
   50  def stream_reader(stream: BinaryIO) -> Callable[[int], bytes]:
   51      """``read(n)`` over a blocking binary stream."""
   52  
   53      def read(n: int) -> bytes:
   54          chunks: list[bytes] = []
   55          left = n
   56          while left:
   57              chunk: Optional[bytes] = stream.read(left)
   58              if not chunk:
   59                  raise ProtocolError("stream closed")
   60              chunks.append(chunk)
   61              left -= len(chunk)
   62          return b"".join(chunks)
   63  
   64      return read
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Framing between the dashboard backend and its perception worker process. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | One message = a 4-byte big-endian length, a UTF-8 JSON header of that length, | Statement / continuation | Contributes One message = a 4-byte big-endian length, a UTF-8 JSON header of that length, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | then the binary blobs the header lists (``"blobs": [len, ...]``) back to back. | Statement / continuation | Contributes then the binary blobs the header lists (``"blobs": [len, ...]``) back to back. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Frames go to the worker this way; results (with JPEGs) come back the same way. | Statement / continuation | Contributes Frames go to the worker this way; results (with JPEGs) come back the same way. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Pure standard library: the backend imports this module, never the worker's | Statement / continuation | Contributes Pure standard library: the backend imports this module, never the worker's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | image stack. | Statement / continuation | Contributes image stack. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import struct | Python import | import struct | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from typing import Any, BinaryIO, Callable, Optional | Python import | from typing import Any, BinaryIO, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | HEADER = struct.Struct("&gt;I") | Assignment / annotation | Updates HEADER from struct.Struct('&gt;I'). | Evaluated in module / file scope; state changes may affect later calls. | HEADER |
| 17 | # A header larger than this is a broken stream, not a message. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | MAX_HEADER = 4 * 1024 * 1024 | Assignment / annotation | Updates MAX_HEADER from 4 * 1024 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_HEADER |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | class ProtocolError(RuntimeError): | Class definition | Binds ProtocolError with bases RuntimeError. | Class body is evaluated when the definition is reached. | ProtocolError |
| 22 | """The stream broke (peer gone, or bytes that are not a message).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def encode(header: dict[str, Any], blobs: tuple[bytes, ...] \| list[bytes] = ()) -&gt; bytes: | Function definition | Binds encode with arguments header: dict[str, Any], blobs: tuple[bytes, ...] \| list[bytes]=() . | Defines the callable during module or class initialization; body runs on invocation. | encode |
| 26 | head = json.dumps({**header, "blobs": [len(b) for b in blobs]}, separators=(",", ":")).encode() | Assignment / annotation | Updates head from json.dumps({**header, 'blobs': [len(b) for b in blobs]}, separators=(',', ':')).encode(). | Evaluated in encode; state changes may affect later calls. | head |
| 27 | return HEADER.pack(len(head)) + head + b"".join(blobs) | Return | Exits with HEADER.pack(len(head)) + head + b''.join(blobs). | Control and any result return to the caller. | Caller |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def write_message(out: BinaryIO, header: dict[str, Any], blobs: tuple[bytes, ...] \| list[bytes] = ()) -&gt; None: | Function definition | Binds write_message with arguments out: BinaryIO, header: dict[str, Any], blobs: tuple[bytes, ...] \| list[bytes]=() . | Defines the callable during module or class initialization; body runs on invocation. | write_message |
| 31 | out.write(encode(header, blobs)) | Function or method call | Applies out.write to encode(header, blobs). | Runs when write_message reaches the expression. | out.write |
| 32 | out.flush() | Function or method call | Applies out.flush to the configured arguments. | Runs when write_message reaches the expression. | out.flush |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def read_message(read: Callable[[int], bytes]) -&gt; tuple[dict[str, Any], list[bytes]]: | Function definition | Binds read_message with arguments read: Callable[[int], bytes] . | Defines the callable during module or class initialization; body runs on invocation. | read_message |
| 36 | """One message; ``read(n)`` returns exactly n bytes or raises ProtocolError.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 37 | (size,) = HEADER.unpack(read(HEADER.size)) | Assignment / annotation | Updates (size,) from HEADER.unpack(read(HEADER.size)). | Evaluated in read_message; state changes may affect later calls. | (size,) |
| 38 | if size &gt; MAX_HEADER: | Conditional | Checks size &gt; MAX_HEADER. | Only the matching branch executes in read_message. | Branch body |
| 39 | raise ProtocolError(f"message header of {size} bytes") | Exception | Raises ProtocolError(f'message header of {size} bytes'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 40 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in read_message; effects depend on adjacent lines. | Enclosing construct |
| 41 | header = json.loads(read(size)) | Assignment / annotation | Updates header from json.loads(read(size)). | Evaluated in read_message; state changes may affect later calls. | header |
| 42 | except ValueError as exc: | Statement / continuation | Contributes except ValueError as exc: to the surrounding expression, declaration or configuration. | Interpreted in read_message; effects depend on adjacent lines. | Enclosing construct |
| 43 | raise ProtocolError(f"message header is not JSON: {exc}") from exc | Exception | Raises ProtocolError(f'message header is not JSON: {exc}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 44 | if not isinstance(header, dict): | Conditional | Checks not isinstance(header, dict). | Only the matching branch executes in read_message. | Branch body |
| 45 | raise ProtocolError("message header is not an object") | Exception | Raises ProtocolError('message header is not an object'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 46 | blobs = [read(int(n)) for n in header.pop("blobs", [])] | Assignment / annotation | Updates blobs from [read(int(n)) for n in header.pop('blobs', [])]. | Evaluated in read_message; state changes may affect later calls. | blobs |
| 47 | return header, blobs | Return | Exits with (header, blobs). | Control and any result return to the caller. | Caller |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def stream_reader(stream: BinaryIO) -&gt; Callable[[int], bytes]: | Function definition | Binds stream_reader with arguments stream: BinaryIO . | Defines the callable during module or class initialization; body runs on invocation. | stream_reader |
| 51 | """``read(n)`` over a blocking binary stream.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def read(n: int) -&gt; bytes: | Function definition | Binds read with arguments n: int . | Defines the callable during module or class initialization; body runs on invocation. | read |
| 54 | chunks: list[bytes] = [] | Assignment / annotation | Updates chunks from []. | Evaluated in stream_reader.read; state changes may affect later calls. | chunks |
| 55 | left = n | Assignment / annotation | Updates left from n. | Evaluated in stream_reader.read; state changes may affect later calls. | left |
| 56 | while left: | Conditional loop | Repeats while left is true. | Runs until the guard changes or control exits. | Loop body |
| 57 | chunk: Optional[bytes] = stream.read(left) | Assignment / annotation | Updates chunk from stream.read(left). | Evaluated in stream_reader.read; state changes may affect later calls. | chunk |
| 58 | if not chunk: | Conditional | Checks not chunk. | Only the matching branch executes in stream_reader.read. | Branch body |
| 59 | raise ProtocolError("stream closed") | Exception | Raises ProtocolError('stream closed'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 60 | chunks.append(chunk) | Function or method call | Applies chunks.append to chunk. | Runs when stream_reader.read reaches the expression. | chunks.append |
| 61 | left -= len(chunk) | Assignment / annotation | Updates left from len(chunk). | Evaluated in stream_reader.read; state changes may affect later calls. | left |
| 62 | return b"".join(chunks) | Return | Exits with b''.join(chunks). | Control and any result return to the caller. | Caller |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return read | Return | Exits with read. | Control and any result return to the caller. | Caller |

<a id="f-2c5f95866583ee"></a>

#### 10.378 Booster_T2/dashboard/backend/pytest.ini

- Package and format — · ini · dashboard Python service. 7 lines.
- Role pytest — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```ini
    1  [pytest]
    2  testpaths = tests
    3  # ROS 2 Humble installs pytest plugins (launch_testing, ...) that break on
    4  # newer pytest and are not needed here: the backend tests never use ROS.
    5  addopts = -q -p no:launch_testing -p no:launch_testing_ros_pytest_entrypoint -p no:launch_ros -p no:ament_copyright -p no:ament_flake8 -p no:ament_pep257 -p no:ament_lint
    6  filterwarnings =
    7      ignore::DeprecationWarning
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | [pytest] | Statement / continuation | Contributes [pytest] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | testpaths = tests | Configuration field | Sets testpaths to tests. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | # ROS 2 Humble installs pytest plugins (launch_testing, ...) that break on | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | # newer pytest and are not needed here: the backend tests never use ROS. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | addopts = -q -p no:launch_testing -p no:launch_testing_ros_pytest_entrypoint -p no:launch_ros -p no:ament_copyright -p no:ament_flake8 -p no:ament_pep257 -p no:ament_lint | Configuration field | Sets addopts to -q -p no:launch_testing -p no:launch_testing_ros_pytest_entrypoint -p no:launch_ros -p no:ament_copyright -p no:ament_flake8 -p no:ament_pe…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | filterwarnings = | Configuration field | Sets filterwarnings to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | ignore::DeprecationWarning | Configuration field | Sets ignore to :DeprecationWarning. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-b495fe8581e85b"></a>

#### 10.379 Booster_T2/dashboard/backend/requirements-dev.txt

- Package and format — · text · dashboard Python service. 3 lines.
- Role requirements dev — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  -r requirements.txt
    2  pytest>=8
    3  httpx>=0.27
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | -r requirements.txt | Statement / continuation | Contributes -r requirements.txt to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | pytest&gt;=8 | Statement / continuation | Contributes pytest&gt;=8 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | httpx&gt;=0.27 | Statement / continuation | Contributes httpx&gt;=0.27 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5e26e1252e2158"></a>

#### 10.380 Booster_T2/dashboard/backend/requirements.txt

- Package and format — · text · dashboard Python service. 5 lines.
- Role requirements — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  # Runtime. rclpy/std_msgs/geometry_msgs come from ROS 2 Humble (apt),
    2  # not pip; they are only needed when DASHBOARD_MOCK_MODE=false.
    3  fastapi>=0.110
    4  uvicorn[standard]>=0.29
    5  pydantic>=2.6
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # Runtime. rclpy/std_msgs/geometry_msgs come from ROS 2 Humble (apt), | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | # not pip; they are only needed when DASHBOARD_MOCK_MODE=false. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | fastapi&gt;=0.110 | Statement / continuation | Contributes fastapi&gt;=0.110 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | uvicorn[standard]&gt;=0.29 | Statement / continuation | Contributes uvicorn[standard]&gt;=0.29 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | pydantic&gt;=2.6 | Statement / continuation | Contributes pydantic&gt;=2.6 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-3c874cf4a35991"></a>

#### 10.381 Booster_T2/dashboard/backend/tests/__init__.py

- Package and format — · python · test/development. 1 lines.
- Role init — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-ec5037fc407ad3"></a>

#### 10.382 Booster_T2/dashboard/backend/tests/ai_fakes.py

- Package and format — · python · test/development. 25 lines.
- Role Test-only planner for Stage 28: returns a scripted raw proposal (as a language model might),.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/ai_tasks.py](part_036.md#f-16e891cef7e7ab).
- Referenced by [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c).
- Definitions ScriptedPlanner L11, steps L24, __init__ L15, propose L19.

**Original source with line numbers**

```python
    1  """Test-only planner for Stage 28: returns a scripted raw proposal (as a language model might),
    2  including malformed ones, so the orchestrator's validation can be tested deterministically."""
    3  
    4  from __future__ import annotations
    5  
    6  from typing import Any, Callable, Union
    7  
    8  from app.models.ai_tasks import AiContext
    9  
   10  
   11  class ScriptedPlanner:
   12      name = "scripted"
   13      detail = "test planner: scripted proposals"
   14  
   15      def __init__(self, proposal: Union[Any, Callable[[str, AiContext], Any]]) -> None:
   16          self.proposal = proposal
   17          self.contexts: list[AiContext] = []
   18  
   19      def propose(self, intent: str, context: AiContext) -> Any:
   20          self.contexts.append(context)
   21          return self.proposal(intent, context) if callable(self.proposal) else self.proposal
   22  
   23  
   24  def steps(*items: dict) -> dict:
   25      return {"summary": "scripted", "steps": list(items)}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Test-only planner for Stage 28: returns a scripted raw proposal (as a language model might), | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 | including malformed ones, so the orchestrator's validation can be tested deterministically.""" | Statement / continuation | Contributes including malformed ones, so the orchestrator's validation can be tested deterministically.""" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | from typing import Any, Callable, Union | Python import | from typing import Any, Callable, Union | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from app.models.ai_tasks import AiContext | Python import | from app.models.ai_tasks import AiContext | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | class ScriptedPlanner: | Class definition | Binds ScriptedPlanner with bases object. | Class body is evaluated when the definition is reached. | ScriptedPlanner |
| 12 | name = "scripted" | Assignment / annotation | Updates name from 'scripted'. | Evaluated in ScriptedPlanner; state changes may affect later calls. | name |
| 13 | detail = "test planner: scripted proposals" | Assignment / annotation | Updates detail from 'test planner: scripted proposals'. | Evaluated in ScriptedPlanner; state changes may affect later calls. | detail |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | def __init__(self, proposal: Union[Any, Callable[[str, AiContext], Any]]) -&gt; None: | Function definition | Binds __init__ with arguments self, proposal: Union[Any, Callable[[str, AiContext], Any]] . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 16 | self.proposal = proposal | Assignment / annotation | Updates self.proposal from proposal. | Evaluated in ScriptedPlanner.__init__; state changes may affect later calls. | self.proposal |
| 17 | self.contexts: list[AiContext] = [] | Assignment / annotation | Updates self.contexts from []. | Evaluated in ScriptedPlanner.__init__; state changes may affect later calls. | self.contexts |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def propose(self, intent: str, context: AiContext) -&gt; Any: | Function definition | Binds propose with arguments self, intent: str, context: AiContext . | Defines the callable during module or class initialization; body runs on invocation. | propose |
| 20 | self.contexts.append(context) | Function or method call | Applies self.contexts.append to context. | Runs when ScriptedPlanner.propose reaches the expression. | self.contexts.append |
| 21 | return self.proposal(intent, context) if callable(self.proposal) else self.proposal | Return | Exits with self.proposal(intent, context) if callable(self.proposal) else self.proposal. | Control and any result return to the caller. | Caller |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | def steps(*items: dict) -&gt; dict: | Function definition | Binds steps with arguments *items: dict . | Defines the callable during module or class initialization; body runs on invocation. | steps |
| 25 | return {"summary": "scripted", "steps": list(items)} | Return | Exits with {'summary': 'scripted', 'steps': list(items)}. | Control and any result return to the caller. | Caller |

<a id="f-5060d473ae5f90"></a>

#### 10.383 Booster_T2/dashboard/backend/tests/conftest.py

- Package and format — · python · test/development. 182 lines.
- Role conftest — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](part_039.md#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/subtitle_log.py](part_039.md#f-4e5df9dffb2237), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d).
- Referenced by [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](part_045.md#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_booster_sdk_motion_wiring.py](part_045.md#f-1eac67a6508c79), [Booster_T2/dashboard/backend/tests/test_command_policy.py](part_045.md#f-452104616232c8), [Booster_T2/dashboard/backend/tests/test_command_target_guard.py](part_045.md#f-14d35e15cdc0cb), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_config.py](part_046.md#f-30e2ceb74c04ad), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9), [Booster_T2/dashboard/backend/tests/test_robot_selection.py](part_048.md#f-969482375dd55e), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4).
- Definitions LiveTopicCache L26, FakeRosFeed L40, mock_client L97, ros_feed L104, ros_client L109, FixedActiveRegistry L115, DescriptorAdapter L130, robot_variant L141, mismatch_feed L149, mismatch_client L154, two_robots L167, live_ros_client L177, __init__ L29, get L33, __init__ L51, start L58, stop L60, robot_live L62, backend_ros_link L75, ros_robot_link L78, _record L81, publish_cmd_vel L86, publish_deadman L89, publish_execute_request L92, __init__ L124, __init__ L133, descriptor L137.

**Original source with line numbers**

```python
    1  from __future__ import annotations
    2  
    3  import dataclasses
    4  import json
    5  import sys
    6  import time
    7  from pathlib import Path
    8  
    9  import pytest
   10  from fastapi.testclient import TestClient
   11  
   12  LOCAL = {"base_url": "http://127.0.0.1:8000", "client": ("127.0.0.1", 50000)}
   13  
   14  sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
   15  
   16  from app.config.settings import Settings  # noqa: E402
   17  from app.main import create_app  # noqa: E402
   18  from app.models.status import DataSource, Link, LinkState  # noqa: E402
   19  from app.robots.base import RobotAdapter  # noqa: E402
   20  from app.robots.booster_t2 import BoosterT2Adapter  # noqa: E402
   21  from app.robots.registry import RobotRegistry  # noqa: E402
   22  from app.robots.booster_t2.ros.topic_cache import TopicCache  # noqa: E402
   23  from app.robots.booster_t2.subtitle_log import SubtitleLog  # noqa: E402
   24  
   25  
   26  class LiveTopicCache(TopicCache):
   27      """A TopicCache whose ``live`` topics always read as just received (no flaky freshness)."""
   28  
   29      def __init__(self) -> None:
   30          super().__init__()
   31          self.live: set[str] = set()
   32  
   33      def get(self, topic):  # type: ignore[no-untyped-def]
   34          message = super().get(topic)
   35          if message is not None and topic in self.live:
   36              return dataclasses.replace(message, received_mono=time.monotonic(), received_wall_ms=time.time() * 1000.0)
   37          return message
   38  
   39  
   40  class FakeRosFeed:
   41      """Stands in for RosManager: ROS-mode semantics, test-controlled cache.
   42  
   43      No robot data until ``robot_live()``: with the Stage 21 command policy the
   44      robot hop is then OFFLINE and movement commands are refused, as for a real
   45      robot that sends nothing.
   46      """
   47  
   48      source = DataSource.ROS
   49      robot_id = "booster_t2"
   50  
   51      def __init__(self) -> None:
   52          self.cache = LiveTopicCache()
   53          self.subtitles = SubtitleLog()
   54          self.link = Link(state=LinkState.CONNECTED, detail="test")
   55          self.published: list[tuple] = []
   56          self.fail = False
   57  
   58      async def start(self) -> None: ...
   59  
   60      async def stop(self) -> None: ...
   61  
   62      def robot_live(self, live: bool = True) -> "FakeRosFeed":
   63          """The robot sends its state topics (always fresh) — or, with ``live=False``, stops (they go stale)."""
   64          from tests.test_robot_state import SETTINGS, conv as converter, low_state
   65  
   66          topics = (SETTINGS.robot_topics.low_state, SETTINGS.robot_topics.robot_states)
   67          if live:
   68              self.cache.put(topics[0], json.dumps({**converter.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}))
   69              self.cache.put(topics[1], json.dumps({"current_mode": 1, "current_body_control": 2, "current_actions": []}))
   70              self.cache.live.update(topics)
   71          else:
   72              self.cache.live.difference_update(topics)
   73          return self
   74  
   75      def backend_ros_link(self) -> Link:
   76          return self.link
   77  
   78      def ros_robot_link(self) -> Link:
   79          return Link(state=LinkState.UNKNOWN, detail="not reported")
   80  
   81      def _record(self, *item) -> None:
   82          if self.fail:
   83              raise RuntimeError("ROS 2 not running")
   84          self.published.append(item)
   85  
   86      def publish_cmd_vel(self, vx, vy, vyaw) -> None:
   87          self._record("cmd_vel", vx, vy, vyaw)
   88  
   89      def publish_deadman(self, held) -> None:
   90          self._record("deadman", held)
   91  
   92      def publish_execute_request(self, requested) -> None:
   93          self._record("execute", requested)
   94  
   95  
   96  @pytest.fixture
   97  def mock_client():
   98      app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
   99      with TestClient(app, **LOCAL) as client:
  100          yield client
  101  
  102  
  103  @pytest.fixture
  104  def ros_feed():
  105      return FakeRosFeed()
  106  
  107  
  108  @pytest.fixture
  109  def ros_client(ros_feed):
  110      app = create_app(Settings(mock_mode=False), feed=ros_feed, run_background=False)
  111      with TestClient(app, **LOCAL) as client:
  112          yield client
  113  
  114  
  115  class FixedActiveRegistry(RobotRegistry):
  116      """Test-only registry with a fixed active robot (Stage 05).
  117  
  118      Lets tests make a robot "active" that the real registry refuses to
  119      select (Unitree R1 is integration_pending), without weakening the real
  120      registry's rule. Lookups behave like the real registry; ``adapters``
  121      replaces the registered adapters (Stage 06 tests).
  122      """
  123  
  124      def __init__(self, robot_id: str, adapters=None) -> None:
  125          super().__init__(adapters)
  126          assert self.get(robot_id) is not None, robot_id
  127          self._active_robot_id = robot_id
  128  
  129  
  130  class DescriptorAdapter(RobotAdapter):
  131      """Test adapter: a fixed descriptor and no runtime at all."""
  132  
  133      def __init__(self, descriptor) -> None:
  134          self._descriptor = descriptor
  135  
  136      @property
  137      def descriptor(self):
  138          return self._descriptor
  139  
  140  
  141  def robot_variant(robot_id: str, **changes) -> DescriptorAdapter:
  142      """A registered robot's descriptor with changed fields (e.g. integration_state)."""
  143      base = RobotRegistry().get(robot_id)
  144      capabilities = base.capabilities.model_copy(update=changes.pop("capabilities", {}))
  145      return DescriptorAdapter(base.model_copy(update={**changes, "capabilities": capabilities}))
  146  
  147  
  148  @pytest.fixture
  149  def mismatch_feed():
  150      return FakeRosFeed()
  151  
  152  
  153  @pytest.fixture
  154  def mismatch_client(mismatch_feed):
  155      """Booster feed served while the active robot is Unitree R1."""
  156      app = create_app(
  157          Settings(mock_mode=False),
  158          feed=mismatch_feed,
  159          run_background=False,
  160          registry=FixedActiveRegistry("unitree_r1"),
  161      )
  162      with TestClient(app, **LOCAL) as client:
  163          yield client
  164  
  165  
  166  @pytest.fixture
  167  def two_robots():
  168      """Booster owns the runtime; a test-only selectable Unitree without command paths (Stages 14-15)."""
  169      feed = FakeRosFeed()
  170      registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="available")])
  171      app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
  172      with TestClient(app, **LOCAL) as client:
  173          yield client, feed
  174  
  175  
  176  @pytest.fixture
  177  def live_ros_client(ros_feed):
  178      """ROS mode with the robot's state topics live: robot hop CONNECTED (Stage 21 movement policy)."""
  179      ros_feed.robot_live()
  180      app = create_app(Settings(mock_mode=False), feed=ros_feed, run_background=False)
  181      with TestClient(app, **LOCAL) as client:
  182          yield client
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import dataclasses | Python import | import dataclasses | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | LOCAL = {"base_url": "http://127.0.0.1:8000", "client": ("127.0.0.1", 50000)} | Assignment / annotation | Updates LOCAL from {'base_url': 'http://127.0.0.1:8000', 'client': ('127.0.0.1', 50000)}. | Evaluated in module / file scope; state changes may affect later calls. | LOCAL |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | sys.path.insert(0, str(Path(__file__).resolve().parents[1])) | Function or method call | Applies sys.path.insert to 0, str(Path(__file__).resolve().parents[1]). | Runs when module / file scope reaches the expression. | sys.path.insert |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.config.settings import Settings  # noqa: E402 | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.main import create_app  # noqa: E402 | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.status import DataSource, Link, LinkState  # noqa: E402 | Python import | from app.models.status import DataSource, Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.base import RobotAdapter  # noqa: E402 | Python import | from app.robots.base import RobotAdapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.booster_t2 import BoosterT2Adapter  # noqa: E402 | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.registry import RobotRegistry  # noqa: E402 | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.robots.booster_t2.ros.topic_cache import TopicCache  # noqa: E402 | Python import | from app.robots.booster_t2.ros.topic_cache import TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.robots.booster_t2.subtitle_log import SubtitleLog  # noqa: E402 | Python import | from app.robots.booster_t2.subtitle_log import SubtitleLog | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | class LiveTopicCache(TopicCache): | Class definition | Binds LiveTopicCache with bases TopicCache. | Class body is evaluated when the definition is reached. | LiveTopicCache |
| 27 | """A TopicCache whose ``live`` topics always read as just received (no flaky freshness).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 30 | super().__init__() | Function or method call | Applies super().__init__ to the configured arguments. | Runs when LiveTopicCache.__init__ reaches the expression. | super().__init__ |
| 31 | self.live: set[str] = set() | Assignment / annotation | Updates self.live from set(). | Evaluated in LiveTopicCache.__init__; state changes may affect later calls. | self.live |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def get(self, topic):  # type: ignore[no-untyped-def] | Function definition | Binds get with arguments self, topic . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 34 | message = super().get(topic) | Assignment / annotation | Updates message from super().get(topic). | Evaluated in LiveTopicCache.get; state changes may affect later calls. | message |
| 35 | if message is not None and topic in self.live: | Conditional | Checks message is not None and topic in self.live. | Only the matching branch executes in LiveTopicCache.get. | Branch body |
| 36 | return dataclasses.replace(message, received_mono=time.monotonic(), received_wall_ms=time.time() * 1000.0) | Return | Exits with dataclasses.replace(message, received_mono=time.monotonic(), received_wall_ms=time.time() * 1000.0). | Control and any result return to the caller. | Caller |
| 37 | return message | Return | Exits with message. | Control and any result return to the caller. | Caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class FakeRosFeed: | Class definition | Binds FakeRosFeed with bases object. | Class body is evaluated when the definition is reached. | FakeRosFeed |
| 41 | """Stands in for RosManager: ROS-mode semantics, test-controlled cache. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | No robot data until ``robot_live()``: with the Stage 21 command policy the | Statement / continuation | Contributes No robot data until ``robot_live()``: with the Stage 21 command policy the to the surrounding expression, declaration or configuration. | Interpreted in FakeRosFeed; effects depend on adjacent lines. | Enclosing construct |
| 44 | robot hop is then OFFLINE and movement commands are refused, as for a real | Statement / continuation | Contributes robot hop is then OFFLINE and movement commands are refused, as for a real to the surrounding expression, declaration or configuration. | Interpreted in FakeRosFeed; effects depend on adjacent lines. | Enclosing construct |
| 45 | robot that sends nothing. | Statement / continuation | Contributes robot that sends nothing. to the surrounding expression, declaration or configuration. | Interpreted in FakeRosFeed; effects depend on adjacent lines. | Enclosing construct |
| 46 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in FakeRosFeed; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | source = DataSource.ROS | Assignment / annotation | Updates source from DataSource.ROS. | Evaluated in FakeRosFeed; state changes may affect later calls. | source |
| 49 | robot_id = "booster_t2" | Assignment / annotation | Updates robot_id from 'booster_t2'. | Evaluated in FakeRosFeed; state changes may affect later calls. | robot_id |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 52 | self.cache = LiveTopicCache() | Assignment / annotation | Updates self.cache from LiveTopicCache(). | Evaluated in FakeRosFeed.__init__; state changes may affect later calls. | self.cache |
| 53 | self.subtitles = SubtitleLog() | Assignment / annotation | Updates self.subtitles from SubtitleLog(). | Evaluated in FakeRosFeed.__init__; state changes may affect later calls. | self.subtitles |
| 54 | self.link = Link(state=LinkState.CONNECTED, detail="test") | Assignment / annotation | Updates self.link from Link(state=LinkState.CONNECTED, detail='test'). | Evaluated in FakeRosFeed.__init__; state changes may affect later calls. | self.link |
| 55 | self.published: list[tuple] = [] | Assignment / annotation | Updates self.published from []. | Evaluated in FakeRosFeed.__init__; state changes may affect later calls. | self.published |
| 56 | self.fail = False | Assignment / annotation | Updates self.fail from False. | Evaluated in FakeRosFeed.__init__; state changes may affect later calls. | self.fail |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | async def start(self) -&gt; None: ... | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | async def stop(self) -&gt; None: ... | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def robot_live(self, live: bool = True) -&gt; "FakeRosFeed": | Function definition | Binds robot_live with arguments self, live: bool=True . | Defines the callable during module or class initialization; body runs on invocation. | robot_live |
| 63 | """The robot sends its state topics (always fresh) — or, with ``live=False``, stops (they go stale).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 64 | from tests.test_robot_state import SETTINGS, conv as converter, low_state | Python import | from tests.test_robot_state import SETTINGS, conv as converter, low_state | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | topics = (SETTINGS.robot_topics.low_state, SETTINGS.robot_topics.robot_states) | Assignment / annotation | Updates topics from (SETTINGS.robot_topics.low_state, SETTINGS.robot_topics.robot_states). | Evaluated in FakeRosFeed.robot_live; state changes may affect later calls. | topics |
| 67 | if live: | Conditional | Checks live. | Only the matching branch executes in FakeRosFeed.robot_live. | Branch body |
| 68 | self.cache.put(topics[0], json.dumps({**converter.low_state_to_dict(low_state()), "rx_rate_hz": 480.0})) | Function or method call | Applies self.cache.put to topics[0], json.dumps({**converter.low_state_to_dict(low_state()), 'rx_rate_hz': 480.0}). | Runs when FakeRosFeed.robot_live reaches the expression. | self.cache.put |
| 69 | self.cache.put(topics[1], json.dumps({"current_mode": 1, "current_body_control": 2, "current_actions": []})) | Function or method call | Applies self.cache.put to topics[1], json.dumps({'current_mode': 1, 'current_body_control': 2, 'current_actions': []}). | Runs when FakeRosFeed.robot_live reaches the expression. | self.cache.put |
| 70 | self.cache.live.update(topics) | Function or method call | Applies self.cache.live.update to topics. | Runs when FakeRosFeed.robot_live reaches the expression. | self.cache.live.update |
| 71 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in FakeRosFeed.robot_live; effects depend on adjacent lines. | Enclosing construct |
| 72 | self.cache.live.difference_update(topics) | Function or method call | Applies self.cache.live.difference_update to topics. | Runs when FakeRosFeed.robot_live reaches the expression. | self.cache.live.difference_update |
| 73 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def backend_ros_link(self) -&gt; Link: | Function definition | Binds backend_ros_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | backend_ros_link |
| 76 | return self.link | Return | Exits with self.link. | Control and any result return to the caller. | Caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def ros_robot_link(self) -&gt; Link: | Function definition | Binds ros_robot_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | ros_robot_link |
| 79 | return Link(state=LinkState.UNKNOWN, detail="not reported") | Return | Exits with Link(state=LinkState.UNKNOWN, detail='not reported'). | Control and any result return to the caller. | Caller |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def _record(self, *item) -&gt; None: | Function definition | Binds _record with arguments self, *item . | Defines the callable during module or class initialization; body runs on invocation. | _record |
| 82 | if self.fail: | Conditional | Checks self.fail. | Only the matching branch executes in FakeRosFeed._record. | Branch body |
| 83 | raise RuntimeError("ROS 2 not running") | Exception | Raises RuntimeError('ROS 2 not running'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 84 | self.published.append(item) | Function or method call | Applies self.published.append to item. | Runs when FakeRosFeed._record reaches the expression. | self.published.append |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def publish_cmd_vel(self, vx, vy, vyaw) -&gt; None: | Function definition | Binds publish_cmd_vel with arguments self, vx, vy, vyaw . | Defines the callable during module or class initialization; body runs on invocation. | publish_cmd_vel |
| 87 | self._record("cmd_vel", vx, vy, vyaw) | Function or method call | Applies self._record to 'cmd_vel', vx, vy, vyaw. | Runs when FakeRosFeed.publish_cmd_vel reaches the expression. | self._record |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def publish_deadman(self, held) -&gt; None: | Function definition | Binds publish_deadman with arguments self, held . | Defines the callable during module or class initialization; body runs on invocation. | publish_deadman |
| 90 | self._record("deadman", held) | Function or method call | Applies self._record to 'deadman', held. | Runs when FakeRosFeed.publish_deadman reaches the expression. | self._record |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def publish_execute_request(self, requested) -&gt; None: | Function definition | Binds publish_execute_request with arguments self, requested . | Defines the callable during module or class initialization; body runs on invocation. | publish_execute_request |
| 93 | self._record("execute", requested) | Function or method call | Applies self._record to 'execute', requested. | Runs when FakeRosFeed.publish_execute_request reaches the expression. | self._record |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | def mock_client(): | Function definition | Binds mock_client with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | mock_client |
| 98 | app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False). | Evaluated in mock_client; state changes may affect later calls. | app |
| 99 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 100 | yield client | Statement / continuation | Contributes yield client to the surrounding expression, declaration or configuration. | Interpreted in mock_client; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | def ros_feed(): | Function definition | Binds ros_feed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | ros_feed |
| 105 | return FakeRosFeed() | Return | Exits with FakeRosFeed(). | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | def ros_client(ros_feed): | Function definition | Binds ros_client with arguments ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | ros_client |
| 110 | app = create_app(Settings(mock_mode=False), feed=ros_feed, run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=ros_feed, run_background=False). | Evaluated in ros_client; state changes may affect later calls. | app |
| 111 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 112 | yield client | Statement / continuation | Contributes yield client to the surrounding expression, declaration or configuration. | Interpreted in ros_client; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | class FixedActiveRegistry(RobotRegistry): | Class definition | Binds FixedActiveRegistry with bases RobotRegistry. | Class body is evaluated when the definition is reached. | FixedActiveRegistry |
| 116 | """Test-only registry with a fixed active robot (Stage 05). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | Lets tests make a robot "active" that the real registry refuses to | Statement / continuation | Contributes Lets tests make a robot "active" that the real registry refuses to to the surrounding expression, declaration or configuration. | Interpreted in FixedActiveRegistry; effects depend on adjacent lines. | Enclosing construct |
| 119 | select (Unitree R1 is integration_pending), without weakening the real | Statement / continuation | Contributes select (Unitree R1 is integration_pending), without weakening the real to the surrounding expression, declaration or configuration. | Interpreted in FixedActiveRegistry; effects depend on adjacent lines. | Enclosing construct |
| 120 | registry's rule. Lookups behave like the real registry; ``adapters`` | Statement / continuation | Contributes registry's rule. Lookups behave like the real registry; ``adapters`` to the surrounding expression, declaration or configuration. | Interpreted in FixedActiveRegistry; effects depend on adjacent lines. | Enclosing construct |
| 121 | replaces the registered adapters (Stage 06 tests). | Statement / continuation | Contributes replaces the registered adapters (Stage 06 tests). to the surrounding expression, declaration or configuration. | Interpreted in FixedActiveRegistry; effects depend on adjacent lines. | Enclosing construct |
| 122 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in FixedActiveRegistry; effects depend on adjacent lines. | Enclosing construct |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def __init__(self, robot_id: str, adapters=None) -&gt; None: | Function definition | Binds __init__ with arguments self, robot_id: str, adapters=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 125 | super().__init__(adapters) | Function or method call | Applies super().__init__ to adapters. | Runs when FixedActiveRegistry.__init__ reaches the expression. | super().__init__ |
| 126 | assert self.get(robot_id) is not None, robot_id | Assertion | Checks self.get(robot_id) is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 127 | self._active_robot_id = robot_id | Assignment / annotation | Updates self._active_robot_id from robot_id. | Evaluated in FixedActiveRegistry.__init__; state changes may affect later calls. | self._active_robot_id |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | class DescriptorAdapter(RobotAdapter): | Class definition | Binds DescriptorAdapter with bases RobotAdapter. | Class body is evaluated when the definition is reached. | DescriptorAdapter |
| 131 | """Test adapter: a fixed descriptor and no runtime at all.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def __init__(self, descriptor) -&gt; None: | Function definition | Binds __init__ with arguments self, descriptor . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 134 | self._descriptor = descriptor | Assignment / annotation | Updates self._descriptor from descriptor. | Evaluated in DescriptorAdapter.__init__; state changes may affect later calls. | self._descriptor |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in DescriptorAdapter; effects depend on adjacent lines. | Enclosing construct |
| 137 | def descriptor(self): | Function definition | Binds descriptor with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | descriptor |
| 138 | return self._descriptor | Return | Exits with self._descriptor. | Control and any result return to the caller. | Caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | def robot_variant(robot_id: str, **changes) -&gt; DescriptorAdapter: | Function definition | Binds robot_variant with arguments robot_id: str, **changes . | Defines the callable during module or class initialization; body runs on invocation. | robot_variant |
| 142 | """A registered robot's descriptor with changed fields (e.g. integration_state).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 143 | base = RobotRegistry().get(robot_id) | Assignment / annotation | Updates base from RobotRegistry().get(robot_id). | Evaluated in robot_variant; state changes may affect later calls. | base |
| 144 | capabilities = base.capabilities.model_copy(update=changes.pop("capabilities", {})) | Assignment / annotation | Updates capabilities from base.capabilities.model_copy(update=changes.pop('capabilities', {})). | Evaluated in robot_variant; state changes may affect later calls. | capabilities |
| 145 | return DescriptorAdapter(base.model_copy(update={**changes, "capabilities": capabilities})) | Return | Exits with DescriptorAdapter(base.model_copy(update={**changes, 'capabilities': capabilities})). | Control and any result return to the caller. | Caller |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | def mismatch_feed(): | Function definition | Binds mismatch_feed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | mismatch_feed |
| 150 | return FakeRosFeed() | Return | Exits with FakeRosFeed(). | Control and any result return to the caller. | Caller |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | def mismatch_client(mismatch_feed): | Function definition | Binds mismatch_client with arguments mismatch_feed . | Defines the callable during module or class initialization; body runs on invocation. | mismatch_client |
| 155 | """Booster feed served while the active robot is Unitree R1.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 156 | app = create_app( | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=mismatch_feed, run_background=False, registry=FixedActiveRegistry('unitree_r1')). | Evaluated in mismatch_client; state changes may affect later calls. | app |
| 157 | Settings(mock_mode=False), | Function or method call | Applies Settings to the configured arguments. | Runs when mismatch_client reaches the expression. | Settings |
| 158 | feed=mismatch_feed, | Statement / continuation | Contributes feed=mismatch_feed, to the surrounding expression, declaration or configuration. | Interpreted in mismatch_client; effects depend on adjacent lines. | Enclosing construct |
| 159 | run_background=False, | Statement / continuation | Contributes run_background=False, to the surrounding expression, declaration or configuration. | Interpreted in mismatch_client; effects depend on adjacent lines. | Enclosing construct |
| 160 | registry=FixedActiveRegistry("unitree_r1"), | Function or method call | Applies FixedActiveRegistry to 'unitree_r1'. | Runs when mismatch_client reaches the expression. | FixedActiveRegistry |
| 161 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 163 | yield client | Statement / continuation | Contributes yield client to the surrounding expression, declaration or configuration. | Interpreted in mismatch_client; effects depend on adjacent lines. | Enclosing construct |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | def two_robots(): | Function definition | Binds two_robots with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | two_robots |
| 168 | """Booster owns the runtime; a test-only selectable Unitree without command paths (Stages 14-15).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 169 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in two_robots; state changes may affect later calls. | feed |
| 170 | registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="available")]) | Assignment / annotation | Updates registry from RobotRegistry([BoosterT2Adapter(), robot_variant('unitree_r1', integration_state='available')]). | Evaluated in two_robots; state changes may affect later calls. | registry |
| 171 | app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry). | Evaluated in two_robots; state changes may affect later calls. | app |
| 172 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 173 | yield client, feed | Statement / continuation | Contributes yield client, feed to the surrounding expression, declaration or configuration. | Interpreted in two_robots; effects depend on adjacent lines. | Enclosing construct |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | def live_ros_client(ros_feed): | Function definition | Binds live_ros_client with arguments ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | live_ros_client |
| 178 | """ROS mode with the robot's state topics live: robot hop CONNECTED (Stage 21 movement policy).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 179 | ros_feed.robot_live() | Function or method call | Applies ros_feed.robot_live to the configured arguments. | Runs when live_ros_client reaches the expression. | ros_feed.robot_live |
| 180 | app = create_app(Settings(mock_mode=False), feed=ros_feed, run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=ros_feed, run_background=False). | Evaluated in live_ros_client; state changes may affect later calls. | app |
| 181 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 182 | yield client | Statement / continuation | Contributes yield client to the surrounding expression, declaration or configuration. | Interpreted in live_ros_client; effects depend on adjacent lines. | Enclosing construct |

<a id="f-24c30af421dec9"></a>

#### 10.384 Booster_T2/dashboard/backend/tests/fake_mapping_launch.py

- Package and format — · python · test/development. 51 lines.
- Role Stands in for ``ros2 launch mapping/t2_rtabmap.launch.py`` in tests: no ROS..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions main L20, saved L23.

**Original source with line numbers**

```python
    1  """Stands in for ``ros2 launch mapping/t2_rtabmap.launch.py`` in tests: no ROS.
    2  
    3  Appends its launch arguments (and ROS_DOMAIN_ID) to $FAKE_MAPPING_ARGS as one
    4  JSON line, creates the database like RTAB-Map (a new map replaces it), prints
    5  launch-like lines and, on SIGINT, RTAB-Map's save message before exiting 0.
    6  $FAKE_MAPPING_CRASH=1: exits with code 1 by itself; $FAKE_MAPPING_IGNORE_INT=1:
    7  ignores SIGINT (a stop that hangs).
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  import json
   13  import os
   14  import signal
   15  import sys
   16  import time
   17  from pathlib import Path
   18  
   19  
   20  def main() -> int:
   21      args = dict(a.split(":=", 1) for a in sys.argv[1:] if ":=" in a)
   22  
   23      def saved(*_: object) -> None:
   24          print("[rtabmap-4] rtabmap: Saving database/long-term memory...done!", flush=True)
   25          print("[INFO] [rtabmap-4]: process has finished cleanly [pid 4]", flush=True)
   26          sys.exit(0)
   27  
   28      signal.signal(signal.SIGINT, signal.SIG_IGN if os.environ.get("FAKE_MAPPING_IGNORE_INT") else saved)
   29      db = Path(args["database_path"])
   30      if args.get("new_map") == "true" or not db.exists():
   31          db.write_bytes(b"fake rtabmap database\n")
   32      else:
   33          with open(db, "ab") as f:
   34              f.write(b"another session\n")
   35      # Recorded last: once the arguments are there, the database exists and SIGINT is handled.
   36      record = os.environ.get("FAKE_MAPPING_ARGS")
   37      if record:
   38          with open(record, "a", encoding="utf-8") as f:
   39              f.write(json.dumps({**args, "ROS_DOMAIN_ID": os.environ.get("ROS_DOMAIN_ID")}) + "\n")
   40      print("[INFO] [launch]: Default logging verbosity is set to INFO", flush=True)
   41      print("[t2_mapping-1] [INFO] [1.0] [booster_t2.mapping.t2_mapping]: TF plan: Published: head joints from /low_state", flush=True)
   42      if os.environ.get("FAKE_MAPPING_CRASH"):
   43          time.sleep(0.2)
   44          print("[ERROR] [rtabmap-4]: process has died [pid 4, exit code -11]", flush=True)
   45          return 1
   46      while True:
   47          time.sleep(0.05)
   48  
   49  
   50  if __name__ == "__main__":
   51      sys.exit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stands in for ``ros2 launch mapping/t2_rtabmap.launch.py`` in tests: no ROS. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Appends its launch arguments (and ROS_DOMAIN_ID) to $FAKE_MAPPING_ARGS as one | Statement / continuation | Contributes Appends its launch arguments (and ROS_DOMAIN_ID) to $FAKE_MAPPING_ARGS as one to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | JSON line, creates the database like RTAB-Map (a new map replaces it), prints | Statement / continuation | Contributes JSON line, creates the database like RTAB-Map (a new map replaces it), prints to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | launch-like lines and, on SIGINT, RTAB-Map's save message before exiting 0. | Statement / continuation | Contributes launch-like lines and, on SIGINT, RTAB-Map's save message before exiting 0. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | $FAKE_MAPPING_CRASH=1: exits with code 1 by itself; $FAKE_MAPPING_IGNORE_INT=1: | Statement / continuation | Contributes $FAKE_MAPPING_CRASH=1: exits with code 1 by itself; $FAKE_MAPPING_IGNORE_INT=1: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ignores SIGINT (a stop that hangs). | Statement / continuation | Contributes ignores SIGINT (a stop that hangs). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import signal | Python import | import signal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | def main() -&gt; int: | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 21 | args = dict(a.split(":=", 1) for a in sys.argv[1:] if ":=" in a) | Assignment / annotation | Updates args from dict((a.split(':=', 1) for a in sys.argv[1:] if ':=' in a)). | Evaluated in main; state changes may affect later calls. | args |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | def saved(*_: object) -&gt; None: | Function definition | Binds saved with arguments *_: object . | Defines the callable during module or class initialization; body runs on invocation. | saved |
| 24 | print("[rtabmap-4] rtabmap: Saving database/long-term memory...done!", flush=True) | Function or method call | Applies print to '[rtabmap-4] rtabmap: Saving database/long-term memory...done!'. | Runs when main.saved reaches the expression. | print |
| 25 | print("[INFO] [rtabmap-4]: process has finished cleanly [pid 4]", flush=True) | Function or method call | Applies print to '[INFO] [rtabmap-4]: process has finished cleanly [pid 4]'. | Runs when main.saved reaches the expression. | print |
| 26 | sys.exit(0) | Function or method call | Applies sys.exit to 0. | Runs when main.saved reaches the expression. | sys.exit |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | signal.signal(signal.SIGINT, signal.SIG_IGN if os.environ.get("FAKE_MAPPING_IGNORE_INT") else saved) | Function or method call | Applies signal.signal to signal.SIGINT, signal.SIG_IGN if os.environ.get('FAKE_MAPPING_IGNORE_INT') else saved. | Runs when main reaches the expression. | signal.signal |
| 29 | db = Path(args["database_path"]) | Assignment / annotation | Updates db from Path(args['database_path']). | Evaluated in main; state changes may affect later calls. | db |
| 30 | if args.get("new_map") == "true" or not db.exists(): | Conditional | Checks args.get('new_map') == 'true' or not db.exists(). | Only the matching branch executes in main. | Branch body |
| 31 | db.write_bytes(b"fake rtabmap database\\n") | Function or method call | Applies db.write_bytes to b'fake rtabmap database\\n'. | Runs when main reaches the expression. | db.write_bytes |
| 32 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 33 | with open(db, "ab") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 34 | f.write(b"another session\\n") | Function or method call | Applies f.write to b'another session\\n'. | Runs when main reaches the expression. | f.write |
| 35 | # Recorded last: once the arguments are there, the database exists and SIGINT is handled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | record = os.environ.get("FAKE_MAPPING_ARGS") | Assignment / annotation | Updates record from os.environ.get('FAKE_MAPPING_ARGS'). | Evaluated in main; state changes may affect later calls. | record |
| 37 | if record: | Conditional | Checks record. | Only the matching branch executes in main. | Branch body |
| 38 | with open(record, "a", encoding="utf-8") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 39 | f.write(json.dumps({**args, "ROS_DOMAIN_ID": os.environ.get("ROS_DOMAIN_ID")}) + "\\n") | Function or method call | Applies f.write to json.dumps({**args, 'ROS_DOMAIN_ID': os.environ.get('ROS_DOMAIN_ID')}) + '\\n'. | Runs when main reaches the expression. | f.write |
| 40 | print("[INFO] [launch]: Default logging verbosity is set to INFO", flush=True) | Function or method call | Applies print to '[INFO] [launch]: Default logging verbosity is set to INFO'. | Runs when main reaches the expression. | print |
| 41 | print("[t2_mapping-1] [INFO] [1.0] [booster_t2.mapping.t2_mapping]: TF plan: Published: head joints from /low_state", flush=True) | Function or method call | Applies print to '[t2_mapping-1] [INFO] [1.0] [booster_t2.mapping.t2_mapping]: TF plan: Published: head joints from /low_state'. | Runs when main reaches the expression. | print |
| 42 | if os.environ.get("FAKE_MAPPING_CRASH"): | Conditional | Checks os.environ.get('FAKE_MAPPING_CRASH'). | Only the matching branch executes in main. | Branch body |
| 43 | time.sleep(0.2) | Function or method call | Applies time.sleep to 0.2. | Runs when main reaches the expression. | time.sleep |
| 44 | print("[ERROR] [rtabmap-4]: process has died [pid 4, exit code -11]", flush=True) | Function or method call | Applies print to '[ERROR] [rtabmap-4]: process has died [pid 4, exit code -11]'. | Runs when main reaches the expression. | print |
| 45 | return 1 | Return | Exits with 1. | Control and any result return to the caller. | Caller |
| 46 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 47 | time.sleep(0.05) | Function or method call | Applies time.sleep to 0.05. | Runs when main reaches the expression. | time.sleep |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 51 | sys.exit(main()) | Function or method call | Applies sys.exit to main(). | Runs when module / file scope reaches the expression. | sys.exit |

<a id="f-117ba3a6b21fcc"></a>

#### 10.385 Booster_T2/dashboard/backend/tests/fake_perception_worker.py

- Package and format — · python · test/development. 65 lines.
- Role A perception worker for tests: the real protocol, no image stack..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/perception_worker/protocol.py](#f-f5d0398378a04d).
- Referenced by No incoming static filename match.
- Definitions main L26.

**Original source with line numbers**

```python
    1  """A perception worker for tests: the real protocol, no image stack.
    2  
    3  Every message it receives is appended to $FAKE_WORKER_LOG (one JSON line),
    4  so tests see which functions were configured and run. Functions named in
    5  $FAKE_WORKER_MISSING fail to load, like a missing model file.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import json
   11  import os
   12  import sys
   13  
   14  from perception_worker.protocol import ProtocolError, read_message, stream_reader, write_message
   15  
   16  RESULTS = {
   17      "detections": [{"label": "person", "confidence": 0.9, "box": {"x": 1, "y": 2, "width": 3, "height": 4}}],
   18      "faces": [{"name": None, "similarity": None, "confidence": 0.8, "box": {"x": 1, "y": 2, "width": 3, "height": 4}}],
   19      "poses": [{"track_id": 1, "confidence": 0.7, "box": {"x": 1, "y": 2, "width": 3, "height": 4}, "keypoints": []}],
   20      "obstacles": {"obstacles": [{"id": 1, "type": "obstacle", "distance_m": 0.7, "zone": "warning",
   21                                   "box": {"x": 1, "y": 2, "width": 3, "height": 4}}], "warning": 1, "caution": 0, "safe": 0,
   22                    "closest_m": 0.7},
   23  }
   24  
   25  
   26  def main() -> int:
   27      log = os.environ.get("FAKE_WORKER_LOG")
   28      missing = set(filter(None, os.environ.get("FAKE_WORKER_MISSING", "").split(",")))
   29      out = sys.stdout.buffer
   30      read = stream_reader(sys.stdin.buffer)
   31      loaded: list[str] = []
   32      write_message(out, {"op": "ready", "pid": os.getpid()})
   33      while True:
   34          try:
   35              header, blobs = read_message(read)
   36          except ProtocolError:
   37              return 0
   38          if log:
   39              with open(log, "a", encoding="utf-8") as f:
   40                  f.write(json.dumps({**header, "loaded": loaded, "blob_sizes": [len(b) for b in blobs]}) + "\n")
   41          op = header.get("op")
   42          if op == "configure":
   43              loaded = [k for k in header["functions"] if k not in missing]
   44              write_message(out, {"op": "configured", "gallery_people": 0, "functions": {
   45                  k: {"loaded": k in loaded, "error": f"FileNotFoundError: {k} model not found" if k in missing else None,
   46                      "model": None if k in missing else f"{k}.pt"} for k in header["functions"]}})
   47          elif op == "process":
   48              reply = {"op": "result", "seq": header["seq"], "errors": {}, "timings_ms": {k: 5.0 for k in loaded}}
   49              blobs_out = []
   50              if header.get("color") is not None:
   51                  reply["color_blob"] = len(blobs_out)
   52                  blobs_out.append(b"\xff\xd8color")
   53              if header.get("depth") is not None:
   54                  reply["depth_blob"] = len(blobs_out)
   55                  blobs_out.append(b"\xff\xd8depth")
   56              for k in loaded:
   57                  if header.get("depth" if k == "obstacles" else "color") is not None:
   58                      reply[k] = RESULTS[k]
   59              write_message(out, reply, blobs_out)
   60          elif op == "quit":
   61              return 0
   62  
   63  
   64  if __name__ == "__main__":
   65      sys.exit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """A perception worker for tests: the real protocol, no image stack. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Every message it receives is appended to $FAKE_WORKER_LOG (one JSON line), | Statement / continuation | Contributes Every message it receives is appended to $FAKE_WORKER_LOG (one JSON line), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | so tests see which functions were configured and run. Functions named in | Statement / continuation | Contributes so tests see which functions were configured and run. Functions named in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | $FAKE_WORKER_MISSING fail to load, like a missing model file. | Statement / continuation | Contributes $FAKE_WORKER_MISSING fail to load, like a missing model file. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from perception_worker.protocol import ProtocolError, read_message, stream_reader, write_message | Python import | from perception_worker.protocol import ProtocolError, read_message, stream_reader, write_message | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | RESULTS = { | Assignment / annotation | Updates RESULTS from {'detections': [{'label': 'person', 'confidence': 0.9, 'box': {'x': 1, 'y': 2, 'width': 3, 'height': 4}}], 'faces': [{'name': None, 'similarity': None, 'confid…. | Evaluated in module / file scope; state changes may affect later calls. | RESULTS |
| 17 | "detections": [{"label": "person", "confidence": 0.9, "box": {"x": 1, "y": 2, "width": 3, "height": 4}}], | Statement / continuation | Contributes "detections": [{"label": "person", "confidence": 0.9, "box": {"x": 1, "y": 2, "width": 3, "height": 4}}], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | "faces": [{"name": None, "similarity": None, "confidence": 0.8, "box": {"x": 1, "y": 2, "width": 3, "height": 4}}], | Statement / continuation | Contributes "faces": [{"name": None, "similarity": None, "confidence": 0.8, "box": {"x": 1, "y": 2, "width": 3, "height": 4}}], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | "poses": [{"track_id": 1, "confidence": 0.7, "box": {"x": 1, "y": 2, "width": 3, "height": 4}, "keypoints": []}], | Statement / continuation | Contributes "poses": [{"track_id": 1, "confidence": 0.7, "box": {"x": 1, "y": 2, "width": 3, "height": 4}, "keypoints": []}], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | "obstacles": {"obstacles": [{"id": 1, "type": "obstacle", "distance_m": 0.7, "zone": "warning", | Statement / continuation | Contributes "obstacles": {"obstacles": [{"id": 1, "type": "obstacle", "distance_m": 0.7, "zone": "warning", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | "box": {"x": 1, "y": 2, "width": 3, "height": 4}}], "warning": 1, "caution": 0, "safe": 0, | Statement / continuation | Contributes "box": {"x": 1, "y": 2, "width": 3, "height": 4}}], "warning": 1, "caution": 0, "safe": 0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | "closest_m": 0.7}, | Statement / continuation | Contributes "closest_m": 0.7}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def main() -&gt; int: | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 27 | log = os.environ.get("FAKE_WORKER_LOG") | Assignment / annotation | Updates log from os.environ.get('FAKE_WORKER_LOG'). | Evaluated in main; state changes may affect later calls. | log |
| 28 | missing = set(filter(None, os.environ.get("FAKE_WORKER_MISSING", "").split(","))) | Assignment / annotation | Updates missing from set(filter(None, os.environ.get('FAKE_WORKER_MISSING', '').split(','))). | Evaluated in main; state changes may affect later calls. | missing |
| 29 | out = sys.stdout.buffer | Assignment / annotation | Updates out from sys.stdout.buffer. | Evaluated in main; state changes may affect later calls. | out |
| 30 | read = stream_reader(sys.stdin.buffer) | Assignment / annotation | Updates read from stream_reader(sys.stdin.buffer). | Evaluated in main; state changes may affect later calls. | read |
| 31 | loaded: list[str] = [] | Assignment / annotation | Updates loaded from []. | Evaluated in main; state changes may affect later calls. | loaded |
| 32 | write_message(out, {"op": "ready", "pid": os.getpid()}) | Function or method call | Applies write_message to out, {'op': 'ready', 'pid': os.getpid()}. | Runs when main reaches the expression. | write_message |
| 33 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 34 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 35 | header, blobs = read_message(read) | Assignment / annotation | Updates (header, blobs) from read_message(read). | Evaluated in main; state changes may affect later calls. | (header, blobs) |
| 36 | except ProtocolError: | Statement / continuation | Contributes except ProtocolError: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 37 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 38 | if log: | Conditional | Checks log. | Only the matching branch executes in main. | Branch body |
| 39 | with open(log, "a", encoding="utf-8") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 40 | f.write(json.dumps({**header, "loaded": loaded, "blob_sizes": [len(b) for b in blobs]}) + "\\n") | Function or method call | Applies f.write to json.dumps({**header, 'loaded': loaded, 'blob_sizes': [len(b) for b in blobs]}) + '\\n'. | Runs when main reaches the expression. | f.write |
| 41 | op = header.get("op") | Assignment / annotation | Updates op from header.get('op'). | Evaluated in main; state changes may affect later calls. | op |
| 42 | if op == "configure": | Conditional | Checks op == 'configure'. | Only the matching branch executes in main. | Branch body |
| 43 | loaded = [k for k in header["functions"] if k not in missing] | Assignment / annotation | Updates loaded from [k for k in header['functions'] if k not in missing]. | Evaluated in main; state changes may affect later calls. | loaded |
| 44 | write_message(out, {"op": "configured", "gallery_people": 0, "functions": { | Function or method call | Applies write_message to out, {'op': 'configured', 'gallery_people': 0, 'functions': {k: {'loaded': k in loaded, 'error': f'FileNotFoundError: {k} model not found' if k …. | Runs when main reaches the expression. | write_message |
| 45 | k: {"loaded": k in loaded, "error": f"FileNotFoundError: {k} model not found" if k in missing else None, | Statement / continuation | Contributes k: {"loaded": k in loaded, "error": f"FileNotFoundError: {k} model not found" if k in missing else None, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 46 | "model": None if k in missing else f"{k}.pt"} for k in header["functions"]}}) | Statement / continuation | Contributes "model": None if k in missing else f"{k}.pt"} for k in header["functions"]}}) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 47 | elif op == "process": | Conditional | Checks op == 'process'. | Only the matching branch executes in main. | Branch body |
| 48 | reply = {"op": "result", "seq": header["seq"], "errors": {}, "timings_ms": {k: 5.0 for k in loaded}} | Assignment / annotation | Updates reply from {'op': 'result', 'seq': header['seq'], 'errors': {}, 'timings_ms': {k: 5.0 for k in loaded}}. | Evaluated in main; state changes may affect later calls. | reply |
| 49 | blobs_out = [] | Assignment / annotation | Updates blobs_out from []. | Evaluated in main; state changes may affect later calls. | blobs_out |
| 50 | if header.get("color") is not None: | Conditional | Checks header.get('color') is not None. | Only the matching branch executes in main. | Branch body |
| 51 | reply["color_blob"] = len(blobs_out) | Assignment / annotation | Updates reply['color_blob'] from len(blobs_out). | Evaluated in main; state changes may affect later calls. | reply['color_blob'] |
| 52 | blobs_out.append(b"\\xff\\xd8color") | Function or method call | Applies blobs_out.append to b'\\xff\\xd8color'. | Runs when main reaches the expression. | blobs_out.append |
| 53 | if header.get("depth") is not None: | Conditional | Checks header.get('depth') is not None. | Only the matching branch executes in main. | Branch body |
| 54 | reply["depth_blob"] = len(blobs_out) | Assignment / annotation | Updates reply['depth_blob'] from len(blobs_out). | Evaluated in main; state changes may affect later calls. | reply['depth_blob'] |
| 55 | blobs_out.append(b"\\xff\\xd8depth") | Function or method call | Applies blobs_out.append to b'\\xff\\xd8depth'. | Runs when main reaches the expression. | blobs_out.append |
| 56 | for k in loaded: | Iteration | Binds k for members of loaded. | Repeats the enclosed operations in main. | Loop body |
| 57 | if header.get("depth" if k == "obstacles" else "color") is not None: | Conditional | Checks header.get('depth' if k == 'obstacles' else 'color') is not None. | Only the matching branch executes in main. | Branch body |
| 58 | reply[k] = RESULTS[k] | Assignment / annotation | Updates reply[k] from RESULTS[k]. | Evaluated in main; state changes may affect later calls. | reply[k] |
| 59 | write_message(out, reply, blobs_out) | Function or method call | Applies write_message to out, reply, blobs_out. | Runs when main reaches the expression. | write_message |
| 60 | elif op == "quit": | Conditional | Checks op == 'quit'. | Only the matching branch executes in main. | Branch body |
| 61 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 65 | sys.exit(main()) | Function or method call | Applies sys.exit to main(). | Runs when module / file scope reaches the expression. | sys.exit |

<a id="f-72081d41a6b7ee"></a>

#### 10.386 Booster_T2/dashboard/backend/tests/manipulation_fakes.py

- Package and format — · python · test/development. 122 lines.
- Role Test-only manipulation double (Stage 27)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e).
- Referenced by [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60).
- Definitions FakeManipulatorPath L42, ManipulatingBooster L109, __init__ L45, catalog L54, request L72, log L93, get L96, reported_actions L99, prerequisites L102, physical_facts L105, __init__ L112, attach L116.

**Original source with line numbers**

```python
    1  """Test-only manipulation double (Stage 27).
    2  
    3  No robot here offers simulated manipulation: Booster hand / gripper actions
    4  are dry-run only (not approved in its action port), the R1's arm actions are
    5  integration pending. ``FakeManipulatorPath`` stands in for a robot motion
    6  path whose action authority simulates hand actions (an adapter double,
    7  software only), so the common manipulation flow can be tested end to end:
    8  explicit robot, catalog membership, offered modes, the Stage 21 guard and the
    9  Stage 22 policy (run by the path, as every real motion path does), identity.
   10  It moves nothing and holds no controller.
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  import itertools
   16  import time
   17  from dataclasses import replace
   18  from typing import Optional
   19  
   20  from app.models.common import ExecutionMode
   21  from app.models.motions import (
   22      MotionActionModel,
   23      MotionCatalogResponse,
   24      MotionCategory,
   25      MotionEvent,
   26      MotionExecution,
   27      MotionMode,
   28      MotionRequestRecord,
   29      MotionState,
   30  )
   31  from app.models.status import CapabilityState, DataSource
   32  from app.robots.booster_t2 import BoosterT2Adapter
   33  from app.services.command_guard import ensure_command_target
   34  from app.services.command_policy import command_kind
   35  from app.services.errors import ApiProblem
   36  from app.models.common import ErrorCode
   37  from app.services.physical_policy import PhysicalFacts, deny_all
   38  
   39  HAND_ACTIONS = ("hand_open_left", "hand_close_left", "hand_grasp_left")
   40  
   41  
   42  class FakeManipulatorPath:
   43      """A motion path whose (fake) action authority simulates hand actions."""
   44  
   45      def __init__(self, robot_id: str = "booster_t2") -> None:
   46          self.robot_id = robot_id
   47          self.active = None  # bound at attach (the registry: Stage 21 guard source)
   48          self.physical = deny_all()
   49          self.records: list[MotionRequestRecord] = []
   50          self.dispatched: list[tuple[str, MotionMode]] = []
   51          self.report_robot: Optional[str] = None  # to inject a foreign result
   52          self._seq = itertools.count(1)
   53  
   54      def catalog(self) -> MotionCatalogResponse:
   55          actions = [
   56              MotionActionModel(id=a, label=a.replace("_", " ").title(), category="dexterous_hand", group="Dexterous Hand",
   57                                description="fake hand action", availability=CapabilityState.DRY_RUN, availability_detail="fake",
   58                                param="closure" if "grasp" in a else None, modes=[MotionMode.DRY_RUN, MotionMode.SIMULATE])
   59              for a in HAND_ACTIONS
   60          ] + [
   61              MotionActionModel(id="mode_damping", label="Damping", category="posture", group="Robot Modes", description="not manipulation",
   62                                availability=CapabilityState.DRY_RUN, availability_detail="fake", modes=[MotionMode.DRY_RUN]),
   63          ]
   64          return MotionCatalogResponse(
   65              robot_id=self.robot_id,
   66              categories=[MotionCategory(key="dexterous_hand", label="Dexterous Hand", total=3, available=3)],
   67              actions=actions,
   68              execution=MotionExecution(dry_run=True, software_execution=True, simulation=True, physical_execution=False, cancel=False,
   69                                        detail="fake action authority (simulation only)"),
   70          )
   71  
   72      def request(self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None) -> MotionRequestRecord:
   73          ensure_command_target(self.active, self.robot_id, f"motion request {action_id}", command_kind(mode))
   74          if action_id not in {a.id for a in self.catalog().actions}:
   75              raise ApiProblem(ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=self.robot_id)
   76          if mode == MotionMode.PHYSICAL:
   77              self.physical.require(self.robot_id, self.physical_facts())
   78          now = time.time() * 1000
   79          state = MotionState.VALIDATED if mode == MotionMode.DRY_RUN else MotionState.ACCEPTED
   80          if mode != MotionMode.DRY_RUN:
   81              self.dispatched.append((action_id, mode))
   82          record = MotionRequestRecord(
   83              robot_id=self.report_robot or self.robot_id, command="motion_request", accepted=True, execution_mode=ExecutionMode.MOCK,
   84              request_id=request_id, message="fake", seq=next(self._seq), requested_at=now, updated_at=now,
   85              finished_at=now if state == MotionState.VALIDATED else None, action_id=action_id, label=action_id, category="dexterous_hand",
   86              mode=mode, state=state, checks=[], source=DataSource.MOCK, closure=closure,
   87              backend="validation" if mode == MotionMode.DRY_RUN else "simulation",
   88              events=[MotionEvent(state=state, at=now, reason="fake")],
   89          )
   90          self.records.insert(0, record)
   91          return record
   92  
   93      def log(self, limit: int = 50) -> list[MotionRequestRecord]:
   94          return self.records[:limit]
   95  
   96      def get(self, request_id: str) -> Optional[MotionRequestRecord]:
   97          return next((r for r in self.records if r.request_id == request_id), None)
   98  
   99      def reported_actions(self):  # type: ignore[no-untyped-def]
  100          return None
  101  
  102      def prerequisites(self):  # type: ignore[no-untyped-def]
  103          return []
  104  
  105      def physical_facts(self) -> PhysicalFacts:
  106          return PhysicalFacts(supports_physical=False, backend_configured=False, backend_detail="fake manipulator: no hardware")
  107  
  108  
  109  class ManipulatingBooster(BoosterT2Adapter):
  110      """Test-only Booster whose motion path is the manipulation double."""
  111  
  112      def __init__(self, path: FakeManipulatorPath, **kwargs) -> None:
  113          super().__init__(**kwargs)
  114          self.fake_path = path
  115  
  116      def attach(self, context):  # type: ignore[no-untyped-def]
  117          paths = super().attach(context)
  118          self.fake_path.active = context.active
  119          if context.physical is not None:
  120              self.fake_path.physical = context.physical
  121          self._paths = replace(paths, motions=self.fake_path)
  122          return self._paths
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Test-only manipulation double (Stage 27). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | No robot here offers simulated manipulation: Booster hand / gripper actions | Statement / continuation | Contributes No robot here offers simulated manipulation: Booster hand / gripper actions to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | are dry-run only (not approved in its action port), the R1's arm actions are | Statement / continuation | Contributes are dry-run only (not approved in its action port), the R1's arm actions are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | integration pending. ``FakeManipulatorPath`` stands in for a robot motion | Statement / continuation | Contributes integration pending. ``FakeManipulatorPath`` stands in for a robot motion to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | path whose action authority simulates hand actions (an adapter double, | Statement / continuation | Contributes path whose action authority simulates hand actions (an adapter double, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | software only), so the common manipulation flow can be tested end to end: | Statement / continuation | Contributes software only), so the common manipulation flow can be tested end to end: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | explicit robot, catalog membership, offered modes, the Stage 21 guard and the | Statement / continuation | Contributes explicit robot, catalog membership, offered modes, the Stage 21 guard and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | Stage 22 policy (run by the path, as every real motion path does), identity. | Statement / continuation | Contributes Stage 22 policy (run by the path, as every real motion path does), identity. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | It moves nothing and holds no controller. | Statement / continuation | Contributes It moves nothing and holds no controller. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import itertools | Python import | import itertools | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from dataclasses import replace | Python import | from dataclasses import replace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from app.models.common import ExecutionMode | Python import | from app.models.common import ExecutionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.models.motions import ( | Python import | from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionCategory, MotionEvent, MotionExecution, MotionMode, MotionRequestRecord, MotionState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | MotionActionModel, | Statement / continuation | Contributes MotionActionModel, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | MotionCatalogResponse, | Statement / continuation | Contributes MotionCatalogResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | MotionCategory, | Statement / continuation | Contributes MotionCategory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | MotionEvent, | Statement / continuation | Contributes MotionEvent, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | MotionExecution, | Statement / continuation | Contributes MotionExecution, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | MotionMode, | Statement / continuation | Contributes MotionMode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | MotionRequestRecord, | Statement / continuation | Contributes MotionRequestRecord, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | MotionState, | Statement / continuation | Contributes MotionState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | from app.models.status import CapabilityState, DataSource | Python import | from app.models.status import CapabilityState, DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.services.command_guard import ensure_command_target | Python import | from app.services.command_guard import ensure_command_target | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.services.command_policy import command_kind | Python import | from app.services.command_policy import command_kind | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from app.services.physical_policy import PhysicalFacts, deny_all | Python import | from app.services.physical_policy import PhysicalFacts, deny_all | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | HAND_ACTIONS = ("hand_open_left", "hand_close_left", "hand_grasp_left") | Assignment / annotation | Updates HAND_ACTIONS from ('hand_open_left', 'hand_close_left', 'hand_grasp_left'). | Evaluated in module / file scope; state changes may affect later calls. | HAND_ACTIONS |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | class FakeManipulatorPath: | Class definition | Binds FakeManipulatorPath with bases object. | Class body is evaluated when the definition is reached. | FakeManipulatorPath |
| 43 | """A motion path whose (fake) action authority simulates hand actions.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def __init__(self, robot_id: str = "booster_t2") -&gt; None: | Function definition | Binds __init__ with arguments self, robot_id: str='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 46 | self.robot_id = robot_id | Assignment / annotation | Updates self.robot_id from robot_id. | Evaluated in FakeManipulatorPath.__init__; state changes may affect later calls. | self.robot_id |
| 47 | self.active = None  # bound at attach (the registry: Stage 21 guard source) | Assignment / annotation | Updates self.active from None. | Evaluated in FakeManipulatorPath.__init__; state changes may affect later calls. | self.active |
| 48 | self.physical = deny_all() | Assignment / annotation | Updates self.physical from deny_all(). | Evaluated in FakeManipulatorPath.__init__; state changes may affect later calls. | self.physical |
| 49 | self.records: list[MotionRequestRecord] = [] | Assignment / annotation | Updates self.records from []. | Evaluated in FakeManipulatorPath.__init__; state changes may affect later calls. | self.records |
| 50 | self.dispatched: list[tuple[str, MotionMode]] = [] | Assignment / annotation | Updates self.dispatched from []. | Evaluated in FakeManipulatorPath.__init__; state changes may affect later calls. | self.dispatched |
| 51 | self.report_robot: Optional[str] = None  # to inject a foreign result | Assignment / annotation | Updates self.report_robot from None. | Evaluated in FakeManipulatorPath.__init__; state changes may affect later calls. | self.report_robot |
| 52 | self._seq = itertools.count(1) | Assignment / annotation | Updates self._seq from itertools.count(1). | Evaluated in FakeManipulatorPath.__init__; state changes may affect later calls. | self._seq |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def catalog(self) -&gt; MotionCatalogResponse: | Function definition | Binds catalog with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | catalog |
| 55 | actions = [ | Assignment / annotation | Updates actions from [MotionActionModel(id=a, label=a.replace('_', ' ').title(), category='dexterous_hand', group='Dexterous Hand', description='fake hand action', availability=Cap…. | Evaluated in FakeManipulatorPath.catalog; state changes may affect later calls. | actions |
| 56 | MotionActionModel(id=a, label=a.replace("_", " ").title(), category="dexterous_hand", group="Dexterous Hand", | Function or method call | Applies MotionActionModel to the configured arguments. | Runs when FakeManipulatorPath.catalog reaches the expression. | MotionActionModel |
| 57 | description="fake hand action", availability=CapabilityState.DRY_RUN, availability_detail="fake", | Statement / continuation | Contributes description="fake hand action", availability=CapabilityState.DRY_RUN, availability_detail="fake", to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 58 | param="closure" if "grasp" in a else None, modes=[MotionMode.DRY_RUN, MotionMode.SIMULATE]) | Statement / continuation | Contributes param="closure" if "grasp" in a else None, modes=[MotionMode.DRY_RUN, MotionMode.SIMULATE]) to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 59 | for a in HAND_ACTIONS | Statement / continuation | Contributes for a in HAND_ACTIONS to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 60 | ] + [ | Statement / continuation | Contributes ] + [ to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 61 | MotionActionModel(id="mode_damping", label="Damping", category="posture", group="Robot Modes", description="not manipulation", | Function or method call | Applies MotionActionModel to the configured arguments. | Runs when FakeManipulatorPath.catalog reaches the expression. | MotionActionModel |
| 62 | availability=CapabilityState.DRY_RUN, availability_detail="fake", modes=[MotionMode.DRY_RUN]), | Statement / continuation | Contributes availability=CapabilityState.DRY_RUN, availability_detail="fake", modes=[MotionMode.DRY_RUN]), to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 63 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | return MotionCatalogResponse( | Return | Exits with MotionCatalogResponse(robot_id=self.robot_id, categories=[MotionCategory(key='dexterous_hand', label='Dexterous Hand', total=3, available=3)], a…. | Control and any result return to the caller. | Caller |
| 65 | robot_id=self.robot_id, | Statement / continuation | Contributes robot_id=self.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 66 | categories=[MotionCategory(key="dexterous_hand", label="Dexterous Hand", total=3, available=3)], | Function or method call | Applies MotionCategory to the configured arguments. | Runs when FakeManipulatorPath.catalog reaches the expression. | MotionCategory |
| 67 | actions=actions, | Statement / continuation | Contributes actions=actions, to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 68 | execution=MotionExecution(dry_run=True, software_execution=True, simulation=True, physical_execution=False, cancel=False, | Function or method call | Applies MotionExecution to the configured arguments. | Runs when FakeManipulatorPath.catalog reaches the expression. | MotionExecution |
| 69 | detail="fake action authority (simulation only)"), | Statement / continuation | Contributes detail="fake action authority (simulation only)"), to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 70 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def request(self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None) -&gt; MotionRequestRecord: | Function definition | Binds request with arguments self, action_id: str, mode: MotionMode, closure: Optional[float]=None, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 73 | ensure_command_target(self.active, self.robot_id, f"motion request {action_id}", command_kind(mode)) | Function or method call | Applies ensure_command_target to self.active, self.robot_id, f'motion request {action_id}', command_kind(mode). | Runs when FakeManipulatorPath.request reaches the expression. | ensure_command_target |
| 74 | if action_id not in {a.id for a in self.catalog().actions}: | Conditional | Checks action_id not in {a.id for a in self.catalog().actions}. | Only the matching branch executes in FakeManipulatorPath.request. | Branch body |
| 75 | raise ApiProblem(ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=self.robot_id) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=self.robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 76 | if mode == MotionMode.PHYSICAL: | Conditional | Checks mode == MotionMode.PHYSICAL. | Only the matching branch executes in FakeManipulatorPath.request. | Branch body |
| 77 | self.physical.require(self.robot_id, self.physical_facts()) | Function or method call | Applies self.physical.require to self.robot_id, self.physical_facts(). | Runs when FakeManipulatorPath.request reaches the expression. | self.physical.require |
| 78 | now = time.time() * 1000 | Assignment / annotation | Updates now from time.time() * 1000. | Evaluated in FakeManipulatorPath.request; state changes may affect later calls. | now |
| 79 | state = MotionState.VALIDATED if mode == MotionMode.DRY_RUN else MotionState.ACCEPTED | Assignment / annotation | Updates state from MotionState.VALIDATED if mode == MotionMode.DRY_RUN else MotionState.ACCEPTED. | Evaluated in FakeManipulatorPath.request; state changes may affect later calls. | state |
| 80 | if mode != MotionMode.DRY_RUN: | Conditional | Checks mode != MotionMode.DRY_RUN. | Only the matching branch executes in FakeManipulatorPath.request. | Branch body |
| 81 | self.dispatched.append((action_id, mode)) | Function or method call | Applies self.dispatched.append to (action_id, mode). | Runs when FakeManipulatorPath.request reaches the expression. | self.dispatched.append |
| 82 | record = MotionRequestRecord( | Assignment / annotation | Updates record from MotionRequestRecord(robot_id=self.report_robot or self.robot_id, command='motion_request', accepted=True, execution_mode=ExecutionMode.MOCK, request_id=request…. | Evaluated in FakeManipulatorPath.request; state changes may affect later calls. | record |
| 83 | robot_id=self.report_robot or self.robot_id, command="motion_request", accepted=True, execution_mode=ExecutionMode.MOCK, | Statement / continuation | Contributes robot_id=self.report_robot or self.robot_id, command="motion_request", accepted=True, execution_mode=ExecutionMode.MOCK, to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.request; effects depend on adjacent lines. | Enclosing construct |
| 84 | request_id=request_id, message="fake", seq=next(self._seq), requested_at=now, updated_at=now, | Function or method call | Applies next to self._seq. | Runs when FakeManipulatorPath.request reaches the expression. | next |
| 85 | finished_at=now if state == MotionState.VALIDATED else None, action_id=action_id, label=action_id, category="dexterous_hand", | Statement / continuation | Contributes finished_at=now if state == MotionState.VALIDATED else None, action_id=action_id, label=action_id, category="dexterous_hand", to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.request; effects depend on adjacent lines. | Enclosing construct |
| 86 | mode=mode, state=state, checks=[], source=DataSource.MOCK, closure=closure, | Statement / continuation | Contributes mode=mode, state=state, checks=[], source=DataSource.MOCK, closure=closure, to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.request; effects depend on adjacent lines. | Enclosing construct |
| 87 | backend="validation" if mode == MotionMode.DRY_RUN else "simulation", | Statement / continuation | Contributes backend="validation" if mode == MotionMode.DRY_RUN else "simulation", to the surrounding expression, declaration or configuration. | Interpreted in FakeManipulatorPath.request; effects depend on adjacent lines. | Enclosing construct |
| 88 | events=[MotionEvent(state=state, at=now, reason="fake")], | Function or method call | Applies MotionEvent to the configured arguments. | Runs when FakeManipulatorPath.request reaches the expression. | MotionEvent |
| 89 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | self.records.insert(0, record) | Function or method call | Applies self.records.insert to 0, record. | Runs when FakeManipulatorPath.request reaches the expression. | self.records.insert |
| 91 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def log(self, limit: int = 50) -&gt; list[MotionRequestRecord]: | Function definition | Binds log with arguments self, limit: int=50 . | Defines the callable during module or class initialization; body runs on invocation. | log |
| 94 | return self.records[:limit] | Return | Exits with self.records[:limit]. | Control and any result return to the caller. | Caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def get(self, request_id: str) -&gt; Optional[MotionRequestRecord]: | Function definition | Binds get with arguments self, request_id: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 97 | return next((r for r in self.records if r.request_id == request_id), None) | Return | Exits with next((r for r in self.records if r.request_id == request_id), None). | Control and any result return to the caller. | Caller |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def reported_actions(self):  # type: ignore[no-untyped-def] | Function definition | Binds reported_actions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | reported_actions |
| 100 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def prerequisites(self):  # type: ignore[no-untyped-def] | Function definition | Binds prerequisites with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | prerequisites |
| 103 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def physical_facts(self) -&gt; PhysicalFacts: | Function definition | Binds physical_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | physical_facts |
| 106 | return PhysicalFacts(supports_physical=False, backend_configured=False, backend_detail="fake manipulator: no hardware") | Return | Exits with PhysicalFacts(supports_physical=False, backend_configured=False, backend_detail='fake manipulator: no hardware'). | Control and any result return to the caller. | Caller |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | class ManipulatingBooster(BoosterT2Adapter): | Class definition | Binds ManipulatingBooster with bases BoosterT2Adapter. | Class body is evaluated when the definition is reached. | ManipulatingBooster |
| 110 | """Test-only Booster whose motion path is the manipulation double.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def __init__(self, path: FakeManipulatorPath, **kwargs) -&gt; None: | Function definition | Binds __init__ with arguments self, path: FakeManipulatorPath, **kwargs . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 113 | super().__init__(**kwargs) | Function or method call | Applies super().__init__ to the configured arguments. | Runs when ManipulatingBooster.__init__ reaches the expression. | super().__init__ |
| 114 | self.fake_path = path | Assignment / annotation | Updates self.fake_path from path. | Evaluated in ManipulatingBooster.__init__; state changes may affect later calls. | self.fake_path |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | def attach(self, context):  # type: ignore[no-untyped-def] | Function definition | Binds attach with arguments self, context . | Defines the callable during module or class initialization; body runs on invocation. | attach |
| 117 | paths = super().attach(context) | Assignment / annotation | Updates paths from super().attach(context). | Evaluated in ManipulatingBooster.attach; state changes may affect later calls. | paths |
| 118 | self.fake_path.active = context.active | Assignment / annotation | Updates self.fake_path.active from context.active. | Evaluated in ManipulatingBooster.attach; state changes may affect later calls. | self.fake_path.active |
| 119 | if context.physical is not None: | Conditional | Checks context.physical is not None. | Only the matching branch executes in ManipulatingBooster.attach. | Branch body |
| 120 | self.fake_path.physical = context.physical | Assignment / annotation | Updates self.fake_path.physical from context.physical. | Evaluated in ManipulatingBooster.attach; state changes may affect later calls. | self.fake_path.physical |
| 121 | self._paths = replace(paths, motions=self.fake_path) | Assignment / annotation | Updates self._paths from replace(paths, motions=self.fake_path). | Evaluated in ManipulatingBooster.attach; state changes may affect later calls. | self._paths |
| 122 | return self._paths | Return | Exits with self._paths. | Control and any result return to the caller. | Caller |

<a id="f-dd57a990f78659"></a>

#### 10.387 Booster_T2/dashboard/backend/tests/navigation_fakes.py

- Package and format — · python · test/development. 119 lines.
- Role Test-only navigation double (Stage 26)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/navigation.py](part_036.md#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e).
- Referenced by [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c).
- Definitions FakeNavigationPath L37, NavigatingBooster L108, __init__ L38, _fresh L50, snapshot L54, goal L80, cancel L91, physical_facts L104, __init__ L113, attach L117.

**Original source with line numbers**

```python
    1  """Test-only navigation double (Stage 26).
    2  
    3  No robot in this project has a navigation interface. ``FakeNavigationPath``
    4  stands in for a robot-side one (an adapter double, software only) so the
    5  common robot-scoped command flow can be tested: guard, physical policy,
    6  offered modes, cancel support, identity. It plans and moves nothing.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import itertools
   12  import time
   13  from dataclasses import replace
   14  from typing import Optional
   15  
   16  from app.models.motions import MotionMode
   17  from app.models.navigation import (
   18      LocalizationInfo,
   19      MapInfo,
   20      NavigationCommand,
   21      NavigationCommands,
   22      NavigationGoalRecord,
   23      NavigationGoalState,
   24      NavigationSnapshot,
   25      NavigationState,
   26      PathInfo,
   27      Pose,
   28  )
   29  from app.models.sensors import SensorOrigin, SensorState
   30  from app.models.status import Freshness
   31  from app.robots.booster_t2 import BoosterT2Adapter
   32  from app.robots.booster_t2.adapter import BOOSTER_T2_SUPPORT
   33  from app.robots.navigation import nav_section
   34  from app.services.physical_policy import PhysicalFacts
   35  
   36  
   37  class FakeNavigationPath:
   38      def __init__(self, robot_id: str = "booster_t2", modes=(MotionMode.DRY_RUN, MotionMode.SIMULATE), can_cancel: bool = True,
   39                   pose_age_s: float = 0.0, map_state: SensorState = SensorState.LIVE) -> None:
   40          self.robot_id = robot_id
   41          self.modes = list(modes)
   42          self.can_cancel = can_cancel
   43          self.pose_age_s = pose_age_s
   44          self.map_state = map_state
   45          self.goals: list[NavigationGoalRecord] = []
   46          self.cancels: list[Optional[str]] = []
   47          self.report_robot: Optional[str] = None  # to inject a foreign result
   48          self._ids = itertools.count(1)
   49  
   50      def _fresh(self, age_s: float) -> Freshness:
   51          age = int(age_s * 1000)
   52          return Freshness(received=True, last_update=time.time() * 1000 - age, age_ms=age, stale=age > 1000, stale_after_ms=1000)
   53  
   54      def snapshot(self) -> NavigationSnapshot:
   55          current = self.goals[-1] if self.goals else None
   56          live = SensorOrigin.MOCK
   57          pose_fresh = self._fresh(self.pose_age_s)
   58          pose_state = SensorState.STALE if pose_fresh.stale else SensorState.LIVE
   59          active = current is not None and current.state in (NavigationGoalState.ACCEPTED, NavigationGoalState.ACTIVE)
   60          return NavigationSnapshot(
   61              robot_id=self.robot_id, server_time=time.time() * 1000, capability="test_later", supported=True, available=True,
   62              state=NavigationState.ACTIVE if active else NavigationState.IDLE, origin=live,
   63              map=nav_section("map", self.map_state, values=MapInfo(frame="map", width_m=10, height_m=8, resolution_m=0.05),
   64                              freshness=self._fresh(0), source="fake:/map", origin=live,
   65                              reason="" if self.map_state == SensorState.LIVE else "no map published"),
   66              localization=nav_section("localization", SensorState.LIVE, values=LocalizationInfo(frame="map", quality="good"),
   67                                       freshness=self._fresh(0), source="fake:/localization", origin=live),
   68              pose=nav_section("pose", pose_state, values=Pose(frame="map", x=1.5, y=-0.5, yaw=0.3), freshness=pose_fresh,
   69                               source="fake:/pose", origin=live, reason="" if pose_state == SensorState.LIVE else "pose stale"),
   70              path=nav_section("path", SensorState.LIVE if active else SensorState.NO_DATA,
   71                               values=PathInfo(frame="map", waypoints=5, length_m=2.4) if active else None,
   72                               source="fake:/plan", origin=live, reason="" if active else "no active goal"),
   73              goal=current,
   74              commands=NavigationCommands(
   75                  goal=NavigationCommand(supported=True, modes=self.modes, detail="fake navigation interface (software only)"),
   76                  cancel=NavigationCommand(supported=self.can_cancel, modes=[], detail="cancel offered" if self.can_cancel else "no cancel interface"),
   77              ),
   78          )
   79  
   80      def goal(self, pose: Pose, mode: MotionMode, request_id: Optional[str] = None) -> NavigationGoalRecord:
   81          now = time.time() * 1000
   82          record = NavigationGoalRecord(
   83              robot_id=self.report_robot or self.robot_id, goal_id=f"{self.robot_id}-nav-{next(self._ids)}", request_id=request_id,
   84              mode=mode, pose=pose,
   85              state=NavigationGoalState.VALIDATED if mode == MotionMode.DRY_RUN else NavigationGoalState.ACCEPTED,
   86              requested_at=now, updated_at=now, backend="validation" if mode == MotionMode.DRY_RUN else "simulation",
   87          )
   88          self.goals.append(record)
   89          return record
   90  
   91      def cancel(self, goal_id: Optional[str] = None, request_id: Optional[str] = None) -> NavigationGoalRecord:
   92          self.cancels.append(goal_id)
   93          target = next((g for g in reversed(self.goals) if goal_id in (None, g.goal_id)), None)
   94          now = time.time() * 1000
   95          if target is None:
   96              target = NavigationGoalRecord(robot_id=self.robot_id, goal_id=goal_id or "none", mode=MotionMode.DRY_RUN,
   97                                            pose=Pose(frame="map", x=0, y=0), state=NavigationGoalState.REJECTED,
   98                                            requested_at=now, updated_at=now, detail="no goal", backend="validation")
   99              return target
  100          canceled = target.model_copy(update={"state": NavigationGoalState.CANCELED, "updated_at": now, "request_id": request_id})
  101          self.goals.append(canceled)
  102          return canceled
  103  
  104      def physical_facts(self) -> PhysicalFacts:
  105          return PhysicalFacts(supports_physical=False, backend_configured=False, backend_detail="fake navigation: no hardware")
  106  
  107  
  108  class NavigatingBooster(BoosterT2Adapter):
  109      """Test-only Booster with a navigation path double (navigation declared test_later here only)."""
  110  
  111      capability_map = {**BOOSTER_T2_SUPPORT, "navigation": "test_later"}
  112  
  113      def __init__(self, navigation: FakeNavigationPath, **kwargs) -> None:
  114          super().__init__(**kwargs)
  115          self.fake_navigation = navigation
  116  
  117      def attach(self, context):  # type: ignore[no-untyped-def]
  118          self._paths = replace(super().attach(context), navigation=self.fake_navigation)
  119          return self._paths
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Test-only navigation double (Stage 26). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | No robot in this project has a navigation interface. ``FakeNavigationPath`` | Statement / continuation | Contributes No robot in this project has a navigation interface. ``FakeNavigationPath`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | stands in for a robot-side one (an adapter double, software only) so the | Statement / continuation | Contributes stands in for a robot-side one (an adapter double, software only) so the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | common robot-scoped command flow can be tested: guard, physical policy, | Statement / continuation | Contributes common robot-scoped command flow can be tested: guard, physical policy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | offered modes, cancel support, identity. It plans and moves nothing. | Statement / continuation | Contributes offered modes, cancel support, identity. It plans and moves nothing. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import itertools | Python import | import itertools | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from dataclasses import replace | Python import | from dataclasses import replace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.models.motions import MotionMode | Python import | from app.models.motions import MotionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.models.navigation import ( | Python import | from app.models.navigation import LocalizationInfo, MapInfo, NavigationCommand, NavigationCommands, NavigationGoalRecord, NavigationGoalState, NavigationSnapshot, NavigationS… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | LocalizationInfo, | Statement / continuation | Contributes LocalizationInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | MapInfo, | Statement / continuation | Contributes MapInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | NavigationCommand, | Statement / continuation | Contributes NavigationCommand, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | NavigationCommands, | Statement / continuation | Contributes NavigationCommands, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | NavigationGoalRecord, | Statement / continuation | Contributes NavigationGoalRecord, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | NavigationGoalState, | Statement / continuation | Contributes NavigationGoalState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | NavigationSnapshot, | Statement / continuation | Contributes NavigationSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | NavigationState, | Statement / continuation | Contributes NavigationState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | PathInfo, | Statement / continuation | Contributes PathInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | Pose, | Statement / continuation | Contributes Pose, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | from app.models.sensors import SensorOrigin, SensorState | Python import | from app.models.sensors import SensorOrigin, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.models.status import Freshness | Python import | from app.models.status import Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.robots.booster_t2.adapter import BOOSTER_T2_SUPPORT | Python import | from app.robots.booster_t2.adapter import BOOSTER_T2_SUPPORT | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.robots.navigation import nav_section | Python import | from app.robots.navigation import nav_section | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.services.physical_policy import PhysicalFacts | Python import | from app.services.physical_policy import PhysicalFacts | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | class FakeNavigationPath: | Class definition | Binds FakeNavigationPath with bases object. | Class body is evaluated when the definition is reached. | FakeNavigationPath |
| 38 | def __init__(self, robot_id: str = "booster_t2", modes=(MotionMode.DRY_RUN, MotionMode.SIMULATE), can_cancel: bool = True, | Function definition | Binds __init__ with arguments self, robot_id: str='booster_t2', modes=(MotionMode.DRY_RUN, MotionMode.SIMULATE), can_cancel: bool=True, pose_age_s: float=0.0, … . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 39 | pose_age_s: float = 0.0, map_state: SensorState = SensorState.LIVE) -&gt; None: | Statement / continuation | Contributes pose_age_s: float = 0.0, map_state: SensorState = SensorState.LIVE) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 40 | self.robot_id = robot_id | Assignment / annotation | Updates self.robot_id from robot_id. | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self.robot_id |
| 41 | self.modes = list(modes) | Assignment / annotation | Updates self.modes from list(modes). | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self.modes |
| 42 | self.can_cancel = can_cancel | Assignment / annotation | Updates self.can_cancel from can_cancel. | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self.can_cancel |
| 43 | self.pose_age_s = pose_age_s | Assignment / annotation | Updates self.pose_age_s from pose_age_s. | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self.pose_age_s |
| 44 | self.map_state = map_state | Assignment / annotation | Updates self.map_state from map_state. | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self.map_state |
| 45 | self.goals: list[NavigationGoalRecord] = [] | Assignment / annotation | Updates self.goals from []. | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self.goals |
| 46 | self.cancels: list[Optional[str]] = [] | Assignment / annotation | Updates self.cancels from []. | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self.cancels |
| 47 | self.report_robot: Optional[str] = None  # to inject a foreign result | Assignment / annotation | Updates self.report_robot from None. | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self.report_robot |
| 48 | self._ids = itertools.count(1) | Assignment / annotation | Updates self._ids from itertools.count(1). | Evaluated in FakeNavigationPath.__init__; state changes may affect later calls. | self._ids |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def _fresh(self, age_s: float) -&gt; Freshness: | Function definition | Binds _fresh with arguments self, age_s: float . | Defines the callable during module or class initialization; body runs on invocation. | _fresh |
| 51 | age = int(age_s * 1000) | Assignment / annotation | Updates age from int(age_s * 1000). | Evaluated in FakeNavigationPath._fresh; state changes may affect later calls. | age |
| 52 | return Freshness(received=True, last_update=time.time() * 1000 - age, age_ms=age, stale=age &gt; 1000, stale_after_ms=1000) | Return | Exits with Freshness(received=True, last_update=time.time() * 1000 - age, age_ms=age, stale=age &gt; 1000, stale_after_ms=1000). | Control and any result return to the caller. | Caller |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def snapshot(self) -&gt; NavigationSnapshot: | Function definition | Binds snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 55 | current = self.goals[-1] if self.goals else None | Assignment / annotation | Updates current from self.goals[-1] if self.goals else None. | Evaluated in FakeNavigationPath.snapshot; state changes may affect later calls. | current |
| 56 | live = SensorOrigin.MOCK | Assignment / annotation | Updates live from SensorOrigin.MOCK. | Evaluated in FakeNavigationPath.snapshot; state changes may affect later calls. | live |
| 57 | pose_fresh = self._fresh(self.pose_age_s) | Assignment / annotation | Updates pose_fresh from self._fresh(self.pose_age_s). | Evaluated in FakeNavigationPath.snapshot; state changes may affect later calls. | pose_fresh |
| 58 | pose_state = SensorState.STALE if pose_fresh.stale else SensorState.LIVE | Assignment / annotation | Updates pose_state from SensorState.STALE if pose_fresh.stale else SensorState.LIVE. | Evaluated in FakeNavigationPath.snapshot; state changes may affect later calls. | pose_state |
| 59 | active = current is not None and current.state in (NavigationGoalState.ACCEPTED, NavigationGoalState.ACTIVE) | Assignment / annotation | Updates active from current is not None and current.state in (NavigationGoalState.ACCEPTED, NavigationGoalState.ACTIVE). | Evaluated in FakeNavigationPath.snapshot; state changes may affect later calls. | active |
| 60 | return NavigationSnapshot( | Return | Exits with NavigationSnapshot(robot_id=self.robot_id, server_time=time.time() * 1000, capability='test_later', supported=True, available=True, state=Naviga…. | Control and any result return to the caller. | Caller |
| 61 | robot_id=self.robot_id, server_time=time.time() * 1000, capability="test_later", supported=True, available=True, | Function or method call | Applies time.time to the configured arguments. | Runs when FakeNavigationPath.snapshot reaches the expression. | time.time |
| 62 | state=NavigationState.ACTIVE if active else NavigationState.IDLE, origin=live, | Statement / continuation | Contributes state=NavigationState.ACTIVE if active else NavigationState.IDLE, origin=live, to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 63 | map=nav_section("map", self.map_state, values=MapInfo(frame="map", width_m=10, height_m=8, resolution_m=0.05), | Function or method call | Applies nav_section to 'map', self.map_state. | Runs when FakeNavigationPath.snapshot reaches the expression. | nav_section |
| 64 | freshness=self._fresh(0), source="fake:/map", origin=live, | Function or method call | Applies self._fresh to 0. | Runs when FakeNavigationPath.snapshot reaches the expression. | self._fresh |
| 65 | reason="" if self.map_state == SensorState.LIVE else "no map published"), | Statement / continuation | Contributes reason="" if self.map_state == SensorState.LIVE else "no map published"), to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 66 | localization=nav_section("localization", SensorState.LIVE, values=LocalizationInfo(frame="map", quality="good"), | Function or method call | Applies nav_section to 'localization', SensorState.LIVE. | Runs when FakeNavigationPath.snapshot reaches the expression. | nav_section |
| 67 | freshness=self._fresh(0), source="fake:/localization", origin=live), | Function or method call | Applies self._fresh to 0. | Runs when FakeNavigationPath.snapshot reaches the expression. | self._fresh |
| 68 | pose=nav_section("pose", pose_state, values=Pose(frame="map", x=1.5, y=-0.5, yaw=0.3), freshness=pose_fresh, | Function or method call | Applies nav_section to 'pose', pose_state. | Runs when FakeNavigationPath.snapshot reaches the expression. | nav_section |
| 69 | source="fake:/pose", origin=live, reason="" if pose_state == SensorState.LIVE else "pose stale"), | Statement / continuation | Contributes source="fake:/pose", origin=live, reason="" if pose_state == SensorState.LIVE else "pose stale"), to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 70 | path=nav_section("path", SensorState.LIVE if active else SensorState.NO_DATA, | Function or method call | Applies nav_section to 'path', SensorState.LIVE if active else SensorState.NO_DATA. | Runs when FakeNavigationPath.snapshot reaches the expression. | nav_section |
| 71 | values=PathInfo(frame="map", waypoints=5, length_m=2.4) if active else None, | Function or method call | Applies PathInfo to the configured arguments. | Runs when FakeNavigationPath.snapshot reaches the expression. | PathInfo |
| 72 | source="fake:/plan", origin=live, reason="" if active else "no active goal"), | Statement / continuation | Contributes source="fake:/plan", origin=live, reason="" if active else "no active goal"), to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 73 | goal=current, | Statement / continuation | Contributes goal=current, to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 74 | commands=NavigationCommands( | Function or method call | Applies NavigationCommands to the configured arguments. | Runs when FakeNavigationPath.snapshot reaches the expression. | NavigationCommands |
| 75 | goal=NavigationCommand(supported=True, modes=self.modes, detail="fake navigation interface (software only)"), | Function or method call | Applies NavigationCommand to the configured arguments. | Runs when FakeNavigationPath.snapshot reaches the expression. | NavigationCommand |
| 76 | cancel=NavigationCommand(supported=self.can_cancel, modes=[], detail="cancel offered" if self.can_cancel else "no cancel interface"), | Function or method call | Applies NavigationCommand to the configured arguments. | Runs when FakeNavigationPath.snapshot reaches the expression. | NavigationCommand |
| 77 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def goal(self, pose: Pose, mode: MotionMode, request_id: Optional[str] = None) -&gt; NavigationGoalRecord: | Function definition | Binds goal with arguments self, pose: Pose, mode: MotionMode, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | goal |
| 81 | now = time.time() * 1000 | Assignment / annotation | Updates now from time.time() * 1000. | Evaluated in FakeNavigationPath.goal; state changes may affect later calls. | now |
| 82 | record = NavigationGoalRecord( | Assignment / annotation | Updates record from NavigationGoalRecord(robot_id=self.report_robot or self.robot_id, goal_id=f'{self.robot_id}-nav-{next(self._ids)}', request_id=request_id, mode=mode, pose=pose…. | Evaluated in FakeNavigationPath.goal; state changes may affect later calls. | record |
| 83 | robot_id=self.report_robot or self.robot_id, goal_id=f"{self.robot_id}-nav-{next(self._ids)}", request_id=request_id, | Function or method call | Applies next to self._ids. | Runs when FakeNavigationPath.goal reaches the expression. | next |
| 84 | mode=mode, pose=pose, | Statement / continuation | Contributes mode=mode, pose=pose, to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.goal; effects depend on adjacent lines. | Enclosing construct |
| 85 | state=NavigationGoalState.VALIDATED if mode == MotionMode.DRY_RUN else NavigationGoalState.ACCEPTED, | Statement / continuation | Contributes state=NavigationGoalState.VALIDATED if mode == MotionMode.DRY_RUN else NavigationGoalState.ACCEPTED, to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.goal; effects depend on adjacent lines. | Enclosing construct |
| 86 | requested_at=now, updated_at=now, backend="validation" if mode == MotionMode.DRY_RUN else "simulation", | Statement / continuation | Contributes requested_at=now, updated_at=now, backend="validation" if mode == MotionMode.DRY_RUN else "simulation", to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.goal; effects depend on adjacent lines. | Enclosing construct |
| 87 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | self.goals.append(record) | Function or method call | Applies self.goals.append to record. | Runs when FakeNavigationPath.goal reaches the expression. | self.goals.append |
| 89 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | def cancel(self, goal_id: Optional[str] = None, request_id: Optional[str] = None) -&gt; NavigationGoalRecord: | Function definition | Binds cancel with arguments self, goal_id: Optional[str]=None, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 92 | self.cancels.append(goal_id) | Function or method call | Applies self.cancels.append to goal_id. | Runs when FakeNavigationPath.cancel reaches the expression. | self.cancels.append |
| 93 | target = next((g for g in reversed(self.goals) if goal_id in (None, g.goal_id)), None) | Assignment / annotation | Updates target from next((g for g in reversed(self.goals) if goal_id in (None, g.goal_id)), None). | Evaluated in FakeNavigationPath.cancel; state changes may affect later calls. | target |
| 94 | now = time.time() * 1000 | Assignment / annotation | Updates now from time.time() * 1000. | Evaluated in FakeNavigationPath.cancel; state changes may affect later calls. | now |
| 95 | if target is None: | Conditional | Checks target is None. | Only the matching branch executes in FakeNavigationPath.cancel. | Branch body |
| 96 | target = NavigationGoalRecord(robot_id=self.robot_id, goal_id=goal_id or "none", mode=MotionMode.DRY_RUN, | Assignment / annotation | Updates target from NavigationGoalRecord(robot_id=self.robot_id, goal_id=goal_id or 'none', mode=MotionMode.DRY_RUN, pose=Pose(frame='map', x=0, y=0), state=NavigationGoalState.RE…. | Evaluated in FakeNavigationPath.cancel; state changes may affect later calls. | target |
| 97 | pose=Pose(frame="map", x=0, y=0), state=NavigationGoalState.REJECTED, | Function or method call | Applies Pose to the configured arguments. | Runs when FakeNavigationPath.cancel reaches the expression. | Pose |
| 98 | requested_at=now, updated_at=now, detail="no goal", backend="validation") | Statement / continuation | Contributes requested_at=now, updated_at=now, detail="no goal", backend="validation") to the surrounding expression, declaration or configuration. | Interpreted in FakeNavigationPath.cancel; effects depend on adjacent lines. | Enclosing construct |
| 99 | return target | Return | Exits with target. | Control and any result return to the caller. | Caller |
| 100 | canceled = target.model_copy(update={"state": NavigationGoalState.CANCELED, "updated_at": now, "request_id": request_id}) | Assignment / annotation | Updates canceled from target.model_copy(update={'state': NavigationGoalState.CANCELED, 'updated_at': now, 'request_id': request_id}). | Evaluated in FakeNavigationPath.cancel; state changes may affect later calls. | canceled |
| 101 | self.goals.append(canceled) | Function or method call | Applies self.goals.append to canceled. | Runs when FakeNavigationPath.cancel reaches the expression. | self.goals.append |
| 102 | return canceled | Return | Exits with canceled. | Control and any result return to the caller. | Caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def physical_facts(self) -&gt; PhysicalFacts: | Function definition | Binds physical_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | physical_facts |
| 105 | return PhysicalFacts(supports_physical=False, backend_configured=False, backend_detail="fake navigation: no hardware") | Return | Exits with PhysicalFacts(supports_physical=False, backend_configured=False, backend_detail='fake navigation: no hardware'). | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | class NavigatingBooster(BoosterT2Adapter): | Class definition | Binds NavigatingBooster with bases BoosterT2Adapter. | Class body is evaluated when the definition is reached. | NavigatingBooster |
| 109 | """Test-only Booster with a navigation path double (navigation declared test_later here only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | capability_map = {**BOOSTER_T2_SUPPORT, "navigation": "test_later"} | Assignment / annotation | Updates capability_map from {**BOOSTER_T2_SUPPORT, 'navigation': 'test_later'}. | Evaluated in NavigatingBooster; state changes may affect later calls. | capability_map |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def __init__(self, navigation: FakeNavigationPath, **kwargs) -&gt; None: | Function definition | Binds __init__ with arguments self, navigation: FakeNavigationPath, **kwargs . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 114 | super().__init__(**kwargs) | Function or method call | Applies super().__init__ to the configured arguments. | Runs when NavigatingBooster.__init__ reaches the expression. | super().__init__ |
| 115 | self.fake_navigation = navigation | Assignment / annotation | Updates self.fake_navigation from navigation. | Evaluated in NavigatingBooster.__init__; state changes may affect later calls. | self.fake_navigation |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | def attach(self, context):  # type: ignore[no-untyped-def] | Function definition | Binds attach with arguments self, context . | Defines the callable during module or class initialization; body runs on invocation. | attach |
| 118 | self._paths = replace(super().attach(context), navigation=self.fake_navigation) | Assignment / annotation | Updates self._paths from replace(super().attach(context), navigation=self.fake_navigation). | Evaluated in NavigatingBooster.attach; state changes may affect later calls. | self._paths |
| 119 | return self._paths | Return | Exits with self._paths. | Control and any result return to the caller. | Caller |

<a id="f-6e3bcb554f7a39"></a>

#### 10.388 Booster_T2/dashboard/backend/tests/perception_fixtures.py

- Package and format — · python · test/development. 85 lines.
- Role Deterministic perception fixtures (Stage 25), for software tests only..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28).
- Referenced by [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316).
- Definitions detection L24, frame L37, FixturePerceptionSource L61, scenario L77, PerceivingBooster L82, latest L70.

**Original source with line numbers**

```python
    1  """Deterministic perception fixtures (Stage 25), for software tests only.
    2  
    3  A ``FixturePerceptionSource`` publishes one fixed frame (origin MOCK) with a
    4  chosen age. Scenarios: no detections, one detection, many detections, stale
    5  frame, malformed frame metadata, missing depth; "integration pending" is the
    6  absence of a source. Small on purpose (at most 24 detections).
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import copy
   12  import time
   13  from dataclasses import dataclass, field
   14  from typing import Any, Optional
   15  
   16  from app.models.sensors import SensorOrigin
   17  from app.robots.booster_t2 import BoosterT2Adapter
   18  from app.robots.booster_t2.adapter import BOOSTER_T2_SUPPORT
   19  from app.robots.perception import PerceptionFrame
   20  
   21  STAMP_MS = 1_790_000_000_000.0
   22  
   23  
   24  def detection(i: int, label: str = "person", **extra: Any) -> dict[str, Any]:
   25      return {"label": label, "confidence": round(0.5 + (i % 5) / 10, 2),
   26              "bbox": {"x": 10.0 + 40 * i, "y": 20.0, "width": 32.0, "height": 64.0}, "track_id": i + 1, **extra}
   27  
   28  
   29  BASE_FRAME: dict[str, Any] = {
   30      "camera": "head_stereo_left", "sequence": 42, "stamp_ms": STAMP_MS, "width": 1280, "height": 720, "encoding": "rgb8",
   31      "detections": [],
   32      "depth": {"camera": "waist_stereo", "width": 640, "height": 400, "min_range_m": 0.2, "max_range_m": 6.0},
   33      "tracked_objects": [],
   34  }
   35  
   36  
   37  def frame(**changes: Any) -> dict[str, Any]:
   38      f = copy.deepcopy(BASE_FRAME)
   39      for key, value in changes.items():
   40          if value is _DROP:
   41              f.pop(key, None)
   42          else:
   43              f[key] = value
   44      return f
   45  
   46  
   47  _DROP = object()
   48  
   49  SCENARIOS: dict[str, tuple[Optional[dict[str, Any]], float]] = {
   50      "no_detections": (frame(), 0.0),
   51      "one_detection": (frame(detections=[detection(0, class_id=0, obj_conf=0.97)],
   52                              tracked_objects=[{"track_id": 1, "label": "person", "confidence": 0.5, "last_seen": STAMP_MS}]), 0.0),
   53      "many_detections": (frame(detections=[detection(i, label=("person", "chair", "bottle")[i % 3]) for i in range(24)]), 0.0),
   54      "stale_frame": (frame(detections=[detection(0)]), 5.0),
   55      "malformed_frame": (frame(detections=[{"label": "person", "confidence": 1.7}]), 0.0),
   56      "missing_depth": (frame(detections=[detection(0)], depth=None), 0.0),
   57  }
   58  
   59  
   60  @dataclass
   61  class FixturePerceptionSource:
   62      raw: Optional[Any]
   63      age_s: float = 0.0
   64      robot_id: str = "booster_t2"
   65      name: str = "fixture:/perception/frame"
   66      origin: SensorOrigin = SensorOrigin.MOCK
   67      stale_after_ms: int = 1000
   68      provides: frozenset[str] = field(default_factory=lambda: frozenset({"camera", "depth", "detections", "tracked_objects"}))
   69  
   70      def latest(self) -> Optional[PerceptionFrame]:
   71          if self.raw is None:
   72              return None
   73          return PerceptionFrame(raw=self.raw, received_mono=time.monotonic() - self.age_s,
   74                                 received_wall_ms=time.time() * 1000.0 - self.age_s * 1000.0)
   75  
   76  
   77  def scenario(name: str, **kwargs: Any) -> FixturePerceptionSource:
   78      raw, age = SCENARIOS[name]
   79      return FixturePerceptionSource(raw=copy.deepcopy(raw), age_s=age, **kwargs)
   80  
   81  
   82  class PerceivingBooster(BoosterT2Adapter):
   83      """Test-only Booster with an injected perception source (perception declared test_later here only)."""
   84  
   85      capability_map = {**BOOSTER_T2_SUPPORT, "perception": "test_later"}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Deterministic perception fixtures (Stage 25), for software tests only. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | A ``FixturePerceptionSource`` publishes one fixed frame (origin MOCK) with a | Statement / continuation | Contributes A ``FixturePerceptionSource`` publishes one fixed frame (origin MOCK) with a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | chosen age. Scenarios: no detections, one detection, many detections, stale | Statement / continuation | Contributes chosen age. Scenarios: no detections, one detection, many detections, stale to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | frame, malformed frame metadata, missing depth; "integration pending" is the | Statement / continuation | Contributes frame, malformed frame metadata, missing depth; "integration pending" is the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | absence of a source. Small on purpose (at most 24 detections). | Statement / continuation | Contributes absence of a source. Small on purpose (at most 24 detections). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import copy | Python import | import copy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.models.sensors import SensorOrigin | Python import | from app.models.sensors import SensorOrigin | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.booster_t2.adapter import BOOSTER_T2_SUPPORT | Python import | from app.robots.booster_t2.adapter import BOOSTER_T2_SUPPORT | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.perception import PerceptionFrame | Python import | from app.robots.perception import PerceptionFrame | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | STAMP_MS = 1_790_000_000_000.0 | Assignment / annotation | Updates STAMP_MS from 1790000000000.0. | Evaluated in module / file scope; state changes may affect later calls. | STAMP_MS |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | def detection(i: int, label: str = "person", **extra: Any) -&gt; dict[str, Any]: | Function definition | Binds detection with arguments i: int, label: str='person', **extra: Any . | Defines the callable during module or class initialization; body runs on invocation. | detection |
| 25 | return {"label": label, "confidence": round(0.5 + (i % 5) / 10, 2), | Return | Exits with {'label': label, 'confidence': round(0.5 + i % 5 / 10, 2), 'bbox': {'x': 10.0 + 40 * i, 'y': 20.0, 'width': 32.0, 'height': 64.0}, 'track_id': i…. | Control and any result return to the caller. | Caller |
| 26 | "bbox": {"x": 10.0 + 40 * i, "y": 20.0, "width": 32.0, "height": 64.0}, "track_id": i + 1, **extra} | Statement / continuation | Contributes "bbox": {"x": 10.0 + 40 * i, "y": 20.0, "width": 32.0, "height": 64.0}, "track_id": i + 1, **extra} to the surrounding expression, declaration or configuration. | Interpreted in detection; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | BASE_FRAME: dict[str, Any] = { | Assignment / annotation | Updates BASE_FRAME from {'camera': 'head_stereo_left', 'sequence': 42, 'stamp_ms': STAMP_MS, 'width': 1280, 'height': 720, 'encoding': 'rgb8', 'detections': [], 'depth': {'camera': 'w…. | Evaluated in module / file scope; state changes may affect later calls. | BASE_FRAME |
| 30 | "camera": "head_stereo_left", "sequence": 42, "stamp_ms": STAMP_MS, "width": 1280, "height": 720, "encoding": "rgb8", | Statement / continuation | Contributes "camera": "head_stereo_left", "sequence": 42, "stamp_ms": STAMP_MS, "width": 1280, "height": 720, "encoding": "rgb8", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "detections": [], | Statement / continuation | Contributes "detections": [], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | "depth": {"camera": "waist_stereo", "width": 640, "height": 400, "min_range_m": 0.2, "max_range_m": 6.0}, | Statement / continuation | Contributes "depth": {"camera": "waist_stereo", "width": 640, "height": 400, "min_range_m": 0.2, "max_range_m": 6.0}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | "tracked_objects": [], | Statement / continuation | Contributes "tracked_objects": [], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def frame(**changes: Any) -&gt; dict[str, Any]: | Function definition | Binds frame with arguments **changes: Any . | Defines the callable during module or class initialization; body runs on invocation. | frame |
| 38 | f = copy.deepcopy(BASE_FRAME) | Assignment / annotation | Updates f from copy.deepcopy(BASE_FRAME). | Evaluated in frame; state changes may affect later calls. | f |
| 39 | for key, value in changes.items(): | Iteration | Binds (key, value) for members of changes.items(). | Repeats the enclosed operations in frame. | Loop body |
| 40 | if value is _DROP: | Conditional | Checks value is _DROP. | Only the matching branch executes in frame. | Branch body |
| 41 | f.pop(key, None) | Function or method call | Applies f.pop to key, None. | Runs when frame reaches the expression. | f.pop |
| 42 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in frame; effects depend on adjacent lines. | Enclosing construct |
| 43 | f[key] = value | Assignment / annotation | Updates f[key] from value. | Evaluated in frame; state changes may affect later calls. | f[key] |
| 44 | return f | Return | Exits with f. | Control and any result return to the caller. | Caller |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | _DROP = object() | Assignment / annotation | Updates _DROP from object(). | Evaluated in module / file scope; state changes may affect later calls. | _DROP |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | SCENARIOS: dict[str, tuple[Optional[dict[str, Any]], float]] = { | Assignment / annotation | Updates SCENARIOS from {'no_detections': (frame(), 0.0), 'one_detection': (frame(detections=[detection(0, class_id=0, obj_conf=0.97)], tracked_objects=[{'track_id': 1, 'label': 'pers…. | Evaluated in module / file scope; state changes may affect later calls. | SCENARIOS |
| 50 | "no_detections": (frame(), 0.0), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 51 | "one_detection": (frame(detections=[detection(0, class_id=0, obj_conf=0.97)], | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 52 | tracked_objects=[{"track_id": 1, "label": "person", "confidence": 0.5, "last_seen": STAMP_MS}]), 0.0), | Statement / continuation | Contributes tracked_objects=[{"track_id": 1, "label": "person", "confidence": 0.5, "last_seen": STAMP_MS}]), 0.0), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "many_detections": (frame(detections=[detection(i, label=("person", "chair", "bottle")[i % 3]) for i in range(24)]), 0.0), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 54 | "stale_frame": (frame(detections=[detection(0)]), 5.0), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 55 | "malformed_frame": (frame(detections=[{"label": "person", "confidence": 1.7}]), 0.0), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 56 | "missing_depth": (frame(detections=[detection(0)], depth=None), 0.0), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | class FixturePerceptionSource: | Class definition | Binds FixturePerceptionSource with bases object. | Class body is evaluated when the definition is reached. | FixturePerceptionSource |
| 62 | raw: Optional[Any] | Assignment / annotation | Updates raw from (annotation only). | Evaluated in FixturePerceptionSource; state changes may affect later calls. | raw |
| 63 | age_s: float = 0.0 | Assignment / annotation | Updates age_s from 0.0. | Evaluated in FixturePerceptionSource; state changes may affect later calls. | age_s |
| 64 | robot_id: str = "booster_t2" | Assignment / annotation | Updates robot_id from 'booster_t2'. | Evaluated in FixturePerceptionSource; state changes may affect later calls. | robot_id |
| 65 | name: str = "fixture:/perception/frame" | Assignment / annotation | Updates name from 'fixture:/perception/frame'. | Evaluated in FixturePerceptionSource; state changes may affect later calls. | name |
| 66 | origin: SensorOrigin = SensorOrigin.MOCK | Assignment / annotation | Updates origin from SensorOrigin.MOCK. | Evaluated in FixturePerceptionSource; state changes may affect later calls. | origin |
| 67 | stale_after_ms: int = 1000 | Assignment / annotation | Updates stale_after_ms from 1000. | Evaluated in FixturePerceptionSource; state changes may affect later calls. | stale_after_ms |
| 68 | provides: frozenset[str] = field(default_factory=lambda: frozenset({"camera", "depth", "detections", "tracked_objects"})) | Assignment / annotation | Updates provides from field(default_factory=lambda: frozenset({'camera', 'depth', 'detections', 'tracked_objects'})). | Evaluated in FixturePerceptionSource; state changes may affect later calls. | provides |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def latest(self) -&gt; Optional[PerceptionFrame]: | Function definition | Binds latest with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | latest |
| 71 | if self.raw is None: | Conditional | Checks self.raw is None. | Only the matching branch executes in FixturePerceptionSource.latest. | Branch body |
| 72 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 73 | return PerceptionFrame(raw=self.raw, received_mono=time.monotonic() - self.age_s, | Return | Exits with PerceptionFrame(raw=self.raw, received_mono=time.monotonic() - self.age_s, received_wall_ms=time.time() * 1000.0 - self.age_s * 1000.0). | Control and any result return to the caller. | Caller |
| 74 | received_wall_ms=time.time() * 1000.0 - self.age_s * 1000.0) | Function or method call | Applies time.time to the configured arguments. | Runs when FixturePerceptionSource.latest reaches the expression. | time.time |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def scenario(name: str, **kwargs: Any) -&gt; FixturePerceptionSource: | Function definition | Binds scenario with arguments name: str, **kwargs: Any . | Defines the callable during module or class initialization; body runs on invocation. | scenario |
| 78 | raw, age = SCENARIOS[name] | Assignment / annotation | Updates (raw, age) from SCENARIOS[name]. | Evaluated in scenario; state changes may affect later calls. | (raw, age) |
| 79 | return FixturePerceptionSource(raw=copy.deepcopy(raw), age_s=age, **kwargs) | Return | Exits with FixturePerceptionSource(raw=copy.deepcopy(raw), age_s=age, **kwargs). | Control and any result return to the caller. | Caller |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | class PerceivingBooster(BoosterT2Adapter): | Class definition | Binds PerceivingBooster with bases BoosterT2Adapter. | Class body is evaluated when the definition is reached. | PerceivingBooster |
| 83 | """Test-only Booster with an injected perception source (perception declared test_later here only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | capability_map = {**BOOSTER_T2_SUPPORT, "perception": "test_later"} | Assignment / annotation | Updates capability_map from {**BOOSTER_T2_SUPPORT, 'perception': 'test_later'}. | Evaluated in PerceivingBooster; state changes may affect later calls. | capability_map |

<a id="f-d8c4440aa199d2"></a>

#### 10.389 Booster_T2/dashboard/backend/tests/replay_fixtures.py

- Package and format — · python · test/development. 85 lines.
- Role Deterministic replay fixtures (Stage 29), written into a temporary root per test..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9).
- Definitions _line L17, header L21, frame L25, s30 L29, write L78.

**Original source with line numbers**

```python
    1  """Deterministic replay fixtures (Stage 29), written into a temporary root per test.
    2  
    3  Booster: a Section 30 JSONL recording (header-less, as the Booster TelemetryLogger writes it).
    4  Dashboard format: a generic Unitree session and every edge case. No fixture is real robot data;
    5  none is shipped in a production directory.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import json
   11  from pathlib import Path
   12  
   13  T0 = 1_790_000_000_000_000_000  # ns
   14  MS = 1_000_000
   15  
   16  
   17  def _line(obj) -> str:  # type: ignore[no-untyped-def]
   18      return json.dumps(obj)
   19  
   20  
   21  def header(session_id: str, robot_id: str = "unitree_r1", version: int = 1, **extra) -> str:  # type: ignore[no-untyped-def]
   22      return _line({"type": "replay_session", "schema_version": version, "session_id": session_id, "robot_id": robot_id, **extra})
   23  
   24  
   25  def frame(seq: int, t_ms: int, stream: str, **payload) -> str:  # type: ignore[no-untyped-def]
   26      return _line({"sequence": seq, "timestamp_ns": T0 + t_ms * MS, "stream": stream, "payload": payload})
   27  
   28  
   29  def s30(seq: int, t_ms: int, source: str, **payload) -> str:  # type: ignore[no-untyped-def]
   30      return _line({"timestamp_ns": T0 + t_ms * MS, "sequence": seq, "source": source, "payload": payload})
   31  
   32  
   33  BOOSTER_SECTION30 = [
   34      s30(1, 0, "imu", roll=0.01, pitch=0.02, yaw=0.0),
   35      s30(2, 100, "odometry", x=0.0, y=0.0, theta=0.0),
   36      s30(3, 200, "mode_status", mode="PREPARE"),
   37      s30(4, 300, "keyboard_teleop", vx=0.2, vy=0.0, vyaw=0.0, deadman=True),
   38      s30(5, 400, "odometry", x=0.05, y=0.0, theta=0.0),
   39      s30(6, 500, "action_validation", action="wave_hand", result="VALIDATED"),
   40      s30(7, 1000, "odometry", x=0.2, y=0.01, theta=0.02),
   41  ]
   42  
   43  UNITREE_GENERIC = [
   44      header("unitree-walk-1", "unitree_r1", notes="generic dashboard-format session"),
   45      frame(1, 0, "joint_state", count=26),
   46      frame(2, 50, "imu", roll=0.0, pitch=0.0, yaw=0.1),
   47      frame(3, 100, "health", status="CONNECTED"),
   48      frame(4, 200, "motion", action_id="wave_hand_continuous", mode="simulate", request_id="u-1"),
   49      frame(5, 300, "imu", roll=0.0, pitch=0.01, yaw=0.12),
   50      frame(6, 400, "log", severity="INFO", message="recorded note"),
   51      frame(7, 2000, "health", status="STALE"),
   52  ]
   53  
   54  COMMAND_EVENTS = [
   55      header("booster-commands", "booster_t2"),
   56      frame(1, 0, "teleop", vx=0.3, vy=0.0, vyaw=0.0, command="cmd_vel"),
   57      frame(2, 100, "motion", action_id="mode_damping", mode="physical", request_id="r-1"),
   58      frame(3, 200, "manipulation", action_id="hand_open_left", mode="dry_run"),
   59      frame(4, 300, "navigation", goal={"frame": "map", "x": 1.0, "y": 2.0}, mode="simulate"),
   60      frame(5, 400, "ai_task", task_id="booster_t2-task-9", intent="wave", code="__import__('os').system('touch /tmp/pwned')"),
   61      frame(6, 500, "odometry", x=1.0, y=2.0, theta=0.0),
   62  ]
   63  
   64  FIXTURES: dict[str, list[str]] = {
   65      "unitree_generic.replay.jsonl": UNITREE_GENERIC,
   66      "empty.replay.jsonl": [header("empty-session", "booster_t2")],
   67      "partial_streams.replay.jsonl": [header("partial-imu", "booster_t2"), frame(1, 0, "imu", yaw=0.0), frame(2, 10, "imu", yaw=0.1)],
   68      "command_events.replay.jsonl": COMMAND_EVENTS,
   69      "stale_sensor.replay.jsonl": [header("stale-sensor", "booster_t2"), frame(1, 0, "sensors", joints="LIVE"), frame(2, 900, "sensors", joints="STALE", age_ms=1500)],
   70      "malformed.replay.jsonl": [header("malformed", "booster_t2"), frame(1, 0, "imu", yaw=0.0), '{"sequence": 2, "timestamp_ns": NaN, "stream": "imu"', frame(3, 20, "imu")],
   71      "out_of_order.replay.jsonl": [header("out-of-order", "booster_t2"), frame(1, 100, "imu"), frame(2, 50, "imu")],
   72      "duplicate_sequence.replay.jsonl": [header("dup-seq", "booster_t2"), frame(1, 0, "imu"), frame(1, 10, "imu")],
   73      "unknown_stream.replay.jsonl": [header("unknown-stream", "unitree_r1"), frame(1, 0, "imu"), frame(3, 10, "thermal_camera_x", c=40.5)],
   74      "future_schema.replay.jsonl": [header("future", "booster_t2", version=2), frame(1, 0, "imu")],
   75  }
   76  
   77  
   78  def write(root: Path, booster_root: Path | None = None) -> None:
   79      """Dashboard fixtures under ``root/replay``; the Booster recording under ``booster_root``."""
   80      (root / "replay").mkdir(parents=True, exist_ok=True)
   81      for name, lines in FIXTURES.items():
   82          (root / "replay" / name).write_text("\n".join(lines) + "\n")
   83      if booster_root is not None:
   84          booster_root.mkdir(parents=True, exist_ok=True)
   85          (booster_root / "telemetry.jsonl").write_text("\n".join(BOOSTER_SECTION30) + "\n")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Deterministic replay fixtures (Stage 29), written into a temporary root per test. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Booster: a Section 30 JSONL recording (header-less, as the Booster TelemetryLogger writes it). | Statement / continuation | Contributes Booster: a Section 30 JSONL recording (header-less, as the Booster TelemetryLogger writes it). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Dashboard format: a generic Unitree session and every edge case. No fixture is real robot data; | Statement / continuation | Contributes Dashboard format: a generic Unitree session and every edge case. No fixture is real robot data; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | none is shipped in a production directory. | Statement / continuation | Contributes none is shipped in a production directory. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | T0 = 1_790_000_000_000_000_000  # ns | Assignment / annotation | Updates T0 from 1790000000000000000. | Evaluated in module / file scope; state changes may affect later calls. | T0 |
| 14 | MS = 1_000_000 | Assignment / annotation | Updates MS from 1000000. | Evaluated in module / file scope; state changes may affect later calls. | MS |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | def _line(obj) -&gt; str:  # type: ignore[no-untyped-def] | Function definition | Binds _line with arguments obj . | Defines the callable during module or class initialization; body runs on invocation. | _line |
| 18 | return json.dumps(obj) | Return | Exits with json.dumps(obj). | Control and any result return to the caller. | Caller |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def header(session_id: str, robot_id: str = "unitree_r1", version: int = 1, **extra) -&gt; str:  # type: ignore[no-untyped-def] | Function definition | Binds header with arguments session_id: str, robot_id: str='unitree_r1', version: int=1, **extra . | Defines the callable during module or class initialization; body runs on invocation. | header |
| 22 | return _line({"type": "replay_session", "schema_version": version, "session_id": session_id, "robot_id": robot_id, **extra}) | Return | Exits with _line({'type': 'replay_session', 'schema_version': version, 'session_id': session_id, 'robot_id': robot_id, **extra}). | Control and any result return to the caller. | Caller |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def frame(seq: int, t_ms: int, stream: str, **payload) -&gt; str:  # type: ignore[no-untyped-def] | Function definition | Binds frame with arguments seq: int, t_ms: int, stream: str, **payload . | Defines the callable during module or class initialization; body runs on invocation. | frame |
| 26 | return _line({"sequence": seq, "timestamp_ns": T0 + t_ms * MS, "stream": stream, "payload": payload}) | Return | Exits with _line({'sequence': seq, 'timestamp_ns': T0 + t_ms * MS, 'stream': stream, 'payload': payload}). | Control and any result return to the caller. | Caller |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | def s30(seq: int, t_ms: int, source: str, **payload) -&gt; str:  # type: ignore[no-untyped-def] | Function definition | Binds s30 with arguments seq: int, t_ms: int, source: str, **payload . | Defines the callable during module or class initialization; body runs on invocation. | s30 |
| 30 | return _line({"timestamp_ns": T0 + t_ms * MS, "sequence": seq, "source": source, "payload": payload}) | Return | Exits with _line({'timestamp_ns': T0 + t_ms * MS, 'sequence': seq, 'source': source, 'payload': payload}). | Control and any result return to the caller. | Caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | BOOSTER_SECTION30 = [ | Assignment / annotation | Updates BOOSTER_SECTION30 from [s30(1, 0, 'imu', roll=0.01, pitch=0.02, yaw=0.0), s30(2, 100, 'odometry', x=0.0, y=0.0, theta=0.0), s30(3, 200, 'mode_status', mode='PREPARE'), s30(4, 300, 'k…. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_SECTION30 |
| 34 | s30(1, 0, "imu", roll=0.01, pitch=0.02, yaw=0.0), | Function or method call | Applies s30 to 1, 0, 'imu'. | Runs when module / file scope reaches the expression. | s30 |
| 35 | s30(2, 100, "odometry", x=0.0, y=0.0, theta=0.0), | Function or method call | Applies s30 to 2, 100, 'odometry'. | Runs when module / file scope reaches the expression. | s30 |
| 36 | s30(3, 200, "mode_status", mode="PREPARE"), | Function or method call | Applies s30 to 3, 200, 'mode_status'. | Runs when module / file scope reaches the expression. | s30 |
| 37 | s30(4, 300, "keyboard_teleop", vx=0.2, vy=0.0, vyaw=0.0, deadman=True), | Function or method call | Applies s30 to 4, 300, 'keyboard_teleop'. | Runs when module / file scope reaches the expression. | s30 |
| 38 | s30(5, 400, "odometry", x=0.05, y=0.0, theta=0.0), | Function or method call | Applies s30 to 5, 400, 'odometry'. | Runs when module / file scope reaches the expression. | s30 |
| 39 | s30(6, 500, "action_validation", action="wave_hand", result="VALIDATED"), | Function or method call | Applies s30 to 6, 500, 'action_validation'. | Runs when module / file scope reaches the expression. | s30 |
| 40 | s30(7, 1000, "odometry", x=0.2, y=0.01, theta=0.02), | Function or method call | Applies s30 to 7, 1000, 'odometry'. | Runs when module / file scope reaches the expression. | s30 |
| 41 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | UNITREE_GENERIC = [ | Assignment / annotation | Updates UNITREE_GENERIC from [header('unitree-walk-1', 'unitree_r1', notes='generic dashboard-format session'), frame(1, 0, 'joint_state', count=26), frame(2, 50, 'imu', roll=0.0, pitch=0.…. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_GENERIC |
| 44 | header("unitree-walk-1", "unitree_r1", notes="generic dashboard-format session"), | Function or method call | Applies header to 'unitree-walk-1', 'unitree_r1'. | Runs when module / file scope reaches the expression. | header |
| 45 | frame(1, 0, "joint_state", count=26), | Function or method call | Applies frame to 1, 0, 'joint_state'. | Runs when module / file scope reaches the expression. | frame |
| 46 | frame(2, 50, "imu", roll=0.0, pitch=0.0, yaw=0.1), | Function or method call | Applies frame to 2, 50, 'imu'. | Runs when module / file scope reaches the expression. | frame |
| 47 | frame(3, 100, "health", status="CONNECTED"), | Function or method call | Applies frame to 3, 100, 'health'. | Runs when module / file scope reaches the expression. | frame |
| 48 | frame(4, 200, "motion", action_id="wave_hand_continuous", mode="simulate", request_id="u-1"), | Function or method call | Applies frame to 4, 200, 'motion'. | Runs when module / file scope reaches the expression. | frame |
| 49 | frame(5, 300, "imu", roll=0.0, pitch=0.01, yaw=0.12), | Function or method call | Applies frame to 5, 300, 'imu'. | Runs when module / file scope reaches the expression. | frame |
| 50 | frame(6, 400, "log", severity="INFO", message="recorded note"), | Function or method call | Applies frame to 6, 400, 'log'. | Runs when module / file scope reaches the expression. | frame |
| 51 | frame(7, 2000, "health", status="STALE"), | Function or method call | Applies frame to 7, 2000, 'health'. | Runs when module / file scope reaches the expression. | frame |
| 52 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | COMMAND_EVENTS = [ | Assignment / annotation | Updates COMMAND_EVENTS from [header('booster-commands', 'booster_t2'), frame(1, 0, 'teleop', vx=0.3, vy=0.0, vyaw=0.0, command='cmd_vel'), frame(2, 100, 'motion', action_id='mode_damping'…. | Evaluated in module / file scope; state changes may affect later calls. | COMMAND_EVENTS |
| 55 | header("booster-commands", "booster_t2"), | Function or method call | Applies header to 'booster-commands', 'booster_t2'. | Runs when module / file scope reaches the expression. | header |
| 56 | frame(1, 0, "teleop", vx=0.3, vy=0.0, vyaw=0.0, command="cmd_vel"), | Function or method call | Applies frame to 1, 0, 'teleop'. | Runs when module / file scope reaches the expression. | frame |
| 57 | frame(2, 100, "motion", action_id="mode_damping", mode="physical", request_id="r-1"), | Function or method call | Applies frame to 2, 100, 'motion'. | Runs when module / file scope reaches the expression. | frame |
| 58 | frame(3, 200, "manipulation", action_id="hand_open_left", mode="dry_run"), | Function or method call | Applies frame to 3, 200, 'manipulation'. | Runs when module / file scope reaches the expression. | frame |
| 59 | frame(4, 300, "navigation", goal={"frame": "map", "x": 1.0, "y": 2.0}, mode="simulate"), | Function or method call | Applies frame to 4, 300, 'navigation'. | Runs when module / file scope reaches the expression. | frame |
| 60 | frame(5, 400, "ai_task", task_id="booster_t2-task-9", intent="wave", code="__import__('os').system('touch /tmp/pwned')"), | Function or method call | Applies frame to 5, 400, 'ai_task'. | Runs when module / file scope reaches the expression. | frame |
| 61 | frame(6, 500, "odometry", x=1.0, y=2.0, theta=0.0), | Function or method call | Applies frame to 6, 500, 'odometry'. | Runs when module / file scope reaches the expression. | frame |
| 62 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | FIXTURES: dict[str, list[str]] = { | Assignment / annotation | Updates FIXTURES from {'unitree_generic.replay.jsonl': UNITREE_GENERIC, 'empty.replay.jsonl': [header('empty-session', 'booster_t2')], 'partial_streams.replay.jsonl': [header('parti…. | Evaluated in module / file scope; state changes may affect later calls. | FIXTURES |
| 65 | "unitree_generic.replay.jsonl": UNITREE_GENERIC, | Statement / continuation | Contributes "unitree_generic.replay.jsonl": UNITREE_GENERIC, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "empty.replay.jsonl": [header("empty-session", "booster_t2")], | Function or method call | Applies header to 'empty-session', 'booster_t2'. | Runs when module / file scope reaches the expression. | header |
| 67 | "partial_streams.replay.jsonl": [header("partial-imu", "booster_t2"), frame(1, 0, "imu", yaw=0.0), frame(2, 10, "imu", yaw=0.1)], | Function or method call | Applies header to 'partial-imu', 'booster_t2'. | Runs when module / file scope reaches the expression. | header |
| 68 | "command_events.replay.jsonl": COMMAND_EVENTS, | Statement / continuation | Contributes "command_events.replay.jsonl": COMMAND_EVENTS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "stale_sensor.replay.jsonl": [header("stale-sensor", "booster_t2"), frame(1, 0, "sensors", joints="LIVE"), frame(2, 900, "sensors", joints="STALE", age_ms=1500)], | Function or method call | Applies header to 'stale-sensor', 'booster_t2'. | Runs when module / file scope reaches the expression. | header |
| 70 | "malformed.replay.jsonl": [header("malformed", "booster_t2"), frame(1, 0, "imu", yaw=0.0), '{"sequence": 2, "timestamp_ns": NaN, "stream": "imu"', frame(3, 20, "imu")], | Function or method call | Applies header to 'malformed', 'booster_t2'. | Runs when module / file scope reaches the expression. | header |
| 71 | "out_of_order.replay.jsonl": [header("out-of-order", "booster_t2"), frame(1, 100, "imu"), frame(2, 50, "imu")], | Function or method call | Applies header to 'out-of-order', 'booster_t2'. | Runs when module / file scope reaches the expression. | header |
| 72 | "duplicate_sequence.replay.jsonl": [header("dup-seq", "booster_t2"), frame(1, 0, "imu"), frame(1, 10, "imu")], | Function or method call | Applies header to 'dup-seq', 'booster_t2'. | Runs when module / file scope reaches the expression. | header |
| 73 | "unknown_stream.replay.jsonl": [header("unknown-stream", "unitree_r1"), frame(1, 0, "imu"), frame(3, 10, "thermal_camera_x", c=40.5)], | Function or method call | Applies header to 'unknown-stream', 'unitree_r1'. | Runs when module / file scope reaches the expression. | header |
| 74 | "future_schema.replay.jsonl": [header("future", "booster_t2", version=2), frame(1, 0, "imu")], | Function or method call | Applies header to 'future', 'booster_t2'. | Runs when module / file scope reaches the expression. | header |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def write(root: Path, booster_root: Path \| None = None) -&gt; None: | Function definition | Binds write with arguments root: Path, booster_root: Path \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | write |
| 79 | """Dashboard fixtures under ``root/replay``; the Booster recording under ``booster_root``.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 80 | (root / "replay").mkdir(parents=True, exist_ok=True) | Function or method call | Applies (root / 'replay').mkdir to the configured arguments. | Runs when write reaches the expression. | (root / 'replay').mkdir |
| 81 | for name, lines in FIXTURES.items(): | Iteration | Binds (name, lines) for members of FIXTURES.items(). | Repeats the enclosed operations in write. | Loop body |
| 82 | (root / "replay" / name).write_text("\\n".join(lines) + "\\n") | Function or method call | Applies (root / 'replay' / name).write_text to '\\n'.join(lines) + '\\n'. | Runs when write reaches the expression. | (root / 'replay' / name).write_text |
| 83 | if booster_root is not None: | Conditional | Checks booster_root is not None. | Only the matching branch executes in write. | Branch body |
| 84 | booster_root.mkdir(parents=True, exist_ok=True) | Function or method call | Applies booster_root.mkdir to the configured arguments. | Runs when write reaches the expression. | booster_root.mkdir |
| 85 | (booster_root / "telemetry.jsonl").write_text("\\n".join(BOOSTER_SECTION30) + "\\n") | Function or method call | Applies (booster_root / 'telemetry.jsonl').write_text to '\\n'.join(BOOSTER_SECTION30) + '\\n'. | Runs when write reaches the expression. | (booster_root / 'telemetry.jsonl').write_text |

<a id="f-f55e421e0ce163"></a>

#### 10.390 Booster_T2/dashboard/backend/tests/sim_t2_room.py

- Package and format — · python · test/development. 272 lines.
- Role A synthetic Booster T2 walking in a furnished room: end-to-end test input for RTAB-Map mapping..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/mapping/kinematics.py](part_043.md#f-38f82adbfa38f9).
- Referenced by No incoming static filename match.
- Definitions trunk_pose L58, head_yaw L69, joints L73, world_trunk L79, _hash L86, _slab L96, render L102, main L140, stamp L173, tfm L177, low_state L186, camera L220, camera_loop L247.

**Original source with line numbers**

```python
    1  """A synthetic Booster T2 walking in a furnished room: end-to-end test input for RTAB-Map mapping.
    2  
    3  TEST ONLY. Run it on an isolated ROS domain, never on the robot's network::
    4  
    5      ROS_DOMAIN_ID=91 ROS_LOCALHOST_ONLY=1 python3 tests/sim_t2_room.py [--robot-imu] [--robot-tf] [--clock-offset -3]
    6  
    7  Publishes what the T2 publishes, as the real robot would (all frames ray-cast,
    8  deterministic):
    9  
   10  
   11  * ``/camera/head/color/image_raw`` (rgb8), ``/camera/head/aligned_depth_to_color/image_raw``
   12    (16UC1, mm) and ``/camera/head/color/camera_info``, 8 Hz, in the frame
   13    ``head_camera_color_optical_frame`` (not the URDF name, as a camera driver would);
   14  * ``/low_state`` (booster_interface/LowState, no header): IMU roll / pitch / yaw,
   15    gyro, accelerometer and the 29 SDK joint positions (head panning), 100 Hz;
   16  * ``--robot-imu``: also ``/imu/data`` (sensor_msgs/Imu, frame ``imu_link``);
   17  * ``--robot-tf``: also the robot's own ``/tf`` (trunk -> head chain -> camera frame).
   18  
   19  Stamps use the robot clock: this computer's + ``--clock-offset`` s, never stepping (monotonic).
   20  The trunk follows an ellipse (two laps close the loop) with a walking sway.
   21  """
   22  
   23  from __future__ import annotations
   24  
   25  import argparse
   26  import json
   27  import math
   28  import os
   29  import sys
   30  import time
   31  from pathlib import Path
   32  
   33  for _var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
   34      os.environ.setdefault(_var, "1")  # one frame at a time: BLAS threads only spin
   35  
   36  import numpy as np  # noqa: E402
   37  
   38  sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
   39  
   40  from mapping.kinematics import CAMERA_LINK, T2Kinematics, Transform, mat_mul, rot_x, rot_y, rot_z  # noqa: E402
   41  
   42  W, H, FX, FY = 480, 272, 330.0, 330.0
   43  CX, CY = (W - 1) / 2.0, (H - 1) / 2.0
   44  CAMERA_FRAME = "head_camera_color_optical_frame"
   45  ROOM = ((-3.5, -3.0, 0.0), (4.5, 3.0, 2.6))
   46  OBSTACLES = [
   47      ((1.4, -2.6, 0.0), (2.4, -1.8, 0.75)),  # table
   48      ((-3.3, 1.2, 0.0), (-2.6, 2.8, 1.9)),  # cabinet
   49      ((0.4, 1.6, 0.0), (0.8, 2.0, 2.6)),  # pillar
   50      ((3.2, 0.4, 0.0), (4.0, 1.2, 0.55)),  # crate
   51      ((-1.0, -2.9, 0.0), (0.6, -2.2, 0.8)),  # sofa
   52  ]
   53  BASE_COLORS = np.array([[0.55, 0.5, 0.45], [0.75, 0.7, 0.6], [0.6, 0.65, 0.75], [0.7, 0.55, 0.5], [0.5, 0.65, 0.55], [0.65, 0.6, 0.7]])
   54  SPEED, A, B, CENTER = 0.3, 1.9, 1.0, (0.5, -0.1)
   55  HEAD_PITCH = -0.25  # looking 14 degrees up from the mount's 35 degrees down
   56  
   57  
   58  def trunk_pose(t: float) -> tuple[float, float, float, float, float]:
   59      """x, y, yaw, roll, pitch of the trunk at time t (constant speed along the ellipse)."""
   60      perimeter = 2 * math.pi * math.sqrt((A * A + B * B) / 2)
   61      theta = 2 * math.pi * SPEED * t / perimeter
   62      x, y = CENTER[0] + A * math.cos(theta), CENTER[1] + B * math.sin(theta)
   63      yaw = math.atan2(B * math.cos(theta), -A * math.sin(theta))
   64      roll = 0.03 * math.sin(2 * math.pi * 0.9 * t)
   65      pitch = 0.02 + 0.015 * math.sin(2 * math.pi * 1.8 * t)
   66      return x, y, yaw, roll, pitch
   67  
   68  
   69  def head_yaw(t: float) -> float:
   70      return 0.25 * math.sin(2 * math.pi * 0.07 * t)
   71  
   72  
   73  def joints(t: float) -> list[float]:
   74      q = [0.0] * 29
   75      q[0], q[1] = head_yaw(t), HEAD_PITCH
   76      return q
   77  
   78  
   79  def world_trunk(kin: T2Kinematics, t: float) -> Transform:
   80      x, y, yaw, roll, pitch = trunk_pose(t)
   81      angles = kin.angles(joints(t))
   82      tilt = mat_mul(rot_y(pitch), rot_x(roll))
   83      return Transform(rot_z(yaw), (x, y, 0.0)) * Transform(tilt, (0.0, 0.0, kin.height(angles, roll, pitch)))
   84  
   85  
   86  def _hash(i: np.ndarray, j: np.ndarray, s: int) -> np.ndarray:
   87      h = (i * 73856093) ^ (j * 19349663) ^ (s * 83492791)
   88      h = (h ^ (h >> 13)) * 1274126177
   89      return ((h >> 8) & 0xFFFF).astype(np.float32) / 65535.0
   90  
   91  
   92  _U, _V = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
   93  D_CAM = np.stack([((_U - CX) / FX).ravel(), ((_V - CY) / FY).ravel(), np.ones(W * H, dtype=np.float32)])  # (3, N)
   94  
   95  
   96  def _slab(o: np.ndarray, inv: np.ndarray, lo: tuple, hi: tuple) -> tuple[list, list, list]:
   97      t1 = [(lo[i] - o[i]) * inv[i] for i in range(3)]
   98      t2 = [(hi[i] - o[i]) * inv[i] for i in range(3)]
   99      return t1, [np.minimum(a, b) for a, b in zip(t1, t2)], [np.maximum(a, b) for a, b in zip(t1, t2)]
  100  
  101  
  102  def render(cam: Transform) -> tuple[np.ndarray, np.ndarray]:
  103      R = np.array(cam.rotation, dtype=np.float32)
  104      o = [float(v) for v in cam.translation]
  105      d = R @ D_CAM
  106      with np.errstate(divide="ignore", invalid="ignore"):
  107          inv = [1.0 / d[i] for i in range(3)]
  108          t1, _, far = _slab(o, inv, *ROOM)
  109          best = np.minimum(np.minimum(far[0], far[1]), far[2])
  110          axis = np.where(far[0] == best, 0, np.where(far[1] == best, 1, 2))
  111          t1_axis = np.choose(axis, t1)
  112          side = np.where(t1_axis == best, 0, 1)
  113          surface = axis * 2 + side
  114          for k, box in enumerate(OBSTACLES):
  115              _, near, far = _slab(o, inv, *box)
  116              tmin = np.maximum(np.maximum(near[0], near[1]), near[2])
  117              tmax = np.minimum(np.minimum(far[0], far[1]), far[2])
  118              hit = (tmax >= tmin) & (tmin > 0.05) & (tmin < best)
  119              if not hit.any():
  120                  continue
  121              ax = np.where(near[0] == tmin, 0, np.where(near[1] == tmin, 1, 2))
  122              best = np.where(hit, tmin, best)
  123              surface = np.where(hit, 6 + k * 6 + ax * 2, surface)
  124              axis = np.where(hit, ax, axis)
  125      p = [o[i] + d[i] * best for i in range(3)]
  126      # Texture coordinates: the two axes of the surface plane.
  127      a = np.where(axis == 0, p[1], p[0])
  128      b = np.where(axis == 2, p[1], p[2])
  129      big_i, big_j = np.floor(a / 0.3).astype(np.int64), np.floor(b / 0.3).astype(np.int64)
  130      small_i, small_j = np.floor(a / 0.08).astype(np.int64), np.floor(b / 0.08).astype(np.int64)
  131      rgb = np.empty((H * W, 3), dtype=np.uint8)
  132      for c in range(3):
  133          base = BASE_COLORS[surface % len(BASE_COLORS), c]
  134          value = base * (0.45 + 0.55 * _hash(big_i, big_j, surface * 3 + c)) * (0.7 + 0.3 * _hash(small_i, small_j, surface * 7 + c))
  135          rgb[:, c] = (np.clip(value, 0, 1) * 255).astype(np.uint8)
  136      depth = np.clip(best * 1000.0, 0, 65535).astype(np.uint16).reshape(H, W)
  137      return rgb.reshape(H, W, 3), depth
  138  
  139  
  140  def main() -> int:
  141      parser = argparse.ArgumentParser()
  142      parser.add_argument("--robot-imu", action="store_true")
  143      parser.add_argument("--robot-tf", action="store_true")
  144      parser.add_argument("--clock-offset", type=float, default=-3.0)
  145      parser.add_argument("--camera-hz", type=float, default=8.0)
  146      parser.add_argument("--truth", help="write the start time here (ground truth = trunk_pose(t - start))")
  147      parser.add_argument("--duration", type=float, default=0.0, help="stop after this many seconds (0 = run until killed)")
  148      args = parser.parse_args()
  149  
  150      import rclpy
  151      import rclpy.executors
  152      import tf2_ros
  153      from booster_interface.msg import LowState, MotorState
  154      from builtin_interfaces.msg import Time as TimeMsg
  155      from geometry_msgs.msg import TransformStamped
  156      from sensor_msgs.msg import CameraInfo, Image, Imu
  157  
  158      rclpy.init()
  159      node = rclpy.create_node("sim_t2_room")
  160      kin = T2Kinematics()
  161      color_pub = node.create_publisher(Image, "/camera/head/color/image_raw", 5)
  162      depth_pub = node.create_publisher(Image, "/camera/head/aligned_depth_to_color/image_raw", 5)
  163      info_pub = node.create_publisher(CameraInfo, "/camera/head/color/camera_info", 5)
  164      low_pub = node.create_publisher(LowState, "/low_state", 50)
  165      imu_pub = node.create_publisher(Imu, "/imu/data", 50) if args.robot_imu else None
  166      tf_pub = tf2_ros.TransformBroadcaster(node) if args.robot_tf else None
  167      # The robot's clock never steps (this computer's wall clock can): stamps follow the monotonic clock.
  168      start = time.monotonic()
  169      robot_epoch = time.time() - start + args.clock_offset
  170      if args.truth:
  171          Path(args.truth).write_text(json.dumps({"start_monotonic": start, "clock_offset": args.clock_offset}))
  172  
  173      def stamp(local: float) -> TimeMsg:
  174          s = local + robot_epoch
  175          return TimeMsg(sec=int(math.floor(s)), nanosec=int((s - math.floor(s)) * 1e9))
  176  
  177      def tfm(parent: str, child: str, t: Transform, st: TimeMsg) -> TransformStamped:
  178          m = TransformStamped()
  179          m.header.stamp, m.header.frame_id, m.child_frame_id = st, parent, child
  180          m.transform.translation.x, m.transform.translation.y, m.transform.translation.z = t.translation
  181          (m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.w) = t.quaternion
  182          return m
  183  
  184      last_r = [None]
  185  
  186      def low_state() -> None:
  187          now = time.monotonic()
  188          t = now - start
  189          x, y, yaw, roll, pitch = trunk_pose(t)
  190          R = world_trunk(kin, t).rotation
  191          msg = LowState()
  192          msg.imu_state.rpy = [float(roll), float(pitch), float(yaw)]
  193          gyro = [0.0, 0.0, 0.0]
  194          if last_r[0] is not None:
  195              prev, dt = last_r[0]
  196              rel = mat_mul(tuple(zip(*prev)), R)  # prev^T R
  197              gyro = [(rel[2][1] - rel[1][2]) / 2 / dt, (rel[0][2] - rel[2][0]) / 2 / dt, (rel[1][0] - rel[0][1]) / 2 / dt]
  198          last_r[0] = (R, 0.01)
  199          g = (R[2][0] * 9.81, R[2][1] * 9.81, R[2][2] * 9.81)  # R^T (0, 0, g)
  200          msg.imu_state.gyro = [float(v) for v in gyro]
  201          msg.imu_state.acc = [float(v) for v in g]
  202          msg.motor_state_serial = [MotorState(q=float(q)) for q in joints(t)]
  203          low_pub.publish(msg)
  204          st = stamp(now)
  205          if imu_pub is not None:
  206              imu = Imu()
  207              imu.header.stamp, imu.header.frame_id = st, "imu_link"
  208              (imu.orientation.x, imu.orientation.y, imu.orientation.z, imu.orientation.w) = Transform(R).quaternion
  209              imu.angular_velocity.x, imu.angular_velocity.y, imu.angular_velocity.z = gyro
  210              imu.linear_acceleration.x, imu.linear_acceleration.y, imu.linear_acceleration.z = g
  211              imu_pub.publish(imu)
  212          if tf_pub is not None:
  213              angles = kin.angles(joints(t))
  214              links = [tfm(link.parent, link.child, link.transform, st) for link in kin.head_links(angles)]
  215              mount = kin.camera_link()
  216              links += [tfm(mount.parent, mount.child, mount.transform, st), tfm(CAMERA_LINK, CAMERA_FRAME, Transform(), st),
  217                        tfm("trunk", "imu_link", Transform(), st)]
  218              tf_pub.sendTransform(links)
  219  
  220      def camera() -> None:
  221          now = time.monotonic()
  222          t = now - start
  223          if args.duration and t > args.duration:
  224              raise SystemExit(0)
  225          cam = world_trunk(kin, t) * kin.camera_in_body(kin.angles(joints(t)))
  226          rgb, depth = render(cam)
  227          st = stamp(now)
  228          for pub, data, enc, step in ((color_pub, rgb, "rgb8", W * 3), (depth_pub, depth, "16UC1", W * 2)):
  229              img = Image()
  230              img.header.stamp, img.header.frame_id = st, CAMERA_FRAME
  231              img.height, img.width, img.encoding, img.step = H, W, enc, step
  232              img.data = data.tobytes()
  233              pub.publish(img)
  234          info = CameraInfo()
  235          info.header.stamp, info.header.frame_id = st, CAMERA_FRAME
  236          info.width, info.height, info.distortion_model = W, H, "plumb_bob"
  237          info.d = [0.0] * 5
  238          info.k = [FX, 0.0, CX, 0.0, FY, CY, 0.0, 0.0, 1.0]
  239          info.r = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]
  240          info.p = [FX, 0.0, CX, 0.0, 0.0, FY, CY, 0.0, 0.0, 0.0, 1.0, 0.0]
  241          info_pub.publish(info)
  242  
  243      import threading
  244  
  245      stop = threading.Event()
  246  
  247      def camera_loop() -> None:
  248          next_t = time.monotonic()
  249          while not stop.is_set():
  250              try:
  251                  camera()
  252              except SystemExit:
  253                  stop.set()
  254                  rclpy.try_shutdown()
  255                  return
  256              next_t += 1.0 / args.camera_hz
  257              stop.wait(max(0.0, next_t - time.monotonic()))
  258  
  259      node.create_timer(0.01, low_state)
  260      threading.Thread(target=camera_loop, daemon=True).start()
  261      try:
  262          rclpy.spin(node)
  263      except (KeyboardInterrupt, SystemExit, rclpy.executors.ExternalShutdownException):
  264          pass
  265      stop.set()
  266      node.destroy_node()
  267      rclpy.try_shutdown()
  268      return 0
  269  
  270  
  271  if __name__ == "__main__":
  272      sys.exit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """A synthetic Booster T2 walking in a furnished room: end-to-end test input for RTAB-Map mapping. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | TEST ONLY. Run it on an isolated ROS domain, never on the robot's network:: | Statement / continuation | Contributes TEST ONLY. Run it on an isolated ROS domain, never on the robot's network:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | ROS_DOMAIN_ID=91 ROS_LOCALHOST_ONLY=1 python3 tests/sim_t2_room.py [--robot-imu] [--robot-tf] [--clock-offset -3] | Statement / continuation | Contributes ROS_DOMAIN_ID=91 ROS_LOCALHOST_ONLY=1 python3 tests/sim_t2_room.py [--robot-imu] [--robot-tf] [--clock-offset -3] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Publishes what the T2 publishes, as the real robot would (all frames ray-cast, | Statement / continuation | Contributes Publishes what the T2 publishes, as the real robot would (all frames ray-cast, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | deterministic): | Statement / continuation | Contributes deterministic): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | * ``/camera/head/color/image_raw`` (rgb8), ``/camera/head/aligned_depth_to_color/image_raw`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | (16UC1, mm) and ``/camera/head/color/camera_info``, 8 Hz, in the frame | Statement / continuation | Contributes (16UC1, mm) and ``/camera/head/color/camera_info``, 8 Hz, in the frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ``head_camera_color_optical_frame`` (not the URDF name, as a camera driver would); | Statement / continuation | Contributes ``head_camera_color_optical_frame`` (not the URDF name, as a camera driver would); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | * ``/low_state`` (booster_interface/LowState, no header): IMU roll / pitch / yaw, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | gyro, accelerometer and the 29 SDK joint positions (head panning), 100 Hz; | Statement / continuation | Contributes gyro, accelerometer and the 29 SDK joint positions (head panning), 100 Hz; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | * ``--robot-imu``: also ``/imu/data`` (sensor_msgs/Imu, frame ``imu_link``); | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * ``--robot-tf``: also the robot's own ``/tf`` (trunk -&gt; head chain -&gt; camera frame). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | Stamps use the robot clock: this computer's + ``--clock-offset`` s, never stepping (monotonic). | Statement / continuation | Contributes Stamps use the robot clock: this computer's + ``--clock-offset`` s, never stepping (monotonic). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | The trunk follows an ellipse (two laps close the loop) with a walking sway. | Statement / continuation | Contributes The trunk follows an ellipse (two laps close the loop) with a walking sway. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | for _var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): | Iteration | Binds _var for members of ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'). | Repeats the enclosed operations in module / file scope. | Loop body |
| 34 | os.environ.setdefault(_var, "1")  # one frame at a time: BLAS threads only spin | Function or method call | Applies os.environ.setdefault to _var, '1'. | Runs when module / file scope reaches the expression. | os.environ.setdefault |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | import numpy as np  # noqa: E402 | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | sys.path.insert(0, str(Path(__file__).resolve().parents[1])) | Function or method call | Applies sys.path.insert to 0, str(Path(__file__).resolve().parents[1]). | Runs when module / file scope reaches the expression. | sys.path.insert |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | from mapping.kinematics import CAMERA_LINK, T2Kinematics, Transform, mat_mul, rot_x, rot_y, rot_z  # noqa: E402 | Python import | from mapping.kinematics import CAMERA_LINK, T2Kinematics, Transform, mat_mul, rot_x, rot_y, rot_z | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | W, H, FX, FY = 480, 272, 330.0, 330.0 | Assignment / annotation | Updates (W, H, FX, FY) from (480, 272, 330.0, 330.0). | Evaluated in module / file scope; state changes may affect later calls. | (W, H, FX, FY) |
| 43 | CX, CY = (W - 1) / 2.0, (H - 1) / 2.0 | Assignment / annotation | Updates (CX, CY) from ((W - 1) / 2.0, (H - 1) / 2.0). | Evaluated in module / file scope; state changes may affect later calls. | (CX, CY) |
| 44 | CAMERA_FRAME = "head_camera_color_optical_frame" | Assignment / annotation | Updates CAMERA_FRAME from 'head_camera_color_optical_frame'. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_FRAME |
| 45 | ROOM = ((-3.5, -3.0, 0.0), (4.5, 3.0, 2.6)) | Assignment / annotation | Updates ROOM from ((-3.5, -3.0, 0.0), (4.5, 3.0, 2.6)). | Evaluated in module / file scope; state changes may affect later calls. | ROOM |
| 46 | OBSTACLES = [ | Assignment / annotation | Updates OBSTACLES from [((1.4, -2.6, 0.0), (2.4, -1.8, 0.75)), ((-3.3, 1.2, 0.0), (-2.6, 2.8, 1.9)), ((0.4, 1.6, 0.0), (0.8, 2.0, 2.6)), ((3.2, 0.4, 0.0), (4.0, 1.2, 0.55)), ((-1.0, …. | Evaluated in module / file scope; state changes may affect later calls. | OBSTACLES |
| 47 | ((1.4, -2.6, 0.0), (2.4, -1.8, 0.75)),  # table | Statement / continuation | Contributes ((1.4, -2.6, 0.0), (2.4, -1.8, 0.75)), # table to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | ((-3.3, 1.2, 0.0), (-2.6, 2.8, 1.9)),  # cabinet | Statement / continuation | Contributes ((-3.3, 1.2, 0.0), (-2.6, 2.8, 1.9)), # cabinet to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | ((0.4, 1.6, 0.0), (0.8, 2.0, 2.6)),  # pillar | Statement / continuation | Contributes ((0.4, 1.6, 0.0), (0.8, 2.0, 2.6)), # pillar to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | ((3.2, 0.4, 0.0), (4.0, 1.2, 0.55)),  # crate | Statement / continuation | Contributes ((3.2, 0.4, 0.0), (4.0, 1.2, 0.55)), # crate to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | ((-1.0, -2.9, 0.0), (0.6, -2.2, 0.8)),  # sofa | Statement / continuation | Contributes ((-1.0, -2.9, 0.0), (0.6, -2.2, 0.8)), # sofa to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | BASE_COLORS = np.array([[0.55, 0.5, 0.45], [0.75, 0.7, 0.6], [0.6, 0.65, 0.75], [0.7, 0.55, 0.5], [0.5, 0.65, 0.55], [0.65, 0.6, 0.7]]) | Assignment / annotation | Updates BASE_COLORS from np.array([[0.55, 0.5, 0.45], [0.75, 0.7, 0.6], [0.6, 0.65, 0.75], [0.7, 0.55, 0.5], [0.5, 0.65, 0.55], [0.65, 0.6, 0.7]]). | Evaluated in module / file scope; state changes may affect later calls. | BASE_COLORS |
| 54 | SPEED, A, B, CENTER = 0.3, 1.9, 1.0, (0.5, -0.1) | Assignment / annotation | Updates (SPEED, A, B, CENTER) from (0.3, 1.9, 1.0, (0.5, -0.1)). | Evaluated in module / file scope; state changes may affect later calls. | (SPEED, A, B, CENTER) |
| 55 | HEAD_PITCH = -0.25  # looking 14 degrees up from the mount's 35 degrees down | Assignment / annotation | Updates HEAD_PITCH from -0.25. | Evaluated in module / file scope; state changes may affect later calls. | HEAD_PITCH |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def trunk_pose(t: float) -&gt; tuple[float, float, float, float, float]: | Function definition | Binds trunk_pose with arguments t: float . | Defines the callable during module or class initialization; body runs on invocation. | trunk_pose |
| 59 | """x, y, yaw, roll, pitch of the trunk at time t (constant speed along the ellipse).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 60 | perimeter = 2 * math.pi * math.sqrt((A * A + B * B) / 2) | Assignment / annotation | Updates perimeter from 2 * math.pi * math.sqrt((A * A + B * B) / 2). | Evaluated in trunk_pose; state changes may affect later calls. | perimeter |
| 61 | theta = 2 * math.pi * SPEED * t / perimeter | Assignment / annotation | Updates theta from 2 * math.pi * SPEED * t / perimeter. | Evaluated in trunk_pose; state changes may affect later calls. | theta |
| 62 | x, y = CENTER[0] + A * math.cos(theta), CENTER[1] + B * math.sin(theta) | Assignment / annotation | Updates (x, y) from (CENTER[0] + A * math.cos(theta), CENTER[1] + B * math.sin(theta)). | Evaluated in trunk_pose; state changes may affect later calls. | (x, y) |
| 63 | yaw = math.atan2(B * math.cos(theta), -A * math.sin(theta)) | Assignment / annotation | Updates yaw from math.atan2(B * math.cos(theta), -A * math.sin(theta)). | Evaluated in trunk_pose; state changes may affect later calls. | yaw |
| 64 | roll = 0.03 * math.sin(2 * math.pi * 0.9 * t) | Assignment / annotation | Updates roll from 0.03 * math.sin(2 * math.pi * 0.9 * t). | Evaluated in trunk_pose; state changes may affect later calls. | roll |
| 65 | pitch = 0.02 + 0.015 * math.sin(2 * math.pi * 1.8 * t) | Assignment / annotation | Updates pitch from 0.02 + 0.015 * math.sin(2 * math.pi * 1.8 * t). | Evaluated in trunk_pose; state changes may affect later calls. | pitch |
| 66 | return x, y, yaw, roll, pitch | Return | Exits with (x, y, yaw, roll, pitch). | Control and any result return to the caller. | Caller |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def head_yaw(t: float) -&gt; float: | Function definition | Binds head_yaw with arguments t: float . | Defines the callable during module or class initialization; body runs on invocation. | head_yaw |
| 70 | return 0.25 * math.sin(2 * math.pi * 0.07 * t) | Return | Exits with 0.25 * math.sin(2 * math.pi * 0.07 * t). | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def joints(t: float) -&gt; list[float]: | Function definition | Binds joints with arguments t: float . | Defines the callable during module or class initialization; body runs on invocation. | joints |
| 74 | q = [0.0] * 29 | Assignment / annotation | Updates q from [0.0] * 29. | Evaluated in joints; state changes may affect later calls. | q |
| 75 | q[0], q[1] = head_yaw(t), HEAD_PITCH | Assignment / annotation | Updates (q[0], q[1]) from (head_yaw(t), HEAD_PITCH). | Evaluated in joints; state changes may affect later calls. | (q[0], q[1]) |
| 76 | return q | Return | Exits with q. | Control and any result return to the caller. | Caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def world_trunk(kin: T2Kinematics, t: float) -&gt; Transform: | Function definition | Binds world_trunk with arguments kin: T2Kinematics, t: float . | Defines the callable during module or class initialization; body runs on invocation. | world_trunk |
| 80 | x, y, yaw, roll, pitch = trunk_pose(t) | Assignment / annotation | Updates (x, y, yaw, roll, pitch) from trunk_pose(t). | Evaluated in world_trunk; state changes may affect later calls. | (x, y, yaw, roll, pitch) |
| 81 | angles = kin.angles(joints(t)) | Assignment / annotation | Updates angles from kin.angles(joints(t)). | Evaluated in world_trunk; state changes may affect later calls. | angles |
| 82 | tilt = mat_mul(rot_y(pitch), rot_x(roll)) | Assignment / annotation | Updates tilt from mat_mul(rot_y(pitch), rot_x(roll)). | Evaluated in world_trunk; state changes may affect later calls. | tilt |
| 83 | return Transform(rot_z(yaw), (x, y, 0.0)) * Transform(tilt, (0.0, 0.0, kin.height(angles, roll, pitch))) | Return | Exits with Transform(rot_z(yaw), (x, y, 0.0)) * Transform(tilt, (0.0, 0.0, kin.height(angles, roll, pitch))). | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def _hash(i: np.ndarray, j: np.ndarray, s: int) -&gt; np.ndarray: | Function definition | Binds _hash with arguments i: np.ndarray, j: np.ndarray, s: int . | Defines the callable during module or class initialization; body runs on invocation. | _hash |
| 87 | h = (i * 73856093) ^ (j * 19349663) ^ (s * 83492791) | Assignment / annotation | Updates h from i * 73856093 ^ j * 19349663 ^ s * 83492791. | Evaluated in _hash; state changes may affect later calls. | h |
| 88 | h = (h ^ (h &gt;&gt; 13)) * 1274126177 | Assignment / annotation | Updates h from (h ^ h &gt;&gt; 13) * 1274126177. | Evaluated in _hash; state changes may affect later calls. | h |
| 89 | return ((h &gt;&gt; 8) & 0xFFFF).astype(np.float32) / 65535.0 | Return | Exits with (h &gt;&gt; 8 & 65535).astype(np.float32) / 65535.0. | Control and any result return to the caller. | Caller |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | _U, _V = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)) | Assignment / annotation | Updates (_U, _V) from np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)). | Evaluated in module / file scope; state changes may affect later calls. | (_U, _V) |
| 93 | D_CAM = np.stack([((_U - CX) / FX).ravel(), ((_V - CY) / FY).ravel(), np.ones(W * H, dtype=np.float32)])  # (3, N) | Assignment / annotation | Updates D_CAM from np.stack([((_U - CX) / FX).ravel(), ((_V - CY) / FY).ravel(), np.ones(W * H, dtype=np.float32)]). | Evaluated in module / file scope; state changes may affect later calls. | D_CAM |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def _slab(o: np.ndarray, inv: np.ndarray, lo: tuple, hi: tuple) -&gt; tuple[list, list, list]: | Function definition | Binds _slab with arguments o: np.ndarray, inv: np.ndarray, lo: tuple, hi: tuple . | Defines the callable during module or class initialization; body runs on invocation. | _slab |
| 97 | t1 = [(lo[i] - o[i]) * inv[i] for i in range(3)] | Assignment / annotation | Updates t1 from [(lo[i] - o[i]) * inv[i] for i in range(3)]. | Evaluated in _slab; state changes may affect later calls. | t1 |
| 98 | t2 = [(hi[i] - o[i]) * inv[i] for i in range(3)] | Assignment / annotation | Updates t2 from [(hi[i] - o[i]) * inv[i] for i in range(3)]. | Evaluated in _slab; state changes may affect later calls. | t2 |
| 99 | return t1, [np.minimum(a, b) for a, b in zip(t1, t2)], [np.maximum(a, b) for a, b in zip(t1, t2)] | Return | Exits with (t1, [np.minimum(a, b) for a, b in zip(t1, t2)], [np.maximum(a, b) for a, b in zip(t1, t2)]). | Control and any result return to the caller. | Caller |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def render(cam: Transform) -&gt; tuple[np.ndarray, np.ndarray]: | Function definition | Binds render with arguments cam: Transform . | Defines the callable during module or class initialization; body runs on invocation. | render |
| 103 | R = np.array(cam.rotation, dtype=np.float32) | Assignment / annotation | Updates R from np.array(cam.rotation, dtype=np.float32). | Evaluated in render; state changes may affect later calls. | R |
| 104 | o = [float(v) for v in cam.translation] | Assignment / annotation | Updates o from [float(v) for v in cam.translation]. | Evaluated in render; state changes may affect later calls. | o |
| 105 | d = R @ D_CAM | Assignment / annotation | Updates d from R @ D_CAM. | Evaluated in render; state changes may affect later calls. | d |
| 106 | with np.errstate(divide="ignore", invalid="ignore"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 107 | inv = [1.0 / d[i] for i in range(3)] | Assignment / annotation | Updates inv from [1.0 / d[i] for i in range(3)]. | Evaluated in render; state changes may affect later calls. | inv |
| 108 | t1, _, far = _slab(o, inv, *ROOM) | Assignment / annotation | Updates (t1, _, far) from _slab(o, inv, *ROOM). | Evaluated in render; state changes may affect later calls. | (t1, _, far) |
| 109 | best = np.minimum(np.minimum(far[0], far[1]), far[2]) | Assignment / annotation | Updates best from np.minimum(np.minimum(far[0], far[1]), far[2]). | Evaluated in render; state changes may affect later calls. | best |
| 110 | axis = np.where(far[0] == best, 0, np.where(far[1] == best, 1, 2)) | Assignment / annotation | Updates axis from np.where(far[0] == best, 0, np.where(far[1] == best, 1, 2)). | Evaluated in render; state changes may affect later calls. | axis |
| 111 | t1_axis = np.choose(axis, t1) | Assignment / annotation | Updates t1_axis from np.choose(axis, t1). | Evaluated in render; state changes may affect later calls. | t1_axis |
| 112 | side = np.where(t1_axis == best, 0, 1) | Assignment / annotation | Updates side from np.where(t1_axis == best, 0, 1). | Evaluated in render; state changes may affect later calls. | side |
| 113 | surface = axis * 2 + side | Assignment / annotation | Updates surface from axis * 2 + side. | Evaluated in render; state changes may affect later calls. | surface |
| 114 | for k, box in enumerate(OBSTACLES): | Iteration | Binds (k, box) for members of enumerate(OBSTACLES). | Repeats the enclosed operations in render. | Loop body |
| 115 | _, near, far = _slab(o, inv, *box) | Assignment / annotation | Updates (_, near, far) from _slab(o, inv, *box). | Evaluated in render; state changes may affect later calls. | (_, near, far) |
| 116 | tmin = np.maximum(np.maximum(near[0], near[1]), near[2]) | Assignment / annotation | Updates tmin from np.maximum(np.maximum(near[0], near[1]), near[2]). | Evaluated in render; state changes may affect later calls. | tmin |
| 117 | tmax = np.minimum(np.minimum(far[0], far[1]), far[2]) | Assignment / annotation | Updates tmax from np.minimum(np.minimum(far[0], far[1]), far[2]). | Evaluated in render; state changes may affect later calls. | tmax |
| 118 | hit = (tmax &gt;= tmin) & (tmin &gt; 0.05) & (tmin &lt; best) | Assignment / annotation | Updates hit from (tmax &gt;= tmin) & (tmin &gt; 0.05) & (tmin &lt; best). | Evaluated in render; state changes may affect later calls. | hit |
| 119 | if not hit.any(): | Conditional | Checks not hit.any(). | Only the matching branch executes in render. | Branch body |
| 120 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in render; effects depend on adjacent lines. | Enclosing construct |
| 121 | ax = np.where(near[0] == tmin, 0, np.where(near[1] == tmin, 1, 2)) | Assignment / annotation | Updates ax from np.where(near[0] == tmin, 0, np.where(near[1] == tmin, 1, 2)). | Evaluated in render; state changes may affect later calls. | ax |
| 122 | best = np.where(hit, tmin, best) | Assignment / annotation | Updates best from np.where(hit, tmin, best). | Evaluated in render; state changes may affect later calls. | best |
| 123 | surface = np.where(hit, 6 + k * 6 + ax * 2, surface) | Assignment / annotation | Updates surface from np.where(hit, 6 + k * 6 + ax * 2, surface). | Evaluated in render; state changes may affect later calls. | surface |
| 124 | axis = np.where(hit, ax, axis) | Assignment / annotation | Updates axis from np.where(hit, ax, axis). | Evaluated in render; state changes may affect later calls. | axis |
| 125 | p = [o[i] + d[i] * best for i in range(3)] | Assignment / annotation | Updates p from [o[i] + d[i] * best for i in range(3)]. | Evaluated in render; state changes may affect later calls. | p |
| 126 | # Texture coordinates: the two axes of the surface plane. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | a = np.where(axis == 0, p[1], p[0]) | Assignment / annotation | Updates a from np.where(axis == 0, p[1], p[0]). | Evaluated in render; state changes may affect later calls. | a |
| 128 | b = np.where(axis == 2, p[1], p[2]) | Assignment / annotation | Updates b from np.where(axis == 2, p[1], p[2]). | Evaluated in render; state changes may affect later calls. | b |
| 129 | big_i, big_j = np.floor(a / 0.3).astype(np.int64), np.floor(b / 0.3).astype(np.int64) | Assignment / annotation | Updates (big_i, big_j) from (np.floor(a / 0.3).astype(np.int64), np.floor(b / 0.3).astype(np.int64)). | Evaluated in render; state changes may affect later calls. | (big_i, big_j) |
| 130 | small_i, small_j = np.floor(a / 0.08).astype(np.int64), np.floor(b / 0.08).astype(np.int64) | Assignment / annotation | Updates (small_i, small_j) from (np.floor(a / 0.08).astype(np.int64), np.floor(b / 0.08).astype(np.int64)). | Evaluated in render; state changes may affect later calls. | (small_i, small_j) |
| 131 | rgb = np.empty((H * W, 3), dtype=np.uint8) | Assignment / annotation | Updates rgb from np.empty((H * W, 3), dtype=np.uint8). | Evaluated in render; state changes may affect later calls. | rgb |
| 132 | for c in range(3): | Iteration | Binds c for members of range(3). | Repeats the enclosed operations in render. | Loop body |
| 133 | base = BASE_COLORS[surface % len(BASE_COLORS), c] | Assignment / annotation | Updates base from BASE_COLORS[surface % len(BASE_COLORS), c]. | Evaluated in render; state changes may affect later calls. | base |
| 134 | value = base * (0.45 + 0.55 * _hash(big_i, big_j, surface * 3 + c)) * (0.7 + 0.3 * _hash(small_i, small_j, surface * 7 + c)) | Assignment / annotation | Updates value from base * (0.45 + 0.55 * _hash(big_i, big_j, surface * 3 + c)) * (0.7 + 0.3 * _hash(small_i, small_j, surface * 7 + c)). | Evaluated in render; state changes may affect later calls. | value |
| 135 | rgb[:, c] = (np.clip(value, 0, 1) * 255).astype(np.uint8) | Assignment / annotation | Updates rgb[:, c] from (np.clip(value, 0, 1) * 255).astype(np.uint8). | Evaluated in render; state changes may affect later calls. | rgb[:, c] |
| 136 | depth = np.clip(best * 1000.0, 0, 65535).astype(np.uint16).reshape(H, W) | Assignment / annotation | Updates depth from np.clip(best * 1000.0, 0, 65535).astype(np.uint16).reshape(H, W). | Evaluated in render; state changes may affect later calls. | depth |
| 137 | return rgb.reshape(H, W, 3), depth | Return | Exits with (rgb.reshape(H, W, 3), depth). | Control and any result return to the caller. | Caller |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | def main() -&gt; int: | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 141 | parser = argparse.ArgumentParser() | Assignment / annotation | Updates parser from argparse.ArgumentParser(). | Evaluated in main; state changes may affect later calls. | parser |
| 142 | parser.add_argument("--robot-imu", action="store_true") | Function or method call | Applies parser.add_argument to '--robot-imu'. | Runs when main reaches the expression. | parser.add_argument |
| 143 | parser.add_argument("--robot-tf", action="store_true") | Function or method call | Applies parser.add_argument to '--robot-tf'. | Runs when main reaches the expression. | parser.add_argument |
| 144 | parser.add_argument("--clock-offset", type=float, default=-3.0) | Function or method call | Applies parser.add_argument to '--clock-offset'. | Runs when main reaches the expression. | parser.add_argument |
| 145 | parser.add_argument("--camera-hz", type=float, default=8.0) | Function or method call | Applies parser.add_argument to '--camera-hz'. | Runs when main reaches the expression. | parser.add_argument |
| 146 | parser.add_argument("--truth", help="write the start time here (ground truth = trunk_pose(t - start))") | Function or method call | Applies parser.add_argument to '--truth'. | Runs when main reaches the expression. | parser.add_argument |
| 147 | parser.add_argument("--duration", type=float, default=0.0, help="stop after this many seconds (0 = run until killed)") | Function or method call | Applies parser.add_argument to '--duration'. | Runs when main reaches the expression. | parser.add_argument |
| 148 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 151 | import rclpy.executors | Python import | import rclpy.executors | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 152 | import tf2_ros | Python import | import tf2_ros | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 153 | from booster_interface.msg import LowState, MotorState | Python import | from booster_interface.msg import LowState, MotorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 154 | from builtin_interfaces.msg import Time as TimeMsg | Python import | from builtin_interfaces.msg import Time as TimeMsg | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 155 | from geometry_msgs.msg import TransformStamped | Python import | from geometry_msgs.msg import TransformStamped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 156 | from sensor_msgs.msg import CameraInfo, Image, Imu | Python import | from sensor_msgs.msg import CameraInfo, Image, Imu | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | rclpy.init() | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 159 | node = rclpy.create_node("sim_t2_room") | API call | Invokes rclpy.create_node with the resolved arguments. | 'sim_t2_room'. Runs in main. | rclpy.create_node |
| 160 | kin = T2Kinematics() | Assignment / annotation | Updates kin from T2Kinematics(). | Evaluated in main; state changes may affect later calls. | kin |
| 161 | color_pub = node.create_publisher(Image, "/camera/head/color/image_raw", 5) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, '/camera/head/color/image_raw', 5. Runs in main. | node.create_publisher |
| 162 | depth_pub = node.create_publisher(Image, "/camera/head/aligned_depth_to_color/image_raw", 5) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, '/camera/head/aligned_depth_to_color/image_raw', 5. Runs in main. | node.create_publisher |
| 163 | info_pub = node.create_publisher(CameraInfo, "/camera/head/color/camera_info", 5) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | CameraInfo, '/camera/head/color/camera_info', 5. Runs in main. | node.create_publisher |
| 164 | low_pub = node.create_publisher(LowState, "/low_state", 50) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | LowState, '/low_state', 50. Runs in main. | node.create_publisher |
| 165 | imu_pub = node.create_publisher(Imu, "/imu/data", 50) if args.robot_imu else None | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Imu, '/imu/data', 50. Runs in main. | node.create_publisher |
| 166 | tf_pub = tf2_ros.TransformBroadcaster(node) if args.robot_tf else None | Dynamic TF setup | Creates a TF broadcaster. A separate send call transmits transforms. | node. Runs in main. | tf2_ros.TransformBroadcaster |
| 167 | # The robot's clock never steps (this computer's wall clock can): stamps follow the monotonic clock. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 168 | start = time.monotonic() | Assignment / annotation | Updates start from time.monotonic(). | Evaluated in main; state changes may affect later calls. | start |
| 169 | robot_epoch = time.time() - start + args.clock_offset | Assignment / annotation | Updates robot_epoch from time.time() - start + args.clock_offset. | Evaluated in main; state changes may affect later calls. | robot_epoch |
| 170 | if args.truth: | Conditional | Checks args.truth. | Only the matching branch executes in main. | Branch body |
| 171 | Path(args.truth).write_text(json.dumps({"start_monotonic": start, "clock_offset": args.clock_offset})) | Function or method call | Applies Path(args.truth).write_text to json.dumps({'start_monotonic': start, 'clock_offset': args.clock_offset}). | Runs when main reaches the expression. | Path(args.truth).write_text |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | def stamp(local: float) -&gt; TimeMsg: | Function definition | Binds stamp with arguments local: float . | Defines the callable during module or class initialization; body runs on invocation. | stamp |
| 174 | s = local + robot_epoch | Assignment / annotation | Updates s from local + robot_epoch. | Evaluated in main.stamp; state changes may affect later calls. | s |
| 175 | return TimeMsg(sec=int(math.floor(s)), nanosec=int((s - math.floor(s)) * 1e9)) | Return | Exits with TimeMsg(sec=int(math.floor(s)), nanosec=int((s - math.floor(s)) * 1000000000.0)). | Control and any result return to the caller. | Caller |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def tfm(parent: str, child: str, t: Transform, st: TimeMsg) -&gt; TransformStamped: | Function definition | Binds tfm with arguments parent: str, child: str, t: Transform, st: TimeMsg . | Defines the callable during module or class initialization; body runs on invocation. | tfm |
| 178 | m = TransformStamped() | Assignment / annotation | Updates m from TransformStamped(). | Evaluated in main.tfm; state changes may affect later calls. | m |
| 179 | m.header.stamp, m.header.frame_id, m.child_frame_id = st, parent, child | Assignment / annotation | Updates (m.header.stamp, m.header.frame_id, m.child_frame_id) from (st, parent, child). | Evaluated in main.tfm; state changes may affect later calls. | (m.header.stamp, m.header.frame_id, m.child_frame_id) |
| 180 | m.transform.translation.x, m.transform.translation.y, m.transform.translation.z = t.translation | Assignment / annotation | Updates (m.transform.translation.x, m.transform.translation.y, m.transform.translation.z) from t.translation. | Evaluated in main.tfm; state changes may affect later calls. | (m.transform.translation.x, m.transform.translation.y, m.transform.translation.z) |
| 181 | (m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.w) = t.quaternion | Assignment / annotation | Updates (m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.… from t.quaternion. | Evaluated in main.tfm; state changes may affect later calls. | (m.transform.rotation.x, m.transform.rotation.y, m.transform.rotation.z, m.transform.rotation.… |
| 182 | return m | Return | Exits with m. | Control and any result return to the caller. | Caller |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | last_r = [None] | Assignment / annotation | Updates last_r from [None]. | Evaluated in main; state changes may affect later calls. | last_r |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | def low_state() -&gt; None: | Function definition | Binds low_state with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | low_state |
| 187 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in main.low_state; state changes may affect later calls. | now |
| 188 | t = now - start | Assignment / annotation | Updates t from now - start. | Evaluated in main.low_state; state changes may affect later calls. | t |
| 189 | x, y, yaw, roll, pitch = trunk_pose(t) | Assignment / annotation | Updates (x, y, yaw, roll, pitch) from trunk_pose(t). | Evaluated in main.low_state; state changes may affect later calls. | (x, y, yaw, roll, pitch) |
| 190 | R = world_trunk(kin, t).rotation | Assignment / annotation | Updates R from world_trunk(kin, t).rotation. | Evaluated in main.low_state; state changes may affect later calls. | R |
| 191 | msg = LowState() | Assignment / annotation | Updates msg from LowState(). | Evaluated in main.low_state; state changes may affect later calls. | msg |
| 192 | msg.imu_state.rpy = [float(roll), float(pitch), float(yaw)] | Assignment / annotation | Updates msg.imu_state.rpy from [float(roll), float(pitch), float(yaw)]. | Evaluated in main.low_state; state changes may affect later calls. | msg.imu_state.rpy |
| 193 | gyro = [0.0, 0.0, 0.0] | Assignment / annotation | Updates gyro from [0.0, 0.0, 0.0]. | Evaluated in main.low_state; state changes may affect later calls. | gyro |
| 194 | if last_r[0] is not None: | Conditional | Checks last_r[0] is not None. | Only the matching branch executes in main.low_state. | Branch body |
| 195 | prev, dt = last_r[0] | Assignment / annotation | Updates (prev, dt) from last_r[0]. | Evaluated in main.low_state; state changes may affect later calls. | (prev, dt) |
| 196 | rel = mat_mul(tuple(zip(*prev)), R)  # prev^T R | Assignment / annotation | Updates rel from mat_mul(tuple(zip(*prev)), R). | Evaluated in main.low_state; state changes may affect later calls. | rel |
| 197 | gyro = [(rel[2][1] - rel[1][2]) / 2 / dt, (rel[0][2] - rel[2][0]) / 2 / dt, (rel[1][0] - rel[0][1]) / 2 / dt] | Assignment / annotation | Updates gyro from [(rel[2][1] - rel[1][2]) / 2 / dt, (rel[0][2] - rel[2][0]) / 2 / dt, (rel[1][0] - rel[0][1]) / 2 / dt]. | Evaluated in main.low_state; state changes may affect later calls. | gyro |
| 198 | last_r[0] = (R, 0.01) | Assignment / annotation | Updates last_r[0] from (R, 0.01). | Evaluated in main.low_state; state changes may affect later calls. | last_r[0] |
| 199 | g = (R[2][0] * 9.81, R[2][1] * 9.81, R[2][2] * 9.81)  # R^T (0, 0, g) | Assignment / annotation | Updates g from (R[2][0] * 9.81, R[2][1] * 9.81, R[2][2] * 9.81). | Evaluated in main.low_state; state changes may affect later calls. | g |
| 200 | msg.imu_state.gyro = [float(v) for v in gyro] | Assignment / annotation | Updates msg.imu_state.gyro from [float(v) for v in gyro]. | Evaluated in main.low_state; state changes may affect later calls. | msg.imu_state.gyro |
| 201 | msg.imu_state.acc = [float(v) for v in g] | Assignment / annotation | Updates msg.imu_state.acc from [float(v) for v in g]. | Evaluated in main.low_state; state changes may affect later calls. | msg.imu_state.acc |
| 202 | msg.motor_state_serial = [MotorState(q=float(q)) for q in joints(t)] | Assignment / annotation | Updates msg.motor_state_serial from [MotorState(q=float(q)) for q in joints(t)]. | Evaluated in main.low_state; state changes may affect later calls. | msg.motor_state_serial |
| 203 | low_pub.publish(msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | msg. Runs in main.low_state. | low_pub.publish |
| 204 | st = stamp(now) | Assignment / annotation | Updates st from stamp(now). | Evaluated in main.low_state; state changes may affect later calls. | st |
| 205 | if imu_pub is not None: | Conditional | Checks imu_pub is not None. | Only the matching branch executes in main.low_state. | Branch body |
| 206 | imu = Imu() | Assignment / annotation | Updates imu from Imu(). | Evaluated in main.low_state; state changes may affect later calls. | imu |
| 207 | imu.header.stamp, imu.header.frame_id = st, "imu_link" | Assignment / annotation | Updates (imu.header.stamp, imu.header.frame_id) from (st, 'imu_link'). | Evaluated in main.low_state; state changes may affect later calls. | (imu.header.stamp, imu.header.frame_id) |
| 208 | (imu.orientation.x, imu.orientation.y, imu.orientation.z, imu.orientation.w) = Transform(R).quaternion | Assignment / annotation | Updates (imu.orientation.x, imu.orientation.y, imu.orientation.z, imu.orientation.w) from Transform(R).quaternion. | Evaluated in main.low_state; state changes may affect later calls. | (imu.orientation.x, imu.orientation.y, imu.orientation.z, imu.orientation.w) |
| 209 | imu.angular_velocity.x, imu.angular_velocity.y, imu.angular_velocity.z = gyro | Assignment / annotation | Updates (imu.angular_velocity.x, imu.angular_velocity.y, imu.angular_velocity.z) from gyro. | Evaluated in main.low_state; state changes may affect later calls. | (imu.angular_velocity.x, imu.angular_velocity.y, imu.angular_velocity.z) |
| 210 | imu.linear_acceleration.x, imu.linear_acceleration.y, imu.linear_acceleration.z = g | Assignment / annotation | Updates (imu.linear_acceleration.x, imu.linear_acceleration.y, imu.linear_acceleration.z) from g. | Evaluated in main.low_state; state changes may affect later calls. | (imu.linear_acceleration.x, imu.linear_acceleration.y, imu.linear_acceleration.z) |
| 211 | imu_pub.publish(imu) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | imu. Runs in main.low_state. | imu_pub.publish |
| 212 | if tf_pub is not None: | Conditional | Checks tf_pub is not None. | Only the matching branch executes in main.low_state. | Branch body |
| 213 | angles = kin.angles(joints(t)) | Assignment / annotation | Updates angles from kin.angles(joints(t)). | Evaluated in main.low_state; state changes may affect later calls. | angles |
| 214 | links = [tfm(link.parent, link.child, link.transform, st) for link in kin.head_links(angles)] | Assignment / annotation | Updates links from [tfm(link.parent, link.child, link.transform, st) for link in kin.head_links(angles)]. | Evaluated in main.low_state; state changes may affect later calls. | links |
| 215 | mount = kin.camera_link() | Assignment / annotation | Updates mount from kin.camera_link(). | Evaluated in main.low_state; state changes may affect later calls. | mount |
| 216 | links += [tfm(mount.parent, mount.child, mount.transform, st), tfm(CAMERA_LINK, CAMERA_FRAME, Transform(), st), | Assignment / annotation | Updates links from [tfm(mount.parent, mount.child, mount.transform, st), tfm(CAMERA_LINK, CAMERA_FRAME, Transform(), st), tfm('trunk', 'imu_link', Transform(), st)]. | Evaluated in main.low_state; state changes may affect later calls. | links |
| 217 | tfm("trunk", "imu_link", Transform(), st)] | Function or method call | Applies tfm to 'trunk', 'imu_link', Transform(), st. | Runs when main.low_state reaches the expression. | tfm |
| 218 | tf_pub.sendTransform(links) | Function or method call | Applies tf_pub.sendTransform to links. | Runs when main.low_state reaches the expression. | tf_pub.sendTransform |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | def camera() -&gt; None: | Function definition | Binds camera with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | camera |
| 221 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in main.camera; state changes may affect later calls. | now |
| 222 | t = now - start | Assignment / annotation | Updates t from now - start. | Evaluated in main.camera; state changes may affect later calls. | t |
| 223 | if args.duration and t &gt; args.duration: | Conditional | Checks args.duration and t &gt; args.duration. | Only the matching branch executes in main.camera. | Branch body |
| 224 | raise SystemExit(0) | Exception | Raises SystemExit(0). | Unwinds until a compatible handler catches it. | Exception handlers |
| 225 | cam = world_trunk(kin, t) * kin.camera_in_body(kin.angles(joints(t))) | Assignment / annotation | Updates cam from world_trunk(kin, t) * kin.camera_in_body(kin.angles(joints(t))). | Evaluated in main.camera; state changes may affect later calls. | cam |
| 226 | rgb, depth = render(cam) | Assignment / annotation | Updates (rgb, depth) from render(cam). | Evaluated in main.camera; state changes may affect later calls. | (rgb, depth) |
| 227 | st = stamp(now) | Assignment / annotation | Updates st from stamp(now). | Evaluated in main.camera; state changes may affect later calls. | st |
| 228 | for pub, data, enc, step in ((color_pub, rgb, "rgb8", W * 3), (depth_pub, depth, "16UC1", W * 2)): | Iteration | Binds (pub, data, enc, step) for members of ((color_pub, rgb, 'rgb8', W * 3), (depth_pub, depth, '16UC1', W * 2)). | Repeats the enclosed operations in main.camera. | Loop body |
| 229 | img = Image() | Assignment / annotation | Updates img from Image(). | Evaluated in main.camera; state changes may affect later calls. | img |
| 230 | img.header.stamp, img.header.frame_id = st, CAMERA_FRAME | Assignment / annotation | Updates (img.header.stamp, img.header.frame_id) from (st, CAMERA_FRAME). | Evaluated in main.camera; state changes may affect later calls. | (img.header.stamp, img.header.frame_id) |
| 231 | img.height, img.width, img.encoding, img.step = H, W, enc, step | Assignment / annotation | Updates (img.height, img.width, img.encoding, img.step) from (H, W, enc, step). | Evaluated in main.camera; state changes may affect later calls. | (img.height, img.width, img.encoding, img.step) |
| 232 | img.data = data.tobytes() | Assignment / annotation | Updates img.data from data.tobytes(). | Evaluated in main.camera; state changes may affect later calls. | img.data |
| 233 | pub.publish(img) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | img. Runs in main.camera. | pub.publish |
| 234 | info = CameraInfo() | Assignment / annotation | Updates info from CameraInfo(). | Evaluated in main.camera; state changes may affect later calls. | info |
| 235 | info.header.stamp, info.header.frame_id = st, CAMERA_FRAME | Assignment / annotation | Updates (info.header.stamp, info.header.frame_id) from (st, CAMERA_FRAME). | Evaluated in main.camera; state changes may affect later calls. | (info.header.stamp, info.header.frame_id) |
| 236 | info.width, info.height, info.distortion_model = W, H, "plumb_bob" | Assignment / annotation | Updates (info.width, info.height, info.distortion_model) from (W, H, 'plumb_bob'). | Evaluated in main.camera; state changes may affect later calls. | (info.width, info.height, info.distortion_model) |
| 237 | info.d = [0.0] * 5 | Assignment / annotation | Updates info.d from [0.0] * 5. | Evaluated in main.camera; state changes may affect later calls. | info.d |
| 238 | info.k = [FX, 0.0, CX, 0.0, FY, CY, 0.0, 0.0, 1.0] | Assignment / annotation | Updates info.k from [FX, 0.0, CX, 0.0, FY, CY, 0.0, 0.0, 1.0]. | Evaluated in main.camera; state changes may affect later calls. | info.k |
| 239 | info.r = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0] | Assignment / annotation | Updates info.r from [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]. | Evaluated in main.camera; state changes may affect later calls. | info.r |
| 240 | info.p = [FX, 0.0, CX, 0.0, 0.0, FY, CY, 0.0, 0.0, 0.0, 1.0, 0.0] | Assignment / annotation | Updates info.p from [FX, 0.0, CX, 0.0, 0.0, FY, CY, 0.0, 0.0, 0.0, 1.0, 0.0]. | Evaluated in main.camera; state changes may affect later calls. | info.p |
| 241 | info_pub.publish(info) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | info. Runs in main.camera. | info_pub.publish |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | stop = threading.Event() | Assignment / annotation | Updates stop from threading.Event(). | Evaluated in main; state changes may affect later calls. | stop |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | def camera_loop() -&gt; None: | Function definition | Binds camera_loop with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | camera_loop |
| 248 | next_t = time.monotonic() | Assignment / annotation | Updates next_t from time.monotonic(). | Evaluated in main.camera_loop; state changes may affect later calls. | next_t |
| 249 | while not stop.is_set(): | Conditional loop | Repeats while not stop.is_set() is true. | Runs until the guard changes or control exits. | Loop body |
| 250 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main.camera_loop; effects depend on adjacent lines. | Enclosing construct |
| 251 | camera() | Function or method call | Applies camera to the configured arguments. | Runs when main.camera_loop reaches the expression. | camera |
| 252 | except SystemExit: | Statement / continuation | Contributes except SystemExit: to the surrounding expression, declaration or configuration. | Interpreted in main.camera_loop; effects depend on adjacent lines. | Enclosing construct |
| 253 | stop.set() | Function or method call | Applies stop.set to the configured arguments. | Runs when main.camera_loop reaches the expression. | stop.set |
| 254 | rclpy.try_shutdown() | Function or method call | Applies rclpy.try_shutdown to the configured arguments. | Runs when main.camera_loop reaches the expression. | rclpy.try_shutdown |
| 255 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 256 | next_t += 1.0 / args.camera_hz | Assignment / annotation | Updates next_t from 1.0 / args.camera_hz. | Evaluated in main.camera_loop; state changes may affect later calls. | next_t |
| 257 | stop.wait(max(0.0, next_t - time.monotonic())) | Function or method call | Applies stop.wait to max(0.0, next_t - time.monotonic()). | Runs when main.camera_loop reaches the expression. | stop.wait |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | node.create_timer(0.01, low_state) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.01, low_state. Runs in main. | node.create_timer |
| 260 | threading.Thread(target=camera_loop, daemon=True).start() | Function or method call | Applies threading.Thread(target=camera_loop, daemon=True).start to the configured arguments. | Runs when main reaches the expression. | threading.Thread(target=camera_loop, daemon=True).start |
| 261 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 262 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 263 | except (KeyboardInterrupt, SystemExit, rclpy.executors.ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, SystemExit, rclpy.executors.ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 264 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | stop.set() | Function or method call | Applies stop.set to the configured arguments. | Runs when main reaches the expression. | stop.set |
| 266 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 267 | rclpy.try_shutdown() | Function or method call | Applies rclpy.try_shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.try_shutdown |
| 268 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 272 | sys.exit(main()) | Function or method call | Applies sys.exit to main(). | Runs when module / file scope reaches the expression. | sys.exit |

<a id="f-f44f6f78f595d2"></a>

#### 10.391 Booster_T2/dashboard/backend/tests/test_adapter_framework.py

- Package and format — · python · test/development. 310 lines.
- Role Stage 07 adapter framework: the adapter owns capabilities and paths (G28)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/identity.py](part_039.md#f-89fd41027f1ac1), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/tests/conftest.py](#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/unitree_contract.py](part_049.md#f-b0fbb1447a4450), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions _context L74, _unitree_with_spy L78, test_adapter_contract_is_small_and_only_descriptor_is_abstract L87, test_registered_adapters_implement_the_contract L94, test_descriptor_bools_are_derived_from_the_adapter_map L107, test_capability_map_must_name_all_nine_areas L121, LaterMotionsAdapter L126, test_capability_responses_come_from_the_adapter L130, test_unattached_booster_has_no_paths L142, test_attached_booster_owns_the_paths_the_backend_serves L153, test_robot_scope_holds_no_robot_service L172, test_booster_attaches_once_and_only_its_own_feed L178, test_a_unitree_feed_never_falls_into_booster_logic L189, _ForeignTelemetry L197, test_a_path_of_another_robot_is_never_available L202, test_legacy_routes_ask_the_adapter L210, test_unitree_answers_metadata_capability_path_and_status_without_a_runtime L224, test_robot_status_reports_the_adapter_runtime L248, test_each_app_has_its_own_registry_and_adapters L260, test_command_guard_still_reads_the_apps_registry L269, _tree L278, test_robot_scope_and_container_know_no_concrete_robot L282, test_only_the_booster_adapter_constructs_booster_paths_and_feeds L296.

**Original source with line numbers**

```python
    1  """Stage 07 adapter framework: the adapter owns capabilities and paths (G28).
    2  
    3  The adapter contract stays small, capability truth lives in the adapter,
    4  the common backend reaches robot paths only through the adapter, Booster
    5  paths are Booster's own, and Unitree answers every question without a
    6  runtime.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import ast
   12  import inspect
   13  import sys
   14  from pathlib import Path
   15  
   16  import pytest
   17  from fastapi.testclient import TestClient
   18  
   19  import app.robots.registry as registry_module
   20  from app.config.settings import Settings
   21  from app.main import create_app
   22  from app.models.robots import CAPABILITY_KEYS
   23  from app.robots.base import RobotAdapter
   24  from app.robots.booster_t2 import BOOSTER_T2_SUPPORT, BoosterT2Adapter
   25  from app.robots.capabilities import capability_support, summary_from_support
   26  from app.robots.identity import KNOWN_ROBOT_IDS, RobotIdentityError
   27  from app.robots.paths import NO_PATHS, PATH_KEYS, AdapterAttachError, AdapterContext, RobotPaths
   28  from app.robots.registry import RobotRegistry
   29  from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
   30  from app.services.command_guard import ensure_command_target
   31  from app.services.log_service import LogService
   32  from app.services.robot_scope import RobotScope
   33  from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
   34  from tests.unitree_contract import RecordingLoader
   35  
   36  APP_DIR = Path(__file__).resolve().parents[1] / "app"
   37  
   38  CONTRACT = {
   39      # identity
   40      "descriptor", "robot_id", "selectable",
   41      # capabilities
   42      "capability_map", "capability_support", "capabilities",
   43      # paths
   44      "paths", "attach", "availability",
   45      # status
   46      "runtime_status", "data_source", "execution_mode",
   47      # lifecycle (Stage 10, driven only by RobotRuntimeManager)
   48      "load_runtime", "release_runtime", "runtime_evidence",
   49      # command guard before any runtime (Stage 19, called once by RobotRuntimeManager)
   50      "bind",
   51      # sensors in the common model (Stage 23); never creates a runtime
   52      "sensor_snapshot",
   53      # robot-reported safety facts (Stage 24); observation only
   54      "safety_facts",
   55      # perception outputs of the robot's own system (Stage 25); display only
   56      "perception_snapshot",
   57      # navigation state (Stage 26); commands go through paths.navigation
   58      "navigation_snapshot",
   59      "manipulation_snapshot",
   60      "replay_sources",
   61      "native_audit",
   62      # camera streams for the Teleop panels; display only, never starts anything
   63      "camera_streams", "camera_frame",
   64      # microphone (Sensors page): status + level, live store for listeners; capture sessions on demand
   65      "audio_status", "audio_source",
   66      # RTAB-Map mapping (Navigation page): the robot feed's mapping store, or why there is none
   67      "mapping_source", "mapping_detail",
   68      "config_fields",
   69      # dual-robot mock mode: a runtime holding no process resources may be co-hosted beside a mock owner
   70      "simulated_runtime",
   71  }
   72  
   73  
   74  def _context(feed=None):
   75      return AdapterContext(settings=Settings(mock_mode=feed is None), logs=LogService(50), active=FixedActiveRegistry("booster_t2"), feed=feed)
   76  
   77  
   78  def _unitree_with_spy(loader):
   79      """Unitree adapter whose runtime factory is configured (an interface is set) but spied."""
   80      config = UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True)
   81      return UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader))
   82  
   83  
   84  # ---- contract ---------------------------------------------------------------------------------
   85  
   86  
   87  def test_adapter_contract_is_small_and_only_descriptor_is_abstract():
   88      public = {name for name in dir(RobotAdapter) if not name.startswith("_")}
   89      assert public == CONTRACT
   90      assert RobotAdapter.__abstractmethods__ == frozenset({"descriptor"})
   91  
   92  
   93  @pytest.mark.parametrize("adapter_cls", [BoosterT2Adapter, UnitreeR1Adapter])
   94  def test_registered_adapters_implement_the_contract(adapter_cls):
   95      adapter = adapter_cls()
   96      assert adapter.robot_id == adapter.descriptor.id
   97      assert set(adapter.capability_map) == set(CAPABILITY_KEYS)
   98      assert [e.key for e in adapter.capabilities()] == list(CAPABILITY_KEYS)
   99      for key in PATH_KEYS:
  100          assert adapter.availability(key).key == key
  101  
  102  
  103  # ---- capability ownership ---------------------------------------------------------------------
  104  
  105  
  106  @pytest.mark.parametrize("adapter_cls", [BoosterT2Adapter, UnitreeR1Adapter])
  107  def test_descriptor_bools_are_derived_from_the_adapter_map(adapter_cls):
  108      adapter = adapter_cls()
  109      assert adapter.descriptor.capabilities == summary_from_support(adapter.capability_map)
  110      for key in CAPABILITY_KEYS:
  111          own = adapter.capability_support(key)
  112          derived = capability_support(adapter.descriptor, key)
  113          # The bool cannot say test_later, nor a pending capability of an available robot
  114          # (Stage 19): the adapter map is authoritative there; everything else must agree.
  115          if own == "integration_pending" and adapter.descriptor.integration_state != "integration_pending":
  116              assert derived == "supported", key
  117          else:
  118              assert derived == ("supported" if own == "test_later" else own), key
  119  
  120  
  121  def test_capability_map_must_name_all_nine_areas():
  122      with pytest.raises(ValueError):
  123          summary_from_support({"telemetry": "supported"})
  124  
  125  
  126  class LaterMotionsAdapter(BoosterT2Adapter):
  127      capability_map = {**BOOSTER_T2_SUPPORT, "motions": "test_later"}
  128  
  129  
  130  def test_capability_responses_come_from_the_adapter():
  131      registry = FixedActiveRegistry("booster_t2", adapters=[LaterMotionsAdapter(), UnitreeR1Adapter()])
  132      app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False, registry=registry)
  133      with TestClient(app, **LOCAL) as client:
  134          caps = {c["key"]: c["support"] for c in client.get("/api/robots/booster_t2/capabilities").json()["capabilities"]}
  135          assert caps["motions"] == "test_later"
  136          assert client.get("/api/robots/booster_t2/motions/catalog").status_code == 200  # test_later is usable
  137  
  138  
  139  # ---- path ownership ---------------------------------------------------------------------------
  140  
  141  
  142  def test_unattached_booster_has_no_paths():
  143      adapter = BoosterT2Adapter()
  144      assert adapter.paths is NO_PATHS
  145      for key in PATH_KEYS:
  146          status = adapter.availability(key)
  147          expected = "CAPABILITY_UNSUPPORTED" if adapter.capability_support(key) == "unsupported" else "CAPABILITY_UNAVAILABLE"
  148          assert status.available is False and status.error_code == expected
  149      runtime = adapter.runtime_status()
  150      assert runtime.loaded is False and runtime.attached is False
  151  
  152  
  153  def test_attached_booster_owns_the_paths_the_backend_serves(ros_client):
  154      services = ros_client.app.state.services
  155      booster = services.registry.adapter("booster_t2")
  156      assert services.feed_robot_id == "booster_t2"
  157      assert services.status is booster.paths.telemetry
  158      assert services.teleop is booster.paths.teleop
  159      assert services.motions is booster.paths.motions
  160      assert services.runtime_manager.owner_robot_id == "booster_t2"
  161      assert booster.paths.runtime is not None
  162      for key in PATH_KEYS:
  163          if booster.capability_support(key) == "unsupported":  # navigation (Stage 26): no path
  164              assert booster.paths.get(key) is None and not booster.availability(key).available
  165              continue
  166          assert booster.availability(key).available is True
  167          assert booster.paths.get(key).robot_id == "booster_t2"
  168      assert booster.runtime_status().attached is True
  169      assert booster.runtime_status().physical_commands_enabled is False
  170  
  171  
  172  def test_robot_scope_holds_no_robot_service():
  173      assert list(inspect.signature(RobotScope.__init__).parameters) == ["self", "registry"]
  174      scope = RobotScope(RobotRegistry())
  175      assert set(vars(scope)) == {"_registry"}
  176  
  177  
  178  def test_booster_attaches_once_and_only_its_own_feed():
  179      adapter = BoosterT2Adapter()
  180      adapter.attach(_context(FakeRosFeed()))
  181      with pytest.raises(AdapterAttachError):
  182          adapter.attach(_context(FakeRosFeed()))
  183      foreign = FakeRosFeed()
  184      foreign.robot_id = "unitree_r1"
  185      with pytest.raises(RobotIdentityError):
  186          BoosterT2Adapter().attach(_context(foreign))
  187  
  188  
  189  def test_a_unitree_feed_never_falls_into_booster_logic():
  190      feed = FakeRosFeed()
  191      feed.robot_id = "unitree_r1"
  192      with pytest.raises(AdapterAttachError, match="cannot be attached"):
  193          create_app(Settings(mock_mode=False), feed=feed, run_background=False)
  194      assert feed.published == []
  195  
  196  
  197  class _ForeignTelemetry:
  198      robot_id = "unitree_r1"
  199      source = "ROS"
  200  
  201  
  202  def test_a_path_of_another_robot_is_never_available():
  203      adapter = BoosterT2Adapter()
  204      adapter._paths = RobotPaths(telemetry=_ForeignTelemetry())  # type: ignore[arg-type]
  205      status = adapter.availability("telemetry")
  206      assert status.available is False and status.error_code == "CAPABILITY_UNAVAILABLE"
  207      assert "serves 'unitree_r1'" in status.detail
  208  
  209  
  210  def test_legacy_routes_ask_the_adapter(ros_client, ros_feed):
  211      """Detaching Booster's paths makes the legacy aliases refuse: they hold no service."""
  212      ros_client.app.state.services.registry.adapter("booster_t2")._paths = NO_PATHS
  213      for method, url in (("GET", "/api/status"), ("GET", "/api/teleop/status"), ("POST", "/api/teleop/stop"),
  214                          ("GET", "/api/motions/catalog"), ("POST", "/api/motions/wave_hand/request")):
  215          response = ros_client.request(method, url)
  216          assert response.status_code == 503, url
  217          assert response.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE", url
  218      assert ros_feed.published == []
  219  
  220  
  221  # ---- Unitree: every answer without a runtime ---------------------------------------------------
  222  
  223  
  224  def test_unitree_answers_metadata_capability_path_and_status_without_a_runtime():
  225      loader = RecordingLoader()
  226      adapter = _unitree_with_spy(loader)
  227      adapter.descriptor
  228      adapter.capabilities()
  229      for key in CAPABILITY_KEYS:
  230          adapter.capability_support(key)
  231      for key in ("telemetry", "teleop"):
  232          status = adapter.availability(key)
  233          assert status.available is False and status.error_code == "ROBOT_INTEGRATION_PENDING"
  234      # Motions (Stage 19): no path until the command guard is bound; then available, still no runtime.
  235      assert adapter.availability("motions").error_code == "CAPABILITY_UNAVAILABLE"
  236      adapter.bind(_context())
  237      assert adapter.availability("motions").available is True
  238      adapter.paths.motions.catalog(), adapter.paths.motions.prerequisites(), adapter.paths.motions.log()
  239      runtime = adapter.runtime_status()
  240      assert (runtime.loaded, runtime.attached, runtime.physical_commands_enabled) == (False, False, False)
  241      with pytest.raises(AdapterAttachError):
  242          adapter.attach(_context())
  243      assert loader.calls == [] and adapter.runtime_loaded is False
  244      assert "unitree_r1.robot" not in sys.modules
  245      assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules)
  246  
  247  
  248  def test_robot_status_reports_the_adapter_runtime(ros_client):
  249      booster = ros_client.get("/api/robots/booster_t2/status").json()["runtime"]
  250      unitree = ros_client.get("/api/robots/unitree_r1/status").json()["runtime"]
  251      assert booster["loaded"] and booster["attached"] and not booster["physical_commands_enabled"]
  252      assert (unitree["loaded"], unitree["attached"], unitree["physical_commands_enabled"]) == (False, False, False)
  253      assert unitree["detail"].startswith("R1Robot runtime not loaded (lazy; ")
  254      assert ros_client.app.state.services.registry.adapter("unitree_r1").runtime_loaded is False
  255  
  256  
  257  # ---- registry per app (G3) --------------------------------------------------------------------
  258  
  259  
  260  def test_each_app_has_its_own_registry_and_adapters():
  261      assert not hasattr(registry_module, "registry")
  262      apps = [create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) for _ in range(2)]
  263      one, two = (a.state.services.registry for a in apps)
  264      assert one is not two
  265      assert one.adapter("booster_t2") is not two.adapter("booster_t2")
  266      assert one.adapter("booster_t2").paths.telemetry is not two.adapter("booster_t2").paths.telemetry
  267  
  268  
  269  def test_command_guard_still_reads_the_apps_registry(mismatch_client, mismatch_feed):
  270      ensure_command_target(mismatch_client.app.state.services.registry, "unitree_r1", "probe")
  271      assert mismatch_client.post("/api/robots/booster_t2/teleop/stop").status_code == 409
  272      assert mismatch_feed.published == []
  273  
  274  
  275  # ---- architecture: robot knowledge stays behind the adapters ---------------------------------
  276  
  277  
  278  def _tree(relative: str) -> ast.AST:
  279      return ast.parse((APP_DIR / relative).read_text(encoding="utf-8"))
  280  
  281  
  282  def test_robot_scope_and_container_know_no_concrete_robot():
  283      for relative in ("services/robot_scope.py", "services/container.py"):
  284          for node in ast.walk(_tree(relative)):
  285              if isinstance(node, ast.ImportFrom):
  286                  assert node.module not in {"app.robots.booster_t2", "app.robots.unitree_r1"}, relative
  287              if isinstance(node, ast.Constant):
  288                  assert node.value not in KNOWN_ROBOT_IDS, (relative, node.value)
  289      imported = {n.module for n in ast.walk(_tree("services/robot_scope.py")) if isinstance(n, ast.ImportFrom)}
  290      assert not imported & {"app.robots.booster_t2.status_service", "app.robots.booster_t2.teleop_service", "app.robots.booster_t2.motion_service"}
  291  
  292  
  293  ROBOT_CONSTRUCTORS = {"StatusService", "TeleopService", "MotionService", "MockFeed", "RosManager", "R1Robot"}
  294  
  295  
  296  def test_only_the_booster_adapter_constructs_booster_paths_and_feeds():
  297      found = []
  298      for path in sorted(APP_DIR.rglob("*.py")):
  299          for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
  300              if isinstance(node, ast.Call):
  301                  name = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", "")
  302                  if name in ROBOT_CONSTRUCTORS:
  303                      found.append((path.relative_to(APP_DIR).as_posix(), name))
  304      assert sorted(found) == sorted([
  305          ("robots/booster_t2/adapter.py", "MockFeed"),
  306          ("robots/booster_t2/adapter.py", "RosManager"),
  307          ("robots/booster_t2/adapter.py", "StatusService"),
  308          ("robots/booster_t2/adapter.py", "TeleopService"),
  309          ("robots/booster_t2/adapter.py", "MotionService"),
  310      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 07 adapter framework: the adapter owns capabilities and paths (G28). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The adapter contract stays small, capability truth lives in the adapter, | Statement / continuation | Contributes The adapter contract stays small, capability truth lives in the adapter, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | the common backend reaches robot paths only through the adapter, Booster | Statement / continuation | Contributes the common backend reaches robot paths only through the adapter, Booster to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | paths are Booster's own, and Unitree answers every question without a | Statement / continuation | Contributes paths are Booster's own, and Unitree answers every question without a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | runtime. | Statement / continuation | Contributes runtime. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import inspect | Python import | import inspect | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | import app.robots.registry as registry_module | Python import | import app.robots.registry as registry_module | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.robots import CAPABILITY_KEYS | Python import | from app.models.robots import CAPABILITY_KEYS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.robots.base import RobotAdapter | Python import | from app.robots.base import RobotAdapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.booster_t2 import BOOSTER_T2_SUPPORT, BoosterT2Adapter | Python import | from app.robots.booster_t2 import BOOSTER_T2_SUPPORT, BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.capabilities import capability_support, summary_from_support | Python import | from app.robots.capabilities import capability_support, summary_from_support | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.robots.identity import KNOWN_ROBOT_IDS, RobotIdentityError | Python import | from app.robots.identity import KNOWN_ROBOT_IDS, RobotIdentityError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.robots.paths import NO_PATHS, PATH_KEYS, AdapterAttachError, AdapterContext, RobotPaths | Python import | from app.robots.paths import NO_PATHS, PATH_KEYS, AdapterAttachError, AdapterContext, RobotPaths | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.services.command_guard import ensure_command_target | Python import | from app.services.command_guard import ensure_command_target | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Python import | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from tests.unitree_contract import RecordingLoader | Python import | from tests.unitree_contract import RecordingLoader | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | APP_DIR = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP_DIR from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP_DIR |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | CONTRACT = { | Assignment / annotation | Updates CONTRACT from {'descriptor', 'robot_id', 'selectable', 'capability_map', 'capability_support', 'capabilities', 'paths', 'attach', 'availability', 'runtime_status', 'data_sou…. | Evaluated in module / file scope; state changes may affect later calls. | CONTRACT |
| 39 | # identity | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | "descriptor", "robot_id", "selectable", | Statement / continuation | Contributes "descriptor", "robot_id", "selectable", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | # capabilities | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | "capability_map", "capability_support", "capabilities", | Statement / continuation | Contributes "capability_map", "capability_support", "capabilities", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | # paths | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | "paths", "attach", "availability", | Statement / continuation | Contributes "paths", "attach", "availability", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | # status | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | "runtime_status", "data_source", "execution_mode", | Statement / continuation | Contributes "runtime_status", "data_source", "execution_mode", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | # lifecycle (Stage 10, driven only by RobotRuntimeManager) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | "load_runtime", "release_runtime", "runtime_evidence", | Statement / continuation | Contributes "load_runtime", "release_runtime", "runtime_evidence", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | # command guard before any runtime (Stage 19, called once by RobotRuntimeManager) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | "bind", | Statement / continuation | Contributes "bind", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | # sensors in the common model (Stage 23); never creates a runtime | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | "sensor_snapshot", | Statement / continuation | Contributes "sensor_snapshot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | # robot-reported safety facts (Stage 24); observation only | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | "safety_facts", | Statement / continuation | Contributes "safety_facts", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | # perception outputs of the robot's own system (Stage 25); display only | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | "perception_snapshot", | Statement / continuation | Contributes "perception_snapshot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | # navigation state (Stage 26); commands go through paths.navigation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | "navigation_snapshot", | Statement / continuation | Contributes "navigation_snapshot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | "manipulation_snapshot", | Statement / continuation | Contributes "manipulation_snapshot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | "replay_sources", | Statement / continuation | Contributes "replay_sources", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | "native_audit", | Statement / continuation | Contributes "native_audit", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | # camera streams for the Teleop panels; display only, never starts anything | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | "camera_streams", "camera_frame", | Statement / continuation | Contributes "camera_streams", "camera_frame", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | # microphone (Sensors page): status + level, live store for listeners; capture sessions on demand | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | "audio_status", "audio_source", | Statement / continuation | Contributes "audio_status", "audio_source", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | # RTAB-Map mapping (Navigation page): the robot feed's mapping store, or why there is none | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | "mapping_source", "mapping_detail", | Statement / continuation | Contributes "mapping_source", "mapping_detail", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "config_fields", | Statement / continuation | Contributes "config_fields", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | # dual-robot mock mode: a runtime holding no process resources may be co-hosted beside a mock owner | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | "simulated_runtime", | Statement / continuation | Contributes "simulated_runtime", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def _context(feed=None): | Function definition | Binds _context with arguments feed=None . | Defines the callable during module or class initialization; body runs on invocation. | _context |
| 75 | return AdapterContext(settings=Settings(mock_mode=feed is None), logs=LogService(50), active=FixedActiveRegistry("booster_t2"), feed=feed) | Return | Exits with AdapterContext(settings=Settings(mock_mode=feed is None), logs=LogService(50), active=FixedActiveRegistry('booster_t2'), feed=feed). | Control and any result return to the caller. | Caller |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def _unitree_with_spy(loader): | Function definition | Binds _unitree_with_spy with arguments loader . | Defines the callable during module or class initialization; body runs on invocation. | _unitree_with_spy |
| 79 | """Unitree adapter whose runtime factory is configured (an interface is set) but spied.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 80 | config = UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True) | Assignment / annotation | Updates config from UnitreeR1RuntimeConfig(network_interface='r1test0', initialize_dds=True). | Evaluated in _unitree_with_spy; state changes may affect later calls. | config |
| 81 | return UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader)) | Return | Exits with UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader)). | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | # ---- contract --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def test_adapter_contract_is_small_and_only_descriptor_is_abstract(): | Function definition | Binds test_adapter_contract_is_small_and_only_descriptor_is_abstract with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_adapter_contract_is_small_and_only_descriptor_is_abstract |
| 88 | public = {name for name in dir(RobotAdapter) if not name.startswith("_")} | Assignment / annotation | Updates public from {name for name in dir(RobotAdapter) if not name.startswith('_')}. | Evaluated in test_adapter_contract_is_small_and_only_descriptor_is_abstract; state changes may affect later calls. | public |
| 89 | assert public == CONTRACT | Assertion | Checks public == CONTRACT. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 90 | assert RobotAdapter.__abstractmethods__ == frozenset({"descriptor"}) | Assertion | Checks RobotAdapter.__abstractmethods__ == frozenset({'descriptor'}). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | @pytest.mark.parametrize("adapter_cls", [BoosterT2Adapter, UnitreeR1Adapter]) | Function or method call | Applies pytest.mark.parametrize to 'adapter_cls', [BoosterT2Adapter, UnitreeR1Adapter]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 94 | def test_registered_adapters_implement_the_contract(adapter_cls): | Function definition | Binds test_registered_adapters_implement_the_contract with arguments adapter_cls . | Defines the callable during module or class initialization; body runs on invocation. | test_registered_adapters_implement_the_contract |
| 95 | adapter = adapter_cls() | Assignment / annotation | Updates adapter from adapter_cls(). | Evaluated in test_registered_adapters_implement_the_contract; state changes may affect later calls. | adapter |
| 96 | assert adapter.robot_id == adapter.descriptor.id | Assertion | Checks adapter.robot_id == adapter.descriptor.id. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 97 | assert set(adapter.capability_map) == set(CAPABILITY_KEYS) | Assertion | Checks set(adapter.capability_map) == set(CAPABILITY_KEYS). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 98 | assert [e.key for e in adapter.capabilities()] == list(CAPABILITY_KEYS) | Assertion | Checks [e.key for e in adapter.capabilities()] == list(CAPABILITY_KEYS). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 99 | for key in PATH_KEYS: | Iteration | Binds key for members of PATH_KEYS. | Repeats the enclosed operations in test_registered_adapters_implement_the_contract. | Loop body |
| 100 | assert adapter.availability(key).key == key | Assertion | Checks adapter.availability(key).key == key. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | # ---- capability ownership --------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | @pytest.mark.parametrize("adapter_cls", [BoosterT2Adapter, UnitreeR1Adapter]) | Function or method call | Applies pytest.mark.parametrize to 'adapter_cls', [BoosterT2Adapter, UnitreeR1Adapter]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 107 | def test_descriptor_bools_are_derived_from_the_adapter_map(adapter_cls): | Function definition | Binds test_descriptor_bools_are_derived_from_the_adapter_map with arguments adapter_cls . | Defines the callable during module or class initialization; body runs on invocation. | test_descriptor_bools_are_derived_from_the_adapter_map |
| 108 | adapter = adapter_cls() | Assignment / annotation | Updates adapter from adapter_cls(). | Evaluated in test_descriptor_bools_are_derived_from_the_adapter_map; state changes may affect later calls. | adapter |
| 109 | assert adapter.descriptor.capabilities == summary_from_support(adapter.capability_map) | Assertion | Checks adapter.descriptor.capabilities == summary_from_support(adapter.capability_map). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | for key in CAPABILITY_KEYS: | Iteration | Binds key for members of CAPABILITY_KEYS. | Repeats the enclosed operations in test_descriptor_bools_are_derived_from_the_adapter_map. | Loop body |
| 111 | own = adapter.capability_support(key) | Assignment / annotation | Updates own from adapter.capability_support(key). | Evaluated in test_descriptor_bools_are_derived_from_the_adapter_map; state changes may affect later calls. | own |
| 112 | derived = capability_support(adapter.descriptor, key) | Assignment / annotation | Updates derived from capability_support(adapter.descriptor, key). | Evaluated in test_descriptor_bools_are_derived_from_the_adapter_map; state changes may affect later calls. | derived |
| 113 | # The bool cannot say test_later, nor a pending capability of an available robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | # (Stage 19): the adapter map is authoritative there; everything else must agree. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | if own == "integration_pending" and adapter.descriptor.integration_state != "integration_pending": | Conditional | Checks own == 'integration_pending' and adapter.descriptor.integration_state != 'integration_pending'. | Only the matching branch executes in test_descriptor_bools_are_derived_from_the_adapter_map. | Branch body |
| 116 | assert derived == "supported", key | Assertion | Checks derived == 'supported'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in test_descriptor_bools_are_derived_from_the_adapter_map; effects depend on adjacent lines. | Enclosing construct |
| 118 | assert derived == ("supported" if own == "test_later" else own), key | Assertion | Checks derived == ('supported' if own == 'test_later' else own). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def test_capability_map_must_name_all_nine_areas(): | Function definition | Binds test_capability_map_must_name_all_nine_areas with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_capability_map_must_name_all_nine_areas |
| 122 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 123 | summary_from_support({"telemetry": "supported"}) | Function or method call | Applies summary_from_support to {'telemetry': 'supported'}. | Runs when test_capability_map_must_name_all_nine_areas reaches the expression. | summary_from_support |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | class LaterMotionsAdapter(BoosterT2Adapter): | Class definition | Binds LaterMotionsAdapter with bases BoosterT2Adapter. | Class body is evaluated when the definition is reached. | LaterMotionsAdapter |
| 127 | capability_map = {**BOOSTER_T2_SUPPORT, "motions": "test_later"} | Assignment / annotation | Updates capability_map from {**BOOSTER_T2_SUPPORT, 'motions': 'test_later'}. | Evaluated in LaterMotionsAdapter; state changes may affect later calls. | capability_map |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | def test_capability_responses_come_from_the_adapter(): | Function definition | Binds test_capability_responses_come_from_the_adapter with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_capability_responses_come_from_the_adapter |
| 131 | registry = FixedActiveRegistry("booster_t2", adapters=[LaterMotionsAdapter(), UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from FixedActiveRegistry('booster_t2', adapters=[LaterMotionsAdapter(), UnitreeR1Adapter()]). | Evaluated in test_capability_responses_come_from_the_adapter; state changes may affect later calls. | registry |
| 132 | app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False, registry=registry). | Evaluated in test_capability_responses_come_from_the_adapter; state changes may affect later calls. | app |
| 133 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 134 | caps = {c["key"]: c["support"] for c in client.get("/api/robots/booster_t2/capabilities").json()["capabilities"]} | Assignment / annotation | Updates caps from {c['key']: c['support'] for c in client.get('/api/robots/booster_t2/capabilities').json()['capabilities']}. | Evaluated in test_capability_responses_come_from_the_adapter; state changes may affect later calls. | caps |
| 135 | assert caps["motions"] == "test_later" | Assertion | Checks caps['motions'] == 'test_later'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 | assert client.get("/api/robots/booster_t2/motions/catalog").status_code == 200  # test_later is usable | Assertion | Checks client.get('/api/robots/booster_t2/motions/catalog').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | # ---- path ownership --------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | def test_unattached_booster_has_no_paths(): | Function definition | Binds test_unattached_booster_has_no_paths with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unattached_booster_has_no_paths |
| 143 | adapter = BoosterT2Adapter() | Assignment / annotation | Updates adapter from BoosterT2Adapter(). | Evaluated in test_unattached_booster_has_no_paths; state changes may affect later calls. | adapter |
| 144 | assert adapter.paths is NO_PATHS | Assertion | Checks adapter.paths is NO_PATHS. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 | for key in PATH_KEYS: | Iteration | Binds key for members of PATH_KEYS. | Repeats the enclosed operations in test_unattached_booster_has_no_paths. | Loop body |
| 146 | status = adapter.availability(key) | Assignment / annotation | Updates status from adapter.availability(key). | Evaluated in test_unattached_booster_has_no_paths; state changes may affect later calls. | status |
| 147 | expected = "CAPABILITY_UNSUPPORTED" if adapter.capability_support(key) == "unsupported" else "CAPABILITY_UNAVAILABLE" | Assignment / annotation | Updates expected from 'CAPABILITY_UNSUPPORTED' if adapter.capability_support(key) == 'unsupported' else 'CAPABILITY_UNAVAILABLE'. | Evaluated in test_unattached_booster_has_no_paths; state changes may affect later calls. | expected |
| 148 | assert status.available is False and status.error_code == expected | Assertion | Checks status.available is False and status.error_code == expected. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 149 | runtime = adapter.runtime_status() | Assignment / annotation | Updates runtime from adapter.runtime_status(). | Evaluated in test_unattached_booster_has_no_paths; state changes may affect later calls. | runtime |
| 150 | assert runtime.loaded is False and runtime.attached is False | Assertion | Checks runtime.loaded is False and runtime.attached is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def test_attached_booster_owns_the_paths_the_backend_serves(ros_client): | Function definition | Binds test_attached_booster_owns_the_paths_the_backend_serves with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_attached_booster_owns_the_paths_the_backend_serves |
| 154 | services = ros_client.app.state.services | Assignment / annotation | Updates services from ros_client.app.state.services. | Evaluated in test_attached_booster_owns_the_paths_the_backend_serves; state changes may affect later calls. | services |
| 155 | booster = services.registry.adapter("booster_t2") | Assignment / annotation | Updates booster from services.registry.adapter('booster_t2'). | Evaluated in test_attached_booster_owns_the_paths_the_backend_serves; state changes may affect later calls. | booster |
| 156 | assert services.feed_robot_id == "booster_t2" | Assertion | Checks services.feed_robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 157 | assert services.status is booster.paths.telemetry | Assertion | Checks services.status is booster.paths.telemetry. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 158 | assert services.teleop is booster.paths.teleop | Assertion | Checks services.teleop is booster.paths.teleop. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 | assert services.motions is booster.paths.motions | Assertion | Checks services.motions is booster.paths.motions. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | assert services.runtime_manager.owner_robot_id == "booster_t2" | Assertion | Checks services.runtime_manager.owner_robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 | assert booster.paths.runtime is not None | Assertion | Checks booster.paths.runtime is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 162 | for key in PATH_KEYS: | Iteration | Binds key for members of PATH_KEYS. | Repeats the enclosed operations in test_attached_booster_owns_the_paths_the_backend_serves. | Loop body |
| 163 | if booster.capability_support(key) == "unsupported":  # navigation (Stage 26): no path | Conditional | Checks booster.capability_support(key) == 'unsupported'. | Only the matching branch executes in test_attached_booster_owns_the_paths_the_backend_serves. | Branch body |
| 164 | assert booster.paths.get(key) is None and not booster.availability(key).available | Assertion | Checks booster.paths.get(key) is None and (not booster.availability(key).available). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_attached_booster_owns_the_paths_the_backend_serves; effects depend on adjacent lines. | Enclosing construct |
| 166 | assert booster.availability(key).available is True | Assertion | Checks booster.availability(key).available is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 | assert booster.paths.get(key).robot_id == "booster_t2" | Assertion | Checks booster.paths.get(key).robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 | assert booster.runtime_status().attached is True | Assertion | Checks booster.runtime_status().attached is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 | assert booster.runtime_status().physical_commands_enabled is False | Assertion | Checks booster.runtime_status().physical_commands_enabled is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | def test_robot_scope_holds_no_robot_service(): | Function definition | Binds test_robot_scope_holds_no_robot_service with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_scope_holds_no_robot_service |
| 173 | assert list(inspect.signature(RobotScope.__init__).parameters) == ["self", "registry"] | Assertion | Checks list(inspect.signature(RobotScope.__init__).parameters) == ['self', 'registry']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 174 | scope = RobotScope(RobotRegistry()) | Assignment / annotation | Updates scope from RobotScope(RobotRegistry()). | Evaluated in test_robot_scope_holds_no_robot_service; state changes may affect later calls. | scope |
| 175 | assert set(vars(scope)) == {"_registry"} | Assertion | Checks set(vars(scope)) == {'_registry'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | def test_booster_attaches_once_and_only_its_own_feed(): | Function definition | Binds test_booster_attaches_once_and_only_its_own_feed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_attaches_once_and_only_its_own_feed |
| 179 | adapter = BoosterT2Adapter() | Assignment / annotation | Updates adapter from BoosterT2Adapter(). | Evaluated in test_booster_attaches_once_and_only_its_own_feed; state changes may affect later calls. | adapter |
| 180 | adapter.attach(_context(FakeRosFeed())) | Function or method call | Applies adapter.attach to _context(FakeRosFeed()). | Runs when test_booster_attaches_once_and_only_its_own_feed reaches the expression. | adapter.attach |
| 181 | with pytest.raises(AdapterAttachError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 182 | adapter.attach(_context(FakeRosFeed())) | Function or method call | Applies adapter.attach to _context(FakeRosFeed()). | Runs when test_booster_attaches_once_and_only_its_own_feed reaches the expression. | adapter.attach |
| 183 | foreign = FakeRosFeed() | Assignment / annotation | Updates foreign from FakeRosFeed(). | Evaluated in test_booster_attaches_once_and_only_its_own_feed; state changes may affect later calls. | foreign |
| 184 | foreign.robot_id = "unitree_r1" | Assignment / annotation | Updates foreign.robot_id from 'unitree_r1'. | Evaluated in test_booster_attaches_once_and_only_its_own_feed; state changes may affect later calls. | foreign.robot_id |
| 185 | with pytest.raises(RobotIdentityError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 186 | BoosterT2Adapter().attach(_context(foreign)) | Function or method call | Applies BoosterT2Adapter().attach to _context(foreign). | Runs when test_booster_attaches_once_and_only_its_own_feed reaches the expression. | BoosterT2Adapter().attach |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | def test_a_unitree_feed_never_falls_into_booster_logic(): | Function definition | Binds test_a_unitree_feed_never_falls_into_booster_logic with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_unitree_feed_never_falls_into_booster_logic |
| 190 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_a_unitree_feed_never_falls_into_booster_logic; state changes may affect later calls. | feed |
| 191 | feed.robot_id = "unitree_r1" | Assignment / annotation | Updates feed.robot_id from 'unitree_r1'. | Evaluated in test_a_unitree_feed_never_falls_into_booster_logic; state changes may affect later calls. | feed.robot_id |
| 192 | with pytest.raises(AdapterAttachError, match="cannot be attached"): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 193 | create_app(Settings(mock_mode=False), feed=feed, run_background=False) | Function or method call | Applies create_app to Settings(mock_mode=False). | Runs when test_a_unitree_feed_never_falls_into_booster_logic reaches the expression. | create_app |
| 194 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | class _ForeignTelemetry: | Class definition | Binds _ForeignTelemetry with bases object. | Class body is evaluated when the definition is reached. | _ForeignTelemetry |
| 198 | robot_id = "unitree_r1" | Assignment / annotation | Updates robot_id from 'unitree_r1'. | Evaluated in _ForeignTelemetry; state changes may affect later calls. | robot_id |
| 199 | source = "ROS" | Assignment / annotation | Updates source from 'ROS'. | Evaluated in _ForeignTelemetry; state changes may affect later calls. | source |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | def test_a_path_of_another_robot_is_never_available(): | Function definition | Binds test_a_path_of_another_robot_is_never_available with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_path_of_another_robot_is_never_available |
| 203 | adapter = BoosterT2Adapter() | Assignment / annotation | Updates adapter from BoosterT2Adapter(). | Evaluated in test_a_path_of_another_robot_is_never_available; state changes may affect later calls. | adapter |
| 204 | adapter._paths = RobotPaths(telemetry=_ForeignTelemetry())  # type: ignore[arg-type] | Assignment / annotation | Updates adapter._paths from RobotPaths(telemetry=_ForeignTelemetry()). | Evaluated in test_a_path_of_another_robot_is_never_available; state changes may affect later calls. | adapter._paths |
| 205 | status = adapter.availability("telemetry") | Assignment / annotation | Updates status from adapter.availability('telemetry'). | Evaluated in test_a_path_of_another_robot_is_never_available; state changes may affect later calls. | status |
| 206 | assert status.available is False and status.error_code == "CAPABILITY_UNAVAILABLE" | Assertion | Checks status.available is False and status.error_code == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 207 | assert "serves 'unitree_r1'" in status.detail | Assertion | Checks "serves 'unitree_r1'" in status.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | def test_legacy_routes_ask_the_adapter(ros_client, ros_feed): | Function definition | Binds test_legacy_routes_ask_the_adapter with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_legacy_routes_ask_the_adapter |
| 211 | """Detaching Booster's paths makes the legacy aliases refuse: they hold no service.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 212 | ros_client.app.state.services.registry.adapter("booster_t2")._paths = NO_PATHS | Assignment / annotation | Updates ros_client.app.state.services.registry.adapter('booster_t2')._paths from NO_PATHS. | Evaluated in test_legacy_routes_ask_the_adapter; state changes may affect later calls. | ros_client.app.state.services.registry.adapter('booster_t2')._paths |
| 213 | for method, url in (("GET", "/api/status"), ("GET", "/api/teleop/status"), ("POST", "/api/teleop/stop"), | Iteration | Binds (method, url) for members of (('GET', '/api/status'), ('GET', '/api/teleop/status'), ('POST', '/api/teleop/stop'), ('GET', '/api/motions/catalog'), ('POST', '/api/motio…. | Repeats the enclosed operations in test_legacy_routes_ask_the_adapter. | Loop body |
| 214 | ("GET", "/api/motions/catalog"), ("POST", "/api/motions/wave_hand/request")): | Statement / continuation | Contributes ("GET", "/api/motions/catalog"), ("POST", "/api/motions/wave_hand/request")): to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_routes_ask_the_adapter; effects depend on adjacent lines. | Enclosing construct |
| 215 | response = ros_client.request(method, url) | Assignment / annotation | Updates response from ros_client.request(method, url). | Evaluated in test_legacy_routes_ask_the_adapter; state changes may affect later calls. | response |
| 216 | assert response.status_code == 503, url | Assertion | Checks response.status_code == 503. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 217 | assert response.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE", url | Assertion | Checks response.json()['detail']['code'] == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 218 | assert ros_feed.published == [] | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | # ---- Unitree: every answer without a runtime --------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | def test_unitree_answers_metadata_capability_path_and_status_without_a_runtime(): | Function definition | Binds test_unitree_answers_metadata_capability_path_and_status_without_a_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_answers_metadata_capability_path_and_status_without_a_runtime |
| 225 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_unitree_answers_metadata_capability_path_and_status_without_a_runtime; state changes may affect later calls. | loader |
| 226 | adapter = _unitree_with_spy(loader) | Assignment / annotation | Updates adapter from _unitree_with_spy(loader). | Evaluated in test_unitree_answers_metadata_capability_path_and_status_without_a_runtime; state changes may affect later calls. | adapter |
| 227 | adapter.descriptor | Statement / continuation | Contributes adapter.descriptor to the surrounding expression, declaration or configuration. | Interpreted in test_unitree_answers_metadata_capability_path_and_status_without_a_runtime; effects depend on adjacent lines. | Enclosing construct |
| 228 | adapter.capabilities() | Function or method call | Applies adapter.capabilities to the configured arguments. | Runs when test_unitree_answers_metadata_capability_path_and_status_without_a_runtime reaches the expression. | adapter.capabilities |
| 229 | for key in CAPABILITY_KEYS: | Iteration | Binds key for members of CAPABILITY_KEYS. | Repeats the enclosed operations in test_unitree_answers_metadata_capability_path_and_status_without_a_runtime. | Loop body |
| 230 | adapter.capability_support(key) | Function or method call | Applies adapter.capability_support to key. | Runs when test_unitree_answers_metadata_capability_path_and_status_without_a_runtime reaches the expression. | adapter.capability_support |
| 231 | for key in ("telemetry", "teleop"): | Iteration | Binds key for members of ('telemetry', 'teleop'). | Repeats the enclosed operations in test_unitree_answers_metadata_capability_path_and_status_without_a_runtime. | Loop body |
| 232 | status = adapter.availability(key) | Assignment / annotation | Updates status from adapter.availability(key). | Evaluated in test_unitree_answers_metadata_capability_path_and_status_without_a_runtime; state changes may affect later calls. | status |
| 233 | assert status.available is False and status.error_code == "ROBOT_INTEGRATION_PENDING" | Assertion | Checks status.available is False and status.error_code == 'ROBOT_INTEGRATION_PENDING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 234 | # Motions (Stage 19): no path until the command guard is bound; then available, still no runtime. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 | assert adapter.availability("motions").error_code == "CAPABILITY_UNAVAILABLE" | Assertion | Checks adapter.availability('motions').error_code == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 236 | adapter.bind(_context()) | Function or method call | Applies adapter.bind to _context(). | Runs when test_unitree_answers_metadata_capability_path_and_status_without_a_runtime reaches the expression. | adapter.bind |
| 237 | assert adapter.availability("motions").available is True | Assertion | Checks adapter.availability('motions').available is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 | adapter.paths.motions.catalog(), adapter.paths.motions.prerequisites(), adapter.paths.motions.log() | Function or method call | Applies adapter.paths.motions.catalog to the configured arguments. | Runs when test_unitree_answers_metadata_capability_path_and_status_without_a_runtime reaches the expression. | adapter.paths.motions.catalog |
| 239 | runtime = adapter.runtime_status() | Assignment / annotation | Updates runtime from adapter.runtime_status(). | Evaluated in test_unitree_answers_metadata_capability_path_and_status_without_a_runtime; state changes may affect later calls. | runtime |
| 240 | assert (runtime.loaded, runtime.attached, runtime.physical_commands_enabled) == (False, False, False) | Assertion | Checks (runtime.loaded, runtime.attached, runtime.physical_commands_enabled) == (False, False, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 241 | with pytest.raises(AdapterAttachError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 242 | adapter.attach(_context()) | Function or method call | Applies adapter.attach to _context(). | Runs when test_unitree_answers_metadata_capability_path_and_status_without_a_runtime reaches the expression. | adapter.attach |
| 243 | assert loader.calls == [] and adapter.runtime_loaded is False | Assertion | Checks loader.calls == [] and adapter.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 244 | assert "unitree_r1.robot" not in sys.modules | Assertion | Checks 'unitree_r1.robot' not in sys.modules. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 245 | assert not any(name.split(".")[0] == "unitree_sdk2py" for name in sys.modules) | Assertion | Checks not any((name.split('.')[0] == 'unitree_sdk2py' for name in sys.modules)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | def test_robot_status_reports_the_adapter_runtime(ros_client): | Function definition | Binds test_robot_status_reports_the_adapter_runtime with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_status_reports_the_adapter_runtime |
| 249 | booster = ros_client.get("/api/robots/booster_t2/status").json()["runtime"] | Assignment / annotation | Updates booster from ros_client.get('/api/robots/booster_t2/status').json()['runtime']. | Evaluated in test_robot_status_reports_the_adapter_runtime; state changes may affect later calls. | booster |
| 250 | unitree = ros_client.get("/api/robots/unitree_r1/status").json()["runtime"] | Assignment / annotation | Updates unitree from ros_client.get('/api/robots/unitree_r1/status').json()['runtime']. | Evaluated in test_robot_status_reports_the_adapter_runtime; state changes may affect later calls. | unitree |
| 251 | assert booster["loaded"] and booster["attached"] and not booster["physical_commands_enabled"] | Assertion | Checks booster['loaded'] and booster['attached'] and (not booster['physical_commands_enabled']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 252 | assert (unitree["loaded"], unitree["attached"], unitree["physical_commands_enabled"]) == (False, False, False) | Assertion | Checks (unitree['loaded'], unitree['attached'], unitree['physical_commands_enabled']) == (False, False, False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 253 | assert unitree["detail"].startswith("R1Robot runtime not loaded (lazy; ") | Assertion | Checks unitree['detail'].startswith('R1Robot runtime not loaded (lazy; '). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 254 | assert ros_client.app.state.services.registry.adapter("unitree_r1").runtime_loaded is False | Assertion | Checks ros_client.app.state.services.registry.adapter('unitree_r1').runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | # ---- registry per app (G3) -------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | def test_each_app_has_its_own_registry_and_adapters(): | Function definition | Binds test_each_app_has_its_own_registry_and_adapters with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_each_app_has_its_own_registry_and_adapters |
| 261 | assert not hasattr(registry_module, "registry") | Assertion | Checks not hasattr(registry_module, 'registry'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 262 | apps = [create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False) for _ in range(2)] | Assignment / annotation | Updates apps from [create_app(Settings(mock_mode=True, mock_scenario='idle'), run_background=False) for _ in range(2)]. | Evaluated in test_each_app_has_its_own_registry_and_adapters; state changes may affect later calls. | apps |
| 263 | one, two = (a.state.services.registry for a in apps) | Assignment / annotation | Updates (one, two) from (a.state.services.registry for a in apps). | Evaluated in test_each_app_has_its_own_registry_and_adapters; state changes may affect later calls. | (one, two) |
| 264 | assert one is not two | Assertion | Checks one is not two. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 265 | assert one.adapter("booster_t2") is not two.adapter("booster_t2") | Assertion | Checks one.adapter('booster_t2') is not two.adapter('booster_t2'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 266 | assert one.adapter("booster_t2").paths.telemetry is not two.adapter("booster_t2").paths.telemetry | Assertion | Checks one.adapter('booster_t2').paths.telemetry is not two.adapter('booster_t2').paths.telemetry. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | def test_command_guard_still_reads_the_apps_registry(mismatch_client, mismatch_feed): | Function definition | Binds test_command_guard_still_reads_the_apps_registry with arguments mismatch_client, mismatch_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_command_guard_still_reads_the_apps_registry |
| 270 | ensure_command_target(mismatch_client.app.state.services.registry, "unitree_r1", "probe") | Function or method call | Applies ensure_command_target to mismatch_client.app.state.services.registry, 'unitree_r1', 'probe'. | Runs when test_command_guard_still_reads_the_apps_registry reaches the expression. | ensure_command_target |
| 271 | assert mismatch_client.post("/api/robots/booster_t2/teleop/stop").status_code == 409 | Assertion | Checks mismatch_client.post('/api/robots/booster_t2/teleop/stop').status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 272 | assert mismatch_feed.published == [] | Assertion | Checks mismatch_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | # ---- architecture: robot knowledge stays behind the adapters --------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | def _tree(relative: str) -&gt; ast.AST: | Function definition | Binds _tree with arguments relative: str . | Defines the callable during module or class initialization; body runs on invocation. | _tree |
| 279 | return ast.parse((APP_DIR / relative).read_text(encoding="utf-8")) | API call | Invokes (APP_DIR / relative).read_text with the resolved arguments. | encoding='utf-8'. Runs in _tree. | (APP_DIR / relative).read_text |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | def test_robot_scope_and_container_know_no_concrete_robot(): | Function definition | Binds test_robot_scope_and_container_know_no_concrete_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_robot_scope_and_container_know_no_concrete_robot |
| 283 | for relative in ("services/robot_scope.py", "services/container.py"): | Iteration | Binds relative for members of ('services/robot_scope.py', 'services/container.py'). | Repeats the enclosed operations in test_robot_scope_and_container_know_no_concrete_robot. | Loop body |
| 284 | for node in ast.walk(_tree(relative)): | Iteration | Binds node for members of ast.walk(_tree(relative)). | Repeats the enclosed operations in test_robot_scope_and_container_know_no_concrete_robot. | Loop body |
| 285 | if isinstance(node, ast.ImportFrom): | Conditional | Checks isinstance(node, ast.ImportFrom). | Only the matching branch executes in test_robot_scope_and_container_know_no_concrete_robot. | Branch body |
| 286 | assert node.module not in {"app.robots.booster_t2", "app.robots.unitree_r1"}, relative | Assertion | Checks node.module not in {'app.robots.booster_t2', 'app.robots.unitree_r1'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 287 | if isinstance(node, ast.Constant): | Conditional | Checks isinstance(node, ast.Constant). | Only the matching branch executes in test_robot_scope_and_container_know_no_concrete_robot. | Branch body |
| 288 | assert node.value not in KNOWN_ROBOT_IDS, (relative, node.value) | Assertion | Checks node.value not in KNOWN_ROBOT_IDS. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 289 | imported = {n.module for n in ast.walk(_tree("services/robot_scope.py")) if isinstance(n, ast.ImportFrom)} | Assignment / annotation | Updates imported from {n.module for n in ast.walk(_tree('services/robot_scope.py')) if isinstance(n, ast.ImportFrom)}. | Evaluated in test_robot_scope_and_container_know_no_concrete_robot; state changes may affect later calls. | imported |
| 290 | assert not imported & {"app.robots.booster_t2.status_service", "app.robots.booster_t2.teleop_service", "app.robots.booster_t2.motion_service"} | Assertion | Checks not imported & {'app.robots.booster_t2.status_service', 'app.robots.booster_t2.teleop_service', 'app.robots.booster_t2.motion_service'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | ROBOT_CONSTRUCTORS = {"StatusService", "TeleopService", "MotionService", "MockFeed", "RosManager", "R1Robot"} | Assignment / annotation | Updates ROBOT_CONSTRUCTORS from {'StatusService', 'TeleopService', 'MotionService', 'MockFeed', 'RosManager', 'R1Robot'}. | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_CONSTRUCTORS |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | def test_only_the_booster_adapter_constructs_booster_paths_and_feeds(): | Function definition | Binds test_only_the_booster_adapter_constructs_booster_paths_and_feeds with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_only_the_booster_adapter_constructs_booster_paths_and_feeds |
| 297 | found = [] | Assignment / annotation | Updates found from []. | Evaluated in test_only_the_booster_adapter_constructs_booster_paths_and_feeds; state changes may affect later calls. | found |
| 298 | for path in sorted(APP_DIR.rglob("*.py")): | Iteration | Binds path for members of sorted(APP_DIR.rglob('*.py')). | Repeats the enclosed operations in test_only_the_booster_adapter_constructs_booster_paths_and_feeds. | Loop body |
| 299 | for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))): | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_only_the_booster_adapter_constructs_booster_paths_and_feeds. | path.read_text |
| 300 | if isinstance(node, ast.Call): | Conditional | Checks isinstance(node, ast.Call). | Only the matching branch executes in test_only_the_booster_adapter_constructs_booster_paths_and_feeds. | Branch body |
| 301 | name = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", "") | Assignment / annotation | Updates name from node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, 'attr', ''). | Evaluated in test_only_the_booster_adapter_constructs_booster_paths_and_feeds; state changes may affect later calls. | name |
| 302 | if name in ROBOT_CONSTRUCTORS: | Conditional | Checks name in ROBOT_CONSTRUCTORS. | Only the matching branch executes in test_only_the_booster_adapter_constructs_booster_paths_and_feeds. | Branch body |
| 303 | found.append((path.relative_to(APP_DIR).as_posix(), name)) | Function or method call | Applies found.append to (path.relative_to(APP_DIR).as_posix(), name). | Runs when test_only_the_booster_adapter_constructs_booster_paths_and_feeds reaches the expression. | found.append |
| 304 | assert sorted(found) == sorted([ | Assertion | Checks sorted(found) == sorted([('robots/booster_t2/adapter.py', 'MockFeed'), ('robots/booster_t2/adapter.py', 'RosManager'), ('robots/booster_t2/adapter.py…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 305 | ("robots/booster_t2/adapter.py", "MockFeed"), | Statement / continuation | Contributes ("robots/booster_t2/adapter.py", "MockFeed"), to the surrounding expression, declaration or configuration. | Interpreted in test_only_the_booster_adapter_constructs_booster_paths_and_feeds; effects depend on adjacent lines. | Enclosing construct |
| 306 | ("robots/booster_t2/adapter.py", "RosManager"), | Statement / continuation | Contributes ("robots/booster_t2/adapter.py", "RosManager"), to the surrounding expression, declaration or configuration. | Interpreted in test_only_the_booster_adapter_constructs_booster_paths_and_feeds; effects depend on adjacent lines. | Enclosing construct |
| 307 | ("robots/booster_t2/adapter.py", "StatusService"), | Statement / continuation | Contributes ("robots/booster_t2/adapter.py", "StatusService"), to the surrounding expression, declaration or configuration. | Interpreted in test_only_the_booster_adapter_constructs_booster_paths_and_feeds; effects depend on adjacent lines. | Enclosing construct |
| 308 | ("robots/booster_t2/adapter.py", "TeleopService"), | Statement / continuation | Contributes ("robots/booster_t2/adapter.py", "TeleopService"), to the surrounding expression, declaration or configuration. | Interpreted in test_only_the_booster_adapter_constructs_booster_paths_and_feeds; effects depend on adjacent lines. | Enclosing construct |
| 309 | ("robots/booster_t2/adapter.py", "MotionService"), | Statement / continuation | Contributes ("robots/booster_t2/adapter.py", "MotionService"), to the surrounding expression, declaration or configuration. | Interpreted in test_only_the_booster_adapter_constructs_booster_paths_and_feeds; effects depend on adjacent lines. | Enclosing construct |
| 310 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in test_only_the_booster_adapter_constructs_booster_paths_and_feeds; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d113d26d59aac0"></a>

#### 10.392 Booster_T2/dashboard/backend/tests/test_ai.py

- Package and format — · python · test/development. 51 lines.
- Role AI subtitle log and /api/ai/state..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_msg_convert.py](part_039.md#f-bf56eb6f27e318), [Booster_T2/dashboard/backend/app/robots/booster_t2/subtitle_log.py](part_039.md#f-4e5df9dffb2237).
- Referenced by No incoming static filename match.
- Definitions sub L9, test_partial_chunks_refine_one_entry L13, test_new_round_or_definite_starts_new_entry_and_blank_is_ignored L25, test_subtitle_conversion L35, test_ai_state_mock_is_read_only L42, test_ai_state_ros_without_robot_is_empty L49.

**Original source with line numbers**

```python
    1  """AI subtitle log and /api/ai/state."""
    2  
    3  from types import SimpleNamespace as NS
    4  
    5  from app.robots.booster_t2.ros import robot_msg_convert as conv
    6  from app.robots.booster_t2.subtitle_log import ROBOT_USER_ID, SubtitleLog
    7  
    8  
    9  def sub(text, user="u1", round_id=1, definite=True):
   10      return {"text": text, "user_id": user, "round_id": round_id, "definite": definite, "language": "en"}
   11  
   12  
   13  def test_partial_chunks_refine_one_entry():
   14      log = SubtitleLog()
   15      log.add(sub("pick", definite=False))
   16      log.add(sub("pick up the", definite=False))
   17      log.add(sub("pick up the box", definite=True))
   18      log.add(sub("Sure.", user=ROBOT_USER_ID))
   19      entries = log.entries()
   20      assert [e.text for e in entries] == ["pick up the box", "Sure."]
   21      assert entries[0].definite and not entries[0].from_robot and entries[1].from_robot
   22      assert log.stats()[0] == 4
   23  
   24  
   25  def test_new_round_or_definite_starts_new_entry_and_blank_is_ignored():
   26      log = SubtitleLog(capacity=3)
   27      log.add(sub("one"))
   28      log.add(sub("two"))
   29      log.add(sub("   "))
   30      log.add(sub("three", round_id=2))
   31      log.add(sub("four", round_id=3))
   32      assert [e.text for e in log.entries()] == ["two", "three", "four"]
   33  
   34  
   35  def test_subtitle_conversion():
   36      msg = NS(text="hi", language="en", user_id=ROBOT_USER_ID, seq=3, definite=True, paragraph=False, round_id=7, magic_number="x")
   37      assert conv.subtitle_to_dict(msg) == {
   38          "text": "hi", "language": "en", "user_id": ROBOT_USER_ID, "seq": 3, "definite": True, "paragraph": False, "round_id": 7,
   39      }
   40  
   41  
   42  def test_ai_state_mock_is_read_only(mock_client):
   43      state = mock_client.get("/api/ai/state").json()
   44      assert state["source"] == "MOCK" and state["subtitle_topic"] == "/ai_subtitle"
   45      assert state["control_available"] is False and "no interface" in state["control_detail"]
   46      assert all("user_id" not in e for e in state["entries"])
   47  
   48  
   49  def test_ai_state_ros_without_robot_is_empty(ros_client):
   50      state = ros_client.get("/api/ai/state").json()
   51      assert state["messages"] == 0 and state["entries"] == [] and state["last_message_age_s"] is None
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """AI subtitle log and /api/ai/state.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from types import SimpleNamespace as NS | Python import | from types import SimpleNamespace as NS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from app.robots.booster_t2.ros import robot_msg_convert as conv | Python import | from app.robots.booster_t2.ros import robot_msg_convert as conv | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from app.robots.booster_t2.subtitle_log import ROBOT_USER_ID, SubtitleLog | Python import | from app.robots.booster_t2.subtitle_log import ROBOT_USER_ID, SubtitleLog | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | def sub(text, user="u1", round_id=1, definite=True): | Function definition | Binds sub with arguments text, user='u1', round_id=1, definite=True . | Defines the callable during module or class initialization; body runs on invocation. | sub |
| 10 | return {"text": text, "user_id": user, "round_id": round_id, "definite": definite, "language": "en"} | Return | Exits with {'text': text, 'user_id': user, 'round_id': round_id, 'definite': definite, 'language': 'en'}. | Control and any result return to the caller. | Caller |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | def test_partial_chunks_refine_one_entry(): | Function definition | Binds test_partial_chunks_refine_one_entry with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_partial_chunks_refine_one_entry |
| 14 | log = SubtitleLog() | Assignment / annotation | Updates log from SubtitleLog(). | Evaluated in test_partial_chunks_refine_one_entry; state changes may affect later calls. | log |
| 15 | log.add(sub("pick", definite=False)) | Function or method call | Applies log.add to sub('pick', definite=False). | Runs when test_partial_chunks_refine_one_entry reaches the expression. | log.add |
| 16 | log.add(sub("pick up the", definite=False)) | Function or method call | Applies log.add to sub('pick up the', definite=False). | Runs when test_partial_chunks_refine_one_entry reaches the expression. | log.add |
| 17 | log.add(sub("pick up the box", definite=True)) | Function or method call | Applies log.add to sub('pick up the box', definite=True). | Runs when test_partial_chunks_refine_one_entry reaches the expression. | log.add |
| 18 | log.add(sub("Sure.", user=ROBOT_USER_ID)) | Function or method call | Applies log.add to sub('Sure.', user=ROBOT_USER_ID). | Runs when test_partial_chunks_refine_one_entry reaches the expression. | log.add |
| 19 | entries = log.entries() | Assignment / annotation | Updates entries from log.entries(). | Evaluated in test_partial_chunks_refine_one_entry; state changes may affect later calls. | entries |
| 20 | assert [e.text for e in entries] == ["pick up the box", "Sure."] | Assertion | Checks [e.text for e in entries] == ['pick up the box', 'Sure.']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 21 | assert entries[0].definite and not entries[0].from_robot and entries[1].from_robot | Assertion | Checks entries[0].definite and (not entries[0].from_robot) and entries[1].from_robot. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 22 | assert log.stats()[0] == 4 | Assertion | Checks log.stats()[0] == 4. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def test_new_round_or_definite_starts_new_entry_and_blank_is_ignored(): | Function definition | Binds test_new_round_or_definite_starts_new_entry_and_blank_is_ignored with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_new_round_or_definite_starts_new_entry_and_blank_is_ignored |
| 26 | log = SubtitleLog(capacity=3) | Assignment / annotation | Updates log from SubtitleLog(capacity=3). | Evaluated in test_new_round_or_definite_starts_new_entry_and_blank_is_ignored; state changes may affect later calls. | log |
| 27 | log.add(sub("one")) | Function or method call | Applies log.add to sub('one'). | Runs when test_new_round_or_definite_starts_new_entry_and_blank_is_ignored reaches the expression. | log.add |
| 28 | log.add(sub("two")) | Function or method call | Applies log.add to sub('two'). | Runs when test_new_round_or_definite_starts_new_entry_and_blank_is_ignored reaches the expression. | log.add |
| 29 | log.add(sub("   ")) | Function or method call | Applies log.add to sub(' '). | Runs when test_new_round_or_definite_starts_new_entry_and_blank_is_ignored reaches the expression. | log.add |
| 30 | log.add(sub("three", round_id=2)) | Function or method call | Applies log.add to sub('three', round_id=2). | Runs when test_new_round_or_definite_starts_new_entry_and_blank_is_ignored reaches the expression. | log.add |
| 31 | log.add(sub("four", round_id=3)) | Function or method call | Applies log.add to sub('four', round_id=3). | Runs when test_new_round_or_definite_starts_new_entry_and_blank_is_ignored reaches the expression. | log.add |
| 32 | assert [e.text for e in log.entries()] == ["two", "three", "four"] | Assertion | Checks [e.text for e in log.entries()] == ['two', 'three', 'four']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def test_subtitle_conversion(): | Function definition | Binds test_subtitle_conversion with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_subtitle_conversion |
| 36 | msg = NS(text="hi", language="en", user_id=ROBOT_USER_ID, seq=3, definite=True, paragraph=False, round_id=7, magic_number="x") | Assignment / annotation | Updates msg from NS(text='hi', language='en', user_id=ROBOT_USER_ID, seq=3, definite=True, paragraph=False, round_id=7, magic_number='x'). | Evaluated in test_subtitle_conversion; state changes may affect later calls. | msg |
| 37 | assert conv.subtitle_to_dict(msg) == { | Assertion | Checks conv.subtitle_to_dict(msg) == {'text': 'hi', 'language': 'en', 'user_id': ROBOT_USER_ID, 'seq': 3, 'definite': True, 'paragraph': False, 'round_id': …. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 38 | "text": "hi", "language": "en", "user_id": ROBOT_USER_ID, "seq": 3, "definite": True, "paragraph": False, "round_id": 7, | Statement / continuation | Contributes "text": "hi", "language": "en", "user_id": ROBOT_USER_ID, "seq": 3, "definite": True, "paragraph": False, "round_id": 7, to the surrounding expression, declaration or configuration. | Interpreted in test_subtitle_conversion; effects depend on adjacent lines. | Enclosing construct |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def test_ai_state_mock_is_read_only(mock_client): | Function definition | Binds test_ai_state_mock_is_read_only with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_ai_state_mock_is_read_only |
| 43 | state = mock_client.get("/api/ai/state").json() | Assignment / annotation | Updates state from mock_client.get('/api/ai/state').json(). | Evaluated in test_ai_state_mock_is_read_only; state changes may affect later calls. | state |
| 44 | assert state["source"] == "MOCK" and state["subtitle_topic"] == "/ai_subtitle" | Assertion | Checks state['source'] == 'MOCK' and state['subtitle_topic'] == '/ai_subtitle'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 45 | assert state["control_available"] is False and "no interface" in state["control_detail"] | Assertion | Checks state['control_available'] is False and 'no interface' in state['control_detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 46 | assert all("user_id" not in e for e in state["entries"]) | Assertion | Checks all(('user_id' not in e for e in state['entries'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def test_ai_state_ros_without_robot_is_empty(ros_client): | Function definition | Binds test_ai_state_ros_without_robot_is_empty with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_ai_state_ros_without_robot_is_empty |
| 50 | state = ros_client.get("/api/ai/state").json() | Assignment / annotation | Updates state from ros_client.get('/api/ai/state').json(). | Evaluated in test_ai_state_ros_without_robot_is_empty; state changes may affect later calls. | state |
| 51 | assert state["messages"] == 0 and state["entries"] == [] and state["last_message_age_s"] is None | Assertion | Checks state['messages'] == 0 and state['entries'] == [] and (state['last_message_age_s'] is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |

