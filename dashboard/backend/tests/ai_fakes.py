"""Test-only planner for Stage 28: returns a scripted raw proposal (as a language model might),
including malformed ones, so the orchestrator's validation can be tested deterministically."""

from __future__ import annotations

from typing import Any, Callable, Union

from app.models.ai_tasks import AiContext


class ScriptedPlanner:
    name = "scripted"
    detail = "test planner: scripted proposals"

    def __init__(self, proposal: Union[Any, Callable[[str, AiContext], Any]]) -> None:
        self.proposal = proposal
        self.contexts: list[AiContext] = []

    def propose(self, intent: str, context: AiContext) -> Any:
        self.contexts.append(context)
        return self.proposal(intent, context) if callable(self.proposal) else self.proposal


def steps(*items: dict) -> dict:
    return {"summary": "scripted", "steps": list(items)}
