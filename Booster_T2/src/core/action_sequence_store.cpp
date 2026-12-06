#include "booster_t2/action_sequence_store.hpp"

namespace booster_t2 {

void
ActionSequenceStore::update(
    const ActionSequenceResult& result)
{
    std::lock_guard<std::mutex> lock(
        mutex_);

    result_ = result;
}

ActionSequenceResult
ActionSequenceStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(
        mutex_);

    return result_;
}

}  // namespace booster_t2
