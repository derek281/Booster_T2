"""Face recognition's known people: the database, enrollment of unknown faces, the /api/faces routes."""

from __future__ import annotations

import pytest

from app.services.faces_service import FacesService
from perception_worker.face_db import FaceDb, FaceDbError

EMB = b"\x00" * 512
JPEG = b"\xff\xd8\xff\xe0face"


@pytest.fixture
def db(tmp_path):
    return FaceDb(tmp_path / "faces.db")


# ---- database ----------------------------------------------------------------------------------


def test_unknown_people_are_numbered_and_numbers_are_not_reused(db):
    assert db.add_auto_person([(EMB, JPEG)])[1] == "Person 1"
    pid2, name2 = db.add_auto_person([(EMB, JPEG), (EMB, None)])
    assert name2 == "Person 2" and db.sample_count(pid2) == 2
    db.delete_person(pid2)
    assert db.add_auto_person([(EMB, JPEG)])[1] == "Person 3"
    assert [p["auto"] for p in db.people()] == [True, True]


def test_a_numbered_name_taken_by_hand_is_skipped(db):
    db.person_named("Person 1")
    assert db.add_auto_person([(EMB, None)])[1] == "Person 2"


def test_rename(db):
    pid, _ = db.add_auto_person([(EMB, JPEG)])
    person = db.rename(pid, "  Alice   Kim ")
    assert person["name"] == "Alice Kim" and person["auto"] is False
    other, _ = db.add_auto_person([(EMB, JPEG)])
    with pytest.raises(FaceDbError) as err:
        db.rename(other, "alice kim")
    assert err.value.code == "duplicate" and "merge" in str(err.value)
    for bad in ("", "   ", "a/b", "x" * 41, "bell\x07"):
        with pytest.raises(FaceDbError) as err:
            db.rename(other, bad)
        assert err.value.code == "invalid"
    with pytest.raises(FaceDbError) as err:
        db.rename(999, "Bob")
    assert err.value.code == "not_found"


def test_merge_moves_samples_and_seen_counts(db):
    a, _ = db.add_auto_person([(EMB, JPEG)])
    b, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)])
    db.seen(a, 1000.0)
    merged = db.merge(b, a)
    assert len(merged["samples"]) == 3 and merged["seen_count"] == 3 and merged["last_seen"] >= 1000.0
    assert [p["id"] for p in db.people()] == [a]
    with pytest.raises(FaceDbError):
        db.merge(a, a)


def test_deleting_the_last_sample_deletes_the_person(db):
    pid, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)])
    first, second = (s["id"] for s in db.person(pid)["samples"])
    assert db.delete_sample(first) == pid
    assert db.delete_sample(second) is None and db.count() == 0
    with pytest.raises(FaceDbError):
        db.delete_sample(second)


def test_version_changes_with_names_and_samples_only(db):
    v = db.version()
    pid, _ = db.add_auto_person([(EMB, JPEG)])
    assert db.version() > v
    v = db.version()
    db.seen(pid)
    assert db.version() == v
    db.add_sample(pid, EMB, JPEG)
    db.rename(pid, "Bob")
    db.set_auto_save(False)
    assert db.version() == v + 3 and db.auto_save() is False
    assert [(p, n) for p, n, _ in db.gallery()] == [(pid, "Bob"), (pid, "Bob")]


def test_photo_imports_are_remembered(db):
    assert not db.imported("John/a.jpg:1")
    db.mark_imported("John/a.jpg:1")
    assert db.imported("John/a.jpg:1")


# ---- enrollment (worker) -----------------------------------------------------------------------


def test_an_unknown_face_is_saved_only_after_it_was_seen_clearly_three_times():
    np = pytest.importorskip("numpy")
    pytest.importorskip("cv2")
    from perception_worker.functions import Enroller

    rng = np.random.default_rng(0)

    def unit(v):
        return (v / np.linalg.norm(v)).astype(np.float32)

    alice, bob = unit(rng.normal(size=128)), unit(rng.normal(size=128))
    e = Enroller()
    assert e.observe(alice, b"1", 0.0) is None
    assert e.observe(bob, b"x", 0.1) is None  # someone else: a separate candidate
    assert e.observe(unit(alice + 0.1 * rng.normal(size=128)), b"2", 0.2) is None
    confirmed = e.observe(alice, b"3", 0.3)
    assert confirmed is not None and [t for _, t in confirmed] == [b"1", b"2", b"3"]
    assert [len(c["samples"]) for c in e.candidates] == [1]  # bob still pending
    # Seen too rarely: the candidate expires before it is confirmed.
    assert e.observe(bob, b"y", 10.0) is None and e.observe(bob, b"z", 20.0) is None
    assert len(e.candidates) == 1 and len(e.candidates[0]["samples"]) == 1


