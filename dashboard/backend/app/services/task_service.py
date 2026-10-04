"""AI task orchestration (Stage 28): plans from a planner, actions only through common services.

    AI planner  →  AiContext (common snapshots of ONE robot)  →  raw proposal
                →  PlanProposal (strict schema)  →  every step resolved against that
                   robot's own catalogs and policies (allowlist)
                →  run: each command step through the common services of the task's
                   robot (MotionRequests / ManipulationService / NavigationService),
                   so the Stage 21 command guard and the Stage 22 physical policy decide

The orchestrator is not a command authority and adds no guard of its own: it
refuses what the catalogs and policies already refuse (to show why before
running) and maps the services' refusals to task reasons. A task belongs to
the robot it was proposed for; selecting another robot never moves, cancels
or retargets it (a run then waits: ``robot_switched``). Physical tasks are
rejected; the AI layer cannot enable physical execution or mark hardware
accepted. Hazardous (protected) actions are refused. Runs are cooperative and
deterministic: a run dispatches steps until one is in progress on the robot's
path; the next run continues. Tasks live in process memory (bounded).
"""

from __future__ import annotations

import threading
import time
from collections import OrderedDict
from typing import Any, Callable, Optional

from pydantic import ValidationError

from app.models.ai_tasks import (
    COMMAND_KINDS,
    SECTION_STALE_STATES,
    STEP_DONE_STATES,
    STEP_FAILED_STATES,
    TERMINAL_TASK_STATES,
    AiContext,
    AiReason,
    ContextAction,
    ContextSection,
    PlanProposal,
    PlanStep,
    StepKind,
    StepStatus,
    Task,
    TaskList,
    TaskProposalRequest,
    TaskStatus,
)
from app.models.common import ErrorCode
from app.models.health import HealthLevel
from app.models.manipulation import ManipulationRequest
from app.models.motions import MotionMode, MotionRequestBody
from app.models.navigation import NavigationGoalRequest
from app.models.status import Severity
from app.services.ai_planner import TaskPlanner
from app.services.errors import ApiProblem

HISTORY = 20
STARTED = frozenset({TaskStatus.RUNNING, TaskStatus.WAITING})
DOMAIN = {StepKind.MOTION: "motion", StepKind.MANIPULATION: "manipulation", StepKind.NAVIGATE: "navigation"}
# Common refusals (ErrorCode, details.reason) → task reasons.
_REASONS: dict[str, AiReason] = {
    "protected": AiReason.ACTION_PROTECTED,
    "physical_execution_disabled": AiReason.PHYSICAL_EXECUTION_DISABLED,
    "mode_not_offered": AiReason.MODE_NOT_OFFERED,
}


def _reason_of(problem: ApiProblem) -> AiReason:
    if problem.code == ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH:
        return AiReason.ROBOT_SWITCHED
    reason = (problem.details or {}).get("reason")
    if reason in _REASONS:
        return _REASONS[reason]
    if problem.code == ErrorCode.RUNTIME_UNAVAILABLE:
        return AiReason.RUNTIME_UNAVAILABLE
    if problem.code in (ErrorCode.CAPABILITY_UNSUPPORTED, ErrorCode.CAPABILITY_UNAVAILABLE, ErrorCode.ROBOT_INTEGRATION_PENDING):
        return AiReason.UNSUPPORTED_CAPABILITY
    if problem.code in (ErrorCode.MOTION_CONFLICT, ErrorCode.REQUEST_ID_CONFLICT):
        return AiReason.TASK_CONFLICT
    if problem.code == ErrorCode.NOT_FOUND:
        return AiReason.INVALID_PLAN
    return AiReason.REQUEST_FAILED


