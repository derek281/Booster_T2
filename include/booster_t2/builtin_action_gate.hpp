#pragma once

#include "booster_t2/builtin_action.hpp"

namespace booster_t2 {

class BuiltinActionGate
{
public:
    bool authorize(
        const BuiltinActionRequest& request) const;
};

}  // namespace booster_t2
