#include "booster_t2/builtin_action_service.hpp"

namespace booster_t2 {

BuiltinActionResult
BuiltinActionService::execute(
    BuiltinActionController& controller,
    const BuiltinActionRequest& request) const
{
    return controller.execute(request);
}

}  // namespace booster_t2
