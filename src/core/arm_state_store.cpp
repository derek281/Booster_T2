#include "booster_t2/arm_state_store.hpp"

namespace booster_t2 {

void ArmStateStore::update(
    const ArmState& state)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_ = state;
}

ArmState
ArmStateStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return state_;
}

void ArmStateStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_ = ArmState{};
}

}  // namespace booster_t2
