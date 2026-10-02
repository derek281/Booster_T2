#include "booster_t2/builtin_action_gate.hpp"

namespace booster_t2 {

bool BuiltinActionGate::authorize(
    const BuiltinActionRequest& request) const
{
    return
        request.type != BuiltinActionType::NONE &&
        request.enable_hardware &&
        request.enable_commands &&
        request.explicit_execute;
}

}  // namespace booster_t2
