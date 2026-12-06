#include "booster_t2/low_level_state_store.hpp"

namespace booster_t2 {

void LowLevelStateStore::update(
    const LowLevelStateSnapshot& state)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_ = state;
}

LowLevelStateSnapshot
LowLevelStateStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return state_;
}

void LowLevelStateStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_ =
        LowLevelStateSnapshot{};
}

}  // namespace booster_t2
