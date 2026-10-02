#pragma once

#include "booster_t2/builtin_action_controller.hpp"

namespace booster_t2 {

class MockBuiltinActionController :
    public BuiltinActionController
{
public:
    BuiltinActionResult execute(
        const BuiltinActionRequest& request) override;
};

}  // namespace booster_t2
