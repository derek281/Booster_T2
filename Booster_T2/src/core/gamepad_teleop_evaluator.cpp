#include "booster_t2/gamepad_teleop_evaluator.hpp"

namespace booster_t2 {

GamepadTeleopDecision
GamepadTeleopEvaluator::evaluate(
    const GamepadTeleopDecision& mapped,
    const LocomotionSupervisorContext& context) const
{
    GamepadTeleopDecision result =
        mapped;

    if (
        mapped.status !=
        GamepadTeleopStatus::MOTION_REQUEST)
    {
        return result;
    }

    LocomotionSupervisor supervisor;

    result.supervisor_evaluated = true;

    result.supervisor_decision =
        supervisor.evaluate(
            mapped.command,
            context);

    result.motion_authorized =
        result.supervisor_decision.authorized;

    if (!result.motion_authorized)
    {
        result.status =
            GamepadTeleopStatus::
                BLOCKED_SUPERVISOR;

        result.stop_required = true;

        result.reason =
            result.supervisor_decision.reason;

        return result;
    }

    result.reason =
        "Gamepad motion authorized";

    return result;
}

}  // namespace booster_t2
