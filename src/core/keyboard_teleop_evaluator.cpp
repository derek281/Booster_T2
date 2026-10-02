#include "booster_t2/keyboard_teleop_evaluator.hpp"

namespace booster_t2 {

KeyboardTeleopDecision
KeyboardTeleopEvaluator::evaluate(
    const KeyboardTeleopEvent& event,
    const LocomotionSupervisorContext& context) const
{
    KeyboardTeleopDecision decision;

    decision.event = event;
    decision.quit_requested =
        event.quit_requested;

    if (
        event.action ==
        KeyboardTeleopAction::INVALID)
    {
        decision.reason =
            "Invalid keyboard input";

        return decision;
    }

    /*
     * STOP and QUIT intentionally request zero velocity
     * without needing motion authorization.
     *
     * This follows the Section 17 behavior where a stop is
     * attempted when movement authorization fails.
     */
    if (
        event.action ==
            KeyboardTeleopAction::STOP ||
        event.action ==
            KeyboardTeleopAction::QUIT)
    {
        decision.stop_required = true;

        decision.reason =
            event.reason;

        return decision;
    }

    LocomotionSupervisor supervisor;

    decision.supervisor_evaluated =
        true;

    decision.supervisor_decision =
        supervisor.evaluate(
            event.command,
            context);

    decision.motion_authorized =
        decision.supervisor_decision.authorized;

    if (!decision.motion_authorized)
    {
        /*
         * A rejected motion request must resolve toward zero,
         * never toward an alternative motion command.
         */
        decision.stop_required = true;

        decision.reason =
            decision.supervisor_decision.reason;

        return decision;
    }

    decision.reason =
        "Keyboard motion authorized";

    return decision;
}

}  // namespace booster_t2
