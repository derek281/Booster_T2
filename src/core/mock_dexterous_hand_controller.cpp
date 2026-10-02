#include "booster_t2/mock_dexterous_hand_controller.hpp"

#include "booster_t2/dexterous_hand_gate.hpp"

namespace booster_t2 {

DexterousResult
MockDexterousHandController::execute(
    const DexterousRequest& request)
{
    DexterousResult result;

    result.command = request.command;
    result.backend =
        "MockDexterousHandController";

    DexterousHandGate gate;

    result.status =
        gate.evaluate(request);

    if (result.status != DexterousStatus::READY)
    {
        result.reason =
            "Dexterous-hand request blocked";

        return result;
    }

    result.authorized = true;
    result.sent = true;
    result.rpc_code = 0;
    result.status =
        DexterousStatus::SUCCESS;

    result.reason =
        "Synthetic ControlDexterousHand success";

    return result;
}

}  // namespace booster_t2
