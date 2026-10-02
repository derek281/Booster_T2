#include "booster_t2/turning_motion_store.hpp"

namespace booster_t2 {

void TurningMotionStore::update(
    const TurningMotionResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

TurningMotionResult
TurningMotionStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

void TurningMotionStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = TurningMotionResult{};
}

}  // namespace booster_t2
