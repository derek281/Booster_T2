#include "booster_t2/action_validation_service.hpp"

#include "booster_t2/action_validator.hpp"

namespace booster_t2 {

ActionValidationResult
ActionValidationService::evaluate(
    const ActionValidationRequest& request) const
{
    ActionValidator validator;

    return validator.validate(request);
}

}  // namespace booster_t2
