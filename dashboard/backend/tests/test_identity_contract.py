"""Stage 05.07 contract guards: robot identity and command target isolation.

These fail when a new route or payload is added without deciding its robot
scope, so G6 / G23 cannot silently reopen. Stage 06 adds the canonical
``/api/robots/{robot_id}/...`` routes to the same inventory.
"""

import ast
from pathlib import Path

from app.config.settings import Settings
from app.main import create_app
from app.services.command_guard import MISMATCH_CODE

APP_DIR = Path(__file__).resolve().parents[1] / "app"

# Global routes: about the backend or the registry, not one robot's data.
GLOBAL_ROUTES = {
    ("GET", "/api/health"),
    ("GET", "/api/logs"),
    ("GET", "/api/robots"),
    ("GET", "/api/robots/active"),
    ("POST", "/api/robots/active/{robot_id}"),  # selection, not a robot command
    # Stage 29: replay sessions of every robot (each names its recording robot); import stores data, commands nothing.
    ("GET", "/api/replay/sessions"),
    ("POST", "/api/replay/import"),
    # Stage 31: the configuration schema covers every domain (each robot section names its robot_id).
    ("GET", "/api/config/schema"),
    ("PATCH", "/api/config/values"),
    # Stage 32: configuration persistence (data, never a robot command).
    ("GET", "/api/config/export"),
    ("POST", "/api/config/import/preview"),
    ("POST", "/api/config/import/apply"),
    ("POST", "/api/config/rollback"),
    # Known people of face recognition: dashboard data, never a robot command.
    ("GET", "/api/faces"),
    ("PATCH", "/api/faces/people/{person_id}"),
    ("POST", "/api/faces/people/{person_id}/merge"),
    ("DELETE", "/api/faces/people/{person_id}"),
    ("DELETE", "/api/faces/samples/{sample_id}"),
    ("PUT", "/api/faces/settings"),
    ("GET", "/api/faces/samples/{sample_id}/image"),
}
# Routes whose identity field is not `robot_id`.
IDENTITY_FIELDS = {
    # Mixed payload: identity is scoped by `feed_robot_id` (Stage 05.03 decision).
    ("GET", "/api/config"): "feed_robot_id",
    # A registry descriptor: the robot it describes.
    ("GET", "/api/robots/{robot_id}"): "id",
}
# Binary image routes (Teleop cameras): no JSON body, so the robot they are about is named by
# the ``X-Robot-Id`` response header instead (asserted in tests/test_cameras.py).
BINARY_ROUTES = {
    ("GET", "/api/robots/{robot_id}/cameras/{key}/frame"),
    ("GET", "/api/robots/{robot_id}/cameras/{key}/stream.mjpg"),
    ("GET", "/api/robots/{robot_id}/perception/runtime/frames/{which}"),
    # Microphone WAV stream (asserted in tests/test_audio.py).
    ("GET", "/api/robots/{robot_id}/audio/stream.wav"),
    # Occupancy grids of RTAB-Map mapping (asserted in tests/test_mapping_runtime.py).
    ("GET", "/api/robots/{robot_id}/navigation/mapping/grid"),
    ("GET", "/api/robots/{robot_id}/navigation/maps/{name}/grid"),
}
# Robot commands and the body that passes validation (so the guard is reached).
_TELEOP_BODIES = {
    "teleop/cmd-vel": {"vx": 0.0},
    "teleop/deadman": {"held": False},
    "teleop/execute-request": {"requested": False},
    "teleop/stop": None,
    "motions/{action_id}/request": {"mode": "dry_run"},
}
COMMAND_BODIES = {
    **{f"/api/{suffix}": body for suffix, body in _TELEOP_BODIES.items()},  # legacy aliases
    **{f"/api/robots/{{robot_id}}/{suffix}": body for suffix, body in _TELEOP_BODIES.items()},  # canonical
}
# Stage 26: no robot has a navigation path, so these stop at the capability check (501) before the
# guard; with a navigation path they reach the same guard (tests/test_navigation.py).
NAVIGATION_BODIES = {
    "/api/robots/{robot_id}/navigation/goal": {"pose": {"frame": "map", "x": 1.0, "y": 0.0}, "mode": "dry_run"},
    "/api/robots/{robot_id}/navigation/cancel": None,
}
# Stage 28: proposing / cancelling an AI task dispatches nothing; running it reaches the same guard per step.
AI_TASK_ROUTES = {
    "/api/robots/{robot_id}/ai/tasks",
    "/api/robots/{robot_id}/ai/tasks/{task_id}/run",
    "/api/robots/{robot_id}/ai/tasks/{task_id}/cancel",
}
# Stage 27: a manipulation request goes through the robot's motion path, so it reaches the same guard.
MANIPULATION_BODIES = {
    "/api/robots/{robot_id}/manipulation/request": {"action_id": "hand_open_left", "mode": "dry_run"},
}


