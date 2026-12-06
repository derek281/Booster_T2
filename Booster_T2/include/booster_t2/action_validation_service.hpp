#pragma once

#include "booster_t2/action_validation.hpp"

namespace booster_t2 {

class ActionValidationService
{
public:
    ActionValidationResult evaluate(
        const ActionValidationRequest& request) const;
};

}  // namespace booster_t2
