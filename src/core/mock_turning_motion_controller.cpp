#include "booster_t2/mock_turning_motion_controller.hpp"

#include "booster_t2/turning_motion_gate.hpp"
#include "booster_t2/turning_motion_validator.hpp"

namespace booster_t2 {

TurningMotionResult
MockTurningMotionController::execute(
    const TurningMotionRequest& request) const
{
    TurningMotionResult result;

    result.direction =
        request.direction;

    result.requested_yaw_rate_rad_s =
        request.yaw_rate_rad_s;

    result.duration_ms =
        request.duration_ms;

    result.backend =
        "MockTurningMotionController";

    TurningMotionValidator validator;

    const auto validation =
        validator.validate(request);

    if (!validation.overall_valid)
    {
        result.status =
            TurningMotionStatus::INVALID_REQUEST;

        result.message =
            validation.message;

        return result;
    }

    TurningMotionGate gate;

    result.command_authorized =
        gate.authorized(request);

    if (!result.command_authorized)
    {
        result.status =
            TurningMotionStatus::BLOCKED;

        result.message =
            "Turning command blocked";

        return result;
    }

    /*
     * Development convention:
     *
     * +vyaw -> intended LEFT / CCW
     * -vyaw -> intended RIGHT / CW
     *
     * Physical T2 validation pending.
     */
    if (
        request.direction ==
        TurningDirection::LEFT)
    {
        result.commanded_vyaw_rad_s =
            request.yaw_rate_rad_s;
    }
    else if (
        request.direction ==
        TurningDirection::RIGHT)
    {
        result.commanded_vyaw_rad_s =
            -request.yaw_rate_rad_s;
    }
    else
    {
        result.commanded_vyaw_rad_s =
            0.0F;
    }

    result.walking_mode_rpc_code = 0;
    result.move_rpc_code = 0;
    result.stop_rpc_code = 0;
    result.prepare_mode_rpc_code = 0;

    result.command_sent = true;
    result.stop_sent = true;

    result.status =
        TurningMotionStatus::SUCCESS;

    result.message =
        "Synthetic turning motion completed";

    return result;
}

}  // namespace booster_t2
