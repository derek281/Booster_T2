#pragma once

#include <mutex>

#include "booster_t2/action_validation.hpp"

namespace booster_t2 {

class ActionValidationStore
{
public:
    void update(
        const ActionValidationResult& result);

    ActionValidationResult snapshot() const;

private:
    mutable std::mutex mutex_;
    ActionValidationResult result_;
};

}  // namespace booster_t2
