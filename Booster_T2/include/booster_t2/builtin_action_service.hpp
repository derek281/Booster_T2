#pragma once

#include "booster_t2/builtin_action.hpp"
#include "booster_t2/builtin_action_controller.hpp"

namespace booster_t2 {

class BuiltinActionService
{
public:
    BuiltinActionResult execute(
        BuiltinActionController& controller,
        const BuiltinActionRequest& request) const;
};

}  // namespace booster_t2
