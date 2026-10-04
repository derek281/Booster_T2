"""Task planners for the AI layer (Stage 28): provider-independent, no robot authority.

A planner turns an operator intent and a robot's common ``AiContext`` into a
raw plan proposal (plain JSON, as a language model would return it). It never
sees vendor objects and never dispatches anything: the ``TaskService``
validates every proposal against the strict ``PlanProposal`` model and the
robot's own catalogs and policies before anything can run.

``MockPlanner`` is the only planner in this project: deterministic keyword
rules over the context's catalogs (no LLM / VLM is integrated and no model
provider is called). Another planner plugs in through the same protocol.
"""

from __future__ import annotations

import re
from typing import Any, Optional, Protocol

from app.models.ai_tasks import AiContext, ContextAction


class TaskPlanner(Protocol):
    name: str
    detail: str

    def propose(self, intent: str, context: AiContext) -> Any:
        """A raw proposal ({"summary": ..., "steps": [...]}); validated by the caller, never trusted."""
        ...


def _find(context: AiContext, domain: str, *words: str) -> Optional[ContextAction]:
    """The first action of ``domain`` whose id contains every word (catalog order)."""
    return next((a for a in context.actions if a.domain == domain and all(w in a.action_id for w in words)), None)


def _numbers(text: str) -> list[float]:
    return [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", text)]


class MockPlanner:
    """Deterministic rule-based planner: keywords → steps naming the robot's own catalog actions.

    Phrases: "status" / "check" (inspect), "wave", "open hand" / "close hand" / "grasp",
    "go to X Y" (navigation), "wait", "damp" / "zero torque" / "lie down" (protected actions:
    proposed as asked, refused by the orchestrator). Anything else: no steps.
    """

    name = "mock"
    detail = "Deterministic rule-based mock planner over the robot's own catalogs; no LLM / VLM or model provider is integrated"

    def propose(self, intent: str, context: AiContext) -> Any:
        text = intent.lower()
        steps: list[dict[str, Any]] = []

        def command(domain: str, *words: str, **extra: Any) -> None:
            action = _find(context, domain, *words)
            kind = "motion" if domain == "motion" else "manipulation"
            if action is not None:
                steps.append({"kind": kind, "action_id": action.action_id, "description": action.label, **extra})
            else:  # what the operator asked for does not exist on this robot: say so, never substitute
                steps.append({"kind": "report", "description": f"No {' '.join(words)} action in this robot's {domain} catalog"})

        if any(w in text for w in ("status", "check", "inspect")):
            steps += [{"kind": "inspect_state", "target": "health", "description": "Read robot health"},
                      {"kind": "inspect_state", "target": "sensors", "description": "Read sensor state"}]
        if "wave" in text:
            steps.append({"kind": "inspect_state", "target": "health", "description": "Read robot health"})
            command("motion", "wave")
        if "open" in text and "hand" in text:
            command("manipulation", "hand_open")
        if "close" in text and "hand" in text:
            command("manipulation", "hand_close")
        if "grasp" in text:
            closure = next((n for n in _numbers(text) if 0 <= n <= 1), 0.5)
            command("manipulation", "grasp", closure=closure)
        if "go to" in text or "navigate" in text:
            xy = _numbers(text) + [0.0, 0.0]
            steps.append({"kind": "navigate", "pose": {"frame": "map", "x": xy[0], "y": xy[1]}, "description": "Navigation goal"})
        if "wait" in text:
            steps.append({"kind": "wait", "condition": "no_active_motion", "description": "Wait until no motion is active"})
        # Hazardous requests are proposed as asked; the orchestrator refuses protected actions.
        for phrase, ids in (("damp", ("damp", "mode_damping")), ("zero torque", ("zero_torque",)), ("lie down", ("stand_to_lie", "lie_down"))):
            if phrase in text:
                action = next((a for a in context.actions if a.domain == "motion" and a.action_id in ids), None)
                if action is not None:
                    steps.append({"kind": "motion", "action_id": action.action_id, "description": action.label})
        if steps:
            steps.append({"kind": "report", "description": "Report the result"})
        return {"summary": f"{len(steps)} step(s) for: {intent[:120]}", "steps": steps}