# ---- API ---------------------------------------------------------------------------------------


@pytest.fixture
def api(mock_client, tmp_path):
    services = mock_client.app.state.services
    services.faces = FacesService(str(tmp_path / "faces.db"), str(tmp_path / "faces"), services.logs)
    return mock_client, services.faces.db, services.logs


def test_routes(api):
    client, db, logs = api
    body = client.get("/api/faces").json()
    assert body["people"] == [] and body["auto_save"] is True and body["database"].endswith("faces.db")
    p1, _ = db.add_auto_person([(EMB, JPEG)])
    p2, _ = db.add_auto_person([(EMB, JPEG), (EMB, JPEG)])
    people = client.get("/api/faces").json()["people"]
    assert {p["name"] for p in people} == {"Person 1", "Person 2"} and all(p["auto"] for p in people)
    sample = people[0]["samples"][0]
    image = client.get(sample["url"])
    assert image.status_code == 200 and image.content == JPEG and image.headers["content-type"] == "image/jpeg"

    r = client.patch(f"/api/faces/people/{p1}", json={"name": "Alice"})
    assert r.status_code == 200 and r.json()["name"] == "Alice" and r.json()["auto"] is False
    r = client.patch(f"/api/faces/people/{p2}", json={"name": "ALICE"})
    assert r.status_code == 422 and "merge" in r.json()["detail"]["message"]
    assert client.patch("/api/faces/people/999", json={"name": "Bob"}).status_code == 404

    merged = client.post(f"/api/faces/people/{p2}/merge", json={"into": p1}).json()
    assert merged["name"] == "Alice" and len(merged["samples"]) == 3
    body = client.delete(f"/api/faces/samples/{merged['samples'][0]['id']}").json()
    assert body["total_samples"] == 2
    assert client.put("/api/faces/settings", json={"auto_save": False}).json()["auto_save"] is False
    assert client.delete(f"/api/faces/people/{p1}").json()["people"] == []
    assert client.get(sample["url"]).status_code == 404
    messages = [e.message for e in logs.query(category="perception")]
    assert "Face recognition: Person 1 renamed to Alice" in messages
    assert "Face recognition: Person 2 merged into Alice" in messages
    assert "Face recognition: Alice deleted" in messages


def test_the_database_is_opened_on_first_use_only(tmp_path):
    from app.services.log_service import LogService

    service = FacesService(str(tmp_path / "sub" / "faces.db"), str(tmp_path), LogService(10))
    assert not (tmp_path / "sub").exists()
    assert service.count() == 0 and (tmp_path / "sub" / "faces.db").exists()


def test_a_doubtful_match_is_unknown_and_never_becomes_a_sample(tmp_path):
    """Regression (2026-10-07): different people scored 0.39-0.48 and were saved into Person 1."""
    np = pytest.importorskip("numpy")
    pytest.importorskip("cv2")
    from perception_worker import functions
    from perception_worker.functions import FACE_MATCH, Enroller, Faces

    rng = np.random.default_rng(1)
    base = rng.normal(size=128).astype(np.float32)
    base /= np.linalg.norm(base)
    noise = rng.normal(size=128).astype(np.float32)
    noise -= noise.dot(base) * base
    noise /= np.linalg.norm(noise)

    def at(similarity):  # a unit vector with this cosine similarity to `base`
        return (similarity * base + np.sqrt(1 - similarity**2) * noise).astype(np.float32)

    db = FaceDb(tmp_path / "faces.db")
    pid, _ = db.add_auto_person([(base.tobytes(), JPEG)])
    faces = object.__new__(Faces)
    faces.db, faces.match, faces.enroller = db, FACE_MATCH, Enroller(same=FACE_MATCH)
    faces.version, faces.checked, faces.last_seen, faces.last_added = -1, 0.0, {}, {}
    faces._reload(force=True)
    face = np.array([10, 10, 100, 100] + [0] * 10 + [0.95], np.float32)
    faces._detect = lambda bgr: np.array([face])
    embedding = {"value": base}
    faces._embed = lambda bgr, f: (embedding["value"], JPEG)
    frame = np.zeros((200, 200, 3), np.uint8)

    embedding["value"] = at(0.48)  # someone else who looks alike
    out = faces.run(frame)
    assert out[0]["name"] is None and out[0]["person_id"] is None and db.sample_count(pid) == 1
    embedding["value"] = at(0.75)  # the same person, another angle: recognized, and learned
    assert faces.run(frame)[0]["name"] == "Person 1" and db.sample_count(pid) == 2
    faces.last_added.clear()
    embedding["value"] = at(0.58)  # recognized, but too doubtful to learn from
    assert faces.run(frame)[0]["name"] == "Person 1" and db.sample_count(pid) == 2
    assert functions.AUGMENT_MIN > FACE_MATCH >= 0.5
