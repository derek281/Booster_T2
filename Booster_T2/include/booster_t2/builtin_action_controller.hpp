#pragma once

#include "booster_t2/builtin_action.hpp"

namespace booster_t2 {

class BuiltinActionController
{
public:
    virtual ~BuiltinActionController() = default;

    virtual BuiltinActionResult execute(
        const BuiltinActionRequest& request) = 0;
};

}  // namespace booster_t2
