#include "booster_t2/linear_motion_store.hpp"

namespace booster_t2 {

void LinearMotionStore::update(
    const LinearMotionResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

LinearMotionResult
LinearMotionStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

void LinearMotionStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = LinearMotionResult{};
}

}  // namespace booster_t2