def _api_routes():
    """(method, path, response schema) for every /api operation, from OpenAPI."""
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
    spec = app.openapi()
    components = spec["components"]["schemas"]
    for path, ops in spec["paths"].items():
        if not path.startswith("/api"):
            continue
        for method, op in ops.items():
            schema = op["responses"].get("200", {}).get("content", {}).get("application/json", {}).get("schema", {})
            if schema.get("type") == "array":
                schema = schema["items"]
            if "$ref" in schema:
                schema = components[schema["$ref"].split("/")[-1]]
            yield method.upper(), path, schema


def test_route_inventory_is_complete():
    routes = {(m, p) for m, p, _ in _api_routes()}
    assert len(routes) >= 29
    assert ("GET", "/api/robots/{robot_id}/telemetry") in routes
    assert ("POST", "/api/robots/{robot_id}/teleop/stop") in routes
    assert ("GET", "/api/status") in routes and ("POST", "/api/teleop/cmd-vel") in routes


def test_every_api_route_has_a_declared_robot_scope():
    for method, path, schema in _api_routes():
        key = (method, path)
        if key in GLOBAL_ROUTES or key in BINARY_ROUTES:
            continue
        field = IDENTITY_FIELDS.get(key, "robot_id")
        assert field in schema.get("properties", {}), f"{method} {path}: response lacks {field}"
        assert field in schema.get("required", []), f"{method} {path}: {field} must be required"


def test_every_robot_command_route_is_guarded(mismatch_client):
    action = mismatch_client.get("/api/motions/catalog").json()["actions"][0]["id"]
    posts = [p for m, p, _ in _api_routes() if m == "POST" and (m, p) not in GLOBAL_ROUTES]
    assert set(posts) == set(COMMAND_BODIES) | set(NAVIGATION_BODIES) | set(MANIPULATION_BODIES) | AI_TASK_ROUTES, "new POST route: classify it and add it here"
    for path, body in NAVIGATION_BODIES.items():
        url = path.replace("{robot_id}", "booster_t2")
        response = mismatch_client.post(url, json=body) if body is not None else mismatch_client.post(url)
        assert response.status_code == 501 and response.json()["detail"]["code"] == "CAPABILITY_UNSUPPORTED", path
    task = mismatch_client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run"}).json()
    assert task["status"] == "VALIDATED"  # not the active robot: proposed, not runnable here
    ran = mismatch_client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/run").json()
    assert (ran["status"], ran["reason"]) == ("WAITING", "robot_switched")  # the guard refused the motion step
    assert [s["request_id"] for s in ran["steps"]] == [None, None, None]
    for path, body in {**COMMAND_BODIES, **MANIPULATION_BODIES}.items():
        url = path.replace("{action_id}", action).replace("{robot_id}", "booster_t2")
        response = mismatch_client.post(url, json=body) if body is not None else mismatch_client.post(url)
        assert response.status_code == 409, path
        assert response.json()["detail"]["code"] == MISMATCH_CODE, path


def _mentions_active(node: ast.AST) -> bool:
    return any(isinstance(n, ast.Attribute) and n.attr in {"active", "active_robot_id"} for n in ast.walk(node))


def test_source_identity_is_never_taken_from_the_active_robot():
    """No `robot_id=...active...` keyword or `robot_id = ...active...` in app/."""
    offenders = []
    for path in sorted(APP_DIR.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.keyword) and node.arg == "robot_id" and _mentions_active(node.value):
                offenders.append(f"{path.name}:{node.value.lineno}")
            if isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                names = {t.attr if isinstance(t, ast.Attribute) else getattr(t, "id", "") for t in targets}
                if names & {"robot_id", "_robot_id"} and node.value is not None and _mentions_active(node.value):
                    offenders.append(f"{path.name}:{node.lineno}")
    assert offenders == []
