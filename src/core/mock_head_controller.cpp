#include "booster_t2/mock_head_controller.hpp"

#include "booster_t2/head_control_gate.hpp"
#include "booster_t2/head_control_validator.hpp"

namespace booster_t2 {

HeadCommandResult
MockHeadController::execute(
    const HeadCommandRequest& request) const
{
    HeadCommandResult result;

    result.type =
        request.type;

    result.requested_pitch_rad =
        request.pitch_rad;

    result.requested_yaw_rad =
        request.yaw_rad;

    result.requested_time_millis =
        request.time_millis;

    result.requested_pitch_direction =
        request.pitch_direction;

    result.requested_yaw_direction =
        request.yaw_direction;

    result.backend =
        "MockHeadController";

    HeadControlValidator validator;

    const auto validation =
        validator.validate(request);

    if (!validation.overall_valid)
    {
        result.status =
            HeadCommandStatus::INVALID_REQUEST;

        result.message =
            validation.message;

        return result;
    }

    HeadControlGate gate;

    result.command_authorized =
        gate.authorized(request);

    if (!result.command_authorized)
    {
        result.status =
            HeadCommandStatus::BLOCKED;

        result.message =
            "Head command blocked";

        return result;
    }

    result.command_sent = true;
    result.rpc_code = 0;

    result.status =
        HeadCommandStatus::SUCCESS;

    result.message =
        "Synthetic head command completed";

    return result;
}

}  // namespace booster_t2
