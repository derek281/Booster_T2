"""Known people of face recognition: list, rename, merge, delete, auto-save setting.

The perception worker saves unknown faces as "Person N" in the same SQLite
file (``perception_worker.face_db``) and re-reads it when it changes, so a
rename here shows on the Perception page within a second. The database is
opened on first use only.
"""

from __future__ import annotations

from typing import Optional

from app.models.common import ErrorCode
from app.models.faces import FaceSample, KnownPeople, KnownPerson
from app.models.status import Severity
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from perception_worker.face_db import FaceDb, FaceDbError

PREFIX = "/api/faces"


def _ms(seconds: Optional[float]) -> Optional[float]:
    return None if seconds is None else seconds * 1000.0


class FacesService:
    def __init__(self, db_path: str, faces_dir: str, logs: LogService) -> None:
        self.db_path = db_path
        self.faces_dir = faces_dir
        self._logs = logs
        self._db: Optional[FaceDb] = None

    @property
    def db(self) -> FaceDb:
        if self._db is None:
            self._db = FaceDb(self.db_path)
        return self._db

    @staticmethod
    def _problem(exc: FaceDbError) -> ApiProblem:
        code = ErrorCode.NOT_FOUND if exc.code == "not_found" else ErrorCode.INVALID_REQUEST
        return ApiProblem(code, str(exc), details={"reason": exc.code})

    @staticmethod
    def _person(p: dict) -> KnownPerson:  # type: ignore[type-arg]
        return KnownPerson(
            id=p["id"], name=p["name"], auto=p["auto"], created_at=_ms(p["created_at"]) or 0.0, updated_at=_ms(p["updated_at"]) or 0.0,
            last_seen=_ms(p["last_seen"]), seen_count=p["seen_count"],
            samples=[FaceSample(id=s["id"], source=s["source"], created_at=_ms(s["created_at"]) or 0.0, url=f"{PREFIX}/samples/{s['id']}/image")
                     for s in p["samples"]],
        )

    def _log(self, message: str, code: str, **details: object) -> None:
        self._logs.add(Severity.INFO, "perception", message, category="perception", code=code, details=details)

    # ---- reads -------------------------------------------------------------------------------

    def people(self) -> KnownPeople:
        people = [self._person(p) for p in self.db.people()]
        return KnownPeople(people=people, auto_save=self.db.auto_save(), total_samples=sum(len(p.samples) for p in people),
                           faces_dir=self.faces_dir, database=self.db_path)

    def count(self) -> int:
        return self.db.count()

    def thumbnail(self, sample_id: int) -> bytes:
        data = self.db.thumbnail(sample_id)
        if data is None:
            raise ApiProblem(ErrorCode.NOT_FOUND, f"No face sample {sample_id}")
        return data

    # ---- writes ------------------------------------------------------------------------------

    def rename(self, person_id: int, name: str) -> KnownPerson:
        try:
            before = self.db.person(person_id)["name"]
            person = self.db.rename(person_id, name)
        except FaceDbError as exc:
            raise self._problem(exc) from exc
        self._log(f"Face recognition: {before} renamed to {person['name']}", "face_rename", person_id=person_id)
        return self._person(person)

    def merge(self, person_id: int, into: int) -> KnownPerson:
        try:
            source = self.db.person(person_id)["name"]
            person = self.db.merge(person_id, into)
        except FaceDbError as exc:
            raise self._problem(exc) from exc
        self._log(f"Face recognition: {source} merged into {person['name']}", "face_merge", person_id=person_id, into=into)
        return self._person(person)

    def delete_person(self, person_id: int) -> KnownPeople:
        try:
            name = self.db.person(person_id)["name"]
            self.db.delete_person(person_id)
        except FaceDbError as exc:
            raise self._problem(exc) from exc
        self._log(f"Face recognition: {name} deleted", "face_delete", person_id=person_id)
        return self.people()

    def delete_sample(self, sample_id: int) -> KnownPeople:
        try:
            self.db.delete_sample(sample_id)
        except FaceDbError as exc:
            raise self._problem(exc) from exc
        return self.people()

    def set_auto_save(self, on: bool) -> KnownPeople:
        self.db.set_auto_save(on)
        self._log(f"Face recognition: saving unknown faces {'on' if on else 'off'}", "face_settings", auto_save=on)
        return self.people()
