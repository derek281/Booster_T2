#include "booster_t2/head_control_gate.hpp"

namespace booster_t2 {

bool HeadControlGate::authorized(
    const HeadCommandRequest& request) const
{
    if (
        request.type ==
        HeadCommandType::NONE)
    {
        return false;
    }

    return
        request.enable_hardware &&
        request.enable_commands &&
        request.explicit_execute;
}

}  // namespace booster_t2
