#include "booster_t2/mock_linear_motion_controller.hpp"

#include "booster_t2/linear_motion_gate.hpp"
#include "booster_t2/linear_motion_validator.hpp"

namespace booster_t2 {

LinearMotionResult
MockLinearMotionController::execute(
    const LinearMotionRequest& request) const
{
    LinearMotionResult result;

    result.direction =
        request.direction;

    result.requested_speed_mps =
        request.speed_mps;

    result.duration_ms =
        request.duration_ms;

    result.backend =
        "MockLinearMotionController";

    LinearMotionValidator validator;

    const auto validation =
        validator.validate(request);

    if (!validation.overall_valid)
    {
        result.status =
            LinearMotionStatus::INVALID_REQUEST;

        result.message =
            validation.message;

        return result;
    }

    LinearMotionGate gate;

    result.command_authorized =
        gate.authorized(request);

    if (!result.command_authorized)
    {
        result.status =
            LinearMotionStatus::BLOCKED;

        result.message =
            "Linear motion command blocked";

        return result;
    }

    if (
        request.direction ==
        LinearMotionDirection::FORWARD)
    {
        result.commanded_vx_mps =
            request.speed_mps;
    }
    else if (
        request.direction ==
        LinearMotionDirection::BACKWARD)
    {
        result.commanded_vx_mps =
            -request.speed_mps;
    }
    else
    {
        result.commanded_vx_mps =
            0.0F;
    }

    result.walking_mode_rpc_code = 0;
    result.move_rpc_code = 0;
    result.stop_rpc_code = 0;

    result.command_sent = true;
    result.stop_sent = true;

    result.status =
        LinearMotionStatus::SUCCESS;

    result.message =
        "Synthetic linear locomotion completed";

    return result;
}

}  // namespace booster_t2
