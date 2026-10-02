#pragma once

#include "booster_t2/action_validation.hpp"

namespace booster_t2 {

class ActionValidator
{
public:
    ActionValidationResult validate(
        const ActionValidationRequest& request) const;
};

}  // namespace booster_t2
