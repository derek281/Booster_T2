#pragma once

#include "booster_t2/action_sequence.hpp"
#include "booster_t2/action_sequence_backend.hpp"
#include "booster_t2/action_validation.hpp"

namespace booster_t2 {

class ActionSequenceExecutor
{
public:
    ActionSequenceResult execute(
        const ActionSequenceDefinition& sequence,
        const ActionValidationRequest& base_request,
        ActionSequenceBackend& backend) const;
};

}  // namespace booster_t2
