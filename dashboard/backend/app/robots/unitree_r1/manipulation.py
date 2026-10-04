"""Unitree R1 manipulation in the common model (Stage 27): integration pending.

What the Unitree R1 project has (audited read-only, not modified):

* an arm action service contract (``data/arm_action_inventory``: preset
  ``ExecuteAction(id)``, custom ``ExecuteAction(name)``, ``StopCustomAction``,
  ``GetActionList``) reached through the project's own C++ arm action gates,
  with commands disabled by default and direct ``rt/arm_sdk`` / LowCmd use
  forbidden by its policy;
* an arm action state contract (``rt/arm/action/state``: holding, id, name)
  whose DDS type is unresolved and whose subscriber the project does not
  allow yet;
* no arm action path through ``R1CommandManager`` (the dashboard's Unitree
  command authority for motions).

So the dashboard shows the R1's manipulation as integration pending: no
action catalog (the robot reports it through ``GetActionList``; a sample file
is not the robot's catalog), no requests, no arm state. Nothing here loads,
builds or starts the R1 runtime, reads DDS or calls the arm action gates.
"""

from __future__ import annotations

from typing import Optional

from app.models.manipulation import ManipulationIssue, ManipulationSnapshot
from app.models.perception import PerceptionSnapshot
from app.models.robots import CapabilitySupport
from app.robots.manipulation import no_manipulation_snapshot

UNITREE_R1_ID = "unitree_r1"

DETAIL = ("R1 arm actions run through the Unitree R1 project's arm action service (its own gates); "
          "the dashboard has no path to it yet: integration pending")
ACTIVITY_REASON = ("R1 arm action state (rt/arm/action/state: holding, id, name) is documented by the Unitree R1 project; "
                   "its DDS type is unresolved and no subscriber is allowed yet")
ARMS_REASON = "No per-arm state is integrated; the R1's joints are on the Sensors page"
ACTIONS_REASON = "The R1 arm action list is reported by the robot's arm service (GetActionList); not read by the dashboard"


def unitree_manipulation_snapshot(support: CapabilitySupport, perception: Optional[PerceptionSnapshot]) -> ManipulationSnapshot:
    return no_manipulation_snapshot(
        UNITREE_R1_ID,
        support,
        DETAIL if support == "integration_pending" else "Unitree R1: no manipulation in the dashboard",
        perception,
        activity_reason=ACTIVITY_REASON,
        arms_reason=ARMS_REASON,
        actions_reason=ACTIONS_REASON,
        issues=[ManipulationIssue(code="arm_action_integration_pending", severity="info", message=DETAIL)],
        extensions={UNITREE_R1_ID: {"arm_action_service": "integration_pending", "hardware_tested": False}},
    )
