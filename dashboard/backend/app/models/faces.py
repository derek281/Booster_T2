"""Known people of face recognition (Face Recognition tab): ``/api/faces``.

The database is the dashboard's own (not a robot's): while Face Names runs on
the Perception page, unknown faces are saved as "Person N"; the tab renames,
merges and deletes them. Sample images are served by URL, never inline.
"""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field


class FaceSample(BaseModel):
    id: int
    # "auto" (saved while Face Names ran) or "photo" (imported from the faces folder).
    source: str
    created_at: float = Field(description="Epoch milliseconds")
    url: str


class KnownPerson(BaseModel):
    id: int
    name: str
    # Still the automatic "Person N" name (never renamed).
    auto: bool
    created_at: float = Field(description="Epoch milliseconds")
    updated_at: float = Field(description="Epoch milliseconds")
    last_seen: Optional[float] = Field(default=None, description="Epoch milliseconds")
    seen_count: int
    samples: list[FaceSample]


class KnownPeople(BaseModel):
    people: list[KnownPerson]
    # Unknown faces are saved as new people (and known people get more samples) while Face Names runs.
    auto_save: bool
    total_samples: int
    faces_dir: str
    database: str


class RenameRequest(BaseModel):
    name: str


class MergeRequest(BaseModel):
    into: int


class FaceSettingsRequest(BaseModel):
    auto_save: bool