class TaskService:
    def __init__(self, scope: Any, health: Any, sensors: Any, perception: Any, navigation: Any, manipulation: Any,
                 motions: Any, planner: TaskPlanner, clock: Callable[[], float] = time.time, logs: Any = None) -> None:
        self._scope = scope
        self._health = health
        self._sensors = sensors
        self._perception = perception
        self._navigation = navigation
        self._manipulation = manipulation
        self._motions = motions
        self.planner = planner
        self._clock = clock
        self._logs = logs
        self._lock = threading.RLock()
        self._tasks: dict[str, "OrderedDict[str, Task]"] = {}
        self._seq = 0

    def _now(self) -> float:
        return self._clock() * 1000.0

    def _log(self, task: Task, message: str, code: str, request_id: Optional[str] = None, **details: Any) -> None:
        """Task-level audit (Stage 30); each dispatched step is also logged by the service that ran it."""
        if self._logs is None:
            return
        bad = task.status in (TaskStatus.REJECTED, TaskStatus.FAILED)
        self._logs.add(Severity.WARN if bad else Severity.INFO, "ai", message, robot_id=task.robot_id, category="ai", code=code,
                       task_id=task.task_id, request_id=request_id, execution_mode=task.mode.value,
                       details={"status": task.status.value, **({"reason": task.reason.value} if task.reason else {}), **details})

    # ---- context (reads only; never builds a runtime) -------------------------------------------------

    def context(self, robot_id: str) -> AiContext:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        return self._context(adapter.robot_id)

    def _context(self, rid: str) -> AiContext:
        health = self._health.robot(rid)
        permissions = {p.kind: p for p in health.runtime.command_permissions}
        software, movement = permissions.get("software"), permissions.get("movement")
        sensors = self._sensors.snapshot(rid)
        perception = self._perception.snapshot(rid)
        navigation = self._navigation.snapshot(rid)
        manipulation = self._manipulation.snapshot(rid)
        live = sum(1 for g in sensors.groups() if g.available)
        sections = [
            ContextSection(key="health", state=health.status.value, available=health.level in (HealthLevel.HEALTHY, HealthLevel.DEGRADED),
                           detail=health.detail),
            ContextSection(key="sensors", state=sensors.joints.state.value, available=sensors.joints.available,
                           detail=f"{live} of {len(sensors.groups())} sensor groups with data; joints {sensors.joints.state.value.lower()}"),
            ContextSection(key="safety", state="OBSERVED", available=True, detail="Policy and robot facts (observation only)"),
            ContextSection(key="perception", state=perception.detections.state.value, available=perception.detections.available,
                           detail=perception.detections.reason or "detections"),
            ContextSection(key="navigation", state=navigation.state.value, available=navigation.available, detail=navigation.reason),
            ContextSection(key="manipulation", state=manipulation.capability, available=manipulation.available, detail=manipulation.reason),
        ]
        manipulation_ids = {a.id for a in manipulation.actions}
        actions = [ContextAction(domain="manipulation", action_id=a.id, label=a.label, modes=a.modes, protected=a.protected,
                                 hazard=a.hazard) for a in manipulation.actions if a.modes]
        physical_allowed, physical_reasons = False, ["no_motion_path"]
        simulation, simulation_detail = False, "No motion path in this backend"
        if any(p.key == "motions" and p.available for p in self._scope.status(rid).paths):
            catalog = self._motions.catalog(rid)
            simulation, simulation_detail = catalog.execution.simulation, catalog.execution.detail
            actions = [
                ContextAction(domain="motion", action_id=a.id, label=a.label, protected=a.protected, hazard=a.hazard,
                              modes=[m for m in a.modes if m != MotionMode.PHYSICAL] if a.availability.value in ("DRY_RUN", "AVAILABLE", "TEST_LATER") else [])
                for a in catalog.actions if a.id not in manipulation_ids
            ] + actions
            status = self._motions.status(rid).physical
            if status is not None:
                physical_allowed, physical_reasons = status.physical_execution_allowed, list(status.reasons)
        if navigation.commands.goal.supported:
            actions.append(ContextAction(domain="navigation", action_id="goal", label="Navigation goal",
                                         modes=[m for m in navigation.commands.goal.modes if m != MotionMode.PHYSICAL]))
        with self._lock:
            current = next((t.task_id for t in reversed(self._tasks.get(rid, {}).values()) if t.status not in TERMINAL_TASK_STATES), None)
        return AiContext(
            robot_id=rid, server_time=self._now(), name=health.name, selected=health.selected,
            capabilities={c.key: c.support for c in health.capabilities},
            health=sections[0],
            software_commands_allowed=bool(software and software.allowed),
            software_commands_reason=(software.message or software.reason) if software and not software.allowed else None,
            software_commands_code=software.code.value if software and not software.allowed and software.code else None,
            movement_commands_allowed=bool(movement and movement.allowed),
            simulation_available=simulation, simulation_detail=simulation_detail,
            sections=sections, actions=actions,
            physical_execution_allowed=physical_allowed, physical_reasons=physical_reasons,
            issues=[i.message for i in health.issues[:5]], current_task=current,
        )

    # ---- reads ----------------------------------------------------------------------------------

    def tasks(self, robot_id: str) -> TaskList:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        rid = adapter.robot_id
        with self._lock:
            tasks = [self._observe(t) for t in reversed(self._tasks.get(rid, {}).values())]
        return TaskList(robot_id=rid, server_time=self._now(), planner=self.planner.name, planner_detail=self.planner.detail, tasks=tasks)

    def get(self, robot_id: str, task_id: str) -> Task:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        with self._lock:
            return self._observe(self._find(adapter.robot_id, task_id))

    # ---- commands (explicit robot only) ------------------------------------------------------

    def propose(self, robot_id: str, body: TaskProposalRequest) -> Task:
        rid = self._scope.resolve(robot_id).robot_id
        context = self._context(rid)
        now = self._now()
        with self._lock:
            self._seq += 1
            task_id = f"{rid}-task-{self._seq}"
        base = dict(task_id=task_id, robot_id=rid, intent=body.intent, mode=body.mode, planner=self.planner.name,
                    created_at=now, updated_at=now, context_time=context.server_time)
        try:
            proposal = PlanProposal.model_validate(self.planner.propose(body.intent, context))
        except ValidationError as exc:
            first = exc.errors()[0]
            detail = f"Invalid plan from the planner: {'.'.join(str(p) for p in first['loc'])}: {first['msg']}"
            task = self._store(Task(**base, status=TaskStatus.REJECTED, reason=AiReason.INVALID_PLAN, detail=detail, steps=[]))
            self._log(task, f"AI task proposed for {rid}: {task.status.value} ({detail})", "task_proposed", planner=self.planner.name)
            return task
        steps = [PlanStep(index=i, **s.model_dump()) for i, s in enumerate(proposal.steps)]
        task = Task(**base, status=TaskStatus.PROPOSED, summary=proposal.summary, steps=steps)
        task = self._store(self._validated(task, context))
        self._log(task, f"AI task proposed for {rid}: {task.status.value}, {len(task.steps)} step(s)", "task_proposed", planner=self.planner.name)
        return task

    def run(self, robot_id: str, task_id: str) -> Task:
        rid = self._scope.resolve(robot_id).robot_id
        with self._lock:
            task = self._observe(self._find(rid, task_id))
            if task.status in TERMINAL_TASK_STATES:
                raise self._conflict(task, f"Task {task_id} is {task.status.value}: {task.detail or 'nothing to run'}")
            other = next((t for t in self._tasks[rid].values() if t.task_id != task_id and t.status in STARTED), None)
            if other is not None:
                raise self._conflict(task, f"Task {other.task_id} of {rid} is {other.status.value}; one task at a time")
        context = self._context(rid)  # always the task's own robot, read now
        task = self._validated(task, context, keep_progress=True)
        if task.status != TaskStatus.REJECTED:
            task = self._advance(task, context)
        task = self._store(task)
        dispatched = [s.request_id for s in task.steps if s.request_id]
        self._log(task, f"AI task run on {rid}: {task.status.value}", "task_run", dispatched_requests=dispatched)
        return task

    def cancel(self, robot_id: str, task_id: str) -> Task:
        rid = self._scope.resolve(robot_id).robot_id
        with self._lock:
            task = self._observe(self._find(rid, task_id))
            if task.status in TERMINAL_TASK_STATES:
                raise self._conflict(task, f"Task {task_id} is already {task.status.value}")
            steps = []
            for s in task.steps:
                if s.status == StepStatus.RUNNING:
                    s = s.model_copy(update={"status": StepStatus.CANCELLED, "detail": (
                        f"Orchestration stopped; request {s.request_id} continues under the robot's own lifecycle (no cancel interface)")})
                elif s.status in (StepStatus.PENDING, StepStatus.VALID):
                    s = s.model_copy(update={"status": StepStatus.CANCELLED})
                steps.append(s)
            task = self._store(task.model_copy(update={"status": TaskStatus.CANCELLED, "steps": steps, "updated_at": self._now(),
                                                       "detail": "Cancelled by the operator; no further step is dispatched"}))
        self._log(task, f"AI task cancelled on {rid}", "task_cancelled")
        return task

    # ---- validation: allowlisted action resolution --------------------------------------------------

    def _validated(self, task: Task, context: AiContext, keep_progress: bool = False) -> Task:
        if not task.steps:
            return task.model_copy(update={"status": TaskStatus.REJECTED, "reason": AiReason.INVALID_PLAN,
                                           "detail": "The planner proposed no steps for this intent"})
        steps, blocked = [], None
        for step in task.steps:
            if keep_progress and step.status not in (StepStatus.PENDING, StepStatus.VALID):
                steps.append(step)
                continue
            reason, detail = self._check(step, task.mode, context)
            step = step.model_copy(update={"status": StepStatus.BLOCKED if reason else StepStatus.VALID, "reason": reason, "detail": detail})
            blocked = blocked or (step if reason else None)
            steps.append(step)
        if blocked is not None:
            return task.model_copy(update={"steps": steps, "status": TaskStatus.REJECTED, "reason": blocked.reason, "updated_at": self._now(),
                                           "detail": f"Step {blocked.index + 1}: {blocked.detail}", "context_time": context.server_time})
        status = task.status if keep_progress and task.status in STARTED else (TaskStatus.READY if context.selected else TaskStatus.VALIDATED)
        detail = task.detail if keep_progress else ("" if context.selected else f"{context.name} is not the active robot: select it to run")
        return task.model_copy(update={"steps": steps, "status": status, "reason": None if not keep_progress else task.reason,
                                       "detail": detail, "context_time": context.server_time, "updated_at": self._now()})

    def _check(self, step: PlanStep, mode: MotionMode, context: AiContext) -> tuple[Optional[AiReason], str]:
        if mode == MotionMode.PHYSICAL:
            return AiReason.PHYSICAL_EXECUTION_DISABLED, "Physical execution is disabled by policy; the AI layer cannot enable it"
        if step.kind not in COMMAND_KINDS:
            return None, step.description
        domain = DOMAIN[step.kind]
        action_id = step.action_id if step.kind != StepKind.NAVIGATE else "goal"
        action = next((a for a in context.actions if a.domain == domain and a.action_id == action_id), None)
        if action is None:
            if step.kind == StepKind.NAVIGATE or context.capabilities.get(domain if domain != "motion" else "motions") in ("unsupported", "integration_pending"):
                return AiReason.UNSUPPORTED_CAPABILITY, f"{context.name} offers no {domain} {'goals' if domain == 'navigation' else 'actions'} to the dashboard"
            return AiReason.INVALID_PLAN, f"'{action_id}' is not an action of {context.name}'s {domain} catalog"
        if action.protected:
            return AiReason.ACTION_PROTECTED, f"{action.label} is protected ({action.hazard or 'hazardous'}): never planned automatically"
        if mode == MotionMode.SIMULATE and mode not in action.modes and step.kind != StepKind.NAVIGATE and not context.simulation_available:
            return AiReason.RUNTIME_UNAVAILABLE, f"Simulation is unavailable on {context.name}'s motion path: {context.simulation_detail}"
        if mode not in action.modes:
            return AiReason.MODE_NOT_OFFERED, f"{action.label} is not offered as {mode.value} (offered: {', '.join(m.value for m in action.modes) or 'none'})"
        # Another robot selected is not a runtime problem: the task waits for its robot (robot_switched at run).
        if not context.software_commands_allowed and context.software_commands_code != ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH.value:
            return AiReason.RUNTIME_UNAVAILABLE, context.software_commands_reason or "The command policy refuses software commands now"
        return None, action.label

    # ---- running ------------------------------------------------------------------------------

    def _advance(self, task: Task, context: AiContext) -> Task:
        steps = list(task.steps)
        for i, step in enumerate(steps):
            if step.status in (StepStatus.DONE, StepStatus.SKIPPED):
                continue
            if step.status == StepStatus.RUNNING:
                steps[i] = step = self._refresh(task.robot_id, step)
                if step.status == StepStatus.RUNNING:
                    return self._with(task, steps, TaskStatus.RUNNING, i, None, f"Step {i + 1} in progress on the robot's path")
                if step.status == StepStatus.FAILED:
                    return self._failed(task, steps, i)
                continue
            outcome = self._execute(task, step, context)
            if outcome is None:  # the guard refused because another robot is active: wait, nothing dispatched
                return self._with(task, steps, TaskStatus.WAITING, i, AiReason.ROBOT_SWITCHED,
                                  f"{context.name} is not the active robot; select it and run again (nothing was sent)")
            steps[i] = step = outcome
            if step.status == StepStatus.FAILED:
                return self._failed(task, steps, i)
            if step.status == StepStatus.RUNNING:
                return self._with(task, steps, TaskStatus.RUNNING, i, None, f"Step {i + 1} in progress on the robot's path")
            if step.status == StepStatus.VALID:  # a wait whose condition does not hold yet
                return self._with(task, steps, TaskStatus.WAITING, i, None, step.detail)
        return self._with(task, steps, TaskStatus.COMPLETED, None, None, "Every step done")

    def _execute(self, task: Task, step: PlanStep, context: AiContext) -> Optional[PlanStep]:
        rid = task.robot_id
        if step.kind == StepKind.INSPECT_STATE:
            section = next(s for s in context.sections if s.key == step.target)
            if section.state in SECTION_STALE_STATES:
                return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.STALE_CONTEXT,
                                               "detail": f"{section.key}: {section.state.lower()} ({section.detail}); not acting on it"})
            return step.model_copy(update={"status": StepStatus.DONE, "detail": f"{section.key}: {section.state} ({section.detail})"})
        if step.kind == StepKind.REPORT:
            done = sum(1 for s in task.steps if s.status == StepStatus.DONE)
            return step.model_copy(update={"status": StepStatus.DONE, "detail": f"{step.description} ({done} step(s) done)".strip()})
        if step.kind == StepKind.WAIT:
            active = self._motions.status(rid).active if any(a.domain == "motion" for a in context.actions) else None
            if active is not None:
                return step.model_copy(update={"status": StepStatus.VALID, "detail": f"Waiting: {active.label} is still {active.state.value}"})
            return step.model_copy(update={"status": StepStatus.DONE, "detail": "No motion active"})
        request_id = f"{task.task_id}-s{step.index + 1}"
        try:
            if step.kind == StepKind.MOTION:
                record = self._motions.request(rid, step.action_id, MotionRequestBody(mode=task.mode, request_id=request_id))
                served, state, message = record.robot_id, record.state.value, record.message
            elif step.kind == StepKind.MANIPULATION:
                record = self._manipulation.request(rid, ManipulationRequest(action_id=step.action_id, mode=task.mode, closure=step.closure,
                                                                             request_id=request_id))
                served, state, message = record.robot_id, record.state.value, record.message
            else:
                goal = self._navigation.goal(rid, NavigationGoalRequest(pose=step.pose, mode=task.mode, request_id=request_id))
                served, state, message = goal.robot_id, goal.state.value, goal.detail
        except ApiProblem as problem:
            reason = _reason_of(problem)
            if reason == AiReason.ROBOT_SWITCHED:
                return None
            return step.model_copy(update={"status": StepStatus.FAILED, "reason": reason, "detail": problem.message})
        if served != rid:  # the services refuse this already; never record a foreign result
            return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.REQUEST_FAILED, "detail": f"result of {served} refused"})
        return self._settle(step.model_copy(update={"request_id": request_id, "request_state": state}), message)

    def _refresh(self, rid: str, step: PlanStep) -> PlanStep:
        """A dispatched step's request state, read from the robot's own path (observation only)."""
        state = step.request_state
        if step.kind in (StepKind.MOTION, StepKind.MANIPULATION):
            record = self._scope.motions(rid, allow_active=True).get(step.request_id)
            state = record.state.value if record is not None else state
        elif step.kind == StepKind.NAVIGATE:
            goal = self._navigation.snapshot(rid).goal
            state = goal.state.value if goal is not None and goal.request_id == step.request_id else state
        return self._settle(step.model_copy(update={"request_state": state}))

    @staticmethod
    def _settle(step: PlanStep, message: str = "") -> PlanStep:
        detail = f"{step.description}: {step.request_state}" + (f" ({message})" if message else "")
        if step.request_state in STEP_DONE_STATES:
            return step.model_copy(update={"status": StepStatus.DONE, "detail": detail})
        if step.request_state in STEP_FAILED_STATES:
            return step.model_copy(update={"status": StepStatus.FAILED, "reason": AiReason.REQUEST_FAILED, "detail": detail})
        return step.model_copy(update={"status": StepStatus.RUNNING, "detail": detail})

    def _failed(self, task: Task, steps: list[PlanStep], i: int) -> Task:
        steps = [s.model_copy(update={"status": StepStatus.SKIPPED}) if j > i and s.status in (StepStatus.PENDING, StepStatus.VALID) else s
                 for j, s in enumerate(steps)]
        return self._with(task, steps, TaskStatus.FAILED, i, steps[i].reason, f"Step {i + 1}: {steps[i].detail}")

    def _with(self, task: Task, steps: list[PlanStep], status: TaskStatus, current: Optional[int], reason: Optional[AiReason], detail: str) -> Task:
        return task.model_copy(update={"steps": steps, "status": status, "current_step": current, "reason": reason, "detail": detail,
                                       "updated_at": self._now()})

    def _observe(self, task: Task) -> Task:
        """A read: a running step's request may have finished (no dispatch; the next run continues)."""
        if task.status != TaskStatus.RUNNING or task.current_step is None:
            return task
        steps = list(task.steps)
        i = task.current_step
        steps[i] = step = self._refresh(task.robot_id, steps[i])
        if step.status == StepStatus.RUNNING:
            return task
        if step.status == StepStatus.FAILED:
            updated = self._failed(task, steps, i)
        elif all(s.status in (StepStatus.DONE, StepStatus.SKIPPED) for s in steps):
            updated = self._with(task, steps, TaskStatus.COMPLETED, None, None, "Every step done")
        else:
            updated = self._with(task, steps, TaskStatus.WAITING, i, None, f"Step {i + 1} finished; run to continue")
        return self._store(updated)

    # ---- store --------------------------------------------------------------------------------

    def _store(self, task: Task) -> Task:
        task = Task.model_validate(task.model_dump())  # every stored task passes the model's truth rules
        with self._lock:
            tasks = self._tasks.setdefault(task.robot_id, OrderedDict())
            tasks[task.task_id] = task
            while len(tasks) > HISTORY:
                tasks.popitem(last=False)
        return task

    def _find(self, rid: str, task_id: str) -> Task:
        task = self._tasks.get(rid, {}).get(task_id)
        if task is None:  # a task of another robot is not this robot's: never found through it
            raise ApiProblem(ErrorCode.NOT_FOUND, f"No task {task_id} for {rid}", robot_id=rid, details={"task_id": task_id})
        return task

    @staticmethod
    def _conflict(task: Task, message: str) -> ApiProblem:
        return ApiProblem(ErrorCode.COMMAND_DISABLED, message, robot_id=task.robot_id,
                          details={"reason": AiReason.TASK_CONFLICT.value, "task_id": task.task_id, "status": task.status.value})
