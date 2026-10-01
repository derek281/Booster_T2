#include "booster_t2/mock_posture_controller.hpp"

#include "booster_t2/posture_gate.hpp"

namespace booster_t2 {

PostureCommandResult
MockPostureController::execute(
    const PostureCommandRequest& request) const
{
    PostureCommandResult result;

    result.command =
        request.command;

    result.backend =
        "MockPostureController";

    PostureGate gate;

    result.command_authorized =
        gate.authorized(request);

    if (!result.command_authorized)
    {
        result.status =
            PostureCommandStatus::BLOCKED;

        result.command_sent = false;

        result.message =
            "Posture command blocked by command gate";

        return result;
    }

    result.command_sent = true;

    result.rpc_code = 0;

    if (
        request.command ==
        PostureCommand::ENTER_PREPARE)
    {
        result.mode_before = 2;
        result.mode_after = 1;

        result.body_control_before = 3;
        result.body_control_after = 2;
    }
    else if (
        request.command ==
        PostureCommand::GET_UP)
    {
        result.mode_before = 1;
        result.mode_after = 1;

        result.body_control_before = 7;
        result.body_control_after = 2;
    }

    result.status =
        PostureCommandStatus::SUCCESS;

    result.message =
        "Synthetic posture command completed";

    return result;
}

}  // namespace booster_t2
