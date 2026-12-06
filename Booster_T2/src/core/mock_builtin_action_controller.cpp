#include "booster_t2/mock_builtin_action_controller.hpp"

#include "booster_t2/builtin_action_gate.hpp"

namespace booster_t2 {

BuiltinActionResult
MockBuiltinActionController::execute(
    const BuiltinActionRequest& request)
{
    BuiltinActionResult result;

    result.type = request.type;
    result.backend = "MockBuiltinActionController";

    BuiltinActionGate gate;

    result.authorized =
        gate.authorize(request);

    if (!result.authorized)
    {
        result.status =
            BuiltinActionStatus::BLOCKED;

        result.message =
            "Built-in action blocked by command gate";

        return result;
    }

    result.sent = true;
    result.rpc_code = 0;
    result.status =
        BuiltinActionStatus::SUCCESS;

    result.message =
        "Synthetic official built-in action success";

    return result;
}

}  // namespace booster_t2
