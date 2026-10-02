#include "booster_t2/lateral_motion_store.hpp"

namespace booster_t2 {

void LateralMotionStore::update(
    const LateralMotionResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

LateralMotionResult
LateralMotionStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

void LateralMotionStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = LateralMotionResult{};
}

}  // namespace booster_t2
