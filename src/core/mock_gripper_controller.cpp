#include "booster_t2/mock_gripper_controller.hpp"

#include "booster_t2/gripper_gate.hpp"

namespace booster_t2 {

GripperResult
MockGripperController::execute(
    const GripperRequest& request)
{
    GripperResult result;

    result.command = request.command;
    result.backend = "MockGripperController";

    GripperGate gate;

    result.status =
        gate.evaluate(request);

    if (result.status != GripperStatus::READY)
    {
        result.reason =
            "Gripper request blocked by gate";

        return result;
    }

    result.authorized = true;
    result.sent = true;
    result.rpc_code = 0;
    result.status = GripperStatus::SUCCESS;

    result.reason =
        "Synthetic ControlGripper success";

    return result;
}

}  // namespace booster_t2
