#include "booster_t2/mock_lateral_motion_controller.hpp"

#include "booster_t2/lateral_motion_gate.hpp"
#include "booster_t2/lateral_motion_validator.hpp"

namespace booster_t2 {

LateralMotionResult
MockLateralMotionController::execute(
    const LateralMotionRequest& request) const
{
    LateralMotionResult result;

    result.direction =
        request.direction;

    result.requested_speed_mps =
        request.speed_mps;

    result.duration_ms =
        request.duration_ms;

    result.backend =
        "MockLateralMotionController";

    LateralMotionValidator validator;

    const auto validation =
        validator.validate(request);

    if (!validation.overall_valid)
    {
        result.status =
            LateralMotionStatus::INVALID_REQUEST;

        result.message =
            validation.message;

        return result;
    }

    LateralMotionGate gate;

    result.command_authorized =
        gate.authorized(request);

    if (!result.command_authorized)
    {
        result.status =
            LateralMotionStatus::BLOCKED;

        result.message =
            "Lateral command blocked";

        return result;
    }

    /*
     * Development convention:
     *
     * positive vy -> LEFT
     * negative vy -> RIGHT
     *
     * Must be physically confirmed on T2.
     */
    if (
        request.direction ==
        LateralDirection::LEFT)
    {
        result.commanded_vy_mps =
            request.speed_mps;
    }
    else if (
        request.direction ==
        LateralDirection::RIGHT)
    {
        result.commanded_vy_mps =
            -request.speed_mps;
    }
    else
    {
        result.commanded_vy_mps =
            0.0F;
    }

    result.walking_mode_rpc_code = 0;
    result.move_rpc_code = 0;
    result.stop_rpc_code = 0;

    result.command_sent = true;
    result.stop_sent = true;

    result.status =
        LateralMotionStatus::SUCCESS;

    result.message =
        "Synthetic lateral motion completed";

    return result;
}

}  // namespace booster_t2
