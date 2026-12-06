#include "booster_t2/action_validation_store.hpp"

namespace booster_t2 {

void
ActionValidationStore::update(
    const ActionValidationResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

ActionValidationResult
ActionValidationStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

}  // namespace booster_t2
