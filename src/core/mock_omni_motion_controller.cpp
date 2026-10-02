#include "booster_t2/mock_omni_motion_controller.hpp"

#include "booster_t2/omni_motion_gate.hpp"
#include "booster_t2/omni_motion_validator.hpp"

namespace booster_t2 {

OmniMotionResult
MockOmniMotionController::execute(
    const OmniMotionRequest& request) const
{
    OmniMotionResult result;

    result.requested_vx_mps =
        request.vx_mps;

    result.requested_vy_mps =
        request.vy_mps;

    result.requested_vyaw_rad_s =
        request.vyaw_rad_s;

    result.duration_ms =
        request.duration_ms;

    result.backend =
        "MockOmniMotionController";

    OmniMotionValidator validator;

    const auto validation =
        validator.validate(request);

    if (!validation.overall_valid)
    {
        result.status =
            OmniMotionStatus::INVALID_REQUEST;

        result.message =
            validation.message;

        return result;
    }

    OmniMotionGate gate;

    result.command_authorized =
        gate.authorized(request);

    if (!result.command_authorized)
    {
        result.status =
            OmniMotionStatus::BLOCKED;

        result.message =
            "Omnidirectional command blocked";

        return result;
    }

    result.commanded_vx_mps =
        request.vx_mps;

    result.commanded_vy_mps =
        request.vy_mps;

    result.commanded_vyaw_rad_s =
        request.vyaw_rad_s;

    result.walking_mode_rpc_code = 0;
    result.move_rpc_code = 0;
    result.stop_rpc_code = 0;
    result.prepare_mode_rpc_code = 0;

    result.command_sent = true;
    result.stop_sent = true;

    result.status =
        OmniMotionStatus::SUCCESS;

    result.message =
        "Synthetic omnidirectional motion completed";

    return result;
}

}  // namespace booster_t2
