"""Known people of face recognition (Face Recognition tab). Dashboard data, not a robot command."""

from __future__ import annotations

from fastapi import APIRouter, Depends
from fastapi.responses import Response

from app.api.deps import get_services
from app.models.faces import FaceSettingsRequest, KnownPeople, KnownPerson, MergeRequest, RenameRequest
from app.services.container import Services

router = APIRouter(prefix="/faces", tags=["faces"])


@router.get("", response_model=KnownPeople)
def faces(services: Services = Depends(get_services)) -> KnownPeople:
    """Every known person ("Person N" until renamed) with their face samples."""
    return services.faces.people()


@router.patch("/people/{person_id}", response_model=KnownPerson)
def rename_person(person_id: int, body: RenameRequest, services: Services = Depends(get_services)) -> KnownPerson:
    """Renames a person; a name another person already has is refused (merge them instead)."""
    return services.faces.rename(person_id, body.name)


@router.post("/people/{person_id}/merge", response_model=KnownPerson)
def merge_person(person_id: int, body: MergeRequest, services: Services = Depends(get_services)) -> KnownPerson:
    """Moves every face sample of this person to ``into`` and deletes this person."""
    return services.faces.merge(person_id, body.into)


@router.delete("/people/{person_id}", response_model=KnownPeople)
def delete_person(person_id: int, services: Services = Depends(get_services)) -> KnownPeople:
    return services.faces.delete_person(person_id)


@router.delete("/samples/{sample_id}", response_model=KnownPeople)
def delete_sample(sample_id: int, services: Services = Depends(get_services)) -> KnownPeople:
    """Deletes one face sample (a wrong match); a person left without samples is deleted."""
    return services.faces.delete_sample(sample_id)


@router.put("/settings", response_model=KnownPeople)
def face_settings(body: FaceSettingsRequest, services: Services = Depends(get_services)) -> KnownPeople:
    return services.faces.set_auto_save(body.auto_save)


@router.get("/samples/{sample_id}/image", response_class=Response)
def sample_image(sample_id: int, services: Services = Depends(get_services)) -> Response:
    """One face sample (aligned crop, JPEG)."""
    return Response(content=services.faces.thumbnail(sample_id), media_type="image/jpeg", headers={"Cache-Control": "private, max-age=3600"})
